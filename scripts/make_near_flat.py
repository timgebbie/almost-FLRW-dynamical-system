"""F3: signed curvature response, flat-reference differences, sensitivity."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
ROOT=Path(__file__).resolve().parents[1]
H=np.genfromtxt(ROOT/"outputs/near-flat-histories.csv",delimiter=",",names=True)
M=np.genfromtxt(ROOT/"diagnostics/near-flat-models.csv",delimiter=",",names=True)
S=np.genfromtxt(ROOT/"diagnostics/near-flat-sensitivity.csv",delimiter=",",names=True)
flat=H[H["delta"]==0]
n=flat["N"]
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":11,
                     "mathtext.fontset":"cm","axes.spines.top":False,"axes.spines.right":False})
fig,ax=plt.subplots(2,2,figsize=(11.7,7.7))
ax=ax.ravel()
deltas=[-.002,-.001,.001,.002]
handles=[]
for d in deltas:
    c="#b24d4e" if d<0 else "#227d78"
    ls="-" if abs(d)>.001 else "--"
    h=H[np.isclose(H["delta"],d,atol=1e-12,rtol=0)]
    model=M[np.isclose(M["delta"],d,atol=1e-12,rtol=0)][0]
    ax[0].plot(n,h["exact_k"]*1e3,c=c,ls=ls,lw=2)
    ax[1].plot(n,(h["q_exact"]-flat["q_exact"])*1e3,c=c,ls=ls,lw=2)
    ax[2].plot(n,(h["E2_exact"]/flat["E2_exact"]-1)*1e3,c=c,ls=ls,lw=2)
    ax[0].plot(model["N_acc"],model["signed_Omega_k_peak"]*1e3,
               c=c,marker="D",ms=5,zorder=5)
    if abs(d)>.001:
        for a,y in [(ax[0],h["raw_k"]*1e3),
                    (ax[1],(h["q_raw"]-flat["q_exact"])*1e3),
                    (ax[2],(h["E2_physical"]/flat["E2_exact"]-1)*1e3)]:
            a.plot(n[::40],y[::40],ls="none",marker="o",ms=3.0,mfc="white",mec=c,mew=.7)
    handles.append(Line2D([0],[0],color=c,ls=ls,lw=2,label=fr"$\delta={d:+.3f}$"))
for a in ax[:3]:
    a.axhline(0,c="#67727d",lw=.85)
    a.axvline(0,c="#a5abb5",ls=":",lw=.9)
    a.set_xlim(-12,6);a.set_xticks([-12,-8,-4,0,4,6])
    a.set_xlabel(r"$N=\ln(a/a_0)$")
    a.grid(color="#e3e8eb",lw=.6)
ax[0].set_title("(a) Signed curvature history",fontweight="semibold")
ax[0].set_ylabel(r"$10^3\Omega_k(N)$")
ax[1].set_title("(b) Deceleration response",fontweight="semibold")
ax[1].set_ylabel(r"$10^3[q(N;\delta)-q(N;0)]$")
ax[2].set_title("(c) Expansion-rate response",fontweight="semibold")
ax[2].set_ylabel(r"$10^3[E^2(N;\delta)/E^2(N;0)-1]$")
a=ax[3]
for key,label,color,marker in [
 ("max_Omega_k_derivative_abs_error",r"$\partial_\delta\Omega_k$","#227d78","o"),
 ("max_q_derivative_abs_error",r"$\partial_\delta q$","#7c509e","s"),
 ("N_acc_derivative_abs_error",r"$\partial_\delta N_{\rm acc}$","#b24d4e","^")]:
    a.loglog(S["step"],S[key],c=color,marker=marker,mfc="white",lw=1.8,label=label)
a.loglog(S["step"],.5*S["max_Omega_k_derivative_abs_error"][0]*(S["step"]/S["step"][0])**2,
         color="#6b7280",ls=":",lw=1.6,label=r"$O(h^2)$")
a.set_title("(d) Centred sensitivity convergence",fontweight="semibold")
from matplotlib.ticker import FixedLocator, FixedFormatter, NullFormatter
a.xaxis.set_major_locator(FixedLocator(sorted(S["step"])))
a.xaxis.set_major_formatter(FixedFormatter(["0.00025", "0.0005", "0.001", "0.002"]))
a.xaxis.set_minor_formatter(NullFormatter())
a.set_xlabel("Curvature step $h$")
a.set_ylabel("Absolute derivative error")
a.grid(which="both",color="#e3e8eb",lw=.6)
a.legend(frameon=False,fontsize=9,loc="upper left")
fig.suptitle("F3  |  Signed near-flat FLRW response",fontsize=17,fontweight="semibold",y=.983)
handles+= [Line2D([0],[0],color="#44515e",marker="D",ls="none",label=r"$q=0$",ms=5),
           Line2D([0],[0],color="#44515e",marker="o",ls="none",mfc="white",label="Numerical samples",ms=4)]
fig.legend(handles=handles,loc="upper center",bbox_to_anchor=(.5,.93),ncol=6,frameon=False,
           handlelength=2,columnspacing=1.1,fontsize=10)
fig.subplots_adjust(left=.103,right=.98,top=.84,bottom=.12,hspace=.47,wspace=.29)
fig.text(.103,.035,r"Fixed matter, photon and $H_0$ reference; $\Omega_{\Lambda0}=\Omega_{\Lambda0}^{\rm flat}-\delta$. "
         r"Negative $\delta=\Omega_{k0}$ is positive spatial curvature. Offsets are illustrative.",fontsize=9.2,color="#465362")
fig.savefig(ROOT/"figures/FLRW-near-flat-panel.png",dpi=180)
fig.savefig(ROOT/"figures/FLRW-near-flat-panel.pdf",metadata={"CreationDate":None,"ModDate":None})
plt.close(fig)
