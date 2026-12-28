# Project plan — Almost-FLRW dynamical systems

**Version:** v1.0.0-rc.1 · 28 December 2026 · first release candidate

## Scientific objective

Determine the dynamical status of observationally constrained almost-FLRW geometry in the exact 1+3 covariant Einstein–matter equations. Establish the exact FLRW invariant subset first, then distinguish evolution within the subset from nonlinear departures from it. Smallness is imposed as a condition on solutions, not as an instruction to discard exact nonlinear terms.

RW denotes geometrical symmetry; FL adds the field equations and dynamics. The almost-EGS result supplies conditional almost-RW controls in the Einstein–Liouville class. This programme asks whether the exact dynamics propagate those controls, with empirical near-flatness a separate condition. See the README and supplement for the accepted distinction.

## Current situation

The [first candidate](RELEASE-NOTES.md) consolidates P1 through D8. It includes 65 reproducible reference files and a separate historical preprint template. The next scientific extension concerns ordered radiation derivatives along the flow.

P1 provides an analytic four-component density flow, its invariant geometry, six directed edges and reduced spectra. The two GE reference reductions, symbolic checks and short numerical comparisons pass. F1 consolidates the geometry and trajectories with a common camera and coordinate system. See the [supplement](supplementary-materials/README.md) for derivations, source conventions and actual evidence. The initial private repository is populated from this audited P1 checkpoint. The P2 pilot exposed a numerical accuracy issue. P2 now passes the declared finite-interval numerical gates using an independently integrated, rescaled physical system; see AUDIT.md and Sec. 6 of the supplement. P2 is integrated at commit 35c1ed2b28b91acf399896a6da3b9871b2d5a519. The signed near-flatness control is now an accepted verified milestone; F3 completes the FL curvature sensitivity benchmark. Accepted v0.5.0 is integrated at commit f5b55af11db3a227b2be776304c531902a86e010. F2 establishes the null late-time acceleration history; v0.5.1 makes the prospective TFG investigation explicit and is accepted on main at ea0ef2d5752d23b9b964134c9d721835219b9024. D1 now sets out the exact transverse state, constraints, source crosswalk, sourced irrotational curvature evolution and initial consistency tests.

## Programme

| Stage | Scope | Evidence or next deliverable |
|---|---|---|
| A / P1 | Exact FLRW mathematics | Accepted with the v0.3.3 consolidation |
| B / P3 | Visual grammar | F1 paired geometry and flow; F2 density/deceleration histories; F3 signed curvature response; F4 signed Bianchi trajectories, F5 free streaming and F6 spatial response; optional alternative projection deferred |
| C / P2 | Verified trajectories | Accepted in v0.4.0: full interval, solver sensitivity, independent dimensional reconstruction |
| C / signed control | Near-flatness within FL | Accepted v0.5.0: signed domain, two-system sweep, analytic sensitivity and F3 |
| P4 | Repository migration | Accepted v0.5.0 integrated on main |
| D1 | Exact almost-FLRW transverse contract | Accepted v0.6.0: state, constraints, Paper 5 crosswalk, local projection/curvature and homogeneous initial-data checks |
| D2 | First exact transverse trajectories | v0.7.0 accepted: axisymmetric Bianchi I, exact brightness characteristics, independent energy/Weyl integration, tangent sensitivities and F4 |
| D3 | Regional dynamics | v0.8.0 accepted with conditional estimates and exact streaming obstruction. Rotating case open |
| D4 | Plane-symmetric photon stress | v0.9.0 accepted, 18 resolution runs and six controls |
| D5 | Regional regularity | v0.10.0 accepted. Longitudinal components, inversion margins, passive rotation, F7 |
| D6 | Tilted dust and vector dynamics | v0.11.0 accepted with exact initial constraints, first variation and F8 |
| D7 | Dust-frame stretching | v0.12.0 accepted, F9 |
| D8 | Rotation constraints and regional comparison | v0.13.0 accepted, F10 |
| RC1 | Software release review | v1.0.0-rc.1, reproducible baseline through D8 |
| E | Covariant coarse-graining | Derive an intermediate scale-dependent model, effective constraints and closure residuals; investigate FLRW as an IR limit |
| F | Late-time acceleration / trace-free gravity | Compare any independently motivated effective trace-free source or exchange closure with conserved GR/TFG; verify identifiability, consistency and observable differences |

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


## Signed near-flatness control — accepted

Separate near-flatness from almost-EGS proximity to FLRW. Use the exact curvature flow and the Planck-normalised flat reference to investigate a signed near-flat family, initially with illustrative offsets ±0.002 rather than posterior draws. The positive-denominator domain on the finite interval has been established analytically, and independent integrations verify the signed family for nine offsets. Compare the curvature budget over epochs, not only today. The present nonnegative simplex is unchanged. See [F3](figures/FLRW-near-flat-panel.png), [checks](diagnostics/near-flat-checks.txt) and Secs. 4.6 and 6.5 of the supplement. Later use the scalar Gauss constraint in the irrotational dust frame for an independent regional almost-flatness diagnostic.

## D1 — exact transverse contract

The [D1 contract](supplementary-materials/STAGE-D-CONTRACT.md) is accepted. Direct angular differentiation, 21 exact rational zonal shear coefficients, symbolic sourced curvature evolution and restricted Hamiltonian/electric-Weyl identities pass. Fifteen Bianchi I initial states are constraint-compatible in the homogeneous reflection-symmetric class; no evolution of them is implied. The scalar spatial curvature away from FL is sourced by shear contracted with trace-free spatial Ricci curvature and radiation-flux divergence. This establishes a precise link to the independent near-flatness budget but is conditional on the irrotational class.

## D2 — exact transverse trajectories

The [D2 contract and evidence](supplementary-materials/STAGE-D2-BIANCHI-I.md) execute the accepted D1 homogeneous invariant sector. Two independent angular-coordinate charts and independently evolved physical energy and electric Weyl variables reduce the risk of a common constraint reconstruction. The 15 signed initial pairs are tested in both present-anchor directions and a separately anchored early collisionless toy forward window. The latter tests radiation–shear coupling, not actual pre-decoupling physics. All 180 paired cases pass; [F4](figures/Bianchi-I-transverse-panel.png) displays the coupled shear, quadrupole and deceleration histories. Centred sensitivities agree with the independent FL homogeneous tangent system, without substituting that tangent system for the nonlinear equations. The result does not imply regional almost-EGS stability.

## D3 — regional propagation

The [regional analysis](supplementary-materials/STAGE-D3-REGIONAL.md) distinguishes constraint preservation from uniform low-moment derivative control. F5 gives a spatially varying exact radiation solution on FL geometry. D4 adds stress feedback. The D3 order-three solution remains a separate control. See Sec. 5 of the analysis for the initial data and convergence requirements.

## D4 and D5 — stress feedback and regularity

The [D4 study](supplementary-materials/STAGE-D4-PLANE.md) evolves a spatially varying axisymmetric quadrupole using the D3 trace-reversed evolution. The initial data satisfy the Einstein constraints. The comparison across two anchors measures local shear, curvature and deceleration. [D5](supplementary-materials/STAGE-D5-REGULARITY.md) tests wavelength and amplitude families on a common slab per anchor. [F1b](figures/FL-invariant-faces.png) adds the four invariant faces to F1. F7 projects the transverse trajectories and displays the conditional diagnostics.

## Physical frame and almost-EGS smallness

Start with the exact projected equations and constraints in the specified physical congruence. Carry the local rest spaces and projected derivatives along the flow. An event on each worldline can set its proper-time origin. Equal readings need not define a global simultaneity surface. Vorticity obstructs hypersurfaces orthogonal to the flow. A frame specifies how to resolve fields at events. A well-posed spacetime evolution also needs compatible data, including spatial information and constraints.

Use the almost-EGS hypotheses of Paper 5 when an estimate requires smallness. Bound the normalised photon dipole, quadrupole and octopole and their ordered derivatives through degree three uniformly over a region. Bound the rank-four moment and its derivatives through degree two separately. Keep redshift, rotation regularity, inversion and absorption margins explicit. Geometrical bounds must be derived. Neither near-flatness nor a small input tilt supplies these hypotheses.

A metric may represent a solution or check an embedding. Avoid assuming a metric solution, a global time foliation or a gauge-invariant perturbation scheme as the starting point. Declare every restricted model and the terms it omits.

## D6 — constrained vector dynamics

[D6](supplementary-materials/STAGE-D6-VECTOR.md) constructs exact tilted data. The first variation retains the photon vector stress and magnetic Weyl constraints. The inventory covers 52 derivative orderings for selected coefficients. Fig. 8 distinguishes passive D5 gains from the constrained linear solution.

## Next mathematical stage

[D7](supplementary-materials/STAGE-D7-STRETCH.md) isolates the quadratic vorticity response. [D8](supplementary-materials/STAGE-D8-ABSORPTION.md) propagates the radiation-gradient curl and rotation divergence and separates absorption from regularity. Next derive a transport estimate for the angular and spatial derivatives entering the octopole equation. Check its scaling against D3. Keep the remaining Ricci and Bianchi constraints open until their coupled propagation is shown. Include scalar and tensor harmonics generated by vector products, check constraints at each order and separate the change in rotation direction from the change in magnitude. Compare against the D6 tangent and test the full regional hypothesis list. Track the Paper 5 Eq. (14) spectral radius only with all required envelopes. Retain separate tests for an exactly isotropic sky and an axisymmetric sky with an invisible axial rotation. Report the unknown inputs explicitly. A global extension of F1b needs additional charts for the closed sector and the turning points at H=0.

## First release candidate

See the [v1.0.0 review](RELEASE-READINESS.md). Scope the reproducible computational study through D8 separately from ongoing nonlinear stability research. Retain a distinct manuscript version.

## Historical first repository checkpoint

Retain the tested scientific kernel, explicit model inputs, actual evidence, F1, the consolidated supplementary material, preprint template and standard configuration/version control. No production package, CI, release tag or publication is required. See [configuration policy](config/CONFIGURATION-POLICY.md) and [version policy](VERSION_POLICY.md). The proposed preprint is a working internal draft, not an accepted source or arXiv submission.

## Future situation

**Stage D.** D1 specifies the constraint-compatible axisymmetric Bianchi I sector with even collisionless photons. D2 integrates it and checks raw Hamiltonian, independently evolved radiation and electric Weyl variables, two angular coordinate charts and FL tangent sensitivity. D3 frames a regional derivative and constraint propagation problem outside the homogeneous model, with precise regularity, domains and ordered derivative budgets. Start with the irrotational class and the D1 scalar-curvature source identity, derive differential inequalities or identify unclosed terms, and separately test whether adding rotating-region absorption conditions is mathematically justified. It would not establish inhomogeneous propagation to pass D2 alone. Paper 5 supplies conditional regional almost-EGS geometric bounds, not a time-evolution theorem. Distinguish isotropic-distribution FLRW from geometrically FLRW states. Establish how redshift, derivatives, inverse and absorption margins propagate, or fail to propagate, under exact constraints and evolution. Tangential fixed-point spectra are not transverse spectra. Treat conserved trace-free gravity and GR as a matched null comparison. Derive the local expansion deceleration from exact Raychaudhuri and track how shear, vorticity and total active gravitational mass enter it; distinguish it from a fitted observational deceleration. Establish the conserved null before investigating an effective branch.

**Stage E.** Interpret exact nonlinear 1+3 dynamics as the resolved classical UV description; almost-FLRW as a candidate intermediate coarse-grained description; FLRW as a candidate IR effective limit. Time evolution at fixed resolution and scale evolution are distinct. A covariant coarse-graining must address tensor transport, frame, domain, nonlinear residuals and constraint compatibility; no claim of emergent FLRW has yet been established. See the supplement for the mathematical formulation.

**Stage F — late-time reacceleration in the trace-free formulation.** The constant-$\Lambda$ FLRW model already passes from deceleration ($q>0$) to acceleration ($q<0$); this is the null result, not a prediction unique to TFG. The project will investigate a physically distinct mechanism for the late-time acceleration, not introduce an ad hoc time dependence in $\Lambda$. Use the preferred trace-free formulation of Paper 5, Sec. V, and retain the following order:

1. Fix the physical source split, congruence and observational reference, preserving the dust/photon assumptions wherever claimed. The conserved TFG branch with the same integration constant is GR; test exact agreement first.
2. Determine whether a Stage E effective stress or exchange current follows from a stated physical hypothesis and covariant coarse-graining. A varying $\Lambda_{\rm eff}$ needs $\nabla_b\Lambda_{\rm eff}=\kappa J_b$ with integrable $J_b$, and total effective stress conservation. A conserved additional stress is another candidate. A pure trace reshuffle is physically degenerate.
3. Require a closed, constraint-compatible FL and transverse system, with the Stage D geometric, radiation and derivative controls. Recover the accepted reference in the null limit before investigating deviations. Do not weaken the almost-EGS hypotheses silently when effective flux or anisotropic stress is present.
4. Compare the onset redshift, $q_0$, $q\to-1$ versus other admissible asymptotics, $H(z)$ and distances; later test growth, shear/Weyl and radiation effects against independent observations. A change in $q$ alone is not enough to identify gravity, source physics or coarse-graining; a small $q<-1$ excursion in a curved constant-$\Lambda$ control is not evidence of phantom matter. The Planck-projected background is a comparison reference, not a refit of the new model.

Stages E and F may inform one another, but the closure and physical source identification are separate gates. The first deliverable for F will be a mathematical consistency and identifiability proposal, not a fitted model.

**Deferred:** general positive-curvature compactification, contracting or bouncing models, general spatially inhomogeneous closure, observational calibration and implementation of new trace-free source physics (Stage F). The project is not an f(R) model, nor a claim to solve quantum gravity.

## Immediate decision

v0.6.0 D1 is accepted on main at a6bd91019637c30847404e73cd736426c4379a93. v0.7.0 D2 accepted. v0.8.0 D3 accepted. D4 accepted on 28 December 2026. D5 and the visual audit accepted. D6 accepted. D7 accepted. D8 accepted. The [first candidate](RELEASE-READINESS.md) is under review on main. The nonnegative simplex remains unchanged, the signed control is finite-interval and no general closed-sector or transverse dynamics are claimed. [NEXT.md](NEXT.md) is the sole live handoff.
