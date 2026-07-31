# 28 - Architecture Diagrams

Common data engineering architecture patterns, rendered as Mermaid diagrams (GitHub renders these natively in .md files).

## 1. Lambda Architecture
Separate batch and speed layers, merged at serving time.
```mermaid
flowchart LR
    A[Data Source] --> B[Batch Layer - Spark full recompute]
    A --> C[Speed Layer - Flink/Streaming real-time]
    B --> D[Batch Views]
    C --> E[Real-time Views]
    D --> F[Serving Layer]
    E --> F
```
**Trade-off**: high accuracy from batch, low latency from streaming, but you maintain two codebases doing similar logic.

## 2. Kappa Architecture
Single streaming pipeline handles both real-time and "batch" (via replay) — simpler than Lambda.
```mermaid
flowchart LR
    A[Data Source] --> B[Kafka - immutable log]
    B --> C[Stream Processing - Flink/Spark Streaming]
    C --> D[Serving Layer]
    B -.replay for backfill.-> C
```
**Trade-off**: one codebase, but requires a stream processor capable of both real-time and reprocessing at scale.

## 3. CDC (Change Data Capture) Pattern
```mermaid
flowchart LR
    A[Source DB - Postgres/MySQL] --> B[CDC Tool - Debezium/DMS]
    B --> C[Kafka Topic - row-level changes]
    C --> D[Data Lake - raw]
    C --> E[Real-time Consumers]
    D --> F[Spark - Transform]
    F --> G[Warehouse]
```
Used when you need near-real-time replication without querying the source OLTP DB directly.

## 4. Medallion Architecture (Bronze/Silver/Gold)
```mermaid
flowchart LR
    A[Raw Source] --> B[Bronze - raw, append-only]
    B --> C[Silver - cleaned, deduped, validated]
    C --> D[Gold - business-level aggregates]
    D --> E[BI / ML / Reporting]
```
Standard in Databricks/Delta Lake ecosystems; also a useful mental model regardless of tooling.

## 5. SCD Type 2 Data Flow
```mermaid
flowchart LR
    A[Source: current record] --> B{Changed vs existing dim row?}
    B -->|No| C[No action]
    B -->|Yes| D[Expire old row - set valid_to = now]
    D --> E[Insert new row - valid_from = now, valid_to = NULL]
```

## 6. Metadata-Driven ETL Framework
```mermaid
flowchart LR
    A[Config Table - source, target, load_type, key] --> B[Generic Pipeline Engine]
    B --> C[Source 1]
    B --> D[Source 2]
    B --> E[Source N]
    C --> F[Target Tables]
    D --> F
    E --> F
```
One engine, N sources driven by config rather than N separate hardcoded pipelines — see `02-Python/03-production-patterns.md` for the code pattern.

---
<sub>© Ritik2703 | The Data Engineer's Operating System | https://github.com/Ritik2703</sub>
<sub>🙏 Radha Vallabh Shree Harivansh 🙏 — "Dream is not what you see in sleep, it is the thing that does not let you sleep." — APJ Abdul Kalam</sub>
