# dbt Testing & Documentation

## Built-in Tests (in schema.yml)
```yaml
models:
  - name: fct_orders
    columns:
      - name: order_id
        tests:
          - unique
          - not_null
      - name: customer_id
        tests:
          - not_null
          - relationships:
              to: ref('dim_customers')
              field: customer_id
      - name: status
        tests:
          - accepted_values:
              values: ['pending', 'completed', 'cancelled']
```

## Custom (Singular) Tests
```sql
-- tests/assert_positive_amounts.sql
-- A test fails if this query returns ANY rows
SELECT * FROM {{ ref('fct_orders') }}
WHERE amount < 0
```

## Custom Generic Tests
```sql
-- macros/test_is_valid_email.sql
{% test is_valid_email(model, column_name) %}
SELECT * FROM {{ model }}
WHERE {{ column_name }} NOT LIKE '%@%.%'
{% endtest %}
```

## Documentation
```bash
dbt docs generate   # builds docs site with model DAG, descriptions, column docs
dbt docs serve      # view locally
```
```yaml
models:
  - name: fct_orders
    description: "One row per order, joined with customer info. Refreshed daily."
    columns:
      - name: order_id
        description: "Primary key, unique order identifier"
```

## Running Tests in CI
```bash
dbt run --select state:modified+   # only run models changed vs a stored manifest (fast CI)
dbt test
```
Tests failing should block a PR merge — this is the core of "data quality as code."

---
<sub>© Ritik2703 | The Data Engineer's Operating System | https://github.com/Ritik2703</sub>
<sub>🙏 Radha Vallabh Shree Harivansh 🙏 — "Learning gives creativity, creativity leads to thinking, thinking provides knowledge." — APJ Abdul Kalam</sub>
