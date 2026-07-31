# pandas Patterns + When to Switch to PySpark

## pandas: Efficient Patterns
```python
import pandas as pd

# Read large CSVs in chunks instead of all at once
for chunk in pd.read_csv("orders.csv", chunksize=100_000):
    process(chunk)

# Vectorized ops instead of .apply() row-by-row (10-100x faster)
df["total"] = df["price"] * df["qty"]          # good
df["total"] = df.apply(lambda r: r.price * r.qty, axis=1)  # avoid — slow

# Efficient dtype usage saves memory
df["category"] = df["category"].astype("category")
df["id"] = pd.to_numeric(df["id"], downcast="integer")

# merge with indicator to debug join mismatches
merged = df1.merge(df2, on="key", how="outer", indicator=True)
merged["_merge"].value_counts()   # see left_only / right_only / both
```

## When pandas Is Not Enough → Switch to PySpark
| Signal | Action |
|---|---|
| Data doesn't fit in memory on one machine | Spark |
| Job needs to scale horizontally across a cluster | Spark |
| Single-machine batch job, data fits in RAM (<a few GB) | pandas is fine, and faster to write |
| Streaming/near-real-time processing | Spark Structured Streaming / Kafka |

## PySpark Basics (mirrors pandas syntax closely)
```python
from pyspark.sql import SparkSession
from pyspark.sql import functions as F

spark = SparkSession.builder.appName("orders_etl").getOrCreate()

df = spark.read.parquet("s3://bucket/orders/")

result = (
    df.filter(F.col("status") == "completed")
      .groupBy("customer_id")
      .agg(F.sum("amount").alias("total_spend"),
           F.count("*").alias("order_count"))
      .orderBy(F.desc("total_spend"))
)

result.write.mode("overwrite").partitionBy("order_date").parquet("s3://bucket/agg/")
```

## Common Mistake: Using pandas UDFs in Spark Without Understanding the Cost
```python
# Slow — row-by-row Python UDF, breaks Spark's optimizations
@F.udf("double")
def slow_calc(x):
    return x * 1.1

# Better — use built-in Spark functions, stays in the JVM/Catalyst optimizer
df.withColumn("adjusted", F.col("amount") * 1.1)
```

---
<sub>© Ritik2703 | The Data Engineer's Operating System | https://github.com/Ritik2703</sub>
<sub>🙏 Radha Vallabh Shree Harivansh 🙏 — "Failure will never overtake me if my determination to succeed is strong enough." — APJ Abdul Kalam</sub>
