# Simulation and grading records

[Overview](../README.md) · [Classification](results.md) · [Worked examples](cases.md)

## Figure 9 · Data roles

One control and 3,997 valid dynamic settings produced 3,998 buildings in a single simulated family. Three surveys per building produced 11,994 point clouds. The training, development and retrospective test groups contain 552, 173 and 174 human-graded cases. The 514 audited cases were excluded from point-cloud training. The remaining 2,585 candidates were used only in the augmented arm.

![Source roles across the parameter grid](figure09.png)

[Source roles and excitation settings](../package/figures/figure09_roles.csv) · [Profile counts by survey and grade](../package/tables/profile_counts.csv)

## Figure 11a–b · Recorded response

The parameter grid contains 4,000 combinations. Three invalid settings have missing values. The zero-amplitude control lies outside this grid. Rotation and horizontal displacement refer to the within-case 95th percentile across members. The projection is a plotting check of panels a and b only. The excitation settings have no earthquake-intensity calibration.

![Response surfaces derived from the parameter grid](figure11ab.png)

[Response grid](../package/figures/figure11_response.csv) · [Plotting script](../package/plot_figures.py)

## Grading checks

[View both kappa measures and the four G2 analyses](grading-and-g2.md)

Comparison | Unchanged | Linearly weighted κ | Count matrix
---|---:|---:|---
Across rubric versions, G3–G5 | 105 / 113 | 0.918 | [3 × 3](../package/development_counts.csv)
Same rater before adjudication | 70 / 73 | 0.930 | [6 × 6](../package/repeat_counts.csv)

The same rater had seen the first answers. Neither comparison estimates agreement across independent raters. [Agreement calculations](../package/tables/paired_grading.csv) · [Results by rubric](../package/tables/test_by_rubric_summary.csv)

## Candidate coverage

Training used all 2,585 candidate labels. G0 accounted for 22, G1 for 156 and G5 for 2,407. None covered G2, G3 or G4. A retrospective filter retained 2,514 records. The 71 outside the support radius remained in training. No filtered model was fitted in this comparison.

[All candidates](../package/candidate_pool.csv) · [Counts by grade](../package/tables/candidate_retention.csv)
