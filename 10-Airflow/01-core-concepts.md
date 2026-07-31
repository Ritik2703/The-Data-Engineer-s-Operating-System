# Airflow Core Concepts

## DAG (Directed Acyclic Graph)
A DAG defines *what* runs and in what order — not the data itself.

```python
from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta

default_args = {
    "owner": "data-eng",
    "retries": 3,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="orders_daily_pipeline",
    default_args=default_args,
    schedule_interval="0 2 * * *",   # 2 AM daily (cron syntax)
    start_date=datetime(2026, 1, 1),
    catchup=False,
    tags=["orders", "daily"],
) as dag:

    def extract(**context):
        ...

    def transform(**context):
        ...

    def load(**context):
        ...

    extract_task = PythonOperator(task_id="extract", python_callable=extract)
    transform_task = PythonOperator(task_id="transform", python_callable=transform)
    load_task = PythonOperator(task_id="load", python_callable=load)

    extract_task >> transform_task >> load_task
```

## Key Concepts
- **Operator** — a template for a task (`PythonOperator`, `BashOperator`, `SparkSubmitOperator`, `PostgresOperator`, etc.)
- **Task** — an instantiated operator inside a DAG
- **Task Instance** — one run of a task for a specific `execution_date`
- **Sensor** — a special operator that waits for a condition (file arrival, external DAG completion, API status) before proceeding
- **Executor** — how tasks actually run: `SequentialExecutor` (dev only), `LocalExecutor`, `CeleryExecutor`, `KubernetesExecutor` (production, isolates each task in its own pod)

## Scheduling: `execution_date` vs Actual Run Time
The most confusing/most-asked concept: Airflow's `execution_date` represents the **start of the interval being processed**, not when the DAG actually runs. A DAG scheduled `@daily` running on Jan 2 has `execution_date = Jan 1` — it's processing "yesterday's" full day of data. (Airflow 2.2+ calls this `logical_date`.)

## Sensors — waiting on external conditions
```python
from airflow.sensors.filesystem import FileSensor

wait_for_file = FileSensor(
    task_id="wait_for_upstream_file",
    filepath="/data/incoming/orders_{{ ds }}.csv",
    poke_interval=60,
    timeout=60 * 60 * 6,   # fail after 6 hours of waiting
    mode="reschedule",     # frees the worker slot while waiting (vs "poke" which holds it)
)
```

## Task Dependencies
```python
task_a >> task_b >> task_c          # sequential
task_a >> [task_b, task_c]          # fan-out
[task_b, task_c] >> task_d          # fan-in
task_a.set_downstream(task_b)       # explicit method form
```

---
<sub>© Ritik2703 | The Data Engineer's Operating System | https://github.com/Ritik2703</sub>
<sub>🙏 Radha Vallabh Shree Harivansh 🙏 — "You have the right to work, but never to the fruit of work." — Bhagavad Gita</sub>
