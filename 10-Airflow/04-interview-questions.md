# Airflow Interview Questions

1. What is a DAG and why must it be acyclic?
2. Explain `execution_date`/`logical_date` — why is it the start of the interval, not the run time?
3. Difference between `SequentialExecutor`, `LocalExecutor`, `CeleryExecutor`, `KubernetesExecutor`?
4. What's a Sensor and what's the difference between `poke` and `reschedule` mode?
5. How do you pass data between tasks? What are the limits of XCom?
6. How would you design a DAG so backfills are safe to run?
7. What is a Task Group and why use one?
8. How do you handle a task that depends on an external system being ready (e.g. a file landing in S3)?
9. What's `catchup=True` vs `False` and when would you want each?
10. How would you dynamically generate 50 similar DAGs from a config list?
11. How do you set up SLA alerts and failure notifications?
12. What happens if the Airflow scheduler goes down mid-DAG-run?
13. How do you test a DAG file before merging to production?
14. Describe how you'd debug a DAG that's stuck in "running" state.
15. What's the difference between a `retry` and Airflow re-triggering the whole DAG?
16. How would you design a DAG to process late-arriving data gracefully?
17. What's connection pooling / connection management best practice in Airflow tasks touching a DB?
18. Explain how the KubernetesExecutor isolates tasks and why that's useful for resource management.

## Cheatsheet
```python
with DAG("id", schedule_interval="@daily", start_date=datetime(2026,1,1), catchup=False) as dag:
    t1 >> t2 >> t3
    t1 >> [t2, t3]

# XCom
context["ti"].xcom_push(key="k", value=v)
context["ti"].xcom_pull(task_ids="task_id", key="k")

# Sensor
FileSensor(task_id="wait", filepath="path/{{ ds }}.csv", mode="reschedule", timeout=21600)

# CLI
airflow dags list
airflow dags trigger <dag_id>
airflow tasks test <dag_id> <task_id> <date>
airflow dags backfill <dag_id> -s 2026-01-01 -e 2026-01-31
```

---
<sub>© Ritik2703 | The Data Engineer's Operating System | https://github.com/Ritik2703</sub>
<sub>🙏 Radha Vallabh Shree Harivansh 🙏 — "Change is the law of the universe." — Bhagavad Gita</sub>
