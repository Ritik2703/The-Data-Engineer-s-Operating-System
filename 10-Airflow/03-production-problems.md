# Airflow - Real Production Problems

### 1. Scheduler lag — DAGs not triggering on time
- **Cause:** Too many DAG files with heavy top-level code (e.g. DB calls at parse time) slowing down the DAG parsing loop.
- **Fix:** Removed all top-level DB/API calls from DAG files (moved into task functions), reduced `dag_dir_list_interval`, split huge DAG folder.

### 2. "Zombie" tasks — marked running but worker actually died
- **Cause:** Worker pod killed by Kubernetes (OOM) mid-task, Airflow didn't detect it immediately.
- **Fix:** Tuned `scheduler_zombie_task_threshold`, added resource requests/limits on KubernetesExecutor pods matched to actual job needs.

### 3. Backfill for 90 days accidentally re-triggered downstream alerts/emails 90 times
- **Cause:** `on_success_callback` sent a notification meant only for live runs, fired on every backfilled run too.
- **Fix:** Added a check for `context["dag_run"].external_trigger` / distinguished backfill runs, gated notification callbacks.

### 4. Two tasks writing to the same table caused inconsistent data
- **Cause:** Missing dependency — task B assumed task A had finished, but they were scheduled to run in parallel with no explicit `>>` link.
- **Fix:** Added explicit dependency, added a DAG integrity test that checks for tables written by multiple independent DAGs.

### 5. XCom-related metadata DB bloat, slowing down the whole Airflow instance
- **Cause:** A task was pushing an entire DataFrame through XCom instead of just a file path/row count.
- **Fix:** Rewrote to push only metadata through XCom; large data passed via S3/GCS paths instead.

### 6. Pipeline silently succeeded despite the upstream source returning zero rows
- **Cause:** No data quality check after extraction — an empty dataframe still "succeeded" without error.
- **Fix:** Added explicit `DataQualityError` raise on zero-row extraction (see Python production patterns) so the task fails loudly.

---
<sub>© Ritik2703 | The Data Engineer's Operating System | https://github.com/Ritik2703</sub>
<sub>🙏 Radha Vallabh Shree Harivansh 🙏 — "Dream is not what you see in sleep, it is the thing that does not let you sleep." — APJ Abdul Kalam</sub>
