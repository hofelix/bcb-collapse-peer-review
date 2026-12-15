"""Render data checks for Fig. 9 and Fig. 11a,b. Run with Python 3."""
from pathlib import Path
import csv
from collections import Counter
import math
import statistics
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from matplotlib.lines import Line2D

root = Path(__file__).resolve().parent
out = root / "plots"
out.mkdir(exist_ok=True)
def read(name):
    with (root / "figures" / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))

data = read("figure09_roles.csv")
grid = read("figure11_response.csv")
styles = {
    "U2585": ("#a3adb7", ".", 6),
    "Q514": ("#ad397a", "s", 13),
    "H552": ("#006da3", "o", 14),
    "DEV173": ("#e59400", "^", 18),
    "TEST174": ("#008268", "D", 14),
}
assert Counter(r["role"] for r in data) == dict(U2585=2585, Q514=514, H552=552, DEV173=173, TEST174=174)
control = [r for r in data if r["is_control"] == "1"]
assert len(control) == 1 and float(control[0]["amplitude_m"]) == 0 and not control[0]["frequency_Hz"]
dynamic = [r for r in data if r["is_control"] == "0"]
assert len(dynamic) == 3997
assert all(int(r["early_band"]) == int(2.5 <= float(r["frequency_Hz"]) <= 3.0) for r in dynamic)
def pair(r):
    return float(r["amplitude_m"]), float(r["frequency_Hz"])
valid = [r for r in grid if r["valid"] == "1"]
assert len(grid) == 4000 and len(valid) == 3997
assert {pair(r) for r in dynamic} == {pair(r) for r in valid}
assert {pair(r) for r in grid} == {(i/40,j/20) for i in range(1,41) for j in range(1,101)}
assert all(r["valid"]=="1" or (r["valid"]=="0" and not r["relative_rotation_P95_deg"] and not r["horizontal_displacement_P95_m"]) for r in grid)
rot = [float(r["relative_rotation_P95_deg"]) for r in valid]
dis = [float(r["horizontal_displacement_P95_m"]) for r in valid]
assert sum(v >= 90 for v in rot) == 3667 and round(statistics.median(rot),2) == 137
assert [round(v,2) for v in statistics.quantiles(dis,method="inclusive")] == [2.35,4.37,9.42]
print("Excited cases", len(valid), "Rotation P95 >= 90 deg", sum(x>=90 for x in rot))
print("Displacement P95 quartiles (m)",statistics.quantiles(dis,method="inclusive"))
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10,"axes.titleweight":"bold",
                     "axes.labelcolor":"#173e52","axes.edgecolor":"#647987","axes.titlecolor":"#173e52"})
fig,(ax,bx)=plt.subplots(1,2,figsize=(13,5.8),gridspec_kw={"width_ratios":[1.25,1]})
fig.subplots_adjust(bottom=.23, left=.065, right=.98, wspace=.20, top=.89)
ax.axhspan(2.50,3.00,facecolor="#ffe5a7",alpha=.64,zorder=0)
legend=[]
for role,(color,marker,size) in styles.items():
    xy=[pair(r) for r in dynamic if r["role"]==role]
    ax.scatter(*zip(*xy),s=size,c=color,marker=marker,linewidths=.22,edgecolors="white")
    legend.append(Line2D([0],[0],marker=marker,ms=8,color=color,ls="",label=role))
ax.set(title="Excited cases by role",xlabel="Amplitude (m)",ylabel="Frequency (Hz)",xlim=(0,1.025),ylim=(0,5.1))
ax.set_xticks(np.arange(0,1.01,.2))
counts=Counter(float(r["amplitude_m"]) for r in data)
assert sum(counts.values()) == 3998 and counts[0]==1
bx.bar(sorted(counts),[counts[a] for a in sorted(counts)],width=.016,color="#006da3")
bx.set(title="All sources by amplitude",xlabel="Amplitude (m)",ylabel="Sources",ylim=(0,105),xlim=(-.024,1.024))
bx.set_xticks(np.arange(0,1.01,.2))
for axis in (ax,bx):
    axis.spines[["top","right"]].set_visible(False)
fig.legend(handles=legend,loc="lower center",bbox_to_anchor=(.5,.064),ncol=5,frameon=False)
fig.text(.5,.035,"The shaded band marks the early test region (2.50–3.00 Hz). The zero-amplitude control contributes to counts only.",ha="center",fontsize=9)
fig.savefig(out/"figure09.png",dpi=180)
plt.close(fig)
X,Y=np.meshgrid(np.arange(1,41)/40,np.arange(1,101)/20)
fig=plt.figure(figsize=(13.6,6.2))
fig.subplots_adjust(left=.015,right=.95,top=.88,bottom=.13,wspace=.14)
for no,(field,heading,cmap) in enumerate([
    ("relative_rotation_P95_deg","(a)   Relative rotation P95 (degrees)","viridis"),
    ("horizontal_displacement_P95_m","(b)   Horizontal displacement P95 (m)","cividis")],1):
    ax=fig.add_subplot(1,2,no,projection="3d")
    Z=np.full(X.shape,np.nan)
    for row in valid:
        a,f=pair(row)
        z=float(row[field])
        Z[round(f*20)-1,round(a*40)-1]=z if no==1 else math.log10(1+z)
    # Retain only cells with four valid corners. No interpolation across missing settings.
    ok=np.isfinite(Z)
    keep=ok[1:,1:] & ok[:-1,1:] & ok[1:,:-1] & ok[:-1,:-1]
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    xyz=np.stack((X,Y,Z),axis=-1)
    faces=np.stack((xyz[:-1,:-1],xyz[:-1,1:],xyz[1:,1:],xyz[1:,:-1]),axis=2)[keep]
    surface=Poly3DCollection(faces,linewidths=.12,edgecolors=(.12,.21,.25,.25),cmap=cmap)
    surface.set_array(faces[:,:,2].mean(axis=1))
    ax.add_collection3d(surface)
    ax.set(xlim=(0,1.01),ylim=(0,5.05),xlabel="Amplitude (m)",ylabel="Frequency (Hz)")
    ax.set_title(heading,pad=8)
    if no==1:
        ax.set_zlim(0,180)
        ax.set_zticks([0,45,90,135,180])
    else:
        ax.set_zlim(0,math.log10(1001))
        ax.set_zticks(np.log10(1+np.array([0,1,3,10,30,100,300,1000])))
        ax.zaxis.set_major_formatter(FuncFormatter(lambda z,pos:str(round(10**z-1))))
    ax.view_init(elev=28,azim=-56)
    ax.set_box_aspect((1.15,1.15,.85))
    ax.tick_params(labelsize=8)
fig.text(.5,.043,"3,997 valid dynamic settings. Cells touching an invalid setting are omitted. Panel (b) uses log₁₀(1 + displacement in metres).",ha="center",fontsize=9)
fig.savefig(out/"figure11ab.png",dpi=180)
plt.close(fig)

# Independent projections for the two G2 examples in Figure 12b-c.
from matplotlib.collections import PolyCollection

def draw_case(case):
    sub = root / "cases" / case
    points, faces = [], []
    for line in (sub / "geometry.obj").read_text(encoding="utf-8").splitlines():
        fields = line.split()
        if not fields:
            continue
        if fields[0] == "v":
            x,y,z = map(float,fields[1:4])
            points.append((x,-z,y))
        if fields[0] == "f":
            faces.append([int(s.split("/")[0])-1 for s in fields[1:]])
    vertices = np.asarray(points)
    clouds = []
    for survey in ("TLS","UAV_SERPENTINE","UAV_SERPENTINE_ORBIT"):
        with np.load(sub / (survey + "_sample.npz"), allow_pickle=False) as f:
            clouds.append(f["xyz"])
    union = np.vstack([vertices] + clouds)
    low, high = union.min(axis=0), union.max(axis=0)
    assert low[2] >= 0 and high[2] <= 15
    low[:2] -= .3
    high[:2] += .3
    low[2],high[2] = 0,15
    fig, axes = plt.subplots(3,4,figsize=(13,9.4),layout="constrained")
    fig.suptitle(case + "     |     G2 reference grade     |     Orthographic views (m)",fontsize=15)
    for i,(u,v) in enumerate(((0,1),(0,2),(1,2))):
        for j,ax in enumerate(axes[i]):
            if j == 0:
                ax.add_collection(PolyCollection([vertices[f][:,[u,v]] for f in faces],
                                  facecolor="#c9dce5",edgecolor="#426375",linewidth=.17,alpha=.62))
            else:
                xyz = clouds[j-1]
                ax.scatter(xyz[:,u],xyz[:,v],s=1.7,c=xyz[:,2],cmap="viridis",vmin=0,vmax=15,linewidths=0)
            ax.set(xlim=(low[u],high[u]),ylim=(low[v],high[v]),xlabel="XYZ"[u],ylabel="XYZ"[v])
            ax.set_aspect("equal",adjustable="box")
            ax.tick_params(labelsize=8)
            if i == 0:
                ax.set_title(["Complete geometry","TLS","Serpentine","Serpentine + orbit"][j])
    fig.savefig(out/(case+".png"),dpi=130)
    plt.close(fig)

for cid in ("job_000811","job_000390"):
    draw_case(cid)
