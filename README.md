# From complete geometry to partial scans

**Six-grade collapse appearance classification in one simulated building family**  
Cheng-Jen Hou and Tsung-Chin Hou · **v1.0.0-rc.4** · [Zenodo dataset](https://doi.org/10.5281/zenodo.25229976) · [Citation](CITATION.cff) · [Downloads and version history](downloads/README.md)

[Check grading agreement and G2 errors](preview/grading-and-g2.md) · [Compare two buildings](preview/cases.md) · [Explore all 15 settings](preview/results.md) · [Browse predictions](preview/records/) · [Open the 54-file index](preview/index.md)

Can a classifier recover a building’s appearance grade when the scan omits part of its geometry? Both buildings below were graded G2 from the full model. Across 90 predictions each, the first received no G2 predictions and the second received 69. Open the case comparison to trace these counts to individual model decisions and sampled points.

[![Complete geometry and the three sampled surveys of two G2 buildings](preview/geometry-and-scans.png)](preview/cases.md)

**How to read the comparison.** The first column shows the complete above-ground wireframe. The other columns show all 2,048 sampled points per survey. Counts combine two training arms, five classifiers and three seeds per survey. The examples cannot establish whether a specific joint was observed.

## Check a reported result

Manuscript | Finding | Inspect in GitHub
---|---|---
Figures 9 and 11a–b | 3,998 valid buildings and three surveys per building | [Input grid and response plots](preview/study.md)
Tables 9 and 9a | G2 had the lowest mean recall in all 15 settings. Point Transformer with TLS reached 82.16% balanced accuracy. | [Cross-validation](preview/results.md#cross-validation) · [Baseline](package/tables/baseline.csv)
Figure 12b–c | The same reference grade produced contrasting predictions. | [Case 811](preview/cases.md#figure-12b) · [Case 390](preview/cases.md#figure-12c)
Table 11 and Figure 13 | Development scores use 173 cases. | [Changes by setting](package/tables/paired_dev_test.csv) · [Confusion counts](package/dev_cells.csv)
Table 12 | PointNet with serpentine UAV scans changed by **−13.93 ± 13.47** percentage points. | [Paired test changes](preview/results.md#paired-changes)
Section 5.6.2, Figure 14 and Table S8-2 | PointNet with TLS changed by **+5.01 ± 11.74** percentage points. | [Three seed pairs per setting](package/tables/test_pairs.csv)
Figure 15 | For PointNet with serpentine scans, G1 recall rose 39.13 points and G2 recall fell 50.00 points. | [Recall by grade](preview/results.md#recall-by-grade)
Tables S10-1 and S10-2 | Cross-version and same-rater checks measure different forms of agreement. | [Agreement and both κ measures](preview/grading-and-g2.md)
Tables S11-1 through S11-4 | Among 18 G2 test buildings, 17 had lower recall with H+U and one was unchanged. | [Error direction and 810 matched predictions](preview/grading-and-g2.md#s11-error-direction-and-paired-predictions)

H uses human labels. H+U adds [2,585 candidates](package/candidate_pool.csv), none graded G2–G4. Changes use H+U minus H within each seed. Mean ± sample SD uses training seeds 21, 42 and 87. These findings concern a single simulated family. Generalization to field scans remains untested.

## Inspect the evidence

- [22 computed result tables](preview/index.md#22-result-tables) and [supporting records](package/)
- [24,840 held-out and 15,660 retrospective test predictions](preview/records/), split into smaller tables by classifier
- [Two worked examples](preview/cases.md), including six coordinate tables with source row indices and normalized inputs
- [Evaluation](package/evaluate.py), [verification](package/verify.py), [plotting](package/plot_figures.py) and [data dictionary](package/README.md)

## Optional local verification

[Download the 54-file verification ZIP](https://raw.githubusercontent.com/hofelix/bcb-collapse-peer-review/v1.0.0-rc.4/downloads/BCB-review-v1.0.0-rc.4.zip) · [Archive checksum](downloads/SHA256SUMS.txt) · [File checksums](package/SHA256SUMS.txt)

In a clean Python environment, start in the extracted folder or in [package](package/) from a checkout. Use Python 3.13.9 on Windows for the closest match to the reference run.

~~~sh
python -m pip install -r requirements.txt
python -I -B verify.py
~~~

Verification checks the recorded predictions, reconstructs six inputs and regenerates 22 result tables. The package excludes full-corpus scans, model weights, raw grading histories and the simulation environment.

## Version and reuse

The GitHub and [Zenodo](https://doi.org/10.5281/zenodo.25229976) copies of **v1.0.0-rc.4** contain the same 54-file verification ZIP. The [package directory](package/) contains the same files in browsable form. The figures and navigation pages in this repository are derived from the research records and are separate from that ZIP.

This version adds unweighted Cohen’s κ to the paired grading results and four post hoc tables for G2 sources. All underlying predictions, grading counts and example inputs are unchanged. Use **v1.0.0-rc.4** for review and citation. [Older ZIP files](downloads/archive/) are for traceability only and may be incomplete.

[Licenses and attribution](LICENSE.md)
