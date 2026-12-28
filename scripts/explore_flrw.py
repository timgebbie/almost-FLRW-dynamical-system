"""Render the P1 invariant geometry and selected exact FLRW trajectories."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "functions"))
import csv
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from mpl_toolkits.mplot3d import proj3d
from flrw import CONFIG, LABELS, VERTICES, HISTORIES, exact, xyz, deceleration, directed_edges

ROOT=Path(__file__).resolve().parents[1]
FIG=ROOT/"figures"
RES=ROOT/"outputs"
COLORS={"flat":"#315DA8","open":"#05766C","curvature":"#B55D24"}
NAMES={"flat":"Planck 2018: dust + photons + Λ","open":"Open: moderate curvature",
       "curvature":"Open: curvature-dominated epoch"}
V=xyz(VERTICES)
EDGES=directed_edges()
N=np.linspace(CONFIG["portrait"]["N_min"], CONFIG["portrait"]["N_max"], CONFIG["portrait"]["samples"])
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":11,
                     "axes.labelsize":12,"pdf.fonttype":42,
                     "axes.unicode_minus":True,"mathtext.fontset":"stix"})

def arrow(ax, points, fraction, color, length=.055, linewidth=1.6, zorder=8):
    """Place a direction arrow by arc length (not equal-N spacing)."""
    p=np.asarray(points)
    seg=np.linalg.norm(np.diff(p,axis=0),axis=1)
    a=np.r_[0,np.cumsum(seg)]
    if a[-1]<1e-12: return
    idx=min(np.searchsorted(a,fraction*a[-1],side="right")-1,len(seg)-1)
    d=p[idx+1]-p[idx]
    if np.linalg.norm(d)<1e-12: return
    direction=d/np.linalg.norm(d)
    tail=(p[idx]+p[idx+1])/2-direction*length/2
    head=tail+length*direction
    tx,ty,_=proj3d.proj_transform(*tail,ax.get_proj())
    hx,hy,_=proj3d.proj_transform(*head,ax.get_proj())
    ax.annotate("",xy=(hx,hy),xytext=(tx,ty),
                arrowprops=dict(arrowstyle="-|>",color=color,lw=linewidth,
                                mutation_scale=13,shrinkA=0,shrinkB=0),
                zorder=zorder,annotation_clip=False)

def scene(fig=None, ax=None, compact=False):
    if ax is None:
        fig=plt.figure(figsize=(9.2,7.7),facecolor="white")
        ax=fig.add_subplot(111,projection="3d",computed_zorder=False)
    # View from outside: the fourth (Milne) vertex is clearly separated.
    ax.view_init(elev=25,azim=-20)
    ax.set_proj_type("ortho")
    ax.set(xlim=(-.07,1.10),ylim=(-.07,1.10),zlim=(-.08,1.10),
           xlabel=r"$\Omega_m$",ylabel=r"$\Omega_r$",zlabel=r"$\Omega_\Lambda$")
    ax.set_box_aspect((1,1,1))
    for axis in (ax.xaxis,ax.yaxis,ax.zaxis):
        axis.set_ticks([0,.5,1] if compact else [0,.25,.5,.75,1])
        axis.pane.set_facecolor((.97,.98,.99,.10))
        axis.pane.set_edgecolor("#DFE5EA")
        axis._axinfo["grid"]["color"]=(.82,.85,.88,.42)
    ax.tick_params(labelsize=8 if compact else 9,pad=0)
    # The flat invariant face is opposite the Milne vertex (index 2).
    faces=[([0,1,3],"#65AAD8",.18),([0,1,2],"#8C97A3",.045),
           ([0,2,3],"#8C97A3",.045),([1,2,3],"#8C97A3",.045)]
    for ix,c,a in faces:
        ax.add_collection3d(Poly3DCollection([V[ix]],facecolors=c,
                              edgecolors="none",alpha=a,zorder=1))
    for i,j in EDGES:
        ax.plot(*V[[i,j]].T,color="#78838F",linewidth=1.35,zorder=3)
    labels={0:(r"$M$ Matter",(12,2),"left","center"),
            1:(r"$R$ Radiation",(10,8),"left","bottom"),
            2:(r"$K$ Milne",(-9,6),"right","bottom"),
            3:(r"$D$ de Sitter",(2,10),"left","bottom")}
    classes=["#B47825","#A72D38","#B47825","#147153"]
    for i,(v,c) in enumerate(zip(V,classes)):
        ax.scatter(*v,color=c,s=66,edgecolors="white",linewidth=.9,
                   depthshade=False,zorder=10)
        text,offset,ha,va=labels[i]
        px,py,_=proj3d.proj_transform(*v,ax.get_proj())
        ax.annotate(text,(px,py),xytext=offset,textcoords="offset points",
                    ha=ha,va=va,fontsize=9 if compact else 11,color="#18232E",weight="medium",
                    zorder=11,annotation_clip=False)
    return fig,ax

def save(fig,stem):
    FIG.mkdir(exist_ok=True)
    fig.savefig(FIG/(stem+".png"),dpi=210,bbox_inches="tight",pad_inches=.14)
    fig.savefig(FIG/(stem+".pdf"),metadata={"CreationDate":None,"ModDate":None},bbox_inches="tight",pad_inches=.14)
    plt.close(fig)

def geometry():
    fig,ax=scene()
    fig.suptitle("Invariant geometry of the expanding FLRW sector",fontsize=15,weight="semibold",y=.96)
    fig.text(.5,.915,r"$\Omega_i\geq0,\ \sum_i\Omega_i=1$  •  arrows point towards increasing $N=\ln(a/a_0)$",
             ha="center",fontsize=11,color="#495565")
    for i,j in EDGES:
        arrow(ax,V[[i,j]],.53,"#485563",length=.085,linewidth=1.5)
    handles=[Patch(facecolor="#65AAD8",alpha=.30,edgecolor="#65AAD8",label=r"Flat face  $\Omega_k=0$"),
             Line2D([],[],color="#78838F",lw=1.6,label="Invariant edge"),
             *[Line2D([],[],linestyle="none",marker="o",color=c,label=l,markersize=7)
               for c,l in [("#A72D38","Source"),("#B47825","Saddle"),("#147153","Sink")]]]
    fig.legend(handles=handles,loc="lower center",bbox_to_anchor=(.5,.035),ncol=3,
               frameon=False,fontsize=10)
    fig.subplots_adjust(left=.035,right=.95,top=.87,bottom=.12)
    save(fig,"P1-geometry")

def flow():
    fig,ax=scene()
    fig.suptitle("Exact FLRW trajectories",fontsize=15,weight="semibold",y=.96)
    fig.text(.5,.915,r"Planck 2018 flat and illustrative open states at $N=0$  •  $-12\leq N\leq6$  •  increasing-$N$ arrows",
             ha="center",fontsize=11,color="#495565")
    handles=[]
    for name,X in HISTORIES.items():
        traj=xyz(exact(N,X))
        col=COLORS[name]
        ls="--" if name=="flat" else "-"
        ax.plot(*traj.T,ls=ls,color=col,lw=2.6,zorder=6)
        arrow(ax,traj,.73,"#25313D",length=.085,linewidth=1.7,zorder=8)
        # Show reference N=0 only; the reference epoch is arbitrary.
        ax.scatter(*xyz(X),marker="s",s=29,facecolors="white",edgecolors=col,
                   linewidth=1.45,depthshade=False,zorder=9)
        handles.append(Line2D([],[],ls=ls,color=col,lw=2.6,label=NAMES[name]))
    handles+=[Line2D([],[],ls="none",marker="s",markerfacecolor="white",
                     markeredgecolor="#485563",label=r"Reference epoch $N=0$"),
              Patch(facecolor="#65AAD8",alpha=.30,label=r"Flat invariant face")]
    fig.legend(handles=handles,loc="lower center",bbox_to_anchor=(.5,.027),ncol=2,
               frameon=False,fontsize=10)
    fig.subplots_adjust(left=.035,right=.95,top=.87,bottom=.145)
    save(fig,"P1-flow")

def data():
    RES.mkdir(exist_ok=True)
    with (RES/"P1-trajectories.csv").open("w",newline="",encoding="utf-8") as f:
        w=csv.writer(f)
        w.writerow(["history","N","Omega_m","Omega_r","Omega_k","Omega_Lambda","q"])
        for name,X in HISTORIES.items():
            Y=exact(N,X)
            for t,x,q in zip(N,Y,deceleration(Y)):
                w.writerow([name,format(t,".16g"),*[format(z,".16g") for z in x],format(q,".16g")])

if __name__=="__main__":
    geometry()
    flow()
    data()
    print("P1 geometry, flow and analytic trajectory data generated.")
