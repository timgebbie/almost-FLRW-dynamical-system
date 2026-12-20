"""F4: signed transverse trajectories; present and early toy kept separate."""
from pathlib import Path
import csv
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import ScalarFormatter, FixedLocator, FuncFormatter
ROOT=Path(__file__).resolve().parents[1]
rows=list(csv.DictReader((ROOT/"outputs/D2-histories.csv").open()))
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10.5,"mathtext.fontset":"cm","axes.spines.top":False,"axes.spines.right":False})
fig,ax=plt.subplots(3,2,figsize=(12,10.2))
cases=[(.01,0,"#227d78","-",r"$s_0/H_{\rm ref}=+0.01$"),(-.01,0,"#b24d4e","-",r"$s_0/H_{\rm ref}=-0.01$"),
       (0,.02,"#227d78","--",r"$\eta=+0.02$"),(0,-.02,"#b24d4e","--",r"$\eta=-0.02$")]
handles=[]
for s,eta,c,ls,label in cases:
    handles.append(Line2D([0],[0],color=c,ls=ls,lw=1.9,label=label))
    for j,cohort in enumerate(["present","early_toy"]):
        sub=[r for r in rows if r["cohort"]==cohort and float(r["s0"])==s and float(r["eta"])==eta]
        sub.sort(key=lambda r:float(r["N"]))
        vals=lambda k: np.array([float(r[k]) for r in sub])
        N=vals("N")
        for i,key in enumerate(["signed_s_H","Pzz","q"]):
            y=vals(key) if i<2 else vals("q")-vals("q_FL")
            ax[i,j].plot(N,y,c=c,ls=ls,lw=1.85)
            if i in [0,2] and s!=0:
                yb=vals("B_signed_s_H") if i==0 else vals("B_q")-vals("q_FL")
                ax[i,j].plot(N[::32],yb[::32],ls="none",marker="o",ms=3.3,mfc="white",mec=c,mew=.7,zorder=4)
for j,(lo,hi) in enumerate([(-2,3),(-10,-6)]):
    for i in range(3):
        a=ax[i,j];a.set_xlim(lo,hi);a.set_xticks(range(lo,hi+1));a.axhline(0,c="#77818b",lw=.85)
        if j==0:
            a.axvline(0,c="#a5abb5",lw=.9,ls=":")
            a.set_yscale("symlog",linthresh=[1e-5,1e-5,1e-7][i],linscale=.8)
        else:
            # photon-only equality in related repository reference; illustrative
            from sys import path
            path.insert(0,str(ROOT/"functions"))
            from flrw import HISTORIES
            eq=np.log(HISTORIES["flat"][1]/HISTORIES["flat"][0])
            a.axvline(eq,c="#a5abb5",lw=.9,ls=":")
            fmt=ScalarFormatter(useMathText=True);fmt.set_powerlimits((-2,2));a.yaxis.set_major_formatter(fmt)
        a.grid(color="#e3e8eb",lw=.6)
        a.set_title(f"({chr(97+2*i+j)}) "+["Signed shear","Photon quadrupole","Deceleration response"][i],fontweight="semibold",fontsize=11)
# Keep log tick labels sparse and show the response close to zero.
def signed_tick(x,_):
    if x==0:return "$0$"
    return ("$-$" if x<0 else "")+fr"$10^{{{int(round(np.log10(abs(x))))}}}$"
for i in (0,1):
    ax[i,0].yaxis.set_major_locator(FixedLocator([-1e-1,-1e-3,-1e-5,0,1e-5,1e-3,1e-1]))
    ax[i,0].yaxis.set_major_formatter(FuncFormatter(signed_tick))
ax[2,0].set_ylim(-1.5e-7,.065)
ax[2,0].yaxis.set_major_locator(FixedLocator([-1e-7,0,1e-7,1e-5,1e-3,1e-2]))
ax[2,0].yaxis.set_major_formatter(FuncFormatter(signed_tick))
ax[0,0].set_ylabel(r"$s/H$ (symlog)")
ax[1,0].set_ylabel(r"$P_{zz}$ (symlog)")
ax[2,0].set_ylabel(r"$q-q_{\rm FL}$ (symlog)")
ax[0,1].set_ylabel(r"$s/H$")
ax[1,1].set_ylabel(r"$P_{zz}$")
ax[2,1].set_ylabel(r"$q-q_{\rm FL}$")
for j in range(2):ax[2,j].set_xlabel(r"$N=\ln(a/a_{\rm today})$")
fig.suptitle("F4  |  Exact axisymmetric Bianchi I trajectories",fontsize=17,fontweight="semibold",y=.979)
handles += [Line2D([0],[0],color="#44515e",marker="o",ls="none",mfc="white",label="Independent system B",ms=4)]
fig.legend(handles=handles,loc="upper center",bbox_to_anchor=(.5,.943),ncol=5,frameon=False,fontsize=10,handlelength=2,columnspacing=1.1)
fig.text(.30,.882,"Present-reference family",ha="center",weight="medium",fontsize=12)
fig.text(.775,.882,"Early collisionless toy (not pre-decoupling physics)",ha="center",weight="medium",fontsize=11.4)
fig.subplots_adjust(left=.115,right=.98,bottom=.090,top=.835,hspace=.43,wspace=.37)
fig.text(.115,.029,"Solid: initial shear, isotropic photons. Dashed: initial photon quadrupole, zero shear. Grey horizontal: FL null.",fontsize=9.4,color="#465362")
fig.text(.115,.009,"Dotted verticals: present anchor / toy photon–matter equality. Present axis uses a symmetric logarithm; right axis linear.",fontsize=9.4,color="#465362")
fig.savefig(ROOT/"figures/Bianchi-I-transverse-panel.png",dpi=180)
fig.savefig(ROOT/"figures/Bianchi-I-transverse-panel.pdf",metadata={"CreationDate":None,"ModDate":None})
plt.close(fig)
