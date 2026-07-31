# SQL - Real Production Problems

Each entry: **Problem → Root Cause → Fix**. These are the kind of scenarios asked in "tell me about a time..." interview rounds.

### 1. Nightly batch job suddenly takes 6 hours instead of 40 minutes
- **Root cause:** Table grew 10x over 6 months, no new index was added, query plan flipped from index scan to seq scan once table statistics changed.
- **Fix:** Added composite index on `(status, created_at)`, ran `ANALYZE`, set up a monthly job to review slow query logs.

### 2. Duplicate rows appearing in the fact table after every backfill
- **Root cause:** Incremental load used `INSERT` instead of `MERGE`/`UPSERT`; re-running the job for the same date range duplicated rows.
- **Fix:** Rewrote load as `MERGE ON (natural_key)`, added a unique constraint as a safety net, made the job idempotent so re-runs are safe.

### 3. Deadlocks during concurrent ETL loads
- **Root cause:** Two pipeline jobs updating the same dimension table in different row order caused a lock cycle.
- **Fix:** Standardized update order (always sort by primary key before updating), reduced transaction scope, added retry-with-backoff in the ETL framework.

### 4. Silent data loss with `NOT IN`
- **Root cause:** `WHERE customer_id NOT IN (SELECT customer_id FROM excluded_customers)` — one NULL in the subquery result made the entire query return zero rows.
- **Fix:** Replaced with `NOT EXISTS`, added a data quality check to catch NULLs in key columns.

### 5. Reporting numbers didn't match between two teams
- **Root cause:** One team's query used `COUNT(DISTINCT order_id)` after a join that fanned out rows (one order joined to multiple line items), inflating counts elsewhere.
- **Fix:** Standardized a single source-of-truth aggregation layer (dbt model) so all teams query pre-aggregated, tested numbers instead of re-deriving them.

### 6. Query timeouts on a dashboard after a "small" schema change
- **Root cause:** A column's data type was changed from `INT` to `VARCHAR` upstream; downstream JOIN now had an implicit cast on every row, killing index usage.
- **Fix:** Added a data contract / schema check step in CI that fails the pipeline if a column type changes without approval.

### 7. Reconciliation job flags mismatches every day even when data is correct
- **Root cause:** Reconciliation compared floating point sums directly; rounding differences between source and target caused false positives.
- **Fix:** Used `ROUND(value, 2)` and a tolerance threshold (`ABS(diff) > 0.01`) instead of exact equality.

## Key Takeaway for Interviews
When asked "tell me about a production issue you fixed," structure your answer as: **Symptom → Investigation (what you checked, e.g. EXPLAIN, logs) → Root cause → Fix → Prevention (what you added so it doesn't happen again)**. Interviewers care more about the investigation process and prevention step than the fix itself.

---
<sub>© Ritik2703 | The Data Engineer's Operating System | https://github.com/Ritik2703</sub>
<sub>🙏 Radha Vallabh Shree Harivansh 🙏 — "Change is the law of the universe." — Bhagavad Gita</sub>
