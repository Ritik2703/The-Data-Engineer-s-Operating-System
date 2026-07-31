# Flagship Project: Netflix-Style Viewing Analytics & Recommendation-Feed Pipeline

An end-to-end batch pipeline that mimics a real streaming platform's data flow: raw viewing events → cleaned/enriched data → aggregated engagement metrics → a "recommendation-ready" dataset, fully orchestrated and production-patterned.

## Business Problem
Netflix-style platforms need to know, per user per day: what was watched, for how long, completion rate, and genre affinity — to power recommendations, engagement dashboards, and content investment decisions.

## Architecture

```mermaid
flowchart LR
    A[Viewing Events\nJSON via API/Kafka] --> B[Raw Zone\nS3 - landing]
    B --> C[Spark Job\nClean + Validate]
    C --> D[Processed Zone\nS3 - Parquet, partitioned by date]
    D --> E[Spark Job\nAggregate: watch_time, completion_rate]
    E --> F[Curated Zone\nfct_viewing_daily, dim_user, dim_content]
    F --> G[Warehouse\nSnowflake / Redshift]
    G --> H[BI Dashboards +\nRecommendation Feature Store]

    I[Airflow] -.orchestrates.-> C
    I -.orchestrates.-> E
    I -.orchestrates.-> G
```

## Tech Stack & Why
| Layer | Tool | Why |
|---|---|---|
| Ingestion | Simulated API/JSON events | Mimics real event stream (would be Kafka in production) |
| Storage | S3-style raw/processed/curated zones | Medallion architecture — cheap, decoupled, replayable |
| Processing | PySpark | Handles scale, the real tool used at Netflix-scale companies |
| Orchestration | Airflow | Industry standard, retries/SLAs/backfills |
| Warehouse | Snowflake/Redshift (DDL provided) | Where BI/analysts query final tables |
| Data Quality | Custom validation + dbt-style tests | Catch bad data before it reaches the warehouse |

## Folder Contents
- `src/ingest.py` — simulates/pulls raw viewing events
- `src/clean_transform.py` — Spark cleaning + validation job
- `src/aggregate.py` — Spark aggregation job (daily watch metrics, completion rate, genre affinity)
- `dags/netflix_pipeline_dag.py` — Airflow DAG orchestrating the full flow
- `diagrams/architecture.md` — Mermaid architecture diagram (also above)
- `sql/warehouse_ddl.sql` — Target warehouse table definitions
- `sql/data_quality_checks.sql` — Post-load validation queries

## Real-World Problems This Project Handles
1. **Late-arriving events** — a user's watch session data can arrive hours after playback; pipeline uses a 3-day lookback window on aggregation
2. **Duplicate events** — client retries can double-send events; deduped on `(user_id, content_id, session_id)`
3. **Schema evolution** — new event fields added by mobile team without warning; validation step fails loudly instead of silently dropping columns
4. **Skewed data** — a handful of viral titles get 1000x the views of average content; partitioning + salting pattern documented in `src/aggregate.py`
5. **Idempotent re-runs** — safe to backfill any date range without creating duplicate aggregates

## How to Run (conceptually — adapt paths/warehouse creds to your environment)
```bash
python src/ingest.py --date 2026-07-20
spark-submit src/clean_transform.py --date 2026-07-20
spark-submit src/aggregate.py --date 2026-07-20
# Or trigger the full flow via Airflow:
airflow dags trigger netflix_viewing_pipeline
```

---
<sub>© Ritik2703 | The Data Engineer's Operating System | https://github.com/Ritik2703</sub>
<sub>🙏 Radha Vallabh Shree Harivansh 🙏 — "All the powers in the universe are already ours, we only cover our eyes and cry that it is dark." — Swami Vivekananda</sub>
