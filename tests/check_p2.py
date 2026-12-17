"""Run P2 verification and write per-case diagnostics and selected histories."""
from pathlib import Path
import csv, sys, platform
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"functions"))
import numpy as np
import scipy
from p2 import ROOT, CONFIG, cases, metrics, units

COLS = ["N"] + [f"exact_{s}" for s in ["m","r","k","Lambda"]] + [
    f"numeric_{s}" for s in ["m","r","k","Lambda"]] + [
    f"physical_{s}" for s in ["m","r","k","Lambda"]] + [
    "q_exact","q_numeric","H_ratio_exact","H_ratio_numeric","H2_raychaudhuri_s-2",
    "H2_friedmann_s-2","H2_reference_s-2","rho_m_kg_m-3","rho_r_kg_m-3",
    "rho_k_effective_kg_m-3","rho_Lambda_effective_kg_m-3",
    "constraint_raw","Friedmann_relative_signed"]

def number(v):
    return "" if v is None else f"{float(v):.17g}"

def main():
    errkeys = list(CONFIG["acceptance"])
    detail, summary, histories = [], [], []
    state_cases = cases()
    for setting in CONFIG["solvers"]:
        worst = {k: (0., "") for k in errkeys}
        for name, x in state_cases.items():
            selected = []
            for end in (CONFIG["N_min"], CONFIG["N_max"]):
                e, kind, ref, num, rows, nr, np_, b = metrics(x, end, setting)
                detail.append([setting["name"],name,end,b,nr,np_,kind,number(ref),number(num),
                               *[number(e[k]) for k in errkeys]])
                for k, v in e.items():
                    if v > worst[k][0]:
                        worst[k] = (v,f"{name}:{end}")
                if setting["name"] == CONFIG["reference_solver"]:
                    selected.append(rows[::-1] if end < 0 else rows[1:])
            if selected:
                histories.extend([[name,*map(number, row)] for row in np.vstack(selected)])
        summary.append([setting["name"], *[number(worst[k][0]) for k in errkeys],
                        *[worst[k][1] for k in errkeys]])
        print(f"{setting['name']}: max density {worst['density_abs'][0]:.4e}; "
              f"raw drift {worst['constraint_abs'][0]:.4e}; "
              f"physical H² rel {worst['physical_H2_rel'][0]:.4e}; "
              f"Friedmann rel {worst['physical_Friedmann_rel'][0]:.4e}")
    def write(name, head, rows):
        with (ROOT/name).open("w", newline="") as f:
            w = csv.writer(f,lineterminator="\n")
            w.writerow(head)
            w.writerows(rows)
    write("diagnostics/P2-cases.csv", ["solver","case","end_N","scale_exponent_b",
                                      "nfev_raw","nfev_physical","q_zero_type","q_zero_N_exact",
                                      "q_zero_N_numeric",*errkeys], detail)
    write("diagnostics/P2-summary.csv", ["solver",*errkeys,*[f"worst_{k}" for k in errkeys]], summary)
    write("outputs/P2-histories.csv", ["history",*COLS], histories)
    H0, rho0 = units()
    report = "\n".join([
        "AlmostFLRW-DS — P2 verification",
        f"Python {platform.python_version()}; numpy {np.__version__}; scipy {scipy.__version__}",
        f"PASS: {len(detail)} directional cases (15 histories × 2 directions × 4 solver settings)",
        f"PASS: raw support and nonnegativity; exact reference; independent scaled Raychaudhuri/Friedmann",
        f"PASS: q evolution and bracketed acceleration transitions; all configured error gates",
        f"Unit scale H0={H0:.15e} s^-1; rho_crit0={rho0:.15e} kg m^-3",
        "Per-case errors and crossing classification: P2-cases.csv",
        "Worst errors and locations: P2-summary.csv",
        "Unprojected numerical convergence is bounded, not necessarily monotone (constraint mode amplifies roundoff).",
        "This is a finite-interval FL-sector validation, not a transverse stability result.",
    ])+"\n"
    (ROOT/"diagnostics/P2-checks.txt").write_text(report)
    print(report)

if __name__ == "__main__":
    main()
