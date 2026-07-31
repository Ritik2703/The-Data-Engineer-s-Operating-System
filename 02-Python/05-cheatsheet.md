# Python DE Cheatsheet

```python
# Chunked CSV read
for chunk in pd.read_csv(f, chunksize=100_000): ...

# Retry decorator
@retry(max_attempts=3, delay=2)
def flaky(): ...

# Context manager for DB
with get_db_connection(dsn) as conn: ...

# Flatten nested JSON
import pandas as pd
flat = pd.json_normalize(nested_json, sep="_")

# Parallel I/O bound tasks
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(max_workers=10) as ex:
    results = list(ex.map(fetch_url, url_list))

# Parallel CPU bound tasks
from concurrent.futures import ProcessPoolExecutor
with ProcessPoolExecutor() as ex:
    results = list(ex.map(heavy_transform, chunks))

# Spark session boilerplate
from pyspark.sql import SparkSession
spark = SparkSession.builder.appName("job").getOrCreate()
```

| Task | Tool |
|---|---|
| Small file, fits in RAM | pandas |
| Doesn't fit in RAM / cluster scale | PySpark |
| I/O-bound (API calls, DB reads) | ThreadPoolExecutor / async |
| CPU-bound (heavy transform) | ProcessPoolExecutor / Spark |

---
<sub>© Ritik2703 | The Data Engineer's Operating System | https://github.com/Ritik2703</sub>
<sub>🙏 Radha Vallabh Shree Harivansh 🙏 — "If you want to shine like a sun, first burn like a sun." — APJ Abdul Kalam</sub>
