"""P2: two unreprojected numerical evolutions and analytic dilution oracle.

The physical evolution is in a direction-dependent common exponential scale.
The scale is selected from initial support alone, not from the exact orbit.
It prevents a tiny dimensional H² from being lost to absolute tolerance.
"""
from pathlib import Path
import json
from itertools import combinations
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from flrw import HISTORIES, VERTICES, LABELS, initial_state, rhs, exact, deceleration, hubble_ratio

ROOT = Path(__file__).resolve().parents[1]
CONFIG = json.loads((ROOT / "config/p2.json").read_text())
# Independent physical balance from conservation/Raychaudhuri, not from rhs().
DILUTION = np.array([3., 4., 2., 0.])

def cases():
    """Five illustrative histories, four vertices, six edges."""
    result = dict(HISTORIES)
    result.update({k: initial_state(v) for k, v in CONFIG["additional_histories"].items()})
    result.update({name: v.copy() for name, v in zip(LABELS, VERTICES)})
    for i, j in combinations(range(4), 2):
        result[f"edge_{LABELS[i]}{LABELS[j]}"] = (VERTICES[i] + VERTICES[j]) / 2
    return result

def physical_scale(x, end):
    active = DILUTION[np.asarray(x) > 0]
    return float(active.max() if end < 0 else active.min())

def physical_rhs(N, z, b):
    """Scaled effective mass-density contributions w_i and scaled H² Y.

    z = exp(bN) * (rho_i^eff/rho_crit0, H²/H0²).
    Raychaudhuri: Y' = (b-2)Y - w_m - 2w_r + 2w_L.
    Curvature enters the independent Friedmann constraint, not acceleration.
    """
    m, r, k, L, h2 = z
    return np.array([(b-3)*m, (b-4)*r, (b-2)*k, b*L,
                     (b-2)*h2 - m - 2*r + 2*L])

def normal_rhs(N, z):
    # All four raw densities; no projection, clipping or derived fourth fraction.
    x = z[:4]
    return np.r_[rhs(N, x), -(1 + deceleration(x))]

def integrate(x, end, setting):
    x = initial_state(x)
    n = int(abs(end)*CONFIG["samples_per_e_fold"]) + 1
    t = np.linspace(0, end, n)
    b = physical_scale(x, end)
    atol, rtol = setting["density_atol"], setting["rtol"]
    common = dict(method=setting["method"], rtol=rtol, t_eval=t,
                  dense_output=True)
    raw = solve_ivp(normal_rhs, (0, end), np.r_[x, 0.],
                    atol=[atol]*4 + [rtol*CONFIG["log_hubble_atol_fraction"]],
                    **common)
    physical = solve_ivp(physical_rhs, (0, end), np.r_[x, 1.],
                         args=(b,), atol=[atol]*4 + [
                             rtol*CONFIG["scaled_hubble2_atol_fraction"]], **common)
    if not raw.success or not physical.success:
        raise RuntimeError(f"{setting['name']} N={end}: {raw.message}; {physical.message}")
    return t, b, raw, physical

def units():
    u = CONFIG["physical_units"]
    H0 = u["H0_km_s_Mpc"] * 1000/u["Mpc_m"]
    rho0 = 3*H0**2/(8*np.pi*u["G_m3_kg_s2"])
    return H0, rho0

def metrics(x, end, setting):
    """Calculate errors without normalising solvers onto the constraint."""
    t, b, raw, physical = integrate(x, end, setting)
    y = raw.y[:4].T
    h = np.exp(raw.y[4])
    w, Y = physical.y[:4].T, physical.y[4]
    ex = exact(t, x)
    href = hubble_ratio(t, x)
    # Alternative direct dilute-sum reference; safe over configured finite range.
    dilution = x[None,:]*np.exp(-t[:,None]*DILUTION[None,:])
    E2 = dilution.sum(axis=1)
    S = np.exp(-b*t)
    H0, rho0 = units()
    rho_si = w*S[:,None]*rho0
    rho_ref_si = dilution*rho0
    h2_si = Y*S*H0**2
    h2_ref_si = E2*H0**2
    friedmann_si = 8*np.pi*CONFIG["physical_units"]["G_m3_kg_s2"]*rho_si.sum(axis=1)/3
    if (not np.isfinite(raw.y).all() or not np.isfinite(physical.y).all()
            or np.any(Y <= 0) or np.any(y < 0) or np.any(w < 0)):
        raise AssertionError(f"Nonfinite or nonpositive-domain output: {setting['name']} {end}")
    support = x > 0
    if not (np.all(y[:,~support] == 0) and np.all(w[:,~support] == 0)):
        raise AssertionError("An absent component was generated")
    # Physical fractions use independently evolved H² in denominator.
    xp = w/Y[:,None]
    if np.any(y[:,support] <= 0) or np.any(w[:,support] <= 0):
        raise AssertionError("Occupied component lost positivity")
    qref = deceleration(ex)
    q = deceleration(y)
    order = np.argsort(t)
    q_increases = np.diff(q[order])
    errors = {
        "density_abs": np.max(np.abs(y-ex)),
        "constraint_abs": np.max(np.abs(y.sum(axis=1)-1)),
        "active_density_rel": np.max(np.abs(y[:,support]/ex[:,support]-1)),
        "normalised_H_rel": np.max(np.abs(h/href-1)),
        "physical_density_rel": np.max(np.abs(rho_si[:,support]/rho_ref_si[:,support]-1)),
        "physical_H2_rel": np.max(np.abs(h2_si/h2_ref_si-1)),
        "physical_Friedmann_rel": np.max(np.abs(h2_si-friedmann_si)/h2_ref_si),
        "physical_vs_normalised_density_abs": np.max(np.abs(xp-y)),
        "q_abs": np.max(np.abs(q-qref)),
        "q_positive_increment": max(0.,np.max(q_increases)),
    }
    # Locate a genuine acceleration transition, including at N=0.
    lo, hi = min(0,end), max(0,end)
    f = lambda n: float(deceleration(exact(n,x)))
    g = lambda n: float(deceleration(raw.sol(n)[:4]))
    if np.all(qref == 0):
        kind, root_ref, root_num = "identically_zero", None, None
    elif f(lo) == 0:
        kind, root_ref, root_num = "endpoint_zero", lo, lo if g(lo) == 0 else None
    elif f(hi) == 0:
        kind, root_ref, root_num = "endpoint_zero", hi, hi if g(hi) == 0 else None
    elif f(lo) > 0 and f(hi) < 0:
        kind, root_ref = "crossing", brentq(f,lo,hi)
        if not (g(lo) >= 0 and g(hi) <= 0):
            raise AssertionError("Numerical acceleration transition not bracketed")
        root_num = brentq(g,lo,hi)
    else:
        kind, root_ref, root_num = "none", None, None
    if root_ref is not None and root_num is None:
        raise AssertionError("Exact endpoint transition absent from numerical orbit")
    errors["q_zero_N_abs"] = abs(root_ref-root_num) if root_ref is not None else 0.
    for key, value in errors.items():
        if not np.isfinite(value) or value > CONFIG["acceptance"][key]:
            raise AssertionError(f"{setting['name']} N={end} {key}: {value:.5g} exceeds "
                                 f"{CONFIG['acceptance'][key]:.5g}")
    rows = np.column_stack([t, ex, y, xp, qref, q, href, h,
                            h2_si, friedmann_si, h2_ref_si, rho_si,
                            y.sum(axis=1)-1, (h2_si-friedmann_si)/h2_ref_si])
    return errors, kind, root_ref, root_num, rows, raw.nfev, physical.nfev, b
