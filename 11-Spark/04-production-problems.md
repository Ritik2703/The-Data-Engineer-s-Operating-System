# Spark - Real Production Problems

### 1. Job fails with OutOfMemoryError (executor)
- **Cause:** A `.collect()` call on a large DataFrame, or a broadcast join where the "small" table turned out to be huge after an upstream data change.
- **Fix:** Removed `.collect()`, wrote intermediate results to storage instead; added a size check before broadcasting; increased `spark.sql.autoBroadcastJoinThreshold` monitoring/alerting.

### 2. One task takes 45 minutes while the other 199 finish in 30 seconds
- **Cause:** Data skew — one `customer_id = -1` "unknown customer" bucket had 60% of rows.
- **Fix:** Salting technique on the join key + AQE skew join handling enabled.

### 3. Job produces thousands of tiny output files ("small file problem")
- **Cause:** Too many partitions relative to data size when writing out (e.g. `repartition(1000)` on a 2GB dataset), which then slows down every downstream read (especially Hive/HDFS metadata overhead).
- **Fix:** `coalesce()` before write to target ~128MB-1GB per file; for Delta tables, ran `OPTIMIZE` (file compaction) on a schedule.

### 4. Pipeline works in dev, extremely slow in production
- **Cause:** Dev tested on a small sample where a shuffle join looked fine; production data triggered a full shuffle sort-merge join on two huge tables.
- **Fix:** Added a data-size-aware test environment (sampled but representative production data), explicitly broadcast the smaller dimension table.

### 5. Silent data loss after a schema change upstream
- **Cause:** Source added a new column; Spark job used a hardcoded schema on read (`StructType(...)`) instead of inferring, and mismatched columns were silently dropped instead of failing.
- **Fix:** Added `mergeSchema` option for Parquet/Delta reads where appropriate, plus a schema validation step that fails loudly (not silently) on unexpected changes.

### 6. Job that used to take 20 minutes now takes 3 hours after a "minor" cluster change
- **Cause:** Cluster autoscaler reduced default executor memory; shuffle spilled to disk heavily.
- **Fix:** Reviewed Spark UI's "Stages" tab for shuffle spill metrics, right-sized executor memory, tuned `spark.sql.shuffle.partitions`.

## Debugging Checklist When a Spark Job Misbehaves
1. Check the **Spark UI** — Stages tab for skew (task duration variance), spill to disk, shuffle read/write size
2. Check `df.explain(True)` for the physical plan — is it doing a broadcast join where expected?
3. Check partition count vs data size
4. Check executor logs for GC pressure / OOM
5. Check if AQE is enabled

---
<sub>© Ritik2703 | The Data Engineer's Operating System | https://github.com/Ritik2703</sub>
<sub>🙏 Radha Vallabh Shree Harivansh 🙏 — "Failure will never overtake me if my determination to succeed is strong enough." — APJ Abdul Kalam</sub>
