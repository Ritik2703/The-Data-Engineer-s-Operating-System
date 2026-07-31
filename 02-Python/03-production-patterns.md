# Python Production Patterns for Pipelines

## 1. Logging Framework (never use `print()` in production pipelines)
```python
import logging

def setup_logger(name: str) -> logging.Logger:
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    handler = logging.StreamHandler()
    handler.setFormatter(logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    ))
    logger.addHandler(handler)
    return logger

logger = setup_logger("orders_pipeline")
logger.info("Starting extraction for %s rows", row_count)
logger.error("Failed to load batch %s", batch_id, exc_info=True)
```

## 2. Config Management — never hardcode credentials/paths
```python
import os
from dataclasses import dataclass

@dataclass
class PipelineConfig:
    source_path: str = os.environ["SOURCE_PATH"]
    target_table: str = os.environ.get("TARGET_TABLE", "orders_fact")
    batch_size: int = int(os.environ.get("BATCH_SIZE", 10000))
```
Use `.env` + `python-dotenv` locally, and a secrets manager (AWS Secrets Manager / Azure Key Vault) in production — never commit credentials.

## 3. Error Handling Framework — fail loud, fail specific
```python
class PipelineError(Exception): ...
class SourceUnavailableError(PipelineError): ...
class DataQualityError(PipelineError): ...

def extract(source):
    try:
        return fetch(source)
    except ConnectionError as e:
        raise SourceUnavailableError(f"Cannot reach {source}") from e

def validate(df):
    if df.empty:
        raise DataQualityError("Extracted dataframe is empty — aborting load")
    if df["id"].duplicated().any():
        raise DataQualityError("Duplicate primary keys detected")
```

## 4. Retry + Alerting Pattern
```python
def run_with_alert(pipeline_fn, alert_fn):
    try:
        pipeline_fn()
    except PipelineError as e:
        alert_fn(f"Pipeline failed: {e}")   # send to Slack/PagerDuty
        raise   # re-raise so orchestrator (Airflow) marks task failed
```

## 5. Idempotent Pipeline Design (critical production pattern)
```python
def load_incremental(df, table, run_date):
    # Delete existing partition for this date, then insert fresh —
    # re-running for the same date always gives the same result
    delete_partition(table, run_date)
    insert_partition(df, table, run_date)
```
Rule of thumb: a well-designed pipeline should be safe to re-run for the same input without creating duplicates or side effects.

## 6. Metadata-Driven ETL Pattern (used in "dynamic framework" style pipelines)
```python
# config table drives what gets extracted, instead of hardcoding per source
PIPELINE_CONFIG = [
    {"source": "orders_api", "target": "raw.orders", "load_type": "incremental", "key": "order_id"},
    {"source": "customers_db", "target": "raw.customers", "load_type": "full", "key": "customer_id"},
]

for cfg in PIPELINE_CONFIG:
    run_pipeline(**cfg)   # one generic function handles every source
```

---
<sub>© Ritik2703 | The Data Engineer's Operating System | https://github.com/Ritik2703</sub>
<sub>🙏 Radha Vallabh Shree Harivansh 🙏 — "Set your heart upon your work, but never on its reward." — Bhagavad Gita</sub>
