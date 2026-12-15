# Individual predictions

[Study overview](../../README.md) · [Summary tables](../results.md) · [Worked examples](../cases.md)

Choose a classifier to view smaller tables in GitHub. These views preserve every row of the corresponding source file. Each case ID links a prediction to its [grade and data role](../../package/sources.csv).

Classifier | Five-fold held-out predictions | Retrospective test predictions
---|---|---
DGCNN | [4,968 rows](oof_predictions-DGCNN.csv) | [3,132 rows](test_predictions-DGCNN.csv)
MinimalRoiPointNet | [4,968 rows](oof_predictions-MinimalRoiPointNet.csv) | [3,132 rows](test_predictions-MinimalRoiPointNet.csv)
Point Transformer | [4,968 rows](oof_predictions-Point_Transformer.csv) | [3,132 rows](test_predictions-Point_Transformer.csv)
PointNet | [4,968 rows](oof_predictions-PointNet.csv) | [3,132 rows](test_predictions-PointNet.csv)
PointNet++ | [4,968 rows](oof_predictions-PointNetPP.csv) | [3,132 rows](test_predictions-PointNetPP.csv)

The held-out set comprises 552 human-graded cases observed by three surveys with three training seeds. The test set comprises 174 cases in two training arms with the same surveys and seeds. Rows from one case are repeated measurements. The development set contains [confusion counts](../../package/dev_cells.csv) only.

Full source tables · [24,840 held-out predictions](../../package/oof_predictions.csv) · [15,660 retrospective test predictions](../../package/test_predictions.csv)
