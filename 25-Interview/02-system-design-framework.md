# A Repeatable Framework for Data Engineering System Design Interviews

Use this structure every time — it signals structured thinking, which matters more than a "perfect" architecture.

## 1. Clarify Requirements (always start here, don't jump to architecture)
- Functional: what does the system need to do? What are the inputs/outputs?
- Non-functional: expected volume (rows/day, GB/day)? Latency requirement (real-time vs daily batch)? Consistency requirement (eventual OK, or must be exact)?
- Ask about existing infra/constraints (cloud provider, existing tools) if not given

## 2. Back-of-the-envelope Estimation
```
e.g. 10M events/day, avg 1KB each = 10GB/day raw
Peak traffic: assume 5x average during peak hours -> design for peak, not average
Retention: 2 years -> 10GB * 365 * 2 = ~7.3TB raw storage (before compression)
```
Even rough numbers show you think about scale, not just logic.

## 3. High-Level Architecture (draw it, even if just describing boxes and arrows)
```
Source(s) -> Ingestion -> Storage (raw) -> Processing -> Storage (curated) -> Serving (BI/API/ML)
                                     ↕
                              Orchestration + Monitoring
```

## 4. Deep-Dive Component Choices, and Justify Trade-offs
For each box, state 2 options and why you picked one:
- "Kafka vs direct API polling — I'd use Kafka because we need multiple independent consumers (fraud + BI) off the same event stream without coupling them."
- "Batch vs streaming — daily BI dashboard doesn't need sub-minute latency, so I'd keep it batch to reduce operational complexity, but I'd add a separate lightweight streaming path only for the fraud use case."

## 5. Data Modeling
- Fact vs dimension tables, grain of the fact table, SCD strategy for slowly changing attributes
- Partitioning strategy (usually date, sometimes + a high-cardinality dimension like region)

## 6. Handle Failure Modes (interviewers love this)
- What if the source is down? (retry with backoff, alert, don't silently skip)
- What if data arrives late? (lookback window / watermarking)
- What if a bad batch corrupts downstream tables? (staging + validation gate before promoting to curated)
- How do you make re-runs safe? (idempotency — always bring this up explicitly)

## 7. Monitoring & Observability
- SLAs on pipeline completion time
- Data quality checks (row counts, null checks, referential integrity)
- Alerting on failure and on anomalies (e.g. volume drop >50%)

## 8. Trade-offs / What You'd Do Differently at 10x Scale
Always end by acknowledging your design's limits — shows seniority. E.g. "at 10x scale I'd revisit the single-region warehouse and consider read replicas or a multi-region lakehouse."

---
<sub>© Ritik2703 | The Data Engineer's Operating System | https://github.com/Ritik2703</sub>
<sub>🙏 Radha Vallabh Shree Harivansh 🙏 — "There is nothing lost by loving, keep your mind on your duty, not the outcome." — Bhagavad Gita</sub>
