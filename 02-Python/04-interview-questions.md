# Python Interview Questions (Data Engineering Focus)

1. Difference between a list and a generator — when would you use each in a pipeline?
2. What is the GIL and does it affect a PySpark job? (No — Spark distributes across processes/JVM, GIL only affects single-process Python threading)
3. How do you handle memory errors when processing a file larger than RAM?
4. Explain decorators with a retry-logic example (see `01-core-for-de.md`).
5. `@staticmethod` vs `@classmethod` vs instance method?
6. How do you make a pipeline function idempotent? Give an example.
7. Difference between `deepcopy` and `copy` — why does it matter when transforming nested JSON?
8. How would you parallelize processing of 1000 independent files in Python?
9. What's the difference between multiprocessing and multithreading, and which fits an I/O-bound API-pull job vs a CPU-bound transformation job?
10. Write a function to flatten a deeply nested JSON into a flat dict (common ingestion task).
11. How do you handle schema drift in incoming JSON/API data in Python?
12. What's a context manager and why use one for DB connections?
13. How would you write a Python script to detect and quarantine bad records instead of failing the whole batch?
14. Explain the difference between `==` and `is`.
15. How do you unit test a function that reads from a database?
16. Design a Python class hierarchy for custom pipeline exceptions.
17. What's the risk of using mutable default arguments in Python functions?
18. How would you implement exponential backoff for a flaky API?
19. Explain lazy evaluation in Spark vs eager evaluation in pandas.
20. How do you profile a slow Python ETL script to find the bottleneck?

---
<sub>© Ritik2703 | The Data Engineer's Operating System | https://github.com/Ritik2703</sub>
<sub>🙏 Radha Vallabh Shree Harivansh 🙏 — "All the powers in the universe are already ours, we only cover our eyes and cry that it is dark." — Swami Vivekananda</sub>
