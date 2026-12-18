# Result fields and calculation conventions

All original CSV files use UTF-8 and include a header row. `run_manifest.json` specifies each file's role and provenance.

| Field | Meaning |
|---|---|
| `run_id`, `seed` | Original experiment identifier and random seed. |
| `task_order` | Task arrival order recorded by the experiment. |
| `target_names` | Attention projections such as `q,k`; distinct from the task basis matrix Q. |
| `k`, `rank` | SVD split point and task subspace rank. |
| `task_slot` | Slot identifier recorded for the task in that run. |
| `task`, `dataset` | Task and dataset identifiers; `Average` identifies an aggregate row. |
| `method` | Original merging or sequential training method key. |
| `independent_accuracy` | Accuracy of the separately evaluated task adapter, expressed as a proportion. |
| `merged_accuracy` | Accuracy after merging, expressed as a proportion. |
| `accuracy_at_learn` | Sequential accuracy when the task was first learned. |
| `final_accuracy` | Sequential accuracy after the last task. |
| `FGT`, `BWT`, `MAA` | Recorded forgetting, backward transfer, and mean stage accuracy; proportions. |
| `retention` | Ratio of merged accuracy to independent accuracy; the aggregate is the mean of task ratios. |
| `c_norm` | Task-update norm recorded by the experiment. |
| `alpha` | Stored task scaling coefficient, denoted by lambda in the manuscript. |
| `keep_ratio`, `merge_scale`, `lambda2` | Merging parameters recorded in the CSV; blanks are preserved. |
| `stage`, `stage_task` | CL integration stage and the task introduced at that stage. |
| `accuracy` | Stage-by-task accuracy in a stage-results CSV; proportion. |
| `correct`, `n` | Correct predictions and evaluated sample count, where recorded. |

`min_norm` and `rms_energy` denote the manuscript's complete-update scaling rules. `ties`, `pcb_github`, and `neuromerging` correspond to TIES-Merging, PCB-Merging, and NeuroMerging. `orbit_sequential` denotes sequential ORBIT.

The original CSVs also retain drop, relative-drop, precision, recall, F1 and forgetting fields where recorded. Re-aggregation uses the metric definitions and reported fields relevant to the manuscript; it does not clamp negative FGT or BWT values.

An `Average` row is not an additional task. The script validates its ACC against the mean of that method's task rows. It then aggregates recorded MAA, FGT and BWT from the run summaries. Stage-result files provide the underlying task-by-stage records for separate inspection.

All values in `summary.json` are percentages. A difference such as 0.88 is the subtraction of two percentage accuracies. Standard deviations use the three seed-level means, with `ddof=1`, rather than treating nine order/seed combinations as independent seeds.

中文：原始 CSV 的 accuracy、MAA、FGT、BWT 為比例；`summary.json` 統一換成百分比。`alpha` 對應正文的 lambda；`Average` 列不能再當作一個任務加入平均。標準差先在每個 seed 內平均三個 orders，再對三個 seed 計算樣本標準差。
