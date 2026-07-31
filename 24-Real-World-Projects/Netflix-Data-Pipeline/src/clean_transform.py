"""
clean_transform.py - Spark job: reads raw viewing events, validates, dedupes,
and writes clean Parquet to the processed zone, partitioned by date.

Handles real-world problems:
  - Duplicate events (client retries)         -> dedupe on natural key
  - Malformed / out-of-range values            -> quarantine, don't silently drop
  - Schema drift                               -> fail loudly on unexpected schema
"""
import argparse
import logging

from pyspark.sql import SparkSession, functions as F, Window

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("clean_transform")

EXPECTED_COLUMNS = {
    "event_id", "user_id", "content_id", "session_id", "genre",
    "watch_seconds", "content_length_seconds", "event_time", "device",
}


def get_spark():
    return (
        SparkSession.builder.appName("netflix_clean_transform")
        .config("spark.sql.adaptive.enabled", "true")
        .config("spark.sql.adaptive.skewJoin.enabled", "true")
        .getOrCreate()
    )


def validate_schema(df):
    actual_columns = set(df.columns)
    missing = EXPECTED_COLUMNS - actual_columns
    if missing:
        # Fail loudly instead of silently proceeding with missing columns
        raise ValueError(f"Schema drift detected. Missing expected columns: {missing}")


def clean(df):
    # Dedupe on natural key, keep first occurrence (client-retry duplicates)
    w = Window.partitionBy("event_id").orderBy(F.col("event_time"))
    df = df.withColumn("rn", F.row_number().over(w)).filter(F.col("rn") == 1).drop("rn")

    # Quarantine malformed rows instead of silently dropping them
    valid = df.filter(
        (F.col("watch_seconds") > 0)
        & (F.col("content_length_seconds") > 0)
        & (F.col("watch_seconds") <= F.col("content_length_seconds") * 1.05)  # allow small buffer
    )
    quarantined = df.exceptAll(valid)

    valid = valid.withColumn(
        "completion_rate",
        F.round(F.col("watch_seconds") / F.col("content_length_seconds"), 4),
    ).withColumn("event_date", F.to_date("event_time"))

    return valid, quarantined


def run(run_date: str):
    spark = get_spark()
    raw_path = f"data/raw/viewing_events/{run_date}/events.json"
    processed_path = "data/processed/viewing_events"
    quarantine_path = "data/quarantine/viewing_events"

    df = spark.read.json(raw_path)
    validate_schema(df)

    clean_df, quarantined_df = clean(df)

    row_count = clean_df.count()
    if row_count == 0:
        raise ValueError(f"Zero valid rows after cleaning for {run_date} — aborting write")

    logger.info("Clean rows: %s | Quarantined rows: %s", row_count, quarantined_df.count())

    (clean_df.write.mode("overwrite")
        .partitionBy("event_date")
        .parquet(f"{processed_path}/event_date={run_date}"))

    if quarantined_df.count() > 0:
        (quarantined_df.write.mode("overwrite")
            .parquet(f"{quarantine_path}/event_date={run_date}"))

    spark.stop()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--date", required=True)
    args = parser.parse_args()
    run(args.date)

# ---
# (c) Ritik2703 | The Data Engineer's Operating System | https://github.com/Ritik2703
# Radha Vallabh Shree Harivansh - "Dream is not what you see in sleep, it is the thing that does not let you sleep." - APJ Abdul Kalam
