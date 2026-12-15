# Classification from partial scans

[All 15 settings](#cross-validation) · [Changes by seed](#paired-changes) · [Recall by grade](#recall-by-grade) · [Source files](../package/tables/)

## Cross-validation

Five folds cover the same 552 human-graded sources per seed. We pool held-out predictions within each seed, then report the mean ± sample SD over three seeds, in percent. G2 had the lowest mean recall in all 15 settings.

Model | Survey | Balanced accuracy (%) | Macro-F1 (%) | G2 recall (%)
---|---|---:|---:|---:
DGCNN | TLS | 79.19 ± 3.30 | 78.44 ± 3.01 | 50.91 ± 11.35
DGCNN | Serpentine | 78.16 ± 1.24 | 77.10 ± 1.73 | 51.52 ± 14.70
DGCNN | Serpentine + orbit | 81.60 ± 2.45 | 81.28 ± 2.21 | 55.15 ± 8.59
MinimalRoiPointNet | TLS | 63.92 ± 1.53 | 62.25 ± 0.93 | 30.30 ± 6.39
MinimalRoiPointNet | Serpentine | 71.07 ± 1.75 | 69.94 ± 1.63 | 37.58 ± 4.20
MinimalRoiPointNet | Serpentine + orbit | 64.58 ± 2.94 | 63.38 ± 2.93 | 27.88 ± 2.78
Point Transformer | TLS | 82.16 ± 1.22 | 81.18 ± 0.96 | 54.55 ± 6.30
Point Transformer | Serpentine | 80.05 ± 1.82 | 78.90 ± 1.69 | 43.64 ± 10.91
Point Transformer | Serpentine + orbit | 79.45 ± 1.92 | 78.86 ± 1.50 | 51.52 ± 5.25
PointNet | TLS | 68.47 ± 5.82 | 68.33 ± 3.97 | 29.70 ± 11.83
PointNet | Serpentine | 69.61 ± 3.25 | 68.71 ± 3.20 | 33.33 ± 7.57
PointNet | Serpentine + orbit | 73.72 ± 1.12 | 72.44 ± 1.61 | 29.70 ± 5.55
PointNet++ | TLS | 75.07 ± 1.66 | 74.85 ± 1.19 | 48.48 ± 7.35
PointNet++ | Serpentine | 77.45 ± 0.75 | 77.00 ± 1.03 | 50.91 ± 3.15
PointNet++ | Serpentine + orbit | 78.11 ± 1.43 | 77.62 ± 1.19 | 54.55 ± 6.56

[Seed scores](../package/tables/oof_seed.csv) · [All grades](../package/tables/oof_mean.csv) · [Standard deviations](../package/tables/oof_sd.csv) · [Predictions by classifier](records/)

The logistic baseline using eight geometric summaries reached 81.58%–83.77% macro-F1. This limits the evidence for an advantage from learned point features in this family. [Inspect baseline results](../package/tables/baseline.csv).

## Paired changes

![Mean change in development and three paired changes in retrospective testing](paired.png)

H uses human labels. H+U adds all 2,585 candidate labels. Subtract the H macro-F1 from H+U within each seed, then average. Values below are percentage points. Development (DEV) and retrospective test (TEST) use different sources.

Model | Survey | DEV mean | TEST 21 | TEST 42 | TEST 87 | TEST mean ± SD
---|---|---:|---:|---:|---:|---:
DGCNN | TLS | +5.87 | +2.43 | +3.11 | +4.58 | +3.37 ± 1.10
DGCNN | Serpentine | +0.42 | +0.02 | +8.11 | +4.39 | +4.17 ± 4.05
DGCNN | Serpentine + orbit | +5.95 | +4.78 | −1.05 | −0.58 | +1.05 ± 3.24
MinimalRoiPointNet | TLS | −0.34 | +2.89 | +0.81 | −1.10 | +0.87 ± 1.99
MinimalRoiPointNet | Serpentine | +1.57 | −4.18 | +1.67 | +5.94 | +1.14 ± 5.08
MinimalRoiPointNet | Serpentine + orbit | +0.18 | −1.05 | +0.61 | −0.37 | −0.27 ± 0.84
Point Transformer | TLS | +0.44 | +9.55 | −9.51 | −3.63 | −1.20 ± 9.76
Point Transformer | Serpentine | −3.85 | −2.32 | +5.53 | −0.90 | +0.77 ± 4.19
Point Transformer | Serpentine + orbit | −3.22 | +0.71 | −5.66 | −4.14 | −3.03 ± 3.33
PointNet | TLS | +10.10 | −7.20 | +6.03 | +16.21 | +5.01 ± 11.74
PointNet | Serpentine | −11.60 | −9.50 | −29.06 | −3.24 | −13.93 ± 13.47
PointNet | Serpentine + orbit | −12.55 | −15.80 | +3.98 | −26.65 | −12.82 ± 15.53
PointNet++ | TLS | −6.95 | +6.53 | +4.11 | −16.13 | −1.83 ± 12.44
PointNet++ | Serpentine | −1.41 | −3.88 | −0.40 | +4.06 | −0.07 ± 3.98
PointNet++ | Serpentine + orbit | +2.60 | +3.73 | +4.23 | −1.85 | +2.04 ± 3.38

[DEV confusion counts](../package/dev_cells.csv) · [Paired means](../package/tables/paired_dev_test.csv) · [TEST seed scores](../package/tables/test_pairs.csv)

## Recall by grade

For each grade, divide the change in correct predictions by the number of cases in that grade times three seeds. Results are percentage points. Positive changes favor H+U.

Model | Survey | G0 | G1 | G2 | G3 | G4 | G5
---|---|---:|---:|---:|---:|---:|---:
DGCNN | TLS | +2.22 | +21.74 | −20.37 | +3.03 | +3.03 | +0.00
DGCNN | Serpentine | +4.44 | +0.00 | +11.11 | −3.03 | +13.64 | −0.78
DGCNN | Serpentine + orbit | +4.44 | +13.04 | −11.11 | +0.00 | −1.52 | +0.00
MinimalRoiPointNet | TLS | +4.44 | +8.70 | −1.85 | −3.03 | −6.06 | +2.35
MinimalRoiPointNet | Serpentine | +0.00 | +2.90 | +5.56 | −3.03 | −1.52 | +0.39
MinimalRoiPointNet | Serpentine + orbit | +0.00 | −1.45 | +0.00 | +0.00 | +0.00 | +0.39
Point Transformer | TLS | −6.67 | +7.25 | −14.81 | +15.15 | −4.55 | −1.57
Point Transformer | Serpentine | +13.33 | +13.04 | −18.52 | −9.09 | +0.00 | +1.18
Point Transformer | Serpentine + orbit | −8.89 | −4.35 | +1.85 | −6.06 | −1.52 | −1.57
PointNet | TLS | +17.78 | −4.35 | −20.37 | +54.55 | −12.12 | −0.39
PointNet | Serpentine | −53.33 | +39.13 | −50.00 | +21.21 | −15.15 | −1.57
PointNet | Serpentine + orbit | −42.22 | +50.72 | −61.11 | +0.00 | −1.52 | −1.18
PointNet++ | TLS | +0.00 | +7.25 | −11.11 | +3.03 | −3.03 | −0.78
PointNet++ | Serpentine | −13.33 | +31.88 | −37.04 | +0.00 | +18.18 | −1.18
PointNet++ | Serpentine + orbit | −13.33 | +8.70 | −1.85 | +15.15 | −1.52 | +0.39

[Figure 15 counts](../package/tables/test_recall_change.csv) · [Return to overview](../README.md)
