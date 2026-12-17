"""Verify the signed curvature experiment and publish all reproducible evidence."""
from pathlib import Path
import sys,csv,platform
import numpy as np
import scipy
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"functions"))
from near_flat import (ROOT, CONFIG, P2, LO, HI, M,R,L0,positive_domain,initial,
                       minimum_E2,exact_signed,q_plus_one,accel_N,sensitivities,
                       accel_sensitivity,integrate)
from flrw import HISTORIES, exact, hubble_ratio, deceleration, initial_state

def num(x):
    return "" if x is None else f"{float(x):.17g}"

def write(rel,heads,rows):
    with (ROOT/rel).open("w",newline="") as f:
        w=csv.writer(f,lineterminator="\n");w.writerow(heads);w.writerows(rows)

def main():
    times=np.linspace(LO,HI,int((HI-LO)*CONFIG["samples_per_e_fold"])+1)
    lower,upper,nlow,nhigh=positive_domain()
    # Positivity boundary is theoretical, not inferred from sampled signs.
    for unavailable in (lower,lower-0.01,upper,upper+0.01,L0,np.nan):
        try:
            initial(unavailable)
        except ValueError:
            pass
        else:
            raise AssertionError("Uncertified/negative-Lambda model accepted")
    try:
        initial_state(initial(-.002))
    except ValueError:
        pass
    else:
        raise AssertionError("P1 simplex was silently extended")
    for bad in (LO-1,HI+1,np.nan):
        try:
            exact_signed(bad,0.)
        except ValueError:
            pass
        else:
            raise AssertionError("Outside-interval normalisation permitted")
    xflat,Eflat,qflat=exact_signed(times,0)
    ref=exact(times,HISTORIES['flat'])
    flat_err=max(np.max(abs(xflat-ref)),np.max(abs(np.sqrt(Eflat)/hubble_ratio(times,HISTORIES['flat'])-1)),
                 np.max(abs(qflat-deceleration(ref))))
    assert flat_err<CONFIG["gates"]["flat_reference_abs"]
    kprime,qprime,Eprime=sensitivities(times)
    nprime=accel_sensitivity()
    diffs=[]
    for delta in sorted({abs(d) for d in CONFIG["curvature_offsets"] if d!=0},reverse=True):
        xp,Ep,qp=exact_signed(times,delta);xm,Em,qm=exact_signed(times,-delta)
        dk=(xp[:,2]-xm[:,2])/(2*delta)
        dq=(qp-qm)/(2*delta)
        dE=(Ep-Em)/(2*delta*Eflat)
        dn=(accel_N(delta)-accel_N(-delta))/(2*delta)
        errors=[np.max(abs(dk-kprime)),np.max(abs(dq-qprime)),
                np.max(abs(dE-Eprime)),abs(dn-nprime)]
        diffs.append([delta,*errors])
    for j in (1,2,4):
        ratios=[diffs[k][j]/diffs[k+1][j] for k in range(len(diffs)-1)]
        assert all(CONFIG["gates"]["sensitivity_min_error_ratio"]<r<CONFIG["gates"]["sensitivity_max_error_ratio"] for r in ratios),ratios
    assert max(d[3] for d in diffs)<1e-10 # E² linear exactly
    write("diagnostics/near-flat-sensitivity.csv",
          ["step","max_Omega_k_derivative_abs_error","max_q_derivative_abs_error",
           "max_fractional_E2_derivative_abs_error","N_acc_derivative_abs_error"],
          [[num(v) for v in row] for row in diffs])
    detail=[]; histories=[]; summary=[]; models=[]
    keys=["fraction_abs","constraint_abs","occupied_fraction_rel","normalised_H_rel","physical_H2_rel",
          "physical_Friedmann_rel","physical_fraction_abs","q_abs","acceleration_root_N_abs","curvature_peak_abs"]
    for delta in CONFIG["curvature_offsets"]:
        x,E2,q=exact_signed(times,delta)
        root=accel_N(delta);pk=exact_signed(root,delta)[0][2]
        Emin,Nmin=minimum_E2(delta)
        assert Emin>0 and abs(pk)>=np.max(abs(x[:,2]))-1e-13
        assert np.max(abs(x.sum(axis=1)-1))<1e-12
        # Unique curvature extremum follows q sign, not a nonnegative variance theorem.
        assert q[0]>0 and q[-1]<0
        models.append([delta,*initial(delta),Emin,Nmin,root,np.exp(-root)-1,pk,
                       float(q_plus_one(HI,delta)),np.max(abs(E2/Eflat-1)),
                       np.max(abs(q-qflat))])
    for setting in (s for s in P2["solvers"] if s["name"] in CONFIG["solvers"]):
        worst={k:0. for k in keys}
        for delta in CONFIG["curvature_offsets"]:
            selected=[]
            for end in (LO,HI):
                e,rows,nroot,peak,n1,n2=integrate(delta,end,setting)
                detail.append([setting["name"],delta,end,n1,n2,num(nroot),num(peak),*[num(e[k]) for k in keys]])
                for k in keys: worst[k]=max(worst[k],e[k])
                if setting["name"]==CONFIG["reference_solver"]:
                    selected.append(rows[::-1] if end<0 else rows[1:])
            if selected:
                histories.extend([[num(delta),*map(num,row)] for row in np.vstack(selected)])
        summary.append([setting["name"],*[num(worst[k]) for k in keys]])
        print(setting["name"], "density",worst["fraction_abs"],"H²",worst["physical_H2_rel"])
    write("diagnostics/near-flat-cases.csv",["solver","delta","end_N","nfev_raw","nfev_physical",
                                              "numerical_N_acc_if_bracketed","exact_signed_peak",*keys],detail)
    write("diagnostics/near-flat-summary.csv",["solver",*keys],summary)
    write("diagnostics/near-flat-models.csv",["delta","Omega_m0","Omega_r0","Omega_k0","Omega_Lambda0",
               "min_E2","N_min_E2","N_acc","z_acc","signed_Omega_k_peak","q_plus_one_at_Nmax",
               "max_abs_fractional_E2_change","max_abs_q_change"],[[num(v) for v in row] for row in models])
    labels=["m","r","k","Lambda"]
    write("outputs/near-flat-histories.csv",["delta","N",*[f"exact_{s}" for s in labels],
        *[f"raw_{s}" for s in labels],*[f"physical_{s}" for s in labels],
        "E2_exact","E2_physical","q_exact","q_raw","H_ratio_raw","raw_constraint","Friedmann_relative_signed"],histories)
    report="\n".join(["AlmostFLRW-DS — signed near-flatness verification",
        f"Python {platform.python_version()}; numpy {np.__version__}; scipy {scipy.__version__}",
        f"PASS: {len(detail)} directional cases; two independent integrations each",
        f"PASS: positive-denominator interval ({lower:.12g}, {upper:.12g}); boundary epochs N={nlow:.10g}, {nhigh:.10g}",
        "Separate Lambda>0 restriction truncates upper bound at Omega_Lambda(flat). Boundary cases rejected.",
        f"PASS: flat reference matches P1; maximum error {flat_err:.5g}",
        "PASS: signed support, physical Friedmann residual, curvature extremum at q=0, acceleration crossings",
        "PASS: second-order central sensitivity errors; E² exactly affine in delta",
        f"N_acc'(0)={nprime:.12g}; max curvature derivative={np.max(kprime):.12g}",
        "No monotonicity gate for q on the signed sector. No extrapolation through H=0.",
        "Model offsets are illustrative, not posterior samples or almost-EGS perturbations."])+"\n"
    (ROOT/"diagnostics/near-flat-checks.txt").write_text(report)
    print(report)
if __name__=="__main__": main()
