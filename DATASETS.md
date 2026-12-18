# 資料集來源說明

ORBIT 的 **Standard CL Benchmark（CL）** 與 **Large Number of Tasks（LT）** 實驗資料，皆取自 [O-LoRA 官方開源 GitHub](https://github.com/cmnfriend/O-LoRA)。資料來源依作者確認資訊登錄。

| Benchmark | 任務數 | 資料集 |
|---|---:|---|
| Standard CL Benchmark（CL） | 4 | DBpedia、Amazon Reviews、Yahoo Answers、AG News |
| Large Number of Tasks（LT） | 15 | MNLI、CB、WiC、COPA、QQP、BoolQ、RTE、IMDB、Yelp Reviews、Amazon Reviews、SST-2、DBpedia、AG News、MultiRC、Yahoo Answers |

兩項 benchmark 的資料取得來源均標示為 O-LoRA GitHub；任務順序、樣本數與訓練參數使用 ORBIT 論文及隨附設定檔所列的實驗設定。

GLUE、SuperGLUE 等原始資料集的相關來源連結，保留於 `dataset_sources.json` 作為資料集背景與引用資訊。該檔案另以 `source_url` 記錄 CL、LT 實驗資料的取得來源，以 `dataset_reference_url` 保留個別資料集或 benchmark 的參考頁面。

## Merging NLP Models

### 七任務組合的文獻出處

這組七任務與 [TIES-Merging（NeurIPS 2023）](https://proceedings.neurips.cc/paper_files/paper/2023/file/1644c9af28ab7916874f6fd6228a9bcf-Paper-Conference.pdf#page=7) 第 6 節「Merging Fully Finetuned NLP Models」所列的集合相同，包含 PAWS、QASC、QuaRTz、Story Cloze、WikiQA、WinoGrande 與 WSC。

[PCB-Merging（NeurIPS 2024）](https://papers.nips.cc/paper_files/paper/2024/file/99fc8bc48b917c301a80cb74d91c0c06-Paper-Conference.pdf#page=23) 的附錄 D，以及 [NeuroMerging（EMNLP 2025）](https://aclanthology.org/2025.emnlp-main.793.pdf#page=6) 的第 5.1 節，也使用相同七任務，並指向 TIES-Merging 的相關實驗。

此處引用的是七任務集合的文獻出處。ORBIT 的訓練、超參數與合併比較使用本文及隨附設定檔所列的實驗設定。

### 個別資料集的取得來源

Merging NLP Models 的七個文字任務，其資料來源與子集配置依專案的 `prepare_data.py` 及 `merge_datasets.py` 整理如下。

| 任務 | 資料來源 | 使用的子集或配置 |
|---|---|---|
| PAWS | [Hugging Face · Google Research Datasets](https://huggingface.co/datasets/google-research-datasets/paws) | `labeled_final` |
| QASC | [Hugging Face · AllenAI](https://huggingface.co/datasets/allenai/qasc) | 預設配置 |
| QuaRTz | [Hugging Face · AllenAI](https://huggingface.co/datasets/allenai/quartz) | 預設配置 |
| Story Cloze | [Hugging Face · MoE-UNC 鏡像](https://huggingface.co/datasets/MoE-UNC/story_cloze) | Story Cloze 2016 |
| WikiQA | [Hugging Face · Microsoft](https://huggingface.co/datasets/microsoft/wiki_qa) | 預設配置 |
| WinoGrande | [AllenAI 官方 GitHub](https://github.com/allenai/winogrande)；下載使用 Hugging Face Datasets 的 `winogrande` 介面 | `winogrande_xl` |
| WSC | [Hugging Face · SuperGLUE](https://huggingface.co/datasets/aps/super_glue) | `wsc.fixed` |

Story Cloze 的下載鏡像與資料準備程式固定的 revision，另記錄於 `dataset_sources.json` 的 `download_reference`。各任務的來源連結、loader 識別名稱及子集配置亦收錄於該檔案，便於對照。

## English

The datasets used in ORBIT's **Standard CL Benchmark (CL)** and **Large Number of Tasks (LT)** experiments were obtained from the publicly released [O-LoRA GitHub repository](https://github.com/cmnfriend/O-LoRA). This acquisition source is recorded based on the authors' confirmation. Task orders, sample counts, and training parameters follow the ORBIT manuscript and accompanying experiment configurations.

The dataset register distinguishes the acquisition source (`source_url`) from dataset and benchmark reference pages (`dataset_reference_url`).

The seven-task collection in **Merging NLP Models** is also evaluated in TIES-Merging (NeurIPS 2023, Section 6), PCB-Merging (NeurIPS 2024, Appendix D), and NeuroMerging (EMNLP 2025, Section 5.1). This attribution concerns the task collection; ORBIT uses the training and merging configurations reported in its own manuscript.

The table above lists the individual dataset sources and subset configurations identified in the project's data-preparation and reader code. PAWS uses `labeled_final`; Story Cloze uses the 2016 task data through the MoE-UNC mirror; WinoGrande uses `winogrande_xl`; and WSC uses SuperGLUE's `wsc.fixed`. QASC, QuaRTz, and WikiQA use the default configurations. Dataset links and loader identifiers are also recorded in `dataset_sources.json`.

## 相關論文

X. Wang et al., “Orthogonal Subspace Learning for Language Model Continual Learning,” Findings of EMNLP, 2023, pp. 10658–10671. [正式論文頁](https://aclanthology.org/2023.findings-emnlp.715/)
