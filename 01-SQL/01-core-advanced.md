# SQL - Core Advanced Concepts

## 1. Window Functions (most tested topic in DE interviews)

Window functions let you compute across a set of rows *related to the current row* without collapsing them like GROUP BY does.

```sql
-- Running total of daily revenue per store
SELECT
    store_id,
    order_date,
    daily_revenue,
    SUM(daily_revenue) OVER (
        PARTITION BY store_id
        ORDER BY order_date
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS running_total
FROM daily_store_revenue;
```

Key functions to master:
- `ROW_NUMBER()`, `RANK()`, `DENSE_RANK()` — dedup and top-N-per-group problems
- `LAG()` / `LEAD()` — period-over-period comparisons (e.g. day-over-day growth)
- `SUM()/AVG()/COUNT() OVER()` — running totals, moving averages
- `NTILE(n)` — bucketing rows into n groups (e.g. quartiles)
- `FIRST_VALUE()` / `LAST_VALUE()` — first/last event per session

**Classic interview pattern — "top 3 products per category by sales":**
```sql
SELECT * FROM (
    SELECT
        category,
        product_name,
        sales,
        DENSE_RANK() OVER (PARTITION BY category ORDER BY sales DESC) AS rnk
    FROM product_sales
) t
WHERE rnk <= 3;
```

**Classic interview pattern — "remove duplicate rows, keep latest":**
```sql
WITH ranked AS (
    SELECT *,
        ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY updated_at DESC) AS rn
    FROM customers
)
SELECT * FROM ranked WHERE rn = 1;
```

## 2. CTEs and Recursive Queries

CTEs (`WITH` clause) make multi-step transformations readable — this is what you write instead of nested subqueries in production SQL.

```sql
WITH monthly_orders AS (
    SELECT customer_id, DATE_TRUNC('month', order_date) AS month, COUNT(*) AS orders
    FROM orders
    GROUP BY 1, 2
),
customer_avg AS (
    SELECT customer_id, AVG(orders) AS avg_monthly_orders
    FROM monthly_orders
    GROUP BY 1
)
SELECT * FROM customer_avg WHERE avg_monthly_orders > 5;
```

**Recursive CTE — org hierarchy / bill-of-materials problems (very common interview ask):**
```sql
WITH RECURSIVE org_chart AS (
    SELECT employee_id, manager_id, name, 1 AS level
    FROM employees
    WHERE manager_id IS NULL

    UNION ALL

    SELECT e.employee_id, e.manager_id, e.name, oc.level + 1
    FROM employees e
    JOIN org_chart oc ON e.manager_id = oc.employee_id
)
SELECT * FROM org_chart ORDER BY level;
```

## 3. Set Operations
- `UNION` (dedup) vs `UNION ALL` (no dedup, faster — use this in pipelines whenever you know there are no dupes)
- `INTERSECT` — rows common to both queries
- `EXCEPT` / `MINUS` — rows in first query not in second (useful for reconciliation checks between source and target tables)

## 4. Joins Beyond the Basics
- `FULL OUTER JOIN` for reconciliation ("what's in source but not target and vice versa")
- Self-joins for sequential event comparison
- `LATERAL JOIN` / `CROSS APPLY` — join a table to a correlated subquery per row (e.g. "top 3 orders per customer" without window functions, common in SQL Server/Postgres)
- Anti-joins: `WHERE NOT EXISTS (...)` — usually faster than `NOT IN` (which breaks silently on NULLs — a classic production bug)

## 5. Pivoting and Unpivoting
```sql
SELECT
    product_id,
    SUM(CASE WHEN month = 'Jan' THEN sales END) AS jan_sales,
    SUM(CASE WHEN month = 'Feb' THEN sales END) AS feb_sales
FROM monthly_sales
GROUP BY product_id;
```

## 6. Gaps and Islands Problem
Detecting consecutive sequences (e.g. "find streaks of consecutive login days") — very common in DE interviews:
```sql
WITH numbered AS (
    SELECT user_id, login_date,
        login_date - (ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY login_date))::int AS grp
    FROM user_logins
)
SELECT user_id, MIN(login_date) AS streak_start, MAX(login_date) AS streak_end, COUNT(*) AS streak_len
FROM numbered
GROUP BY user_id, grp
ORDER BY streak_len DESC;
```

---
<sub>© Ritik2703 | The Data Engineer's Operating System | https://github.com/Ritik2703</sub>
<sub>🙏 Radha Vallabh Shree Harivansh 🙏 — "Arise, awake, and stop not till the goal is reached." — Swami Vivekananda</sub>
