# What could the classifier see?

[Overview](../README.md) · [Figure 12b](#figure-12b) · [Figure 12c](#figure-12c) · [Case index](../package/case_assets.csv)

Both buildings have reference grade G2. The gray wireframe represents complete above-ground geometry. Green points show the exact 2,048 sampled returns used in each survey, prior to normalization. All four columns use the same projection within each row.

![Complete wireframe geometry alongside TLS and two UAV surveys](geometry-and-scans.png)

Each survey contributes 30 decisions per case, combining five classifiers, two training arms and three seeds. The views do not establish which return came from a particular joint or why a prediction failed.

## Reading a point record

Each linked CSV presents the two stored arrays side by side, in sampling order. The zero-based source row refers to the original region of interest. XYZ is the measured location in metres. The final columns are the float32 network input. For each axis, subtract the case and survey center in the [case index](../package/case_assets.csv), divide by 25 and cast to float32. OBJ coordinates (x, y, z) map to scanner coordinates (x, −z, y).

## Figure 12b

**job_000811** · [90 individual decisions](records/job_000811.csv) · [Above-ground OBJ](../package/cases/job_000811/geometry.obj)

Survey | G0 | G1 | G2 | G3 | G4 | G5 | Point preview | Stored arrays
---|---:|---:|---:|---:|---:|---:|---|---
TLS | 28 | 2 | 0 | 0 | 0 | 0 | [2,048 rows](points/job_000811-TLS.csv) | [Sample](../package/cases/job_000811/TLS_sample.npz) · [Input](../package/cases/job_000811/TLS_input.npy)
Serpentine | 26 | 4 | 0 | 0 | 0 | 0 | [2,048 rows](points/job_000811-UAV_SERPENTINE.csv) | [Sample](../package/cases/job_000811/UAV_SERPENTINE_sample.npz) · [Input](../package/cases/job_000811/UAV_SERPENTINE_input.npy)
Serpentine + orbit | 28 | 2 | 0 | 0 | 0 | 0 | [2,048 rows](points/job_000811-UAV_SERPENTINE_ORBIT.csv) | [Sample](../package/cases/job_000811/UAV_SERPENTINE_ORBIT_sample.npz) · [Input](../package/cases/job_000811/UAV_SERPENTINE_ORBIT_input.npy)

![Three orthogonal views for each survey of job_000811](job_000811.png)

## Figure 12c

**job_000390** · [90 individual decisions](records/job_000390.csv) · [Above-ground OBJ](../package/cases/job_000390/geometry.obj)

Survey | G0 | G1 | G2 | G3 | G4 | G5 | Point preview | Stored arrays
---|---:|---:|---:|---:|---:|---:|---|---
TLS | 0 | 9 | 21 | 0 | 0 | 0 | [2,048 rows](points/job_000390-TLS.csv) | [Sample](../package/cases/job_000390/TLS_sample.npz) · [Input](../package/cases/job_000390/TLS_input.npy)
Serpentine | 0 | 7 | 23 | 0 | 0 | 0 | [2,048 rows](points/job_000390-UAV_SERPENTINE.csv) | [Sample](../package/cases/job_000390/UAV_SERPENTINE_sample.npz) · [Input](../package/cases/job_000390/UAV_SERPENTINE_input.npy)
Serpentine + orbit | 0 | 5 | 25 | 0 | 0 | 0 | [2,048 rows](points/job_000390-UAV_SERPENTINE_ORBIT.csv) | [Sample](../package/cases/job_000390/UAV_SERPENTINE_ORBIT_sample.npz) · [Input](../package/cases/job_000390/UAV_SERPENTINE_ORBIT_input.npy)

![Three orthogonal views for each survey of job_000390](job_000390.png)
