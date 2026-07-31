# Spark Core Concepts

## RDD vs DataFrame vs Dataset
- **RDD** — low-level, no schema, no optimizer. Rarely written directly today; good to understand conceptually for interviews.
- **DataFrame** — schema-aware, goes through the Catalyst optimizer. What you use 95% of the time.
- **Dataset** — typed DataFrame (Scala/Java only, not Python).

## Lazy Evaluation
Nothing runs until an **action** is called. Transformations just build a logical plan (DAG).

```python
df2 = df.filter(F.col("status") == "active")   # transformation - nothing runs yet
df3 = df2.groupBy("region").count()             # transformation - still nothing runs
df3.show()                                       # ACTION - triggers execution
```

**Transformations** (lazy): `filter`, `select`, `groupBy`, `join`, `withColumn`, `orderBy`
**Actions** (trigger execution): `show()`, `count()`, `collect()`, `write()`, `take()`

Why it matters: Spark can optimize the *entire chain* before running anything (predicate pushdown, column pruning) — this is why you should chain transformations rather than materializing intermediate DataFrames unnecessarily.

## Transformations: Narrow vs Wide
- **Narrow** (no shuffle, fast): `filter`, `select`, `withColumn`, `union`
- **Wide** (requires shuffle across the network, expensive): `groupBy`, `join`, `distinct`, `repartition`, `orderBy`

This distinction is the single most important thing for understanding Spark performance.

## Spark Architecture
```
Driver (runs your main program, builds DAG, schedules tasks)
   │
   ├── Executor 1 (JVM process on a worker node, runs tasks, holds cached data)
   ├── Executor 2
   └── Executor N
```
- **Job** = triggered by an action
- **Stage** = a set of tasks that can run without a shuffle (bounded by wide transformations)
- **Task** = unit of work on one partition, runs on one executor core

## collect() — Use With Extreme Caution
```python
data = df.collect()  # pulls ALL rows to the driver's memory — OOMs on large data
```
Use `.show(n)`, `.take(n)`, or write to storage instead, unless you're certain the result is small (e.g. after an aggregation).

---
<sub>© Ritik2703 | The Data Engineer's Operating System | https://github.com/Ritik2703</sub>
<sub>🙏 Radha Vallabh Shree Harivansh 🙏 — "Excellence is a continuous process, not an accident." — APJ Abdul Kalam</sub>
