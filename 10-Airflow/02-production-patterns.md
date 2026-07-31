# Airflow Production Patterns

## 1. Dynamic DAG Generation (metadata-driven, ties to the Python metadata-driven pattern)
```python
SOURCES = ["orders", "customers", "products"]

for source in SOURCES:
    dag_id = f"ingest_{source}"
    globals()[dag_id] = build_ingestion_dag(source)  # factory function returns a DAG
```
Used when you have many similar pipelines (e.g. one per source table) and don't want 50 near-duplicate DAG files.

## 2. XComs — passing small data between tasks
```python
def extract(**context):
    row_count = 1500
    context["ti"].xcom_push(key="row_count", value=row_count)

def validate(**context):
    row_count = context["ti"].xcom_pull(task_ids="extract", key="row_count")
    if row_count == 0:
        raise ValueError("No rows extracted")
```
XComs are for small metadata (counts, file paths, flags) — never pass large datasets through XComs (they're stored in the metadata DB).

## 3. SLAs and Alerting
```python
def slack_alert_on_failure(context):
    task_instance = context["task_instance"]
    send_slack_message(f"❌ {task_instance.task_id} failed in {task_instance.dag_id}")

default_args = {
    "on_failure_callback": slack_alert_on_failure,
    "sla": timedelta(hours=2),   # alert if task takes longer than expected
}
```

## 4. Idempotent + Backfill-Safe Tasks
```python
def load(**context):
    execution_date = context["ds"]  # e.g. "2026-07-19"
    delete_partition(table="orders_fact", partition_date=execution_date)
    insert_partition(table="orders_fact", partition_date=execution_date, data=transformed_data)
```
This makes `airflow tasks run` or a manual backfill for any past date safe to re-execute without creating duplicates.

## 5. Task Groups (organizing complex DAGs visually)
```python
from airflow.utils.task_group import TaskGroup

with TaskGroup("extract_group") as extract_group:
    extract_orders = PythonOperator(task_id="extract_orders", ...)
    extract_customers = PythonOperator(task_id="extract_customers", ...)
```

## 6. Connections & Secrets
Never hardcode credentials in DAG files — use Airflow **Connections** (`Admin > Connections` or set via env vars `AIRFLOW_CONN_*`) and a secrets backend (AWS Secrets Manager / HashiCorp Vault) in production.

## 7. Testing DAGs in CI
```bash
# Catch import errors / cycles before merging
airflow dags list-import-errors
python -m pytest tests/test_dag_integrity.py
```
A basic `test_dag_integrity.py` loads every DAG file and asserts no import errors and no cycles — this is the minimum CI check every DE repo should have.

---
<sub>© Ritik2703 | The Data Engineer's Operating System | https://github.com/Ritik2703</sub>
<sub>🙏 Radha Vallabh Shree Harivansh 🙏 — "Arise, awake, and stop not till the goal is reached." — Swami Vivekananda</sub>
