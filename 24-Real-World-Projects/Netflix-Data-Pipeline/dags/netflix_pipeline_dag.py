"""
netflix_pipeline_dag.py - Orchestrates the full Netflix-style viewing pipeline:
ingest -> clean/validate -> aggregate -> load to warehouse -> data quality check.

Production patterns demonstrated:
  - Idempotent, backfill-safe (uses {{ ds }} for the date, deletes+rewrites partition)
  - Failure alerting via callback
  - Data quality gate before marking pipeline successful
"""
from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator


def alert_on_failure(context):
    ti = context["task_instance"]
    # In production this posts to Slack/PagerDuty
    print(f"ALERT: {ti.task_id} failed in DAG {ti.dag_id} for {context['ds']}")


default_args = {
    "owner": "data-eng",
    "retries": 3,
    "retry_delay": timedelta(minutes=5),
    "on_failure_callback": alert_on_failure,
}

with DAG(
    dag_id="netflix_viewing_pipeline",
    description="End-to-end viewing analytics pipeline (ingest -> clean -> aggregate -> load)",
    default_args=default_args,
    schedule_interval="0 3 * * *",
    start_date=datetime(2026, 1, 1),
    catchup=False,
    tags=["netflix", "flagship", "daily"],
) as dag:

    ingest = BashOperator(
        task_id="ingest_raw_events",
        bash_command="python src/ingest.py --date {{ ds }}",
    )

    clean_transform = BashOperator(
        task_id="clean_and_validate",
        bash_command="spark-submit src/clean_transform.py --date {{ ds }}",
    )

    aggregate = BashOperator(
        task_id="aggregate_metrics",
        bash_command="spark-submit src/aggregate.py --date {{ ds }}",
    )

    def load_to_warehouse(**context):
        run_date = context["ds"]
        # In production: COPY/MERGE curated Parquet into Snowflake/Redshift
        print(f"Loading curated data for {run_date} into warehouse (see sql/warehouse_ddl.sql)")

    load = PythonOperator(task_id="load_to_warehouse", python_callable=load_to_warehouse)

    def data_quality_gate(**context):
        # In production: run sql/data_quality_checks.sql and raise if any check fails
        run_date = context["ds"]
        print(f"Running data quality checks for {run_date} (see sql/data_quality_checks.sql)")

    dq_check = PythonOperator(task_id="data_quality_gate", python_callable=data_quality_gate)

    ingest >> clean_transform >> aggregate >> load >> dq_check

# ---
# (c) Ritik2703 | The Data Engineer's Operating System | https://github.com/Ritik2703
# Radha Vallabh Shree Harivansh - "You have the right to work, but never to the fruit of work." - Bhagavad Gita
