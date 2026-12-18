# ORBIT experimental results and configurations

This package contains the per-run results underlying the ORBIT experiments in **ORBIT: Orthogonal Right-Singular Bases for Independent and Mergeable Task Adapters**.

Manuscript authors: Kuo-Chung Yu and Yung-Hsiang Hsu.

It contains 138 runs: 54 attention-projection runs, 54 rank runs, 9 Large Number of Tasks runs, 18 sequential CL runs, and 3 Merging NLP Models runs. The 273 result CSVs are copied byte-for-byte from the recorded experiment outputs. Notebook checkpoint copies and earlier prototype outputs are excluded.

## Recompute the reported summaries

Use Python 3.9 or later; no additional packages or GPU are needed.

```sh
python summarize_results.py
python verify_results.py
```

`summary.json` reports unrounded percentages, per-order means, seed means, and sample standard deviations. Tasks are equally weighted within each run; task orders are averaged within each seed before computing the mean and sample standard deviation over seeds. Merging NLP Models equally averages its seven tasks before aggregation over seeds. Rounding is applied only when comparing with the manuscript tables.

## Contents and provenance

- `results/`: per-task final results and, for CL runs, stage-by-task accuracies. Proportions in the original CSVs are preserved.
- `configurations/`: training parameters and merging settings. The 21 sequential/NLP configuration records are extracted from the corresponding saved run configs. Local storage paths are omitted. The 117 independent CL configuration records use author-confirmed learning rates, weight decay and epochs, manuscript Appendix B, and metadata recorded in the CSVs. These are explicitly marked as reconstructed records.
- `run_manifest.json`: benchmark, order, seed, projection, rank, file paths, configuration provenance, and original CSV SHA-256 hashes for every run.
- `DATASETS.md`: dataset acquisition statement in Chinese and English. Standard CL Benchmark and Large Number of Tasks use data obtained from the O-LoRA GitHub repository, as confirmed by the authors. The Merging NLP Models task collection is attributed to the TIES-Merging experiment, with matching collections documented in PCB-Merging and NeuroMerging. Individual dataset links and subset configurations are listed separately.
- `dataset_sources.json`: experiment acquisition sources, dataset reference pages, and helper-code loader identifiers. CL/LT acquisition is attributed to O-LoRA; original dataset references are recorded separately. No historical revision is inferred from a current dataset page.
- `paper_tables.json`: manuscript table transcription used for numerical comparison. Published external baseline values are attributed to O-LoRA and CSBoRA and are distinct from the ORBIT run data.
- `verification.json`: numerical comparison with the manuscript's ORBIT result cells.
- `SHA256SUMS.txt`: file integrity hashes.

This package supports re-aggregation of recorded experimental results. Training source code, pretrained weights, task checkpoints, and third-party raw text datasets are outside its current contents. Their distribution is a separate sharing decision. Obtain datasets through the upstream sources and their applicable access terms.

## 中文說明

本資料包整理 ORBIT 論文的 138 組實驗、273 份原始結果 CSV、逐 run 設定及公開資料集來源。執行上述兩個指令即可重新彙整結果並核對論文中的 ORBIT 數值。

Standard CL Benchmark（CL）與 Large Number of Tasks（LT）的實驗資料皆取自 O-LoRA 官方開源 GitHub；Merging NLP Models 的七個任務另逐項列出來源連結及子集配置，詳見 `DATASETS.md`。

原始 CSV 的數值及內容保持不變。序列式訓練與 Merging NLP Models 共 21 組設定來自同一 run 保存的 config；獨立 CL 的 117 組設定則依作者確認資訊、附錄及 CSV metadata 整理，並明確標示來源。這些設定紀錄不冒充原 run 保存的 config。

此套件用於重算既有實驗結果，分享範圍為結果、設定、資料來源及彙整工具。論文作者為 Kuo-Chung Yu、Yung-Hsiang Hsu；正式公開的 repository、DOI 及資料包授權由作者確認後填寫。
