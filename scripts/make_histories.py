"""F2: density and deceleration histories from tested P2 numerical data."""
from pathlib import Path
import csv
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

ROOT = Path(__file__).resolve().parents[1]
DATA = np.genfromtxt(ROOT/"outputs/P2-histories.csv", delimiter=",", names=True,
                    dtype=None, encoding="utf-8")
with (ROOT/"diagnostics/P2-cases.csv").open() as f:
    transitions = {r["case"]: float(r["q_zero_N_exact"]) for r in csv.DictReader(f)
                   if r["solver"] == "DOP853-tight" and r["q_zero_type"] == "crossing"}
PALETTE = {"m":"#ad6416", "r":"#286fa5", "k":"#25816f", "Lambda":"#7b509b"}
NAMES = {"flat":"Planck-normalised flat", "open":"Open reference", "curvature":"Curvature dominated"}
LABELS = {"m":r"$\Omega_m$", "r":r"$\Omega_r$", "k":r"$\Omega_k$",
          "Lambda":r"$\Omega_\Lambda$"}
plt.rcParams.update({"font.size":10,"font.family":"DejaVu Sans",
                     "mathtext.fontset":"cm","axes.spines.top":False,
                     "axes.spines.right":False})
fig, axes = plt.subplots(2,3, figsize=(13,6.15), sharex=True, sharey="row",
                         gridspec_kw={"height_ratios":[1.42,1]})
for j,(name,title) in enumerate(NAMES.items()):
    d = DATA[DATA["history"] == name]
    n = d["N"]
    a,b = axes[:,j]
    for s,color in PALETTE.items():
        a.plot(n,d[f"exact_{s}"],color=color,lw=2.0)
        a.plot(n[::32],d[f"numeric_{s}"][::32],marker="o",ms=2.6,
               linestyle="none",markeredgewidth=.65,mec=color,mfc="white",zorder=5)
    b.plot(n,d["q_exact"],color="#303a49",lw=2)
    b.plot(n[::32],d["q_numeric"][::32],marker="o",ms=2.8,linestyle="none",
           markeredgewidth=.75,mec="#303a49",mfc="white",zorder=5)
    b.axhline(0,ls="--",lw=.9,color="#6b7280")
    if name in transitions:
        root=transitions[name]
        b.plot(root,0,marker="D",ms=5,color="#bc4c43",zorder=6)
        b.annotate(fr"$N_{{\rm acc}}\simeq {root:.2f}$",(root,0),
                   xytext=(7,10),textcoords="offset points",color="#8a3a32",fontsize=9)
    a.set_title(f"({chr(97+j)}) {title}",fontweight="semibold",fontsize=11,pad=8)
    for ax in a,b:
        ax.axvline(0,color="#a7aeb8",lw=.85,ls=":")
        ax.grid(True,color="#e4e7eb",lw=.55,alpha=.9)
        ax.set_xlim(-12,6)
        ax.set_xticks([-12,-8,-4,0,4,6])
    a.set_ylim(-.035,1.035)
    a.set_yticks([0,.25,.5,.75,1.0])
    b.set_ylim(-1.10,1.10)
    b.set_yticks([-1,-.5,0,.5,1])
    b.set_xlabel(r"$N=\ln(a/a_0)$")
axes[0,0].set_ylabel("Density fraction")
axes[1,0].set_ylabel(r"Deceleration $q$")
fig.legend(handles=[Line2D([0],[0],color=PALETTE[s],lw=2,label=LABELS[s]) for s in PALETTE]
           +[Line2D([0],[0],color="#303a49",marker="o",mfc="white",ls="none",
                    label="Numerical samples",ms=4),
             Line2D([0],[0],color="#bc4c43",marker="D",ls="none",label=r"$q=0$",ms=5)],
           ncol=6,loc="upper center",bbox_to_anchor=(.5,.93),frameon=False,
           columnspacing=1.35,handlelength=2.2)
fig.suptitle("F2  |  FLRW density and deceleration histories",y=.98,
             fontsize=16,fontweight="semibold")
fig.subplots_adjust(left=.075,right=.985,top=.815,bottom=.13,wspace=.13,hspace=.11)
fig.text(.075,.035,"Exact dilution curves (lines); raw DOP853-tight integration (open markers). "
         "N = 0 is today only for the flat Planck-projected case.",fontsize=9,color="#4b5563")
fig.savefig(ROOT/"figures/FLRW-history-panel.png",dpi=180)
fig.savefig(ROOT/"figures/FLRW-history-panel.pdf",metadata={"CreationDate":None,"ModDate":None})
plt.close(fig)
