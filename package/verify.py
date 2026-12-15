"""Check the package, recompute all 18 tables from scratch and compare exact hashes."""
import csv
import hashlib
import os
from pathlib import Path
import runpy
import shutil
import tempfile

root = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Use normal Python mode so the analytical assertions run.")
for var in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS","NUMEXPR_NUM_THREADS","LOKY_MAX_CPU_COUNT"):
    os.environ[var] = "1"

def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def verify_cases():
    import json
    import numpy as np
    from collections import Counter

    def records(name):
        with (root / name).open(encoding="utf-8-sig", newline="") as f:
            return list(csv.DictReader(f))

    expected = {"job_000811": {"0": 82, "1": 8}, "job_000390": {"1": 21, "2": 69}}
    surveys = ("TLS", "UAV_SERPENTINE", "UAV_SERPENTINE_ORBIT")
    sources = {r["case_id"]: r for r in records("sources.csv")}
    assets = records("case_assets.csv")
    assert len(assets) == 6
    assert {(r["case_id"], r["modality"]) for r in assets} == {(k,m) for k in expected for m in surveys}
    tests = records("test_predictions.csv")
    for case, counts in expected.items():
        sub = root / "cases" / case
        ref = sources[case]
        assert ref["grade"] == "G2" and ref["split"] == "TEST174"
        records90 = [r for r in tests if r["case_id"] == case]
        assert len(records90) == 90 and {r["truth"] for r in records90} == {"2"}
        assert len({(r["model"], r["modality"], r["seed"], r["arm"]) for r in records90}) == 90
        assert Counter(r["prediction"] for r in records90) == counts
        geom = sub / "geometry.obj"
        tags = Counter(s.split()[0] for s in geom.read_text(encoding="utf-8").splitlines() if s.strip())
        assert (tags["o"], tags["v"], tags["f"]) == (632, 5632, 4080)
        for t in (r for r in assets if r["case_id"] == case):
            assert ref["source_OBJ_sha256"].lower() == t["source_obj_sha256"]
            assert digest(geom) == t["obj_sha256"]
            m = t["modality"]
            sample = sub / (m + "_sample.npz")
            assert digest(sample) == t["sample_sha256"]
            with np.load(sample, allow_pickle=False) as z:
                assert set(z.files) == {"xyz","source_rows"}
                xyz, idx = z["xyz"], z["source_rows"]
            assert xyz.shape == (2048,3) and xyz.dtype == np.dtype("<f8") and np.isfinite(xyz).all()
            assert idx.shape == (2048,) and idx.dtype == np.dtype("<i8")
            assert len(np.unique(idx)) == 2048 and 0 <= idx.min() and idx.max() < int(t["roi_rows"])
            tensor = np.load(sub / (m + "_input.npy"), allow_pickle=False)
            assert tensor.shape == (2048,3) and tensor.dtype == np.dtype("<f4")
            assert hashlib.sha256(tensor.tobytes(order="C")).hexdigest() == t["input_bytes_sha256"]
            center = np.asarray(json.loads(t["centering_xyz"]), dtype=np.float64)
            recreated = ((xyz-center)/float(t["divisor"])).astype("<f4")
            assert recreated.tobytes(order="C") == tensor.tobytes(order="C")
        print("PASS:", case, "3 input tensors and 90 predictions")


def check():
    hashes = {}
    for line in (root / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
        expected, name = line.split("  ", 1)
        path = root / name
        if name in hashes or path.resolve() != path or not path.is_relative_to(root) or not path.is_file():
            raise ValueError(name)
        if digest(path) != expected:
            raise ValueError("Checksum mismatch for " + name)
        hashes[name] = expected
    tables = {k:v for k,v in hashes.items() if k.startswith("tables/") and k.endswith(".csv")}
    inputs = [k for k in hashes if "/" not in k and k.endswith(".csv") and k != "case_assets.csv"]
    if len(tables)!=18 or len(inputs)!=8 or "evaluate.py" not in hashes:
        raise ValueError("Incomplete input set or reference tables.")
    print("Verified", len(hashes), "manifest entries.")
    assert len(hashes) == 49
    verify_cases()
    previous = Path.cwd()
    with tempfile.TemporaryDirectory(prefix="recheck-",dir=root) as tmp:
        work = Path(tmp)
        for name in inputs + ["evaluate.py"]:
            shutil.copyfile(root / name, work / name)
        try:
            os.chdir(work)
            runpy.run_path(str(work / "evaluate.py"),run_name="__main__")
        finally:
            os.chdir(previous)
        actual = {p.relative_to(work).as_posix():digest(p) for p in (work/"tables").glob("*.csv")}
        changed = sorted(n for n in actual.keys() | tables.keys() if actual.get(n)!=tables.get(n))
        for name in sorted(actual):
            print("MATCH" if name not in changed else "DIFF", name, actual[name])
        if changed:
            raise ValueError("Check numerical precision, line endings, package versions and data for " + ", ".join(changed))
    print("PASS: all 18 regenerated tables match byte for byte.")

if __name__=="__main__":
    check()
