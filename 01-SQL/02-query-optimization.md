# SQL - Query Optimization

## 1. Reading an Execution Plan
```sql
EXPLAIN ANALYZE SELECT * FROM orders WHERE customer_id = 12345;
```
What to look for:
- **Seq Scan** on a large table → missing index, usually the #1 fix
- **Nested Loop** with a huge row estimate → often means a missing join index
- **Sort** taking a long time → consider an index that avoids the sort, or increase `work_mem` (Postgres)
- Estimated rows vs actual rows differing a lot → stale statistics, run `ANALYZE`

## 2. Indexing Strategy
- Index columns used in `WHERE`, `JOIN`, and `ORDER BY` — not every column
- Composite index column order matters: put the most selective / most frequently filtered column first
- Covering index: include all columns a query needs so the DB never touches the table (index-only scan)
- Too many indexes slow down writes (every INSERT/UPDATE has to update every index) — don't over-index staging/write-heavy tables

## 3. Partition Pruning
On partitioned tables (common in warehouses like Snowflake/BigQuery/Redshift), always filter on the partition column so the engine skips irrelevant partitions:
```sql
-- Good: prunes partitions
SELECT * FROM events WHERE event_date >= '2026-07-01';

-- Bad: function on partition column defeats pruning
SELECT * FROM events WHERE DATE_TRUNC('month', event_date) = '2026-07-01';
```

## 4. Avoid These Common Anti-Patterns
| Anti-pattern | Why it's bad | Fix |
|---|---|---|
| `SELECT *` | Pulls unnecessary columns/IO | Select only needed columns |
| `WHERE col NOT IN (subquery)` | Breaks silently with NULLs, no index use | Use `NOT EXISTS` |
| Function on indexed column (`WHERE UPPER(name)='X'`) | Kills index usage | Functional index or store normalized value |
| Implicit type casting in JOIN/WHERE | Kills index usage | Match data types explicitly |
| Correlated subquery in SELECT list | Runs once per row | Rewrite as JOIN or window function |

## 5. Data Skew (very common real production problem)
Skew = one key has way more rows than others (e.g. one `customer_id` with 40% of all orders). Symptoms: one task/reducer takes forever while others finish instantly.
Fixes:
- Salting: add a random suffix to the skewed key, aggregate in two stages
- Broadcast the smaller side of a join instead of shuffling both sides (see Spark section)
- Pre-aggregate before joining

## 6. Query Optimization Checklist (use this before shipping any pipeline query)
- [ ] Filters pushed down as early as possible
- [ ] Joins on indexed / partitioned columns
- [ ] No `SELECT *` in production code
- [ ] `EXPLAIN` checked for seq scans on large tables
- [ ] Aggregations done after filtering, not before
- [ ] Statistics up to date (`ANALYZE` / warehouse equivalent)

---
<sub>© Ritik2703 | The Data Engineer's Operating System | https://github.com/Ritik2703</sub>
<sub>🙏 Radha Vallabh Shree Harivansh 🙏 — "Dream is not what you see in sleep, it is the thing that does not let you sleep." — APJ Abdul Kalam</sub>
