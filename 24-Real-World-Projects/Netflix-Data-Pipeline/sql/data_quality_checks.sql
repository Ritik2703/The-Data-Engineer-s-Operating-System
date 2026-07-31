-- Data quality gate: run after load, before marking the pipeline successful.
-- Each query should return 0 rows. If any returns rows, fail the DAG (see dags/netflix_pipeline_dag.py).

-- 1. No duplicate primary keys
SELECT event_date, user_id, content_id, COUNT(*)
FROM fct_viewing_daily
GROUP BY 1, 2, 3
HAVING COUNT(*) > 1;

-- 2. No negative or impossible completion rates
SELECT * FROM fct_viewing_daily
WHERE avg_completion_rate < 0 OR avg_completion_rate > 1.05;

-- 3. No orphan content_id (referential check against dim_content)
SELECT f.content_id
FROM fct_viewing_daily f
LEFT JOIN dim_content d ON f.content_id = d.content_id
WHERE d.content_id IS NULL;

-- 4. Row count sanity check — flag if today's volume drops >50% vs 7-day average
WITH daily_counts AS (
    SELECT event_date, COUNT(*) AS row_count
    FROM fct_viewing_daily
    GROUP BY 1
),
avg_last_7 AS (
    SELECT AVG(row_count) AS avg_count
    FROM daily_counts
    WHERE event_date BETWEEN CURRENT_DATE - 8 AND CURRENT_DATE - 1
)
SELECT dc.event_date, dc.row_count, a.avg_count
FROM daily_counts dc, avg_last_7 a
WHERE dc.event_date = CURRENT_DATE
  AND dc.row_count < 0.5 * a.avg_count;

-- ---
-- (c) Ritik2703 | The Data Engineer's Operating System | https://github.com/Ritik2703
-- Radha Vallabh Shree Harivansh - "You have the right to work, but never to the fruit of work." - Bhagavad Gita
