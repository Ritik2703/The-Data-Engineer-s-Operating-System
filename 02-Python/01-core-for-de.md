# Python Core Concepts a Data Engineer Actually Uses

## 1. Generators — for streaming large files without loading into memory
```python
def read_large_file(path):
    with open(path) as f:
        for line in f:
            yield line.strip()

# Process a 50GB file line by line without OOM
for line in read_large_file("huge_log.txt"):
    process(line)
```
Why it matters: pandas' `read_csv(chunksize=...)` and Spark's lazy evaluation both build on this idea — never load what you can stream.

## 2. Decorators — used everywhere in pipeline frameworks
```python
import time, functools, logging

def retry(max_attempts=3, delay=2):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    logging.warning(f"Attempt {attempt} failed: {e}")
                    if attempt == max_attempts:
                        raise
                    time.sleep(delay * attempt)  # exponential-ish backoff
        return wrapper
    return decorator

@retry(max_attempts=3, delay=2)
def call_flaky_api():
    ...
```

## 3. Context Managers — guaranteed cleanup (DB connections, files, locks)
```python
from contextlib import contextmanager
import psycopg2

@contextmanager
def get_db_connection(dsn):
    conn = psycopg2.connect(dsn)
    try:
        yield conn
    finally:
        conn.close()

with get_db_connection(DSN) as conn:
    ...  # connection always closed, even on exception
```

## 4. Type Hints — required in any production DE codebase today
```python
from typing import Optional

def load_incremental(table: str, since: str, batch_size: int = 10_000) -> int:
    """Returns number of rows loaded."""
    ...
```

## 5. `*args`/`**kwargs` and functional patterns
Used constantly in building generic ETL functions:
```python
def apply_transformations(df, *transform_funcs):
    for fn in transform_funcs:
        df = fn(df)
    return df

result = apply_transformations(raw_df, clean_nulls, dedupe, normalize_dates)
```

## 6. Working with APIs (requests) — the most common ingestion pattern
```python
import requests
from requests.adapters import HTTPAdapter, Retry

session = requests.Session()
retries = Retry(total=5, backoff_factor=1, status_forcelist=[429, 500, 502, 503, 504])
session.mount("https://", HTTPAdapter(max_retries=retries))

def fetch_paginated(url, params=None):
    while url:
        resp = session.get(url, params=params, timeout=30)
        resp.raise_for_status()
        data = resp.json()
        yield from data["results"]
        url = data.get("next")  # pagination
```

## 7. Working with Databases (SQLAlchemy / connectors)
```python
from sqlalchemy import create_engine
import pandas as pd

engine = create_engine("postgresql://user:pass@host:5432/db")

def load_to_db(df: pd.DataFrame, table: str, if_exists: str = "append"):
    df.to_sql(table, engine, if_exists=if_exists, index=False, chunksize=5000, method="multi")
```

---
<sub>© Ritik2703 | The Data Engineer's Operating System | https://github.com/Ritik2703</sub>
<sub>🙏 Radha Vallabh Shree Harivansh 🙏 — "The world is the great gymnasium where we come to make ourselves strong." — Swami Vivekananda</sub>
