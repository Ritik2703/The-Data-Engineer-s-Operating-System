# boto3 Patterns for Data Engineers

```python
import boto3

s3 = boto3.client("s3")

# Upload
s3.upload_file("local_file.parquet", "my-bucket", "raw/orders/2026/07/20/data.parquet")

# List objects under a prefix (paginated - important for large buckets)
paginator = s3.get_paginator("list_objects_v2")
for page in paginator.paginate(Bucket="my-bucket", Prefix="raw/orders/2026/07/"):
    for obj in page.get("Contents", []):
        print(obj["Key"], obj["Size"])

# Read a file directly into pandas
import pandas as pd
obj = s3.get_object(Bucket="my-bucket", Key="raw/orders/data.csv")
df = pd.read_csv(obj["Body"])

# Trigger a Glue job
glue = boto3.client("glue")
response = glue.start_job_run(JobName="orders_etl_job", Arguments={"--run_date": "2026-07-20"})

# Query Athena from Python
athena = boto3.client("athena")
query_id = athena.start_query_execution(
    QueryString="SELECT * FROM orders WHERE dt='2026-07-20'",
    QueryExecutionContext={"Database": "raw_db"},
    ResultConfiguration={"OutputLocation": "s3://my-bucket/athena-results/"},
)["QueryExecutionId"]
```

## Common Pattern: S3 Event → Lambda → Trigger Pipeline
```python
def lambda_handler(event, context):
    for record in event["Records"]:
        bucket = record["s3"]["bucket"]["name"]
        key = record["s3"]["object"]["key"]
        # Trigger downstream processing, e.g. start a Glue job or Step Function
        trigger_pipeline(bucket, key)
```

---
<sub>© Ritik2703 | The Data Engineer's Operating System | https://github.com/Ritik2703</sub>
<sub>🙏 Radha Vallabh Shree Harivansh 🙏 — "You have the right to work, but never to the fruit of work." — Bhagavad Gita</sub>
