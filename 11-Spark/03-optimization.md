# Spark Optimization

## Caching
```python
df.cache()      # store in memory (and disk if it doesn't fit), for DataFrames reused multiple times
df.persist(StorageLevel.MEMORY_AND_DISK)
df.unpersist()  # free it when done
```
Only cache DataFrames that are reused more than once downstream — caching a DataFrame used only once adds overhead for no benefit.

## File Format Choice
| Format | Notes |
|---|---|
| Parquet | Columnar, compressed, predicate pushdown, splittable — default choice for analytics |
| Delta Lake / Iceberg | Parquet + ACID transactions, time travel, schema evolution — use for warehouse/lakehouse tables |
| CSV/JSON | Avoid for anything beyond raw ingestion landing zone — no schema, no compression, slow |

## Predicate & Projection Pushdown
Spark automatically pushes filters and column selection down to the file scan when using Parquet — so filter and select early in your code even though it doesn't matter *logically* where you put it in a lazy chain, it helps the optimizer and keeps code readable.

## Adaptive Query Execution (AQE) — enable this
```python
spark.conf.set("spark.sql.adaptive.enabled", "true")
spark.conf.set("spark.sql.adaptive.skewJoin.enabled", "true")
```
AQE re-optimizes the query plan at runtime based on actual data statistics (e.g. auto-handles skew, coalesces small shuffle partitions).

## Avoid UDFs When Built-ins Exist
```python
# Slow - Python UDF serializes data between JVM and Python process per row
@F.udf("string")
def to_upper(s): return s.upper()

# Fast - stays in JVM, uses Catalyst
df.withColumn("upper_name", F.upper(F.col("name")))
```

## Executor Sizing (config tuning basics)
```
--num-executors 20
--executor-cores 4        # 4-5 is usually the sweet spot (more causes HDFS I/O contention)
--executor-memory 8g
--conf spark.sql.shuffle.partitions=200   # default 200, tune based on data size (rule of thumb: ~partition target size / 128MB)
```

## Common Optimization Checklist
- [ ] AQE enabled
- [ ] Broadcast join used for small dimension tables
- [ ] No unnecessary `.collect()` calls
- [ ] Filters/select applied early
- [ ] Output partitioned appropriately (`partitionBy` on a low-cardinality column like date)
- [ ] Avoided `.repartition()` right before a write unless needed (use `.coalesce()`)
- [ ] No unused UDFs where built-in functions would work

---
<sub>© Ritik2703 | The Data Engineer's Operating System | https://github.com/Ritik2703</sub>
<sub>🙏 Radha Vallabh Shree Harivansh 🙏 — "The world is the great gymnasium where we come to make ourselves strong." — Swami Vivekananda</sub>
