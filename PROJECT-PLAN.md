# Project plan — Almost-FLRW dynamical systems

**Version:** v0.4.0 · 17 December 2026 · P2 accepted development checkpoint

## Scientific objective

Determine the dynamical status of observationally constrained almost-FLRW geometry in the exact 1+3 covariant Einstein–matter equations. Establish the exact FLRW invariant subset first, then distinguish evolution within the subset from nonlinear departures from it. Smallness is imposed as a condition on solutions, not as an instruction to discard exact nonlinear terms.

RW denotes geometrical symmetry; FL adds the field equations and dynamics. The almost-EGS result supplies conditional almost-RW controls in the Einstein–Liouville class. This programme asks whether the exact dynamics propagate those controls, with empirical near-flatness a separate condition. See the README and supplement for the accepted distinction.

## Current situation

P1 provides an analytic four-component density flow, its invariant geometry, six directed edges and reduced spectra. The two GE reference reductions, symbolic checks and short numerical comparisons pass. F1 consolidates the geometry and trajectories with a common camera and coordinate system. See the [supplement](supplementary-materials/README.md) for derivations, source conventions and actual evidence. The initial private repository is populated from this audited P1 checkpoint. The P2 pilot exposed a numerical accuracy issue. P2 now passes the declared finite-interval numerical gates using an independently integrated, rescaled physical system; see AUDIT.md and Sec. 6 of the supplement.

## Programme

| Stage | Scope | Evidence or next deliverable |
|---|---|---|
| A / P1 | Exact FLRW mathematics | Implemented, P1 evidence recorded; review the v0.3.3 consolidation |
| B / P3 | Visual grammar | F1 paired geometry and flow; F2 density/deceleration histories delivered; optional alternative projection deferred |
| C / P2 | Verified trajectories | Accepted in v0.4.0: full interval, solver sensitivity, independent dimensional reconstruction |
| P4 | Repository migration | v0.4.0 accepted for integration on main |
| D | Exact almost-FLRW transverse dynamics | Specify state space, physical congruence, target, constraints, diagnostic functionals and propagation of Paper 5 hypotheses |
| E | Covariant coarse-graining | Derive an intermediate scale-dependent model, effective constraints and closure residuals; investigate FLRW as an IR limit |

## P2 — numerical cross-check and diagnostic histories (accepted)

Integrate all four variables independently with SciPy; retain raw values so constraint drift cannot be hidden by deriving or projecting the fourth density. Compare with the analytic solution on a finite specified interval in $N$, including backward and forward integration where appropriate. Reconstruct $H(N)$ from the dilution laws and compare with $H'=-(1+q)H$.

Initial states at $N_0=0$: the Planck-normalised flat model matches the related CMBR repository; other histories are illustrative.

| History | $(\Omega_m,\Omega_r,\Omega_k,\Omega_\Lambda)$ |
|---|---|
| Planck 2018 flat dust–photon–Lambda | (0.31377210, 0.0000545024, 0, 0.68617339) |
| Open dust–radiation–curvature–Lambda | (0.20, 0.0001, 0.50, 0.2999) |
| Curvature-dominated reference epoch | (0.10, 0.0001, 0.80, 0.0999) |
| Dust/curvature/Lambda boundary | (0.30, 0, 0.20, 0.50) |
| Radiation/Lambda edge | (0, 0.5, 0, 0.5) |

These examples sample different trajectories and invariant subsets; they do not imply that every trajectory visits each intermediate saddle. Add all four exact equilibria and all six edges as verification cases independently of these examples.

Proposed starting interval $-12\le N-N_0\le 6$; adjust if the relevant transitions are not resolved. Start with DOP853 and tolerances $\mathrm{rtol}=10^{-10}$, $\mathrm{atol}=10^{-12}$; compare with a second solver or tighter tolerances. Initial checks on finite agreed intervals:

- constraint sum, positivity/invariance and finite values;
- maximum absolute density error against analytic reference (provisional target $10^{-7}$, reviewed alongside convergence and actual values);
- boundary preservation, fixed-point eigenvalues and agreement with the two single-fluid GE reductions;
- $q'=-\tfrac12\operatorname{Var}_x(n)\le0$ on the compact nonnegative sector; locate $q=0$ where a crossing occurs;
- dimensional Friedmann residual and Hubble reconstruction, with scale/units stated.

Use scale-aware errors where a component is tiny, and report numerical failures rather than clipping them or silently shortening intervals. Boundary points belonging to $\Lambda=0$ or other absent-species families require appropriate reconstruction; a fixed positive $\Lambda$ is not reconstructed on its zero-density face.

**Delivered:** [F2](figures/FLRW-history-panel.png), [configuration](config/p2.json), [per-case evidence](diagnostics/P2-cases.csv), [solver summary](diagnostics/P2-summary.csv) and raw numerical/physical [histories](outputs/P2-histories.csv). Four DOP853/RK45 settings, 15 histories, two integration directions; all 120 tests pass. The original pilot remains immutable evidence. Raw constraint drift is not monotone under tighter tolerances; no projection is used.


## Next experiment — signed near-flatness control

Separate near-flatness from almost-EGS proximity to FLRW. Use the exact curvature flow and the Planck-normalised flat reference to investigate a signed near-flat family, initially with illustrative offsets ±0.002 rather than posterior draws. Verify the positive-denominator domain for the closed side before extending the numerical kernel. Compare the curvature budget over epochs, not only at today; later use the scalar Gauss constraint in the irrotational dust frame to define an independent regional almost-flatness diagnostic. The present nonnegative simplex is unchanged. See Sec. 4.6 of the supplement.

## First repository checkpoint

Retain the tested scientific kernel, explicit model inputs, actual evidence, F1, the consolidated supplementary material, preprint template and standard configuration/version control. No production package, CI, release tag or publication is required. See [configuration policy](config/CONFIGURATION-POLICY.md) and [version policy](VERSION_POLICY.md). The proposed preprint is a working internal draft, not an accepted source or arXiv submission.

## Future situation

**Stage D.** Paper 5 supplies conditional regional almost-EGS geometric bounds, not a time-evolution theorem. Distinguish isotropic-distribution FLRW from geometrically FLRW states. Establish how redshift, derivatives, inverse and absorption margins propagate, or fail to propagate, under exact constraints and evolution. Tangential fixed-point spectra are not transverse spectra. Treat conserved trace-free gravity and GR as a matched null comparison; investigate a nonconserved effective branch only with integrable source dynamics and motivated closure.

**Stage E.** Interpret exact nonlinear 1+3 dynamics as the resolved classical UV description; almost-FLRW as a candidate intermediate coarse-grained description; FLRW as a candidate IR effective limit. Time evolution at fixed resolution and scale evolution are distinct. A covariant coarse-graining must address tensor transport, frame, domain, nonlinear residuals and constraint compatibility; no claim of emergent FLRW has yet been established. See the supplement for the mathematical formulation.

**Deferred:** general positive-curvature compactification, contracting or bouncing models, general spatially inhomogeneous closure, observational calibration and new trace-free source physics. The project is not an f(R) model, nor a claim to solve quantum gravity.

## Immediate decision

The maintainer accepted v0.4.0. Implement the signed near-flatness control before Stage D. The current simplex explicitly excludes the closed side; no new curvature or transverse dynamics are claimed. [NEXT.md](NEXT.md) is the sole live handoff.
