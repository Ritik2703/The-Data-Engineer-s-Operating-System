# Spark Partitioning, Shuffle, Joins

## Partitioning
Data is split into partitions distributed across executors. Partition count matters a lot:
- **Too few partitions** → underutilized cluster, some executors idle
- **Too many small partitions** → scheduling overhead dominates ("small file problem" when writing out)

```python
df.rdd.getNumPartitions()          # check current partition count
df.repartition(200)                # shuffle to exactly 200 partitions (expensive, full shuffle)
df.coalesce(50)                    # reduce partitions without full shuffle (cheap, use before writing out)
```

Rule of thumb: aim for partition sizes of ~128MB–1GB each. `coalesce` for reducing, `repartition` when you need an even/random redistribution (e.g. before a heavy join).

## Shuffle — the most expensive operation in Spark
A shuffle happens whenever data with the same key needs to end up on the same executor (`groupBy`, `join`, `distinct`, `orderBy`). It involves writing to disk and transferring over the network.

Minimize shuffles by:
- Filtering and selecting columns *before* the shuffle (reduces data moved)
- Using `reduceByKey`-style patterns instead of `groupByKey` (aggregate before shuffling, not after)
- Reusing existing partitioning where possible (`bucketBy` for tables joined repeatedly)

## Broadcast Join — the #1 join optimization
When one side of a join is small (fits in executor memory, typically <a few hundred MB), broadcast it to every executor instead of shuffling both sides.
```python
from pyspark.sql import functions as F
result = big_df.join(F.broadcast(small_df), on="key")
```
Spark auto-broadcasts tables under `spark.sql.autoBroadcastJoinThreshold` (default 10MB) — but explicitly broadcasting is safer when you know the size and want to force the plan.

## Data Skew — real production headache
Symptom: 199 tasks finish in seconds, 1 task takes 40 minutes. Usually one key has disproportionately many rows (e.g. `customer_id = NULL` or a "default" bucket).

**Salting technique:**
```python
# Add random salt to skewed key, join on salted key, then aggregate
from pyspark.sql import functions as F
salted = df.withColumn("salted_key", F.concat(F.col("key"), F.lit("_"), (F.rand() * 10).cast("int")))
```

## Join Strategies Spark Chooses Between
| Strategy | When used |
|---|---|
| Broadcast Hash Join | One side small enough to fit in memory |
| Sort Merge Join | Both sides large, default for big-big joins |
| Shuffle Hash Join | One side moderately smaller, disabled by default in many versions |

Check which one Spark picked with `df.explain()`.

---
<sub>© Ritik2703 | The Data Engineer's Operating System | https://github.com/Ritik2703</sub>
<sub>🙏 Radha Vallabh Shree Harivansh 🙏 — "A person can rise through the efforts of their own mind." — Bhagavad Gita</sub>
