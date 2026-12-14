# Six-grade collapse appearance classification from partial point clouds

**Peer review package · v1.0.0-rc.2**  
[Download the 50-file verification ZIP](https://raw.githubusercontent.com/hofelix/bcb-collapse-peer-review/main/BCB-R020-review-v1.0.0-rc.2.zip) · [View the ZIP on GitHub](BCB-R020-review-v1.0.0-rc.2.zip) · [Zenodo version DOI](https://doi.org/10.5281/zenodo.25205140)

This package accompanies *From complete geometry to partial scans: Traceable point clouds and six-grade collapse appearance classification within one simulated building family*. It links results from partial scans to recorded grades and, for two examples, to the complete geometry and actual model inputs. The archive contains the research files and verification code only.

**Archive SHA-256**  
`a62f95ccaf6b67e422d920657a6a1cba4e55daf86872eab02332e0d1738e8d9c`

## How to verify the results

Download the named ZIP above, extract it into a writable folder and open that folder. The archive opens directly at `verify.py`. The reference environment used Python 3.13.9 on Windows. In a fresh Python environment run

```sh
python -m pip install -r requirements.txt
python -I -B verify.py
```

The script checks the file hashes, reconstructs six input tensors and checks 180 predictions for two G2 examples. It then recomputes 18 CSV result tables from recorded predictions and counts in a temporary directory. A successful run ends with `PASS: all 18 regenerated tables match byte for byte.` The calculation requires no GPU. See the README inside the ZIP for the data dictionary, environment and optional plotting commands.

## Where to look in the extracted ZIP

| Manuscript | File | Check |
|---|---|---|
| Figure 12b–c | `tables/case_predictions.csv`, `case_assets.csv`, `cases/` | Compare the two G2 examples, job_000390 and job_000811, across all three surveys. |
| Table 11 and Figure 13 | `tables/paired_dev_test.csv`, `dev_cells.csv` | Use the development-set column for DEV173. |
| Table 12 | `tables/test_pairs.csv` | For PointNet with `UAV_SERPENTINE`, the mean paired change in Macro-F1 is −13.93 percentage points (sample SD 13.47). |
| Section 5.6.2, Figure 14 and Table S8-2 | `tables/test_pairs.csv` | For PointNet with TLS, the mean paired change is +5.01 percentage points (sample SD 11.74). This combination is outside the three examples in Table 12. |
| Figure 15 | `tables/test_recall_change.csv` | For PointNet and UAV_SERPENTINE, G1 recall rose by 39.13 percentage points and G2 recall fell by 50.00. |
| Candidate selection | `tables/candidate_retention.csv` | Training used all 2,585 candidates. The filter analysis was retrospective. |
| Table S10-1 | `development_counts.csv` | Cross-version grading matrix. Of 113 paired grades, 105 were unchanged. |
| Table S10-2 | `repeat_counts.csv` | Same-rater repeat grading matrix. Of 73 paired grades, 70 were unchanged. |

The two matrices are at the ZIP root. See `tables/paired_grading.csv` for their agreement and linear-weighted kappa summaries.

Compare H+U (human and candidate labels) with H (human labels) within each seed (21, 42 and 87) before averaging. All differences are H+U minus H. The tables reflect one simulated building family. These checks do not rerun the simulations or train new models. Full-corpus scans, trained weights, raw grading histories and the simulation environment are excluded.

## Attribution and reuse for v1.0.0-rc.2

- **Data and examples** — Credit Cheng-Jen Hou and Tsung-Chin Hou. The 29 CSV files and 14 case files are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- **Software** — `evaluate.py`, `plot_figures.py` and `verify.py` are licensed under the [MIT License](https://opensource.org/license/mit). Copyright (c) 2026 Cheng-Jen Hou.

See the README inside the named ZIP for the full notice and file scope. The [previous review copy](https://github.com/hofelix/bcb-collapse-peer-review/releases/tag/v1.0.0-rc.1) remains available. Only the README and checksum manifest changed inside the ZIP.

## 繁體中文查核說明

下載頁首指定的 50 檔 ZIP，解壓縮後進入含有 `verify.py` 的目錄，按上述指令執行。程式會查核兩個案例的六組輸入及 180 筆預測，並從既有紀錄重算 18 張 CSV 結果表。圖 13 至 15 的差值均以 H+U 減 H，先依種子配對，再取平均。本版本供審查核對，僅含可公開的研究成果與驗證程式。

本版 43 份資料與案例採 CC BY 4.0，署名為 Cheng-Jen Hou 與 Tsung-Chin Hou。三支 Python 程式採 MIT 授權，權利人為 Cheng-Jen Hou。
