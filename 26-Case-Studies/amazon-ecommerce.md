# Case Study: Amazon-Style E-commerce Order Pipeline

## Business Context
Every order touches inventory, payments, shipping, and recommendations — all needing near-real-time and batch data simultaneously.

## Data Flow
```mermaid
flowchart LR
    A[Order Service - OLTP DB] -->|CDC| B[Streaming - Kafka/Kinesis]
    B --> C[Raw Lake - S3]
    C --> D[Spark - Clean, Dedup, Enrich]
    D --> E[Curated Lake - fct_orders, fct_inventory]
    E --> F[Warehouse - Redshift/Snowflake]
    F --> G[BI: Sales Dashboards]
    B --> H[Real-time: Fraud Detection Service]
    E --> I[Recommendation Feature Store]
```

## Scale Challenges
- **Volume**: millions of orders/day across regions → partitioned ingestion by region + date
- **Consistency**: order status changes (placed → shipped → delivered → returned) need CDC, not polling
- **Fraud detection needs sub-second latency** — separate real-time path off the same Kafka topic, doesn't wait for the batch pipeline
- **Peak events (sales, festivals)**: 10-50x normal traffic — autoscaling consumers, backpressure handling in streaming layer

## Tech Stack & Why
| Layer | Tool | Why |
|---|---|---|
| CDC | Debezium / DMS | Captures every order state change without polling the OLTP DB |
| Streaming | Kafka/Kinesis | Decouples producers (order service) from consumers (fraud, analytics) |
| Storage | S3 data lake, Medallion zones | Cheap, replayable, decoupled from compute |
| Batch processing | Spark | Handles the scale of daily reconciliation and aggregation |
| Warehouse | Redshift/Snowflake | BI and finance reporting |
| Real-time | Flink/Kinesis Analytics | Fraud scoring needs sub-second decisions, can't wait for batch |

## Key Design Decisions
- **SCD Type 2 on order status** — need full history of an order's lifecycle, not just current state, for returns/dispute analysis
- **Idempotent order ingestion** — retries from the order service must not double-count revenue (dedupe on `order_id + event_type`)
- **Separate hot (real-time fraud) and cold (batch BI) paths off the same stream** — avoids building two separate ingestion systems

---
<sub>© Ritik2703 | The Data Engineer's Operating System | https://github.com/Ritik2703</sub>
<sub>🙏 Radha Vallabh Shree Harivansh 🙏 — "You have to dream before your dreams can come true." — APJ Abdul Kalam</sub>
