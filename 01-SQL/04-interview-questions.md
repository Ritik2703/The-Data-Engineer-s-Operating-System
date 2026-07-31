# SQL Interview Questions (Data Engineering Focus)

## Conceptual
1. Difference between `WHERE` and `HAVING`? — `WHERE` filters rows before grouping, `HAVING` filters groups after aggregation.
2. Difference between `RANK()`, `DENSE_RANK()`, `ROW_NUMBER()`? — `RANK` leaves gaps after ties, `DENSE_RANK` doesn't, `ROW_NUMBER` never ties.
3. `DELETE` vs `TRUNCATE` vs `DROP`? — DELETE is row-by-row + logged + rollback-able; TRUNCATE deallocates pages, resets identity, minimal logging; DROP removes the object entirely.
4. Clustered vs non-clustered index? — Clustered defines physical row order (one per table); non-clustered is a separate structure pointing to rows (many allowed).
5. What is a covering index and why does it matter for pipeline queries?
6. Explain `MERGE`/`UPSERT` and why it's central to incremental loading.
7. What's the difference between `UNION` and `UNION ALL` and which should you default to in pipelines?
8. What is normalization vs denormalization, and why do warehouses often denormalize?
9. Explain ACID properties with a data pipeline example.
10. What is a data contract and why does schema drift break pipelines?

## Query-writing (practice these, don't just read)
11. Find the 2nd highest salary per department without using `LIMIT`/`TOP`.
12. Find customers who ordered in every month of the current year.
13. Find consecutive login streaks per user (gaps-and-islands, see `01-core-advanced.md`).
14. Given a `sessions` table with `login_time`/`logout_time`, find overlapping sessions per user.
15. Write a query to detect duplicate rows across all columns without a unique key.
16. Calculate month-over-month growth % per product using `LAG()`.
17. Find the longest gap (in days) between consecutive orders for each customer.
18. Pivot a long-format sales table into wide format (one column per month).
19. Write a SCD Type 2 merge query given a staging table and a dimension table.
20. Find the top 3 selling products per region using window functions.

## Scenario-based (system design flavored)
21. "Our nightly job is timing out — walk me through how you'd debug it." (see `03-production-problems.md`)
22. "Two source systems disagree on revenue for the same day — how do you reconcile?"
23. "How would you design an idempotent incremental load?"
24. "A dimension table's row count doubled overnight — what do you check first?"
25. "How do you detect and handle late-arriving data in a daily batch pipeline?"

> Tip: In interviews, always say your assumptions out loud (e.g. "assuming no NULLs in the join key") — interviewers are evaluating your reasoning, not just the final query.

---
<sub>© Ritik2703 | The Data Engineer's Operating System | https://github.com/Ritik2703</sub>
<sub>🙏 Radha Vallabh Shree Harivansh 🙏 — "Take up one idea, make that one idea your whole life." — Swami Vivekananda</sub>
