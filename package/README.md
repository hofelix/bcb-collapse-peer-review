# Traceable synthetic point clouds and label governance for six-grade building-collapse appearance classification

**v1.0.0-rc.5** · [Zenodo](https://doi.org/10.5281/zenodo.25266496) · [GitHub evidence guide](https://github.com/hofelix/bcb-collapse-peer-review/tree/v1.0.0-rc.5)

**Cheng-Jen Hou, Tsung-Chin Hou, and Bao-Tian Chiang**

Funding was provided by the National Science and Technology Council, Taiwan (NSTC 110-2625-M-006-017, 111-2625-M-006-009, 113-2625-M-006-002 and 114-2625-M-492-003). The funder had no role in study design, data collection, analysis, interpretation, manuscript preparation or the decision to submit.

This package accompanies “Traceable synthetic point clouds and label governance for six-grade building-collapse appearance classification”. It supports recalculation from recorded predictions and counts, review of acquisition baselines and inspection of two examples. It does not contain the manuscript.

## Start with a reported comparison

| Manuscript | Evidence | What to check |
|---|---|---|
| Figure 12b and c | [Predictions per case](tables/case_predictions.csv) and [case index](case_assets.csv) | The two G2 examples have contrasting outcomes across 90 predictions each. |
| Table 11 and Figure 13 | [Paired changes](tables/paired_dev_test.csv) and [development confusion counts](dev_cells.csv) | Use dev_delta for the mean change on DEV173. The two arms each have three seeds in each setting. |
| Table 12 | [TEST174 seed pairs](tables/test_pairs.csv) | PointNet with UAV_SERPENTINE changed by −13.93 ± 13.47 percentage points (mean ± sample SD). |
| Section 5.6.2, Figure 14 and Table S8-2 | [TEST174 seed pairs](tables/test_pairs.csv) | Filter for PointNet and TLS. The mean change across seeds 21, 42 and 87 is +5.01 percentage points, with sample SD 11.74. |
| Figure 15 | [Recall changes by grade](tables/test_recall_change.csv) | For PointNet with UAV_SERPENTINE, recall rose by 39.13 percentage points for G1 and fell by 50.00 for G2. |

Subtract the human-only score from the augmented score within each seed, then average. Multiply the unrounded proportions by 100 to obtain percentage points. The two arms are labelled human_only (H) and human_plus_pseudo (H+U). The 22 CSV tables in this package are computational outputs. A manuscript table may use several of these files or a subset of their rows.

## Run the checks

Start in the package directory of a checkout or at the root of the extracted verification ZIP. Use Python 3.13.9 on Windows for the closest match to the reference environment. Run these commands from the extracted folder in an isolated Python environment.

```sh
python -m pip install -r requirements.txt
python -I -B verify.py
```

The verifier checks the SHA-256 manifest, validates both examples and their six tensors, copies only the eight input CSV files and the evaluation script to an empty temporary directory, and compares all 22 generated CSV files with the reference hashes. It leaves the reference tables intact. A successful run ends with `PASS: all 22 regenerated tables match byte for byte.` Different line endings, numerical libraries or platforms can change a byte-level comparison. Inspect any discrepancy before using the results. To retain freshly generated outputs, run `python -I -B evaluate.py` in a disposable copy. That command writes to `tables/`.

To regenerate the plotting checks, install the additional plotting dependency and run the following commands.

```sh
python -m pip install -r requirements-figures.txt
python -I -B plot_figures.py
```

The script writes four files under plots/ (figure09.png, figure11ab.png, job_000811.png and job_000390.png). These are independent data plots. Page layout and typography can differ from the manuscript. The PCA panels in Figure 11c–d fall outside this check.

## Inputs and units

| File | Record and purpose |
|---|---|
| oof_predictions.csv | 24,840 out-of-fold predictions. Each model, survey and seed covers the same 552 human-graded sources. Pool held-out folds within a seed before summarizing three seed-level scores. |
| test_predictions.csv | 15,660 retrospective predictions for TEST174. Pair human-only and augmented arms within model, survey and seed. |
| dev_cells.csv | 90 runs with 36 confusion cells each, totalling 173 observations per run. Individual DEV predictions are unavailable here. |
| sources.csv | Source key, grade, split, source and geometry groups, rubric and OBJ fingerprint for H552 and TEST174. Use case_id to join prediction records. Grade G0 through G5 corresponds to integer labels 0 through 5. |
| scan_features.csv | One row per H552 source and survey, with held-out fold, acquisition profile and eight geometry summaries of normalized classifier inputs. The script fits logistic regression on training folds only. |
| candidate_pool.csv | All 2,585 candidates were used in H+U training, including all 71 outside the support radius. The vote and distance thresholds below apply only to a retrospective count. |
| development_counts.csv | 113 paired grades across rubric versions, restricted to G3–G5. Rows give initial grades and columns give later grades. |
| repeat_counts.csv | 73 same-rater repeats before adjudication. The rater had seen the first answers. This measures within-rater repeatability. |

## Candidate counts and training

In the H+U runs, training used the full candidate pool without vote or distance filtering. The retrospective check counts candidates with a winning vote share of at least two thirds and a nearest-anchor distance no greater than the group support radius. In `tables/candidate_retention.csv`, `eligible` counts the original pool within each grade and `retained` counts those meeting both criteria. Of the 2,585 candidates, 2,514 meet both criteria (22 G0, 156 G1 and 2,336 G5). The other 71 are G5 cases outside the radius. No filtered model was trained in this comparison. These counts cannot establish whether filtering improves performance.

## Reading the results

Scores are proportions. Multiply by 100 for percentages or percentage-point differences. BA averages per-grade recalls and Macro_F1 averages the six per-grade F1 scores. The SD files use sample standard deviations across seeds. A positive paired difference favours the augmented arm. Version comparisons describe distinct subsets of sources. The historical and same-rater grading matrices support agreement, unweighted kappa and linearly weighted kappa.

- Use `tables/rubric_models.csv` for Table S9-3 and `tables/paired_grading.csv` for Tables S10-1 and S10-2.
- Use `tables/test_recall_change.csv` for Figure 15. A grade's denominator is its number of sources multiplied by three seeds.
- Use `tables/case_predictions.csv` for the two G2 examples and `test_predictions.csv` for individual model decisions. The 90 predictions for each example combine five classifiers, three surveys, three seeds and two arms.

## Figure data

The simulation used a 10 s duration setting and generation seed 21. Amplitude is measured in metres and frequency in hertz. The excitation settings have no earthquake-intensity calibration.

**Figure 9.** `figures/figure09_roles.csv` has 3,998 rows. H552 denotes human training cases, DEV173 development cases, TEST174 retrospective test cases, Q514 manually audited cases excluded from point-cloud training, and U2585 residual candidates. A zero-amplitude control has a blank frequency and contributes to the amplitude counts only. The early_band flag marks 2.50–3.00 Hz inclusive, independently of the later role. The plotting files omit project-specific source paths and IDs. The amplitude and frequency pair identifies each valid dynamic grid setting.

**Figure 11a–b.** `figures/figure11_response.csv` contains 40 amplitudes (0.025–1 m, step 0.025) by 100 frequencies (0.05–5 Hz, step 0.05). The three invalid settings have blank response values. The zero-amplitude control is outside this grid. The two response columns are the within-case 95th percentiles of member rotations relative to their initial orientations (degrees) and horizontal displacements (metres). The script uses the recorded P95 values. It omits cells touching invalid settings and applies log10(1 + displacement in metres) to the height of panel b, labelling ticks in metres. It does not fill holes with synthetic data.

Across the 3,997 valid dynamic settings, 3,667 have a rotation P95 of at least 90 degrees. Median rotation P95 is 137.00 degrees. The displacement P95 quartiles are 2.35, 4.37 and 9.42 m.

## Checking S10 and S11

Run the verifier above. The two count matrices give separate estimates of unweighted and linearly weighted Cohen’s kappa in tables/paired_grading.csv. Neither series estimates agreement between independent raters.

For S11, filter the held-out and test predictions separately to truth 2 and join sources.csv on case_id. OOF_H is the held-out evaluation. TEST_H and TEST_HU refer to human-only and augmented training on the same test buildings. A source supplies 45 predictions per arm.

- [S11-1](tables/s11_1_distribution.csv) counts predictions by grade. Divide below by errors for the share of errors below G2.
- [S11-2](tables/s11_2_direction.csv) counts buildings with more errors below than above G2 and buildings with a strict G1 majority among errors. The v5.5 rows use the recorded rubric. The minus3 rows remove the same three buildings with the most H predictions of G0 from both arms.
- [S11-3](tables/s11_3_paired.csv) shows recall as a proportion and the H+U minus H difference in percentage points. Matching uses case_id, model, modality and seed. Omitting one model leaves 36 pairs per building.
- [Figure S11-1](tables/s11_4_transitions.csv) cross-tabulates paired predictions from H (rows) to H+U (columns). Neither arm predicted G5. Divide each cell by its H row total for the figure. Among 407 H predictions of G2, 166 changed to G1 (40.8%). Among the 182 that lost a correct G2 prediction, those same 166 account for 91.21%.

These post hoc comparisons use recorded predictions. They cannot establish which structural members were visible or isolate a causal mechanism.

## Two contrasting G2 examples

Figure 12b shows job_000811, with 82 G0 predictions and eight G1 predictions. Figure 12c shows job_000390, with 69 G2 and 21 G1 predictions. Both reference grades are G2. Each case has 90 predictions across five models, three surveys, three seeds and two arms. Use the case and modality keys in `case_assets.csv` to find the geometry, samples and inputs in `cases/<case_id>/`.

- `geometry.obj` contains the complete above-ground geometry used for grading. Only the first comment was replaced to omit an internal filename. The OBJ vertex coordinates (x, y, z) map to scanner coordinates (x, −z, y) in metres. Each case contains 632 objects, 5,632 vertices and 4,080 faces.
- Each `*_sample.npz` contains `xyz` (2,048 × 3 float64 coordinates in scanner space, metres) and `source_rows` (2,048 zero-based int64 row indices in the original region-of-interest file). The two arrays have the same point order. Additional acquisition columns and segment metadata are outside this subset.
- Each `*_input.npy` contains the original 2,048 × 3 float32 tensor. Subtract the three coordinates in `centering_xyz` from each sampled XYZ row, divide by `divisor` and cast the result to little-endian float32. The verifier compares the resulting bytes with the stored input.
- In the asset index, `source_obj_sha256` matches the historical OBJ digest in `sources.csv`, ignoring letter case. `obj_sha256` and `sample_sha256` refer to the files supplied here. `input_bytes_sha256` covers the C-order tensor payload, excluding the NPY header. The manifest covers the entire NPY file. `roi_sha256` and `roi_rows` refer to the original point cloud, which is not distributed. The profile records the source acquisition configuration.

The plotting script also writes two panels of XY, XZ and YZ projections, one per example, with the Z range fixed to 0–15 m. The projections support visual inspection. They do not establish which component generated an individual return or explain a classifier's decision. The additional cases in Figure 12a and Supplementary Figure S1-4 have prediction records only in this package.

## Scope and access

Full-corpus scans, point-cloud training weights, raw rater histories, project development files and the simulation environment are excluded. The scripts do not rerun the simulations, generate scans, retrain the neural networks or run full-network inference.

## Version and reuse

RC.5 updates the title, attribution, funding and supplementary figure reference. All 22 result tables, source data and analysis scripts are identical to RC.4. SHA256SUMS.txt covers the other 53 files in the archive.

### Dataset citation

C.-J. Hou, T.-C. Hou, and B.-T. Chiang. Reproducibility package for “Traceable synthetic point clouds and label governance for six-grade building-collapse appearance classification”. Version v1.0.0-rc.5. [Zenodo](https://doi.org/10.5281/zenodo.25266496) · [Project repository](https://github.com/hofelix/bcb-collapse-peer-review/tree/v1.0.0-rc.5).

### Data and examples

All 33 CSV files and the 14 files under `cases/` are licensed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). Credit **Cheng-Jen Hou, Tsung-Chin Hou, and Bao-Tian Chiang** for reuse of these 47 files. Include the source, link to the licence and describe any changes.

### Software

The MIT License below applies to `evaluate.py`, `plot_figures.py` and `verify.py`. Dependencies are distributed separately under their respective terms. No additional licence is assigned to the README, dependency lists or checksum manifest.

~~~text
MIT License

Copyright (c) 2026 Cheng-Jen Hou

Permission is hereby granted, free of charge, to any person obtaining
a copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to
permit persons to whom the Software is furnished to do so, subject to
the following conditions:

The above copyright notice and this permission notice shall be
included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY
CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT,
TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE
SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
~~~

<details>
<summary>繁體中文｜查證步驟</summary>

解壓縮後進入含有 verify.py 的目錄。請在獨立 Python 環境安裝 requirements.txt 所列套件，再執行上方指令。程式核對兩案六組模型輸入，並從既有預測與統計紀錄重算 22 張結果表。無須 GPU。圖 13 至 15 的差值均為 H+U 減 H，單位為百分點。三支程式採 MIT 授權。33 個 CSV 及 cases/ 內 14 個案例檔案採 CC BY 4.0，資料再利用署名與資料集引用均依序列為 Cheng-Jen Hou、Tsung-Chin Hou 與 Bao-Tian Chiang。

</details>
