# AWS Production Patterns

## IAM Least Privilege
Never use `*` in IAM policies for production pipeline roles. Scope to specific actions and resources:
```json
{
  "Effect": "Allow",
  "Action": ["s3:GetObject", "s3:PutObject"],
  "Resource": "arn:aws:s3:::my-bucket/raw/orders/*"
}
```

## Cost Control Checklist
- [ ] S3 lifecycle policies to transition old raw data to Glacier/IA
- [ ] Athena/Redshift Spectrum queries scan Parquet, partitioned, not raw CSV
- [ ] EMR/Glue jobs use Spot instances for non-critical batch work
- [ ] Redshift cluster right-sized, pause/resume for dev clusters outside work hours
- [ ] CloudWatch billing alarms set

## Security Basics
- Encrypt S3 buckets at rest (SSE-S3 or SSE-KMS)
- VPC endpoints for S3/Glue so traffic doesn't leave AWS network
- Secrets Manager for DB credentials, never hardcoded or in plain env files committed to git
- Enable S3 access logging + CloudTrail for audit trail on data lake buckets

## CDC from RDS using DMS (common banking/e-commerce pattern)
AWS Database Migration Service can stream row-level changes from RDS/Postgres/MySQL into S3 or Kinesis continuously — common source for a real-time lakehouse.

# Interview Questions
1. Difference between Glue and EMR — when would you pick each?
2. How does Redshift distribution style affect join performance?
3. How do you minimize Athena query cost?
4. Explain a common architecture for a real-time pipeline using Kinesis.
5. How do you secure a data lake in S3 (encryption, access control, network)?
6. What's the difference between Kinesis Data Streams and Firehose?
7. How would you design a CDC pipeline from an RDS database into a data lake?
8. What's the role of the Glue Catalog and how does it integrate with Athena/Redshift Spectrum?
9. How do you handle schema evolution in a Glue Catalog table?
10. Explain cost optimization strategies for a heavy daily EMR Spark job.

# Cheatsheet
```
S3        -> object storage / data lake
Glue      -> serverless ETL + metadata catalog
EMR       -> managed Spark/Hadoop clusters
Redshift  -> MPP data warehouse
Athena    -> serverless SQL on S3
Kinesis   -> real-time streaming (Data Streams=custom, Firehose=managed delivery)
Lambda    -> event-driven serverless compute (<15 min jobs)
DMS       -> CDC from relational DBs
Step Functions -> AWS-native orchestration
MWAA      -> managed Airflow
```

---
<sub>© Ritik2703 | The Data Engineer's Operating System | https://github.com/Ritik2703</sub>
<sub>🙏 Radha Vallabh Shree Harivansh 🙏 — "Arise, awake, and stop not till the goal is reached." — Swami Vivekananda</sub>
