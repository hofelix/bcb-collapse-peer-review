# Research file index

[Grading and G2](grading-and-g2.md) · [Overview](../README.md) · [Classification](results.md) · [Case viewer](cases.md) · [Predictions by classifier](records/)

The package contains 54 files. Three groups below separate computed outputs, source records and the files used to reproduce them. Case geometry and arrays are linked individually. Each array also has a readable coordinate view in the case viewer.

## 22 result tables

Result | File | Rows
---|---|---:
Acquisition and geometry baselines | [baseline.csv](../package/tables/baseline.csv) | 9
Held-out logistic predictions | [baseline_predictions.csv](../package/tables/baseline_predictions.csv) | 4,968
Retrospective candidate counts | [candidate_retention.csv](../package/tables/candidate_retention.csv) | 6
Predictions for the worked examples | [case_predictions.csv](../package/tables/case_predictions.csv) | 4
Held-out means across seeds | [oof_mean.csv](../package/tables/oof_mean.csv) | 15
Held-out sample SD | [oof_sd.csv](../package/tables/oof_sd.csv) | 15
Held-out scores per seed | [oof_seed.csv](../package/tables/oof_seed.csv) | 45
Changes in development and test scores | [paired_dev_test.csv](../package/tables/paired_dev_test.csv) | 15
Agreement and both kappa measures | [paired_grading.csv](../package/tables/paired_grading.csv) | 2
Acquisition profiles by grade | [profile_counts.csv](../package/tables/profile_counts.csv) | 31
Model results by rubric | [rubric_models.csv](../package/tables/rubric_models.csv) | 20
Test scores by rubric and seed | [test_by_rubric_seed.csv](../package/tables/test_by_rubric_seed.csv) | 180
Test scores by rubric | [test_by_rubric_summary.csv](../package/tables/test_by_rubric_summary.csv) | 4
Test means across seeds | [test_mean.csv](../package/tables/test_mean.csv) | 30
Matched macro-F1 by seed | [test_pairs.csv](../package/tables/test_pairs.csv) | 45
Correct counts and recall changes | [test_recall_change.csv](../package/tables/test_recall_change.csv) | 90
Test sample SD | [test_sd.csv](../package/tables/test_sd.csv) | 30
Test scores per seed | [test_seed.csv](../package/tables/test_seed.csv) | 90
S11-1 · Grade distribution | [s11_1_distribution.csv](../package/tables/s11_1_distribution.csv) | 3
S11-2 · Direction by building | [s11_2_direction.csv](../package/tables/s11_2_direction.csv) | 8
S11-3 · Paired changes | [s11_3_paired.csv](../package/tables/s11_3_paired.csv) | 6
Figure S11-1 · Transitions including totals | [s11_4_transitions.csv](../package/tables/s11_4_transitions.csv) | 6

## 11 source and supporting tables

- [candidate_pool.csv](../package/candidate_pool.csv)
- [case_assets.csv](../package/case_assets.csv)
- [dev_cells.csv](../package/dev_cells.csv)
- [development_counts.csv](../package/development_counts.csv)
- [figures/figure09_roles.csv](../package/figures/figure09_roles.csv)
- [figures/figure11_response.csv](../package/figures/figure11_response.csv)
- [oof_predictions.csv](../package/oof_predictions.csv)
- [repeat_counts.csv](../package/repeat_counts.csv)
- [scan_features.csv](../package/scan_features.csv)
- [sources.csv](../package/sources.csv)
- [test_predictions.csv](../package/test_predictions.csv)

## 14 case files

- [cases/job_000390/TLS_input.npy](../package/cases/job_000390/TLS_input.npy)
- [cases/job_000390/TLS_sample.npz](../package/cases/job_000390/TLS_sample.npz)
- [cases/job_000390/UAV_SERPENTINE_ORBIT_input.npy](../package/cases/job_000390/UAV_SERPENTINE_ORBIT_input.npy)
- [cases/job_000390/UAV_SERPENTINE_ORBIT_sample.npz](../package/cases/job_000390/UAV_SERPENTINE_ORBIT_sample.npz)
- [cases/job_000390/UAV_SERPENTINE_input.npy](../package/cases/job_000390/UAV_SERPENTINE_input.npy)
- [cases/job_000390/UAV_SERPENTINE_sample.npz](../package/cases/job_000390/UAV_SERPENTINE_sample.npz)
- [cases/job_000390/geometry.obj](../package/cases/job_000390/geometry.obj)
- [cases/job_000811/TLS_input.npy](../package/cases/job_000811/TLS_input.npy)
- [cases/job_000811/TLS_sample.npz](../package/cases/job_000811/TLS_sample.npz)
- [cases/job_000811/UAV_SERPENTINE_ORBIT_input.npy](../package/cases/job_000811/UAV_SERPENTINE_ORBIT_input.npy)
- [cases/job_000811/UAV_SERPENTINE_ORBIT_sample.npz](../package/cases/job_000811/UAV_SERPENTINE_ORBIT_sample.npz)
- [cases/job_000811/UAV_SERPENTINE_input.npy](../package/cases/job_000811/UAV_SERPENTINE_input.npy)
- [cases/job_000811/UAV_SERPENTINE_sample.npz](../package/cases/job_000811/UAV_SERPENTINE_sample.npz)
- [cases/job_000811/geometry.obj](../package/cases/job_000811/geometry.obj)

## 3 scripts and 4 supporting documents

- [README.md](../package/README.md)
- [SHA256SUMS.txt](../package/SHA256SUMS.txt)
- [evaluate.py](../package/evaluate.py)
- [plot_figures.py](../package/plot_figures.py)
- [requirements-figures.txt](../package/requirements-figures.txt)
- [requirements.txt](../package/requirements.txt)
- [verify.py](../package/verify.py)
