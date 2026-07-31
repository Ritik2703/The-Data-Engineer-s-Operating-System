# dbt Core Concepts

## Models — just `SELECT` statements dbt turns into tables/views
```sql
-- models/marts/fct_orders.sql
WITH orders AS (
    SELECT * FROM {{ ref('stg_orders') }}
),
customers AS (
    SELECT * FROM {{ ref('stg_customers') }}
)
SELECT
    o.order_id,
    o.order_date,
    c.customer_name,
    o.amount
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
```
- `{{ ref('model_name') }}` — references another dbt model, builds the dependency graph (DAG) automatically
- `{{ source('raw_db', 'orders') }}` — references a raw source table, declared in a `sources.yml`

## Materializations
| Type | Behavior | Use for |
|---|---|---|
| `view` | Query runs every time it's selected from | Lightweight, frequently-changing logic |
| `table` | Fully rebuilt every run | Smaller tables, full refresh acceptable |
| `incremental` | Only new/changed rows processed | Large fact tables — critical for cost/performance |
| `ephemeral` | Inlined as a CTE into downstream models, never created as an object | Reusable logic that doesn't need its own table |

```sql
{{ config(materialized='incremental', unique_key='order_id') }}

SELECT * FROM {{ source('raw', 'orders') }}
{% if is_incremental() %}
WHERE updated_at > (SELECT MAX(updated_at) FROM {{ this }})
{% endif %}
```

## Jinja + Macros — reusable SQL logic
```sql
{% macro cents_to_dollars(column_name) %}
    ({{ column_name }} / 100.0)
{% endmacro %}

-- usage
SELECT {{ cents_to_dollars('amount_cents') }} AS amount_dollars FROM orders
```

## Project Structure (standard convention)
```
models/
  staging/       -- 1:1 with source tables, light cleaning (renaming, type casting)
  intermediate/  -- reusable joined/transformed logic
  marts/         -- final business-facing tables (fact/dim)
sources.yml       -- declares raw tables dbt reads from
schema.yml        -- documents + tests columns per model
```

---
<sub>© Ritik2703 | The Data Engineer's Operating System | https://github.com/Ritik2703</sub>
<sub>🙏 Radha Vallabh Shree Harivansh 🙏 — "Strength is life, weakness is death." — Swami Vivekananda</sub>
