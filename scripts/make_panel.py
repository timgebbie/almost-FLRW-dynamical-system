"""First-principles panel: common fixed camera, two complementary views."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "functions"))
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from explore_flrw import scene, arrow, V, EDGES, N, COLORS, HISTORIES, exact, xyz

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"figures"
plt.rcParams.update({"font.size":10,"axes.labelsize":11})

def panel():
    fig=plt.figure(figsize=(13.2,6.6),facecolor="white")
    ax1=fig.add_subplot(121,projection="3d",computed_zorder=False)
    ax2=fig.add_subplot(122,projection="3d",computed_zorder=False)
    for ax in (ax1,ax2):
        scene(fig,ax,compact=True)
    ax1.set_title("(a)  Invariant geometry",fontsize=14,weight="semibold",pad=7)
    ax2.set_title("(b)  Exact phase trajectories",fontsize=14,weight="semibold",pad=7)
    for i,j in EDGES:
        arrow(ax1,V[[i,j]],.53,"#485563",length=.085,linewidth=1.4)
    flow_handles=[]
    names={"flat":"Planck 2018 (flat)","open":"Open, moderate curvature","curvature":"Open, curvature dominated"}
    for name,X in HISTORIES.items():
        Y=xyz(exact(N,X))
        c=COLORS[name]; ls="--" if name=="flat" else "-"
        ax2.plot(*Y.T,ls=ls,color=c,lw=2.3,zorder=6)
        arrow(ax2,Y,.73,"#25313D",length=.085,linewidth=1.4)
        ax2.scatter(*xyz(X),marker="s",s=26,facecolors="white",edgecolors=c,
                    linewidth=1.3,depthshade=False,zorder=9)
        flow_handles.append(Line2D([],[],ls=ls,color=c,lw=2.3,label=names[name]))
    geom_handles=[
        Patch(facecolor="#65AAD8",alpha=.30,label=r"Flat face $\Omega_k=0$"),
        Line2D([],[],color="#78838F",lw=1.5,label="Invariant edge"),
        *[Line2D([],[],ls="none",marker="o",color=c,label=l,markersize=6)
          for c,l in [("#A72D38","Source"),("#B47825","Saddle"),("#147153","Sink")]]
    ]
    flow_handles.append(Line2D([],[],ls="none",marker="s",markerfacecolor="white",
                             markeredgecolor="#485563",label=r"$N=0$ reference"))
    fig.suptitle("FLRW from first principles",fontsize=19,weight="semibold",y=.975)
    fig.text(.5,.923,r"Expanding flat/open sector  •  $\Omega_m+\Omega_r+\Omega_k+\Omega_\Lambda=1$  •  arrows: increasing $N=\ln(a/a_0)$",
             ha="center",fontsize=11,color="#495565")
    fig.subplots_adjust(left=.025,right=.965,top=.87,bottom=.19,wspace=.08)
    fig.legend(handles=geom_handles,loc="lower center",bbox_to_anchor=(.26,.057),
               ncol=3,frameon=False,fontsize=10,columnspacing=1.25,handletextpad=.5)
    fig.legend(handles=flow_handles,loc="lower center",bbox_to_anchor=(.75,.057),
               ncol=2,frameon=False,fontsize=10,columnspacing=1.35,handletextpad=.5)
    fig.text(.5,.025,"Analytic trajectories over −12 ≤ N ≤ 6; Planck 2018 flat reference; open histories illustrative.",
             ha="center",fontsize=9.5,color="#495565")
    OUT.mkdir(exist_ok=True)
    for ext in ("png","pdf"):
        fig.savefig(OUT/("FLRW-baseline-panel."+ext),dpi=210,facecolor="white",
                    bbox_inches="tight",pad_inches=.12,metadata={"CreationDate":None,"ModDate":None} if ext=="pdf" else {})
    plt.close(fig)
if __name__=="__main__":
    panel()
