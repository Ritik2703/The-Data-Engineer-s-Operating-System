# SQL Cheatsheet

```sql
-- Window functions
ROW_NUMBER() OVER (PARTITION BY col ORDER BY col2)
RANK() OVER (...)          -- gaps after ties
DENSE_RANK() OVER (...)    -- no gaps
LAG(col, 1) OVER (...)     -- previous row value
LEAD(col, 1) OVER (...)    -- next row value
SUM(col) OVER (PARTITION BY x ORDER BY y ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)

-- Dedup keep latest
WITH r AS (SELECT *, ROW_NUMBER() OVER (PARTITION BY key ORDER BY updated_at DESC) rn FROM t)
SELECT * FROM r WHERE rn = 1;

-- Upsert (Postgres)
INSERT INTO t (id, val) VALUES (1, 'a')
ON CONFLICT (id) DO UPDATE SET val = EXCLUDED.val;

-- Upsert (Snowflake/SQL Server style MERGE)
MERGE INTO target t USING source s ON t.id = s.id
WHEN MATCHED THEN UPDATE SET t.val = s.val
WHEN NOT MATCHED THEN INSERT (id, val) VALUES (s.id, s.val);

-- Anti-join (safe NULL-proof version of NOT IN)
SELECT * FROM a WHERE NOT EXISTS (SELECT 1 FROM b WHERE b.id = a.id);

-- Pivot
SELECT id, SUM(CASE WHEN month='Jan' THEN val END) AS jan FROM t GROUP BY id;

-- Gaps and islands (streaks)
login_date - ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY login_date)::int AS grp
```

| Concept | One-liner |
|---|---|
| Index | Speeds up reads, slows down writes |
| Partition pruning | Filter on partition column, avoid functions on it |
| NOT IN vs NOT EXISTS | Prefer NOT EXISTS — NULL-safe |
| UNION vs UNION ALL | UNION ALL is faster, no dedup |
| Clustered index | Defines physical row order, one per table |

---
<sub>© Ritik2703 | The Data Engineer's Operating System | https://github.com/Ritik2703</sub>
<sub>🙏 Radha Vallabh Shree Harivansh 🙏 — "Excellence is a continuous process, not an accident." — APJ Abdul Kalam</sub>
