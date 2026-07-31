# Spark Cheatsheet

```python
from pyspark.sql import SparkSession, functions as F

spark = SparkSession.builder.appName("job") \
    .config("spark.sql.adaptive.enabled", "true") \
    .config("spark.sql.adaptive.skewJoin.enabled", "true") \
    .getOrCreate()

df = spark.read.parquet("path")

# Broadcast join
df.join(F.broadcast(small_df), "key")

# Repartition vs coalesce
df.repartition(200)     # full shuffle, even distribution
df.coalesce(50)          # no shuffle, reduce only, use before write

# Cache
df.cache(); df.count()   # materialize the cache
df.unpersist()

# Write partitioned
df.write.mode("overwrite").partitionBy("date").parquet("path")

# Inspect plan
df.explain(True)

# Check partitions
df.rdd.getNumPartitions()
```

| Symptom | Likely cause | Fix |
|---|---|---|
| One task very slow | Skew | Salting, AQE skew join |
| OOM on driver | `.collect()` on big data | Avoid collect, write instead |
| Thousands of tiny files | Too many partitions on write | `coalesce()` before write |
| Job slow, high shuffle | Wide transformations | Broadcast small side, filter early |

---
<sub>© Ritik2703 | The Data Engineer's Operating System | https://github.com/Ritik2703</sub>
<sub>🙏 Radha Vallabh Shree Harivansh 🙏 — "All the powers in the universe are already ours, we only cover our eyes and cry that it is dark." — Swami Vivekananda</sub>
