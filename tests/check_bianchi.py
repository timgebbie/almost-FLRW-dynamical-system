"""D2 finite expanding-branch checks; full collisionless brightness."""
from pathlib import Path
import sys,json,csv
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"functions"))
from bianchi import *
from transverse import sphere,moments,margin_matrices
cfg=json.loads((ROOT/"config/d2.json").read_text())
gates=cfg["gates"]
guard_cfg=cfg["guard"]
out=ROOT/"diagnostics"
output=ROOT/"outputs"
def write(path,rows):
    with path.open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

# Independently evaluate the five-dimensional inverse margins using the D1 tensor machinery.
e,w=sphere(32,40);z=e[:,2]**2
margin_err=0.;Nm=0
for beta in [-.3,-.1,0,.1,.3]:
    for eta in cfg["initial_quadrupole_legendre_amplitude"]:
        D=np.exp(-beta)*(1-z)+np.exp(2*beta)*z
        F=(1+eta*legendre2(np.exp(2*beta)*z/D))/D**2
        F/=w@F # unit mean definition, not trajectory or constraint projection
        v,P,R,U=moments(e,w,F)
        m,c,delta,Mm,Schur=margin_matrices(v,P,R,U)
        _,A,B,_,_=lagrangian(beta,eta,128)
        PP,UU,M,mm=moment_values(A,B)
        M2=1-A-(1-2*A+B)/4;M1=(1+A)/2-(A-B)
        vals=sorted([M,M1,M1,M2,M2])
        residual=max(abs(P[2,2]-PP),abs(U[2,2,2,2]-UU),abs(m-mm),abs(c-mm),abs(delta-mm),max(abs(np.linalg.eigvalsh(Mm)-vals)))
        margin_err=max(margin_err,residual);Nm+=1
assert margin_err<gates["moment_chart_abs"]
records=[];histories=[];models=[]
# Run reference before each setting comparison; report all, no hidden failure.
reference=cfg["settings"][-1]
idkeys=["cohort","anchor","s0","eta","end"]
for cohort in cfg["cohorts"]:
    anchor=cohort["N_anchor"]
    for s0 in cfg["shear_over_Href"]:
        for eta in cfg["initial_quadrupole_legendre_amplitude"]:
            model=Model(anchor,s0,eta)
            for end in cohort["offset_endpoints"]:
                ns=int(abs(end)*cfg["samples_per_efold"])+1
                refs=None
                for setting in [reference]+cfg["settings"][:-1]:
                    x,a,b,na,nb=integrate(model,end,setting,guard_cfg,ns)
                    rows=[];errs=[]
                    for t,aa,bb in zip(x,a,b):
                        row,err=metrics(model,t,aa,bb,setting["angular_nodes"],guard_cfg)
                        rows.append(row);errs.append(err)
                    maxima={key:max(r[key] for r in errs) for key in errs[0]}
                    ar=np.array([[r[v] for v in ["H_Href","signed_s_H","beta","Pzz","Uzzzz","q","Ezz_H2"]] for r in rows])
                    if refs is None:
                        refs=ar
                        delta=0.
                    else:
                        diff=np.abs(ar-refs);diff[:,0]=np.abs(ar[:,0]/refs[:,0]-1)
                        delta=float(diff.max())
                    maxima["reference_setting_difference"]=delta
                    for key,v in maxima.items():
                        if not np.isfinite(v) or v>gates[key]:
                            raise AssertionError((cohort["name"],s0,eta,end,setting["name"],key,v,gates[key]))
                    meta=dict(cohort=cohort["name"],anchor=anchor,s0=s0,eta=eta,end=end)
                    records.append(dict(**meta,setting=setting["name"],angular_nodes=setting["angular_nodes"],nfev_A=na,nfev_B=nb,**maxima))
                    if setting==reference:
                        histories.extend(dict(**meta,**r) for r in rows)
                        models.append(dict(**meta,Href_over_H0=model.href_over_H0,H_initial_over_Href=model.h0,
                            final_s_H=rows[-1]["signed_s_H"],final_Pzz=rows[-1]["Pzz"],final_Ezz_H2=rows[-1]["Ezz_H2"],
                            max_abs_s_H=max(abs(r["signed_s_H"]) for r in rows),
                            max_abs_beta=max(abs(r["beta"]) for r in rows),
                            max_abs_Pzz=max(abs(r["Pzz"]) for r in rows),
                            max_abs_Uzzzz=max(abs(r["Uzzzz"]) for r in rows),
                            max_abs_Ezz_H2=max(abs(r["Ezz_H2"]) for r in rows),
                            max_abs_delta_q=max(abs(r["q"]-r["q_FL"]) for r in rows),
                            min_margin=min(r["m_margin"] for r in rows),min_smin_M=min(r["smin_M"] for r in rows),
                            min_d_H=min(r["d_H"] for r in rows),min_F_lower_bound=min(r["F_lower_bound"] for r in rows),min_H_Href=min(r["H_Href"] for r in rows)))
    print("Finished cohort",cohort["name"],flush=True)
write(out/"D2-cases.csv",records)
write(out/"D2-models.csv",models)
write(output/"D2-histories.csv",histories)
summary=[]
for setting in cfg["settings"]:
    rec=[r for r in records if r["setting"]==setting["name"]]
    summary.append(dict(setting=setting["name"],cases=len(rec),**{key:max(r[key] for r in rec) for key in gates}))
write(out/"D2-summary.csv",summary)
# Independent homogeneous tangent system about the FL reference, solely
# as a sensitivity diagnostic of the exact nonlinear flows.
tangent=[]
for cohort in cfg["cohorts"]:
    anchor=cohort["N_anchor"]
    for end in cohort["offset_endpoints"]:
        def select(ss,ee):
            return [r for r in histories if r["cohort"]==cohort["name"] and r["end"]==end and r["s0"]==ss and r["eta"]==ee]
        x=np.array([r["x"] for r in select(0,0)])
        def pair(ss,ee):
            return np.array([[r["signed_s_H"],r["Pzz"]] for r in select(ss,ee)])
        def rhs(x,y):
            f=exact(anchor+x,HISTORIES["flat"])
            q=.5*f[0]+f[1]-f[3]
            mat=np.array([[q-2,3*f[1]],[-8/15,0]])
            return (mat@y.reshape(2,2)).flatten()
        sol=solve_ivp(rhs,(0,end),np.eye(2).flatten(),method="DOP853",rtol=1e-13,atol=1e-15,t_eval=x)
        assert sol.success
        T=sol.y.T.reshape(-1,2,2)
        hs=cfg["tangent_check"]["shear_steps"]
        errors=[]
        for h in hs:
            approx=(pair(h,0)-pair(-h,0))/(2*h)
            err=np.max(abs(approx-T[:,:,0]),axis=0)
            errors.append(err)
            tangent.append(dict(cohort=cohort["name"],anchor=anchor,end=end,parameter="shear",step=h,
                                max_S_derivative_error=err[0],max_P_derivative_error=err[1],
                                max_S_derivative=np.max(abs(T[:,0,0])),max_P_derivative=np.max(abs(T[:,1,0]))))
        ratios=errors[0]/errors[1]
        assert np.all((ratios>=cfg["tangent_check"]["min_shear_error_ratio"])&(ratios<=cfg["tangent_check"]["max_shear_error_ratio"])),(cohort["name"],end,ratios)
        h=cfg["tangent_check"]["quadrupole_step"]
        Teta=T[:,:,1]*(2/15)
        err=np.max(abs((pair(0,h)-pair(0,-h))/(2*h)-Teta),axis=0)
        tangent.append(dict(cohort=cohort["name"],anchor=anchor,end=end,parameter="eta",step=h,max_S_derivative_error=err[0],
                            max_P_derivative_error=err[1],max_S_derivative=np.max(abs(Teta[:,0])),max_P_derivative=np.max(abs(Teta[:,1]))))
write(out/"D2-tangent.csv",tangent)
text=["AlmostFLRW-DS — D2 exact axisymmetric Einstein-Liouville trajectories",
      f"Python {sys.version.split()[0]}; numpy {np.__version__}",
      f"PASS: {len(records)} directional cases at four settings; {2*len(records)} integrations (A and B)",
      f"PASS: independent D1 tensor margin cross-check ({Nm} grids), max residual {margin_err:.8e}",
      "PASS: positive expanding branch, angular lower bound, redshift and inverse margins on sampled histories; no clipping or projection",
      "PASS: two angular coordinate charts, kinetic energy and corrected quadrupole derivatives, raw Hamiltonian and independently evolved electric Weyl checks",
      "PASS: flat reference in both systems, signed shear and independently signed quadrupole",
      "PASS: homogeneous FL tangent check; centred shear-step errors reduce by ~100 on a tenfold step reduction (three directional windows). Eta secants reported at one step.",
      "Present N=0 reference: -2 to 3. Early N=-10 to -6 forward toy only; no pre-decoupling physical inference.",
      "Global maxima across every setting/case:"]
text += [f"{k}: {max(r[k] for r in records):.8e}" for k in gates]
text += ["Reference-setting sample extrema:",
         *[f"{k}: {fun(r[k] for r in models):.8e}" for k,fun in [("max_abs_s_H",max),("max_abs_beta",max),("max_abs_Pzz",max),("min_margin",min),("min_smin_M",min),("min_d_H",min),("min_F_lower_bound",min)]]]
(out/"D2-checks.txt").write_text("\n".join(text)+"\n")
print("\n".join(text))
