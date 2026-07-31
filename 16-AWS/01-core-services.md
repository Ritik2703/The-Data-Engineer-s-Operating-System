# AWS Core Services for Data Engineers

## S3 — the foundation of almost every AWS data pipeline
- Object storage, used as the "data lake" layer
- Structure with a clear prefix convention: `s3://bucket/raw/<source>/<year>/<month>/<day>/`
- Lifecycle policies to move old data to Glacier for cost savings
- Partitioning by date in the key path enables partition pruning when queried by Athena/Spark

## Glue — serverless ETL + metadata catalog
- **Glue Catalog** — central metadata store (table schemas), used by Athena, Redshift Spectrum, EMR
- **Glue Crawler** — auto-discovers schema from S3 files and populates the catalog
- **Glue Jobs** — managed Spark jobs for ETL without managing clusters
- **Glue Studio** — visual ETL job builder

## EMR — managed Hadoop/Spark clusters
- Use when you need long-running or very large Spark/Hive jobs with more control over cluster config than Glue offers
- Can run on EC2 or EKS; spot instances heavily used for cost savings on non-critical jobs

## Redshift — cloud data warehouse
- MPP (massively parallel processing) columnar warehouse
- **Distribution style** (`KEY`, `ALL`, `EVEN`) and **sort keys** are the two most important performance levers — analogous to partitioning/indexing elsewhere
- `Redshift Spectrum` lets you query S3 data directly without loading it in

## Lambda — serverless compute for lightweight/event-driven pipelines
- Good for: triggering a pipeline when a file lands in S3, small transformations, API-based ingestion
- Not good for: long-running (>15 min max) or memory-heavy Spark-style jobs

## Kinesis — real-time streaming
- **Kinesis Data Streams** — like Kafka, custom consumers
- **Kinesis Firehose** — managed, auto-delivers to S3/Redshift/OpenSearch with minimal setup (no consumer code needed)

## Athena — serverless SQL over S3
- Query S3 data directly via the Glue Catalog, pay per data scanned — partition and use Parquet/columnar formats to minimize cost

## Step Functions — orchestration (AWS-native alternative to Airflow)
- State-machine based, good for Lambda-heavy event-driven workflows; Airflow (MWAA) still more common for complex DE pipelines

## Typical AWS Data Stack
```
Ingestion:  Kinesis Firehose / Lambda / DMS (for CDC from RDS)
Storage:    S3 (raw → processed → curated zones, "Medallion" style)
Catalog:    Glue Catalog
Processing: Glue Jobs / EMR (Spark)
Warehouse:  Redshift
Query:      Athena (ad-hoc) / Redshift (BI)
Orchestration: MWAA (managed Airflow) / Step Functions
```

---
<sub>© Ritik2703 | The Data Engineer's Operating System | https://github.com/Ritik2703</sub>
<sub>🙏 Radha Vallabh Shree Harivansh 🙏 — "In a day when you don't come across any problems, you can be sure you are traveling in a wrong path." — Swami Vivekananda</sub>
