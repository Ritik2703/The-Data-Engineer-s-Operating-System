# Case Study: Banking-Style Transaction Data Warehouse

## Business Context
Highly regulated environment — every transaction needs full auditability, strict consistency, and long retention (7-10 years). Fraud detection needs near-real-time; regulatory reporting needs guaranteed-correct batch.

## Data Flow
```mermaid
flowchart LR
    A[Core Banking System - Mainframe/OLTP] -->|CDC| B[Change Data Capture Layer]
    B --> C[Kafka - transaction events]
    C --> D[Real-time: Fraud Detection]
    C --> E[Raw Lake - immutable, append-only]
    E --> F[Spark - Validation + Reconciliation]
    F --> G[Warehouse: fct_transactions - SCD2 on account status]
    G --> H[Regulatory Reporting]
    G --> I[Risk & Fraud Analytics]
```

## Scale Challenges
- **Regulatory correctness over speed** — a report being late is bad, a report being *wrong* can mean legal liability. Every batch load has mandatory reconciliation against the source system before being marked "final."
- **Full audit trail** — SCD Type 2 required on virtually everything (account status, balances, customer info) since regulators can ask "what did this record look like on date X?"
- **Data retention** — 7-10 years of transaction history must remain queryable, driving strong partitioning/compression strategy
- **Legacy source systems** — many banks still run mainframe core banking systems; CDC/extraction has to work around batch-only nightly extracts from these systems

## Tech Stack & Why
| Layer | Tool | Why |
|---|---|---|
| CDC | Custom extraction / DMS from mainframe nightly batch | Legacy systems often can't stream directly |
| Streaming (where available) | Kafka | For newer digital-banking transaction sources |
| Processing | Spark | Validation, reconciliation logic |
| Warehouse | Enterprise DW (Teradata/Snowflake) with strict SCD2 | Full history + audit requirement |
| Governance | Data catalog + lineage tooling | Regulators require provable data lineage |

## Key Design Decisions
- **Immutable raw zone** — transaction events are never updated in place, only appended, to preserve a perfect audit trail
- **Mandatory reconciliation gate** — every batch load compares row counts and control totals against the source system before downstream tables are refreshed; on mismatch, the pipeline halts rather than publishing unverified numbers
- **SCD Type 2 everywhere it matters** — balances, account status, customer risk rating — "what was true as-of date X" is a first-class query pattern, not an afterthought

---
<sub>© Ritik2703 | The Data Engineer's Operating System | https://github.com/Ritik2703</sub>
<sub>🙏 Radha Vallabh Shree Harivansh 🙏 — "A person is made by their conviction, as they believe, so they become." — Bhagavad Gita</sub>
