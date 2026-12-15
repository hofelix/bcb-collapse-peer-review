"""Recalculate the 22 reference tables from the supplied CSV inputs; run with Python 3."""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix
import sklearn

base = Path(__file__).resolve().parent
results=base/"tables"
results.mkdir(exist_ok=True)
def table(name,frame):
    frame.to_csv(results/(name+".csv"), index=False)
def metrics(y,p):
    cm=confusion_matrix(y,p, labels=range(6))
    recall=np.diag(cm)/cm.sum(1)
    f1=2*np.diag(cm)/(cm.sum(1)+cm.sum(0))
    return dict(BA=recall.mean(),Macro_F1=f1.mean(),**{f"G{i}":v for i,v in enumerate(recall)})
for split in ("oof","test"):
    df=pd.read_csv(base/(split+"_predictions.csv"))
    keys=["model","modality"]+(["arm"] if split=="test" else [])
    runs=[]
    for key,d in df.groupby(keys+["seed"]):
        assert len(d)==d.case_id.nunique()==(552 if split=="oof" else 174)
        runs.append(dict(zip(keys+["seed"],key))|metrics(d.truth,d.prediction))
    runs=pd.DataFrame(runs)
    table(split+"_seed",runs)
    table(split+"_mean",runs.groupby(keys).mean(numeric_only=True).drop(columns="seed").reset_index())
    table(split+"_sd",runs.groupby(keys).std(numeric_only=True).drop(columns="seed").reset_index())
    if split=="test":
        pairs=runs.pivot(index=["model","modality","seed"],columns="arm",values="Macro_F1")
        pairs["difference"]=pairs.human_plus_pseudo-pairs.human_only
        table("test_pairs",pairs.reset_index())
        g2_cases=df[df.case_id.isin(["job_000811","job_000390"])]
        table("case_predictions",g2_cases.groupby(["case_id","prediction"]).size().reset_index(name="count"))
features=pd.read_csv(base/"scan_features.csv")
table("profile_counts",features.groupby(["modality","profile","truth"]).size().reset_index(name="sources"))
geometry=["span_x","span_y","span_z","z10","z50","z90","z_sd","middle_third"]
predictions=[]
scores=[]
for mod,d in features.groupby("modality"):
    for design in ("profile","geometry","joint"):
        parts=[]
        if design in ("profile","joint"):
            parts.append(("profile",OneHotEncoder(handle_unknown="ignore"),["profile"]))
        if design in ("geometry","joint"):
            parts.append(("geometry",StandardScaler(),geometry))
        preds=np.full(len(d),-1)
        for fold in sorted(d.fold.unique()):
            train=d.fold!=fold
            estimator=make_pipeline(ColumnTransformer(parts),LogisticRegression(C=1.0,solver="lbfgs",max_iter=2000))
            estimator.fit(d.loc[train],d.loc[train,"truth"])
            preds[~train]=estimator.predict(d.loc[~train])
        assert (preds>=0).all()
        scores.append(dict(modality=mod,design=design)|metrics(d.truth,preds))
        predictions.extend(d[["case_id","modality","truth","fold"]].assign(design=design,prediction=preds).to_dict("records"))
table("baseline_predictions",pd.DataFrame(predictions))
table("baseline",pd.DataFrame(scores))
pool=pd.read_csv(base/"candidate_pool.csv",float_precision="round_trip")
pool["kept"]=(pool.vote_share>=2/3)&(pool.nearest_distance<=pool.support_radius)
summary=pool.groupby("grade").kept.agg(["size","sum"]).reindex([f"G{i}" for i in range(6)],fill_value=0).rename(columns={"size":"eligible","sum":"retained"})
summary["removed"]=summary.eligible-summary.retained
summary["retention"]=summary.retained/summary.eligible.replace(0,np.nan)
table("candidate_retention",summary.reset_index())
print(pd.DataFrame(scores)[["modality","design","BA","Macro_F1","G2"]].to_string(index=False))
print(summary.to_string())
print("scikit-learn",sklearn.__version__)


sources=pd.read_csv(base/"sources.csv")
test=pd.read_csv(base/"test_predictions.csv").merge(sources[["case_id","rubric"]],on="case_id",validate="many_to_one")
test["version"]=np.where(test.rubric=="5.5","v5.5","earlier")
keys=["model","modality","arm","seed","version"]
sens=[]
for key,d in test.groupby(keys):
    sens.append(dict(zip(keys,key))|dict(n=len(d))|metrics(d.truth,d.prediction))
table("test_by_rubric_seed",pd.DataFrame(sens))
table("test_by_rubric_summary",pd.DataFrame(sens).groupby(["version","arm"])[["BA","Macro_F1","G2"]].mean().reset_index())
dev=pd.read_csv(base/"dev_cells.csv")
rows=[]
for key,d in dev.groupby(["model","modality","seed","arm"]):
    cm=d.pivot(index="truth",columns="prediction",values="count").to_numpy()
    assert cm.sum()==173
    rows.append(dict(zip(["model","modality","seed","arm"],key))|{"Macro_F1":np.mean(2*np.diag(cm)/(cm.sum(0)+cm.sum(1)))})
dp=pd.DataFrame(rows).pivot(index=["model","modality","seed"],columns="arm",values="Macro_F1")
dp["dev_delta"]=dp.human_plus_pseudo-dp.human_only
joint=pairs[["difference"]].join(dp[["dev_delta"]],validate="one_to_one").groupby(["model","modality"]).mean()
table("paired_dev_test",joint.reset_index())
assert ((joint.difference>0).sum(),(joint.dev_delta>0).sum(),((joint>0).all(axis=1)).sum())==(8,8,6)


# R019. Mean of nine fixed runs (three surveys by three seeds), within arm.
by_model=pd.DataFrame(sens).groupby(['model','arm','version'])
assert (by_model.size()==9).all()
table('rubric_models',by_model[['BA','Macro_F1','G2']].mean().reset_index())
# Exact paired changes in numbers correctly classified. Grade denominators
# are constant across the six runs in a setting, so these preserve recall signs.
test=pd.read_csv(base/'test_predictions.csv')
assert test.groupby('case_id').truth.nunique().max()==1
assert test.case_id.nunique()==174
test['correct']=(test.truth==test.prediction).astype(int)
sp=test.groupby(['model','modality','truth','arm']).correct.sum().unstack()
sp['delta_correct']=sp.human_plus_pseudo-sp.human_only
sp['delta_recall']=sp.delta_correct/(3*test.drop_duplicates('case_id').truth.value_counts().reindex(sp.index.get_level_values('truth')).to_numpy())
table('test_recall_change',sp.reset_index())
deltas=sp.delta_correct.unstack()
assert ((deltas[1]>0).sum(),(deltas[2]<0).sum(),((deltas[1]>0)&(deltas[2]<0)).sum())==(11,11,10)
# S10. Unweighted and linearly weighted agreement from the released aggregate counts.
checks=[]
for tag in ['development','repeat']:
    matrix=pd.read_csv(base/(tag+'_counts.csv'),index_col=0)
    assert list(matrix.index)==list(matrix.columns)
    a=matrix.to_numpy()
    n=a.sum()
    k=len(a)
    dist=np.abs(np.subtract.outer(np.arange(k),np.arange(k)))/(k-1)
    expected=np.outer(a.sum(axis=1),a.sum(axis=0))/n
    kappa=1-(a*dist).sum()/(expected*dist).sum()
    checks.append(dict(series=tag,n=n,unchanged=np.trace(a),agreement=np.trace(a)/n,linear_kappa=kappa,
                       unweighted_kappa=1-(n-np.trace(a))/(n-np.trace(expected))))
table('paired_grading',pd.DataFrame(checks))
assert [round(x['linear_kappa'],3) for x in checks]==[.918,.930]

assert [round(x['unweighted_kappa'],3) for x in checks]==[.890,.942]


# S11. Each source contributes 45 held-out decisions per arm.
sources = pd.read_csv(base / 'sources.csv').set_index('case_id', verify_integrity=True)
keys = ['case_id', 'model', 'modality', 'seed']
def g2_rows(split):
    rows = pd.read_csv(base / (split + '_predictions.csv')).query('truth == 2')
    rows = rows.join(sources[['grade', 'rubric']], on='case_id', validate='many_to_one')
    assert rows.grade.eq('G2').all() and rows.prediction.between(0, 5).all()
    return rows

oof_g2 = g2_rows('oof')
test_g2 = g2_rows('test')
h = test_g2.query("arm == 'human_only'")
u = test_g2.query("arm == 'human_plus_pseudo'")
groups = {'OOF_H': oof_g2, 'TEST_H': h, 'TEST_HU': u}
assert [len(g) for g in groups.values()] == [2475, 810, 810]
assert len(test_g2) == 1620
for group in groups.values():
    assert group.groupby('case_id').size().eq(45).all()
    assert not group.duplicated(keys).any()

def by_source(rows):
    return pd.crosstab(rows.case_id, rows.prediction).reindex(columns=range(6), fill_value=0)

distributions = []
for label, rows in groups.items():
    counts = by_source(rows).sum()
    distributions.append([label, rows.case_id.nunique(), *counts, counts[0]+counts[1],
                          len(rows)-counts[2]])
table('s11_1_distribution', pd.DataFrame(distributions, columns=[
    'population', 'sources', 'G0','G1','G2','G3','G4','G5','below','errors']))

# Identify the three sources under H only. Use the same exclusions in both arms.
omit = by_source(h)[0].nlargest(3)
assert omit.tolist() == [43, 39, 17] and by_source(h)[0].sum() == 100
subsets = {k+'_v5.5': g[g.rubric.astype(str).eq('5.5')] for k,g in groups.items()}
trimmed = {k+'_minus3': g[~g.case_id.isin(omit.index)] for k,g in groups.items() if k.startswith('TEST')}
directions = []
for label, rows in (groups | subsets | trimmed).items():
    a = by_source(rows)
    low = a[0] + a[1]
    high = a[3] + a[4] + a[5]
    directions.append([label, len(a), a[2].sum()/len(rows), low.sum(), (low+high).sum(),
                       (low>high).sum(), (2*a[1] > low+high).sum()])
table('s11_2_direction', pd.DataFrame(directions, columns=[
    'population','sources','recall','below','errors','sources_more_below','sources_G1_majority']))

pairs = h[keys+['prediction']].merge(u[keys+['prediction']], on=keys,
                                     suffixes=('_H','_HU'), validate='one_to_one')
assert len(pairs) == 810 and pairs.case_id.nunique() == 18
changes = []
for omitted in [None] + sorted(pairs.model.unique()):
    part = pairs if omitted is None else pairs[pairs.model != omitted]
    assert part.groupby('case_id').size().eq(45 if omitted is None else 36).all()
    hits = part[['prediction_H','prediction_HU']].eq(2).groupby(part.case_id).sum()
    change = hits.prediction_HU - hits.prediction_H
    first, second = hits.sum()/len(part)
    changes.append([omitted or 'none',first,second,100*(second-first),
                    (change<0).sum(),(change==0).sum(),(change>0).sum()])
table('s11_3_paired', pd.DataFrame(changes, columns=[
    'omitted_model','H_recall','HU_recall','delta_pp','decreased','unchanged','increased']))
assert pairs[['prediction_H','prediction_HU']].max().max() < 5
transitions = pd.crosstab(pairs.prediction_H, pairs.prediction_HU, margins=True, margins_name='Total')
transitions.index = ['G'+str(i) for i in range(5)] + ['Total']
transitions.columns = transitions.index
table('s11_4_transitions', transitions.rename_axis('H_to_HU').reset_index())
assert transitions.loc['G2','G1'] == 166 and transitions.loc['G1','G2'] == 52
