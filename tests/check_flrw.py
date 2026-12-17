"""P1 checks. Symbolic reference + analytic and short numerical checks."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "functions"))
import platform
import numpy as np
import scipy
import sympy as s
import matplotlib
from scipy.integrate import solve_ivp
from flrw import (CONFIG, N_EXP, LABELS, VERTICES, HISTORIES, rhs, exact,
                  deceleration, reduced_rhs, hubble_ratio, directed_edges)

ROOT = Path(__file__).resolve().parents[1]
lines = []
def report(message):
    lines.append(message)
    print(message)

def check(condition, message):
    if not condition:
        raise AssertionError(message)
    report("PASS  " + message)

def main():
    version="v"+(ROOT/"VERSION").read_text().strip()
    report(f"AlmostFLRW-DS {version} — P1 verification")
    report(f"Python {platform.python_version()}; NumPy {np.__version__}; "
           f"SciPy {scipy.__version__}; SymPy {s.__version__}; "
           f"Matplotlib {matplotlib.__version__}")
    # Cross-check the stamped, neutrino-free Planck CMBR background.
    stamp = CONFIG["Planck_2018_reference"]
    h = stamp["h"]
    m = (stamp["Omega_b_h2"] + stamp["Omega_c_h2"]) / h**2
    r = stamp["Omega_gamma_h2"] / h**2
    check(np.allclose(HISTORIES["flat"], [m,r,0,1-m-r], rtol=0, atol=1e-15)
          and abs(m/r-1-5756.032767434077)<1e-8,
          "Planck CMBR model: stamped density projection and photon-only equality z=5756.03.")
    # Work on the three free coordinates, not on the unconstrained 4D Jacobian.
    m,r,k,L = s.symbols("m r k L", real=True)
    q = m/2+r-L
    bar = 3*m+4*r+2*k
    F = s.Matrix([(bar-a)*b for a,b in zip((3,4,2,0),(m,r,k,L))])
    check(s.factor(sum(F)) == bar*(m+r+k+L-1), "Constraint propagation: sum F = bar_n (sum x-1).")
    G = s.Matrix([(2*q-1)*m,2*(q-1)*r,2*(1+q)*L])
    sub = {k:1-m-r-L}
    check(all(s.simplify(F[i].subs(sub)-z)==0 for i,z in zip((0,1,3),G)),
          "Reduced 3-coordinate ODE agrees with four-component ODE.")
    check(s.simplify(F[2].subs(sub)-2*q*(1-m-r-L))==0,
          "Curvature evolution Omega_k'=2q Omega_k.")
    for i,b in enumerate((m,r,k,L)):
        check(F[i].subs(b,0)==0, f"Face Omega_{LABELS[i]}=0 is invariant.")
    # GE Eq. (2.13): Omega' = [2q-(3 gamma-2)] Omega.
    # GE Eqs. (2.11)-(2.12): K'=2qK, Omega_Lambda'=2(1+q)Omega_Lambda.
    O,K,g = s.symbols("Omega K gamma", real=True)
    qge = (3*g-2)*O/2-L
    for absent, vals, present, gamma in [
        (r,{m:O,r:0,k:-K},0,1),
        (m,{m:0,r:O,k:-K},1,s.Rational(4,3))]:
        q1=q.subs(vals)
        check(s.simplify(q1-qge.subs(g,gamma))==0, f"GE deceleration, gamma={gamma}.")
        # Four-component equations coincide on its Friedmann constraint.
        geconstraint={K:O+L-1}
        expr=F[present].subs(vals).subs(geconstraint)
        target=((2*qge-(3*g-2))*O).subs(g,gamma)
        check(s.simplify(expr-target)==0, f"GE fluid equation, gamma={gamma}, Eq. (2.13).")
        check(s.simplify((-F[2].subs(vals)-2*q1*K).subs(geconstraint))==0,
              f"GE K' equation, gamma={gamma}, K_GE=-Omega_k.")
        check(s.simplify((F[3].subs(vals)-2*(1+q1)*L).subs(geconstraint))==0,
              f"GE Lambda equation, gamma={gamma}.")
    J=G.jacobian([m,r,L])
    spectra={"R":[1,2,4],"M":[-1,1,3],"K":[-2,-1,2],"D":[-4,-3,-2]}
    for i,V in enumerate(VERTICES):
        d=dict(zip((m,r,L),map(int,V[[0,1,3]])))
        E=J.subs(d).eigenvals()
        actual=sorted(int(e) for e,mult in E.items() for _ in range(mult))
        check(actual==spectra[LABELS[i]] and np.all(rhs(0,V)==0),
              f"{LABELS[i]} equilibrium: reduced Jacobian eigenvalues {actual}.")
    qdot=s.factor(sum(a*f for a,f in zip((3,4,2,0),F))/2)
    variance=sum(a*a*b for a,b in zip((3,4,2,0),(m,r,k,L)))-bar**2
    check(s.simplify(qdot+variance/2)==0,"q'=-Var_x(n)/2 on simplex.")
    for i,j in directed_edges():
        X=(VERTICES[i]+VERTICES[j])/2
        T=exact(np.array([-30.,0.,30.]),X)
        absent=[a for a in range(4) if a not in (i,j)]
        check(np.all(T[:,absent]==0) and np.max(abs(T[0]-VERTICES[i]))<1e-12
              and np.max(abs(T[-1]-VERTICES[j]))<1e-12,
              f"Directed edge {LABELS[i]} -> {LABELS[j]}: endpoints and support.")
    # Independent checks against the exact dilution solution.
    times=np.linspace(-12,6,721)
    rng=np.random.default_rng(31032)
    states=list(HISTORIES.values())+list(rng.dirichlet(np.ones(4),size=12))
    max_sum=max_rhs=max_deriv=0.
    for X in states:
        Y=exact(times,X)
        max_sum=max(max_sum,np.max(abs(Y.sum(axis=1)-1)))
        check(np.all(Y>=0) and np.all(np.isfinite(Y))
              and np.all(Y[:,X==0]==0)
              and np.all(np.diff(deceleration(Y))<=1e-13),
              "Exact solution: support, simplex nonnegativity and monotonic q.")
        calc=np.array([rhs(t,y)[[0,1,3]] for t,y in zip(times,Y)])
        ref=np.array([reduced_rhs(t,y[[0,1,3]]) for t,y in zip(times,Y)])
        max_rhs=max(max_rhs,np.max(abs(calc-ref)))
        # derivative measured using central differences, independent of formula in rhs.
        h=2e-5
        deriv=(exact(times+h,X)-exact(times-h,X))/(2*h)
        max_deriv=max(max_deriv,np.max(abs(deriv-np.array([rhs(t,y) for t,y in zip(times,Y)]))))
    check(max_sum<2e-13 and max_rhs<2e-13 and max_deriv<1e-8,
          f"Exact reference error: simplex {max_sum:.2e}, RHS cross-check {max_rhs:.2e}, FD derivative {max_deriv:.2e}.")
    check(np.all(np.isfinite(exact([-1000.,1000.],HISTORIES["flat"])))
          and np.all(exact([-1000.,1000.],HISTORIES["flat"])[:,2]==0),
          "Log-sum-exp remains finite and preserves zero curvature over extreme N.")
    for bad in [[.3,.2,.1,.3],[-.1,.4,.3,.4]]:
        try:
            exact(0,bad)
        except ValueError:
            continue
        raise AssertionError("Invalid state was accepted.")
    check(True, "Reject invalid initial states rather than silently renormalising.")
    check(deceleration(VERTICES[1])==1 and deceleration(VERTICES[0])==.5
          and deceleration(VERTICES[2])==0 and deceleration(VERTICES[3])==-1,
          "q at the four equilibria.")
    # Brief integration in both directions is a P1 smoke test, not full P2.
    max_num=max_drift=max_H=0.
    for name,X in HISTORIES.items():
        H0=1.
        def system(t,z):
            x=z[:4]
            return np.r_[rhs(t,x),- (N_EXP@x)*z[4]/2]
        for end in CONFIG["smoke_test"]["endpoints"]:
            ts=np.linspace(0,end,CONFIG["smoke_test"]["samples"])
            sol=solve_ivp(system,(0,end),np.r_[X,H0],method=CONFIG["smoke_test"]["method"],
                          t_eval=ts,rtol=CONFIG["smoke_test"]["rtol"],atol=CONFIG["smoke_test"]["atol"])
            if not sol.success:
                raise RuntimeError(sol.message)
            err=np.max(abs(sol.y[:4].T-exact(ts,X)))
            drift=np.max(abs(sol.y[:4].sum(axis=0)-1))
            herr=np.max(abs(sol.y[4]/hubble_ratio(ts,X)-1))
            max_num=max(max_num,err); max_drift=max(max_drift,drift); max_H=max(max_H,herr)
            check(err<1e-7 and drift<1e-8 and herr<1e-8 and np.min(sol.y[:4])>=-1e-12,
                  f"{name:9s} N=0->{end:+g}: raw solver max |dx|={err:.2e}, constraint={drift:.2e}, relative H={herr:.2e}.")
    report(f"SUMMARY: max density error {max_num:.3e}; max constraint drift {max_drift:.3e}; max relative H error {max_H:.3e}.")
    report("P1 checks passed. Full interval, solver/tolerance convergence and dimensional Friedmann reconstruction remain P2.")
    (ROOT/"diagnostics").mkdir(exist_ok=True)
    (ROOT/"diagnostics"/"P1-checks.txt").write_text("\n".join(lines)+"\n",encoding="utf-8")
if __name__=="__main__":
    main()
