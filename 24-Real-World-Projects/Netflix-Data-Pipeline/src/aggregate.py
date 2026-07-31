"""
aggregate.py - Spark job: aggregates cleaned viewing events into daily
engagement metrics per user/content/genre — the recommendation-ready dataset.

Handles real-world problems:
  - Data skew (one viral title = huge share of events)  -> salting before shuffle
  - Late-arriving data                                    -> 3-day lookback reprocessing
  - Idempotent re-runs                                    -> overwrite exact partition, not append
"""
import argparse
import logging
from datetime import datetime, timedelta

from pyspark.sql import SparkSession, functions as F, Window

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("aggregate")


def get_spark():
    return (
        SparkSession.builder.appName("netflix_aggregate")
        .config("spark.sql.adaptive.enabled", "true")
        .config("spark.sql.adaptive.skewJoin.enabled", "true")
        .getOrCreate()
    )


def salted_content_agg(df, salt_buckets: int = 8):
    """Demonstrates the salting pattern for a skewed groupBy key (content_id),
    since one viral title dominates the dataset (see src/ingest.py)."""
    salted = df.withColumn("salt", (F.rand() * salt_buckets).cast("int"))

    stage1 = (
        salted.groupBy("content_id", "salt")
        .agg(
            F.sum("watch_seconds").alias("watch_seconds_partial"),
            F.count("*").alias("views_partial"),
        )
    )

    stage2 = (
        stage1.groupBy("content_id")
        .agg(
            F.sum("watch_seconds_partial").alias("total_watch_seconds"),
            F.sum("views_partial").alias("total_views"),
        )
    )
    return stage2


def run(run_date: str):
    spark = get_spark()
    processed_path = "data/processed/viewing_events"
    curated_path = "data/curated"

    # 3-day lookback window to catch late-arriving events for recent dates
    run_dt = datetime.strptime(run_date, "%Y-%m-%d")
    lookback_dates = [(run_dt - timedelta(days=i)).strftime("%Y-%m-%d") for i in range(3)]
    paths = [f"{processed_path}/event_date={d}" for d in lookback_dates]

    df = spark.read.parquet(*paths)

    # --- fct_viewing_daily: per user/content daily engagement ---
    fct_viewing_daily = (
        df.groupBy("event_date", "user_id", "content_id", "genre")
        .agg(
            F.sum("watch_seconds").alias("watch_seconds"),
            F.avg("completion_rate").alias("avg_completion_rate"),
            F.count("*").alias("session_count"),
        )
    )

    # --- content popularity, using the skew-safe salted aggregation ---
    content_popularity = salted_content_agg(df)

    # --- genre affinity per user (feeds recommendation feature store) ---
    genre_affinity = (
        df.groupBy("user_id", "genre")
        .agg(F.sum("watch_seconds").alias("genre_watch_seconds"))
        .withColumn(
            "rank",
            F.row_number().over(
                Window.partitionBy("user_id").orderBy(F.desc("genre_watch_seconds"))
            ),
        )
    )

    # Idempotent write: overwrite exact partition, safe to re-run for same date
    (fct_viewing_daily.write.mode("overwrite")
        .partitionBy("event_date")
        .parquet(f"{curated_path}/fct_viewing_daily/event_date={run_date}"))

    (content_popularity.write.mode("overwrite")
        .parquet(f"{curated_path}/content_popularity/event_date={run_date}"))

    (genre_affinity.write.mode("overwrite")
        .parquet(f"{curated_path}/genre_affinity/event_date={run_date}"))

    logger.info("Aggregation complete for %s (lookback: %s)", run_date, lookback_dates)
    spark.stop()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--date", required=True)
    args = parser.parse_args()
    run(args.date)

# ---
# (c) Ritik2703 | The Data Engineer's Operating System | https://github.com/Ritik2703
# Radha Vallabh Shree Harivansh - "Arise, awake, and stop not till the goal is reached." - Swami Vivekananda
