# Scenario-Based Interview Questions

These are the "design a pipeline for X" or "here's a broken system, fix it" style questions common in mid-to-senior DE interviews. Answer using the framework in `02-system-design-framework.md`.

1. Design a pipeline to ingest and process 10 million daily e-commerce order events, feeding both a real-time fraud check and a next-day BI dashboard.
2. A daily batch job that used to run in 30 minutes now takes 4 hours — walk me through your debugging process.
3. Design a data pipeline for a food delivery app that needs live ETA predictions per order.
4. How would you build a pipeline that's resilient to an upstream API being down for hours?
5. Design a Slowly Changing Dimension (SCD Type 2) solution for a customer table that changes address/plan frequently.
6. Two teams report different revenue numbers from "the same" data — how do you find and fix the root cause?
7. Design a schema and pipeline for a banking system requiring 7 years of auditable transaction history.
8. How would you design a pipeline to detect and handle duplicate events from a flaky mobile client?
9. Your pipeline needs to reprocess 6 months of historical data after a bug fix — how do you do this without disrupting the live pipeline or double-counting?
10. Design a data quality framework that catches bad data before it reaches business dashboards.
11. How would you migrate a legacy SSIS-based ETL system to a modern cloud stack with zero downtime?
12. Design a metadata-driven ingestion framework that can onboard a new data source by adding a config row, not new code.
13. A partner's API changed its schema without notice and broke your pipeline — how do you make the system resilient to this in the future?
14. Design the data architecture for a ride-hailing app's surge pricing feature.
15. How would you design cost-efficient storage and query architecture for a company with 5 years of clickstream data, most of which is rarely queried?

> Framework tip: for every scenario, structure your answer as **Requirements clarification → High-level architecture → Data flow → Scale/failure considerations → Trade-offs**. Interviewers grade the *process*, not a single "correct" answer.

---
<sub>© Ritik2703 | The Data Engineer's Operating System | https://github.com/Ritik2703</sub>
<sub>🙏 Radha Vallabh Shree Harivansh 🙏 — "If you want to shine like a sun, first burn like a sun." — APJ Abdul Kalam</sub>
