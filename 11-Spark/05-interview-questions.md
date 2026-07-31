# Spark Interview Questions

1. Explain lazy evaluation and why it matters for performance.
2. Narrow vs wide transformation — give 3 examples of each.
3. What triggers a shuffle? How do you minimize it?
4. Explain broadcast join and when Spark auto-broadcasts.
5. What's data skew, how do you detect it, and how do you fix it (salting)?
6. `repartition()` vs `coalesce()` — difference and when to use each.
7. What is the Catalyst optimizer?
8. Explain `cache()` vs `persist()` and storage levels.
9. What's the small file problem and how do you avoid it?
10. RDD vs DataFrame vs Dataset — when would you still use RDDs?
11. What is Adaptive Query Execution (AQE) and what problems does it solve?
12. Explain the driver/executor architecture and what happens if the driver runs out of memory.
13. How does Spark achieve fault tolerance? (RDD lineage / DAG recomputation)
14. Why are Python UDFs slower than built-in functions? How would you avoid them?
15. What's the difference between `groupByKey` and `reduceByKey` and why does it matter?
16. How would you handle a job that's failing intermittently due to executor OOM?
17. Explain how you'd design a Spark job to process 500GB of daily data efficiently.
18. What is bucketing and how does it help repeated joins?
19. How do you tune `spark.sql.shuffle.partitions`?
20. Walk through what happens end-to-end when you call `.write().parquet()` on a DataFrame.

---
<sub>© Ritik2703 | The Data Engineer's Operating System | https://github.com/Ritik2703</sub>
<sub>🙏 Radha Vallabh Shree Harivansh 🙏 — "Set your heart upon your work, but never on its reward." — Bhagavad Gita</sub>
