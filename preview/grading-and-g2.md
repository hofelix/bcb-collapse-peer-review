# Paired grading and errors for G2 buildings

[Study overview](../README.md) · [All 54 files](index.md) · [Worked examples](cases.md) · [Verification instructions](../package/README.md)

## S10 · Paired grading

The two series address different questions. In the first, the rubric and display both changed. In the second, one rater had already seen the initial answers. Neither series measures independent inter-rater agreement.

Series | Agreed | Agreement | Unweighted κ | Linear κ
--- | ---: | ---: | ---: | ---:
[v5.1 to v5.2](../package/development_counts.csv) | 105/113 | 92.92% | 0.890 | 0.918
[Same rater, v5.5](../package/repeat_counts.csv) | 70/73 | 95.89% | 0.942 | 0.930

[Unrounded estimates](../package/tables/paired_grading.csv) · [Evaluation code](../package/evaluate.py)

All eight changes in the development set involved adjacent grades. The repeat set included one four-grade change. Linear weighting distinguishes those distances. The development set contained no G2 buildings. The nine initial G2 grades repeated in the second set cannot establish G2 reliability in the test set.

## S11 Error direction and paired predictions

The unit of comparison is a building. Each contributes 45 decisions per arm from five classifiers, three surveys and three seeds. H uses human labels. H+U adds candidate labels. The two test arms cover the same 18 buildings.

### S11-1 · Predictions for reference G2 buildings

Group | Buildings | G0 | G1 | G2 | G3 | G4 | G5 | Below / errors
--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---:
OOF H | 55 | 222 | 1008 | 1072 | 86 | 70 | 17 | 1230/1403 (87.67%)
Test H | 18 | 100 | 282 | 407 | 18 | 3 | 0 | 382/403 (94.79%)
Test H+U | 18 | 94 | 407 | 283 | 25 | 1 | 0 | 501/527 (95.07%)

[Download the counts and estimates for S11-1](../package/tables/s11_1_distribution.csv)

### S11-2 · Error direction by building

“More below” counts buildings with more G0–G1 than G3–G5 predictions. “G1 majority” counts buildings where G1 explains more than half of all errors.

Group | Buildings | Recall | Below / errors | More below | G1 majority
--- | ---: | ---: | ---: | ---: | ---:
OOF H | 55 | 43.31% | 1230/1403 | 51 | 45
Test H | 18 | 50.25% | 382/403 | 17 | 15
Test H+U | 18 | 34.94% | 501/527 | 18 | 16
OOF H · v5.5 | 22 | 56.87% | 373/427 | 21 | 21
Test H · v5.5 | 4 | 64.44% | 60/64 | 4 | 4
Test H+U · v5.5 | 4 | 45.56% | 93/98 | 4 | 4
Test H · omit 3 | 15 | 59.70% | 251/272 | 14 | 14
Test H+U · omit 3 | 15 | 41.78% | 367/393 | 15 | 15

The same three buildings were omitted from both arms for a sensitivity check. Under H, job_000811, job_001189 and job_001275 accounted for 43, 39 and 17 of the 100 G0 predictions. A downward tendency persisted for 14 of the remaining 15 buildings under H. The v5.5 restriction selects only four test buildings.

[Download the counts and estimates for S11-2](../package/tables/s11_2_direction.csv)

### S11-3 · Paired recall and classifier omissions

Differences are H+U minus H in percentage points. The last three columns count buildings. Each omission leaves 36 pairs per building and uses overlapping data.

Omitted classifier | H (%) | H+U (%) | Change (pp) | Lower | Tied | Higher
--- | ---: | ---: | ---: | ---: | ---: | ---:
none | 50.25 | 34.94 | -15.31 | 17 | 1 | 0
DGCNN | 52.01 | 34.57 | -17.44 | 16 | 2 | 0
MinimalRoiPointNet | 50.15 | 30.71 | -19.44 | 17 | 1 | 0
Point Transformer | 50.00 | 33.49 | -16.51 | 16 | 2 | 0
PointNet | 47.69 | 39.51 | -8.18 | 14 | 3 | 1
PointNet++ | 51.39 | 36.42 | -14.97 | 16 | 2 | 0

[Download the counts and estimates for S11-3](../package/tables/s11_3_paired.csv)

### Figure S11-1 · Matched transitions

![Paired predictions for 18 G2 buildings. Of 407 correct predictions under H, 225 remain correct and 166 change to G1 under H+U.](Figure_S11-1.png)

Cells give percentages within each H row, with raw counts in parentheses. H and H+U are paired on building, classifier, survey and seed. The 810 pairs come from 18 buildings. The table below gives the counts in accessible text.

Rows show H and columns show H+U. Each pair shares a building, classifier, survey and seed. Neither arm predicted G5.

H → H+U | G0 | G1 | G2 | G3 | G4 | Total
--- | ---: | ---: | ---: | ---: | ---: | ---:
G0 | 82 | 17 | 1 | 0 | 0 | 100
G1 | 10 | 219 | 52 | 1 | 0 | 282
G2 | 2 | 166 | 225 | 14 | 0 | 407
G3 | 0 | 3 | 5 | 10 | 0 | 18
G4 | 0 | 2 | 0 | 0 | 1 | 3
Total | 94 | 407 | 283 | 25 | 1 | 810

Of 407 correct H predictions, 225 remained correct. Of the 182 that changed to an incorrect prediction, 166 (91.21%) changed to G1. In the full H = G2 row, the same 166 pairs account for 40.8%. The reverse shift occurred in 52 pairs. Across all transitions the correct count fell by 124. These post hoc comparisons cannot establish which components were visible or isolate a causal training effect.

[Download the counts for Figure S11-1](../package/tables/s11_4_transitions.csv)

[Source metadata](../package/sources.csv) · [Held-out decisions](../package/oof_predictions.csv) · [Test decisions](../package/test_predictions.csv)
