# Case Study: Swiggy/Zomato-Style Food Delivery Order Analytics

## Business Context
Real-time three-sided marketplace (customer, restaurant, delivery partner) — needs live ETA prediction, restaurant demand forecasting, and delivery partner allocation, all data-driven.

## Data Flow
```mermaid
flowchart LR
    A[Customer App] -->|order events| B[Kafka]
    C[Delivery Partner App] -->|GPS pings, status| B
    D[Restaurant POS] -->|order accepted/ready| B
    B --> E[Stream Processing - Flink/Spark Streaming]
    E --> F[Real-time: ETA Prediction, Partner Allocation]
    B --> G[Raw Lake - S3]
    G --> H[Spark Batch - Daily Aggregation]
    H --> I[Warehouse - fct_orders, fct_delivery_time]
    I --> J[BI: City-level Demand Dashboards]
    I --> K[ML Feature Store: Demand Forecasting]
```

## Scale Challenges
- **GPS ping volume**: delivery partner location pings every few seconds × thousands of active partners = huge streaming volume, needs downsampling before storage
- **Hyperlocal demand spikes**: lunch/dinner rush per city/zone — needs near-real-time aggregation for partner allocation, not just daily batch
- **Multi-source join complexity**: customer order + restaurant prep time + delivery partner location, three independent event streams that must be correlated by `order_id`
- **Late/out-of-order GPS events** (partner phone loses signal) — watermarking needed in stream processing

## Tech Stack & Why
| Layer | Tool | Why |
|---|---|---|
| Streaming | Kafka | High-throughput event backbone across 3 producer types |
| Stream processing | Flink / Spark Structured Streaming | Windowed aggregation with watermarking for late GPS data |
| Batch | Spark | Daily/weekly demand forecasting features |
| Warehouse | Snowflake/BigQuery-style | City/zone-level BI reporting |
| Real-time serving | Redis / feature store | ETA and allocation models need millisecond lookups |

## Key Design Decisions
- **Downsample GPS pings** before long-term storage (keep full resolution only in a short-TTL hot store for real-time ETA, aggregate to 1-min intervals for the lake)
- **Event-time windowing with watermarks** to handle late-arriving partner location updates without waiting forever
- **Zone-level partitioning** (not just date) since almost all queries filter by city/zone for operational dashboards

---
<sub>© Ritik2703 | The Data Engineer's Operating System | https://github.com/Ritik2703</sub>
<sub>🙏 Radha Vallabh Shree Harivansh 🙏 — "In a day when you don't come across any problems, you can be sure you are traveling in a wrong path." — Swami Vivekananda</sub>
