# dbt Production Patterns

## SCD Type 2 with dbt snapshots
```sql
-- snapshots/customers_snapshot.sql
{% snapshot customers_snapshot %}
{{
    config(
      target_schema='snapshots',
      unique_key='customer_id',
      strategy='timestamp',
      updated_at='updated_at',
    )
}}
SELECT * FROM {{ source('raw', 'customers') }}
{% endsnapshot %}
```
Running `dbt snapshot` on a schedule automatically maintains `dbt_valid_from`/`dbt_valid_to` columns — full SCD Type 2 history without writing merge logic by hand.

## Incremental Model Strategy for Large Fact Tables
```sql
{{ config(
    materialized='incremental',
    unique_key='order_id',
    incremental_strategy='merge',   -- vs 'delete+insert', warehouse-dependent
    partition_by={'field': 'order_date', 'data_type': 'date'}
) }}

SELECT * FROM {{ source('raw', 'orders') }}
{% if is_incremental() %}
WHERE order_date > (SELECT MAX(order_date) FROM {{ this }})
{% endif %}
```

## CI/CD for dbt (Slim CI pattern)
```yaml
# .github/workflows/dbt_ci.yml
- name: Run dbt on modified models only
  run: |
    dbt deps
    dbt run --select state:modified+ --state ./prod-manifest
    dbt test --select state:modified+ --state ./prod-manifest
```
Only builds/tests models affected by the PR's changes — full project runs are too slow/expensive for every commit.

## Common Mistakes
- Not using `ref()`/`source()` consistently (hardcoding table names breaks the DAG and lineage)
- Making everything a `table` materialization — expensive at scale, use `incremental` for fact tables
- No tests on primary keys — the single most valuable test to add everywhere
- Business logic duplicated across models instead of centralized in `intermediate/`

# Interview Questions
1. What's the difference between `ref()` and `source()`?
2. Explain materializations and when to use `incremental` vs `table`.
3. How does dbt implement SCD Type 2? What are `dbt_valid_from`/`dbt_valid_to`?
4. How would you set up Slim CI for a large dbt project?
5. What's the difference between a generic test and a singular test?
6. How do you handle a late-arriving/backfilled row in an incremental model?
7. What's `state:modified+` and why does it matter for CI cost/speed?
8. How do you enforce not-null/unique tests on your primary keys across an entire project?

---
<sub>© Ritik2703 | The Data Engineer's Operating System | https://github.com/Ritik2703</sub>
<sub>🙏 Radha Vallabh Shree Harivansh 🙏 — "The soul that is not moved, the man who does not feel, becomes fit for eternity." — Bhagavad Gita</sub>
