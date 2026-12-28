# Stage D4 audit — v0.9.0 accepted

21 December 2026 · Accepted baseline [v0.8.0](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/a2fd1c2f2ea024c9f07b63832ee82eb59002d1df).

[Equations](supplementary-materials/STAGE-D4-PLANE.md) · [Results](diagnostics/D4-checks.txt) · [Resolution](diagnostics/D4-resolution.csv) · [F6](figures/Plane-response-panel.png)

- Selected periodic plane symmetry, a spatial quadrupole, two independent epochs and finite proper time to isolate the pressure source. The initial FL constraints permit nonzero electric Weyl. Exact symmetry reduction and numerical collocation are distinct.
- All six earlier test scripts passed. D4 covers 18 resolution runs plus six controls. The exploratory 16-point early grid exceeds the working Hamiltonian limit. Retain this failure as resolution evidence. Base and reference grids pass. The maximum reference momentum residual is below 2.7e-12. Both projected photon balances are below 8e-15 and the scalar curvature identity below 4.5e-11 in the recorded units.
- FL, homogeneous D2 and signed spatial translation checks pass. D3 has a separate azimuthal dependence and is tested separately. Fig. 6 inspected. There is no second independent spatial solver or proof of uniform propagation. The analytic reduction requires independent scientific review.
- No new source papers, changes to the APS P1 preprint, release or tag. Next work concerns a family of wavelengths and regularity bounds. No effective acceleration source has been introduced.

---

# Stage D3 audit — v0.8.0 accepted

20 December 2026 · Accepted D2 commit 392f3ac61ef29924c88b559e4ee1bf73724a00df. Handoff corrected on main at c36233e6c44ccddd154edc8387a9162307a8a64c. D3 accepted on 20 December 2026. Scientific source commit 40df0fdeeb6395f7ba00cf92d5d1a77a3c66ec12.

- [D3](supplementary-materials/STAGE-D3-REGIONAL.md) uses the frozen Paper 5 derivative orders, irrotational dust and a fixed positive reference scale. The degree-seven construction is a new project calculation requiring scientific review. It addresses initial sufficiency. The regional theorem is unaffected.
- Exact polynomial moments and Taylor remainder give a strictly positive streaming coefficient. An independent associated Legendre quadrature gives the same value to within 1e-13. The maximum sampled stress perturbation residual is below 5e-18. [Report](diagnostics/D3-checks.txt) and [table](diagnostics/D3-streaming.csv).
- Symbolic checks cover the energy algebra and integrating factor. The covariant projections and ordered derivative argument are analytic, without formal certification. The ADM residual estimate assumes periodic slices, conserved matter and the spatial trace-reversed equations.
- All six test scripts pass. The D2 comparison covers 5,445 samples. Prior numerical evidence was preserved apart from the P1 version heading. F5 inspected with comoving derivatives explicitly labelled.
- No gravitational feedback from this mode. General inhomogeneous stability, rotating absorption, scale closure and a new late-time source remain open. Earlier APS preprint unchanged.

---

# Stage D2 audit — v0.7.0 accepted

**Date:** 20 December 2026. Accepted v0.6.0 D1 was integrated on private main at `a6bd91019637c30847404e73cd736426c4379a93` (tree `7dd9dc236183dd3e7fc282f22cc4ec72b1a67091`). The maintainer accepted D1 and authorised continuation. D2 accepted for integration.

| Area | Finding |
|---|---|
| Scope | Exact spatially flat axisymmetric Bianchi I Einstein–Liouville trajectories with geodesic dust, even collisionless photons and constant positive Lambda. Full angular characteristic, not a finite-rank truncation. Expanding branch and fixed physical reference densities; actual initial H follows the Hamiltonian. |
| Independent formulations | A evolves beta, log H and normalised shear using initial momentum angular coordinates. B evolves scaled physical H², shear, photon energy and electric Weyl independently using current angular directions. Neither uses a constraint reset or projection. B electric Gauss residual is measured, as are both raw Hamiltonian residuals. |
| Evidence | 15 signed initial pairs, three directional windows, four solver/quadrature settings; 180 paired directional cases, 360 ODE integrations, all gates pass. 256-node diagnostic; angular chart agreement 7.44e-15, kinetic derivative residual 4.45e-16. Independent D1 tensor margin/eigenvalue check on 15 grids, max residual 7.78e-15. |
| Constraint and flow errors | All settings: max relative H² difference 2.013e-8, radiation 2.782e-10, Hamiltonian relative residual 2.124e-8, signed shear absolute 2.883e-9, deceleration absolute 1.073e-8, normalised electric Weyl (including Gauss) 3.801e-9. Reference-setting Hamiltonian residual 6.815e-12, Weyl 8.027e-13. Flat-control errors 1.132e-8 and 3.631e-12 respectively. |
| Guards and angular inverse | Reference histories max abs(s/H)=0.351559, max abs(beta)=0.217056; min conservative margin=0.225875, min measured singular value=0.429112, min d/H=3.9999595, min comoving angular brightness lower bound=0.411302. These are finite-window sample extrema, not regional absorption or all-time certificates. |
| Transverse tangent | Independent FL tangent equation with radiation-limit damped complex pair. Centred shear sensitivity error declines by a factor 97.4–100 for tenfold step reduction; eta sensitivity at a single step. No inference of general transverse stability. |
| Physical interpretation | Present backward evolution can amplify shear despite exactly zero spatial curvature. Forward shear can decay while the photon quadrupole persists. An independently anchored early radiation-rich toy shows shear reversal from photon stress; the toy excludes collisions, baryon–photon physics and neutrinos. It is not an observational fit or physical pre-decoupling prediction. |
| Visual evidence | F4 inspected: three observables by two independent ensembles, explicit signed amplitudes and exact isotropic null, open independent-system markers, labelled different axis scalings and explicit toy warning. Existing F1–F3 remain unchanged. |
| Sources and configuration | No new source or input parameter fit. D1 contract and frozen fingerprints retained; explicit amplitudes, domains, solver gates and tangent test in config/d2.json. Early cohort is an illustrative modelling decision for testing stronger radiation backreaction. |
| Previous evidence | All accepted P1/P2/near-flat/D1 kernels, inputs, histories, prior figures and preprint source unchanged; P1 report differs only by version header. |
| Status | D2 accepted. D3 regional propagation/obstruction formulation next; Stage E scale flow and Stage F trace-free late-time branch remain future. Earlier APS P1 preprint retained; local REVTeX unavailable. No stable tag or release. |

[D2 derivation](supplementary-materials/STAGE-D2-BIANCHI-I.md) · [D2 checks](diagnostics/D2-checks.txt) · [Case evidence](diagnostics/D2-cases.csv) · [Solver summary](diagnostics/D2-summary.csv) · [Tangent checks](diagnostics/D2-tangent.csv) · [F4](figures/Bianchi-I-transverse-panel.png) · [NEXT](NEXT.md).

## Reproduction and packaging

From a fresh copy with caches removed, reran P1, P2, signed near-flatness, D1 and D2 checks and all five figure scripts with the pinned Python environment. All 18 diagnostics, four history CSVs, six PNGs and F2–F4 PDFs reproduced byte-for-byte. The three legacy P1 PDFs differ in timestamp metadata; their accepted bytes are retained. Relative Markdown file links checked; archives carry independently verified SHA-256 manifests. Frozen source PDFs are included only in the private project bundle and checked against the original SHA-256 records.

---

# Stage D1 audit — v0.6.0 accepted checkpoint

**Date:** 17 December 2026. Accepted baseline: private main v0.5.1, commit `ea0ef2d5752d23b9b964134c9d721835219b9024`. The maintainer accepted the late-time acceleration planning patch and requested continuation. The maintainer accepted v0.6.0 D1 and authorised main integration and D2 continuation.

| Area | Finding |
|---|---|
| Scope | Exact geodesic physical dust-frame Einstein–Liouville state/constraint contract; fixed constant Lambda (matched GR/conserved TFG). Distinguish geometrical and angular-distribution targets, local and fitted q. No general PDE solver. |
| Sources | All three frozen source fingerprints pass. MGE printed Eq. (89) quadrupole shear coefficient and Eq. (90) lower-rank sign inspected, compared with Paper 5 App. A; rotation/flux sign component of App. C checked. General Weyl terms transcribed from MGE in stated convention, not all independently rederived. |
| Regional geometry | Derived and symbolically checked exact sourced irrotational scalar-curvature law, reducing to previous signed FL control when sources vanish. Conditional order estimates require Paper 5 budgets; no proof those budgets propagate. |
| Angular consistency | 12 positive manufactured nonaxisymmetric jets; primitive brightness differentiation versus normalised moments and conservation. Maximum monopole 4.45e-16, dipole 2.16e-16, quadrupole 2.78e-16. Weak shear bilinear and matrix/Schur checks pass. Min m=0.329533, c0=0.329473, delta=0.329448, measured min singular M=0.530323. No spatial regional or time evolution inferred from constructed jets. |
| Coefficients | 21 exact rational zonal shear projections for output ranks 2–8 and three input ranks. Agreement with App. A, not a full independent proof at arbitrary tensor rank. |
| Restricted transverse sector | Axisymmetric Bianchi I with positive even photons and exact proposed angular closure from spatial Killing momenta. Hamiltonian derivative and electric-Weyl residual symbolically verified on the constraint; 15 initial states with max Hamiltonian residual 1.75e-16, trace-free Gauss residual 3.05e-19 and direct angular pressure error 3.41e-15. No time integration or kinetic closure convergence tested yet. |
| Previous baseline | All accepted P1/P2/signed code, configurations, histories, data, figures and preprint source unchanged. P1 check header updated; numerical values unchanged. |
| Reproduction | Independent fresh copy, pinned environment: reran P1, P2, near-flat, D1 and all figure scripts. All reports, CSVs, PNGs, F2/F3 PDFs reproduced byte-for-byte. Prior P1 PDFs preserved rather than regenerate timestamp metadata. Relative Markdown links checked and ZIP hashes independently verified. |
| Configuration | Deterministic seed, angular quadrature, amplitudes, rational rank range and absolute gate in config/d1.json; no tuning to observational data. Curated snapshot excludes frozen source PDFs; private bundle includes them. |
| Status | D1 accepted for main integration. D2 exact restricted transverse integration next; D3 regional derivative and constraint propagation; Stage E scale flow and Stage F late-time trace-free branch remain future. No tag or stable release. Earlier APS P1 preprint retained; REVTeX not locally available. |

[D1 contract](supplementary-materials/STAGE-D-CONTRACT.md) · [D1 report](diagnostics/D1-checks.txt) · [Angular cases](diagnostics/D1-angular.csv) · [Initial states](diagnostics/D1-initial-states.csv) · [NEXT](NEXT.md).

---

# Documentation amendment audit — v0.5.1

**Date:** 17 December 2026. Accepted v0.5.0 integrated on private main at `f5b55af11db3a227b2be776304c531902a86e010`. This patch implements the maintainer's explicit requests to define q under F2 and incorporate late-time acceleration via the trace-free research programme. It does not advance the numerical model.

- The FL deceleration formula follows from the exact Raychaudhuri equation and present inputs; q0 = -0.52923284. The local covariant q identity is stated in the supplement with the geodesic-congruence hypothesis.
- Paper 5 Sec. V, Eq. (25) provides the conserved TFG null, integrability, effective conservation and trace-reassignment degeneracy. The homogeneous exchange equation has the signs implied by that source. A varying Lambda is not assumed or implemented.
- Stage F is a planned non-null research question, informed by Stage E closure; Stage D is still the next scientific task. No inference of a new acceleration mechanism from the accepted curves.
- All simulation kernels, data, figures, input configurations and frozen sources are unchanged. P1 report version heading is refreshed; numerical evidence is unchanged. Relative Markdown links and manifest checked. No stable tag or release.

---

# Project audit — v0.5.0 signed near-flatness accepted checkpoint

**Date:** 17 December 2026. **Accepted basis:** v0.4.0, private repository main commit
`35c1ed2b28b91acf399896a6da3b9871b2d5a519`. The maintainer accepted v0.4.0 and authorised continuation. All 45 files in its integrated Git tree were checked against the local accepted snapshot. The maintainer accepted the numerical v0.5.0 checkpoint on 17 December 2026 and requested a late-time acceleration planning refinement; not a stable release.

| Area | Finding |
|---|---|
| Scope | Separate exact FL curvature sensitivity at fixed Planck-projected matter, photon and H0 values; Lambda compensates. Nine offsets, not posterior draws or almost-EGS deviations. |
| Domain | Analytical strict denominator-positive interval (-1.04888390606, 0.686177615726) for -12 ≤ N ≤ 6, using the past ratio's unique minimum and the monotone future ratio. Additional positive-Lambda restriction. Boundary cases rejected, sampled models have minimum E² ≥ 0.68417. No continuation through H=0. |
| Numerical checks | 72 directional cases, 144 ODE integrations; all configured gates pass. Maximum raw density error 9.3654e-11, raw constraint drift 1.7764e-15, occupied raw density relative error 6.7502e-10, physical H² relative error 1.2204e-10, physical Friedmann relative residual 2.6556e-15. |
| Acceleration and curvature | Exact numerator root and magnitude extremum agree with raw numerical counterparts; max epoch error 6.3516e-11, curvature extremum error 1.2998e-13. Present offsets ±0.002 attain |Omega_k| ≈0.0026 near z=0.635. |
| Sensitivity | Exact flat-reference first derivatives; maximum curvature derivative 1.29887002059, N_acc'(0)=0.485693951326. Centred errors decrease quadratically on successive halving. The maximum relative change in H² is 0.2915%; affine in offset. |
| Interpretation | Signed contributions invalidate the nonnegative variance argument for q monotonicity. The largest negative offset has q+1 slightly negative at the late endpoint; this is geometric, not phantom matter. Near-flatness does not imply almost-EGS smallness or the reverse. |
| Prior evidence | P1/P2 code, configurations, prior data and all earlier figures preserved. P1 report differs only in version header; no changes to prior reported errors. |
| Visual evidence | F3 inspected as a four-panel figure: signed histories, q and E² response and centred sensitivity. Explicit sign convention and illustrative offsets. |
| Current limitations | Finite expanding FL benchmark only. No general closed-sector portrait, regional nonlinear transverse stability or IR closure. APS P1 preprint retained, REVTeX unavailable. |

[Signed checks](diagnostics/near-flat-checks.txt) · [Model summary](diagnostics/near-flat-models.csv) · [Per-case evidence](diagnostics/near-flat-cases.csv) · [Sensitivity](diagnostics/near-flat-sensitivity.csv) · [F3](figures/FLRW-near-flat-panel.png) · [Derivation](supplementary-materials/README.md#65-signed-near-flatness-validation).

## Reproduction audit

In a fresh copy with caches removed, reran P1, P2, the signed checks, and all designated figure scripts with the pinned Python environment. All reports and CSVs, all five PNGs, F2 and F3 PDFs reproduce byte-for-byte. Regenerated P1 PDF timestamps change; the accepted P1 PDF bytes are preserved. Previously accepted P1 numeric report is identical after its version heading. All relative Markdown file links are checked and ZIP member hashes are independently validated. Frozen input PDFs are included only in the private project bundle and verified against their original SHA-256 records.

## Next gate

Integrate accepted v0.5.0 on main. The requested late-time acceleration planning amendment precedes Stage D. Stage D begins with the exact covariant state/constraint contract, sign/coefficients audit and hypothesis-propagation identities under a declared dust congruence. A minimal invariant transverse test is to be proposed only after establishing consistent equations, constraints and radiation closure conditions; the almost-EGS problem is not solved by a homogeneous test. Stage E retains the classical UV / intermediate / IR coarse-graining distinction. No tag or release authorised.

---

# Project audit — v0.4.0 P2 accepted development checkpoint

**Date:** 17 December 2026. **Accepted basis:** v0.3.3, repository main commit
`ffcddf583b693a101008f30d5e99bbd5b5a804d0`.
The maintainer accepted the preceding baseline and P2 evidence on 17 December 2026, authorising integration of v0.4.0; this is not a stable release.

## P2 findings

| Item | Result |
|---|---|
| P1 preservation | Exact kernel, inputs and F1 assets unchanged; P1 regression reproduces prior errors. |
| Long interval | 15 histories (5 examples, 4 vertices, 6 edge midpoints), two directions and 4 solver settings; all 120 pass. |
| Raw density constraint | Max density error 9.3794e-8; raw simplex drift 9.4026e-8 (both below 1e-7). |
| Small components | Max occupied raw density relative error 9.4034e-8, physical density relative error 8.1960e-8; exact zero support retained. |
| Independent physical reconstruction | Common direction-dependent scale; independently evolved five physical variables. Worst H² relative error 1.2204e-10, vs 3.9376e-4 in pilot; residual from independent SI quantities at most 3.0737e-13. |
| Solver sensitivity | Physical H² errors decrease with tighter absolute/relative settings; raw constraint error is nonmonotone under roundoff amplification, especially on matter/radiation edge in forward N. The standard setting is close to the 1e-7 gate. |
| Deceleration histories | F2 inspected; roots computed from bracketing on the exact and raw flows. All transition error gates pass. Flat Nacc=-0.4916809142 (zacc=0.6350623108 in the photon-only reference). |
| Reproduction | Configuration and gates explicit; output tables are computed from unprojected solver states. Fresh-copy reproduction is recorded below. |
| Scientific limits | Expanding flat/open FL sector only. Signed curvature control, closed-side domain and exact almost-FLRW transverse evolution remain future work. No inference of regional almost-EGS hypothesis propagation. |
| Repository | Maintainer approval obtained for v0.4.0 integration on main. No tag or release. |
| Preprint | Earlier P1 template retained; REVTeX still unavailable in the local environment. |

See [supplement Sec. 6](supplementary-materials/README.md#6-verification-results), [P2 checks](diagnostics/P2-checks.txt), [case table](diagnostics/P2-cases.csv), [summary](diagnostics/P2-summary.csv), [F2](figures/FLRW-history-panel.png) and [NEXT](NEXT.md).

## Fresh-copy reproduction

A separate clean working copy was created from the candidate, Python caches removed, and the prescribed P1, P2 and figure commands rerun with the pinned environment. The P1 and P2 reports, per-case and summary CSVs, P1 and P2 trajectory CSVs, all four PNG figures and the new F2 PDF reproduced byte-for-byte. The accepted P1 PDF bytes are retained; their regenerated creation metadata was not used as a byte-level gate. All relative Markdown file links resolved. The distribution ZIPs are checked independently against SHA-256 manifests.

## Closure decision

P2 is numerically complete for its declared nonnegative FLRW domain and error budgets, accepted by the maintainer. The next scientific experiment isolates signed near-flatness within FL before tackling Stage D; it is not an almost-EGS perturbation. The accepted v0.3.3 audit is retained below as historical evidence.

---

# Final project and development-path audit — v0.3.3

**Date:** 17 December 2026. **Decision:** ready to initialise the private repository as a P1-based **development checkpoint**. Not ready for a validated computational stable release or a claim of nonlinear almost-FLRW stability. The maintainer authorised initial repository population after this audit. This changes the migration timing only: P2 is now the first live repository experiment, not a waived scientific gate.

| Area | Audit assessment |
|---|---|
| Scientific narrative | RW is geometrical symmetry; FL imposes the field equations. The almost-EGS result controls regional transverse geometry conditionally; empirical near-flatness is an independent direction within FL. Exact classical UV, intermediate coarse-grained description and candidate FLRW IR are distinct scale descriptions. |
| Mathematical baseline | Correct constraint, curvature sign, exact analytic solution, all faces and edges, reduced tangent spectra, monotonic q. The 3D tetrahedron is only expanding flat/open FLRW. |
| Planck data | Same stamped photon-only PLANCK_MODEL as the related CMBR repository, not the full fit; inputs and photon-only equality verified. |
| Visual evidence | Inspected paired original F1 panel, with a shared camera and labelled Planck reference. Analytic trajectories support the visual claim. |
| P1 checks | Pass; density error 2.184e-11, constraint drift 8.882e-16, relative H/H0 error 1.739e-11 over N=0 to ±3. Clean extraction reproduced the check report and trajectory CSV exactly in the tested environment. |
| P2 pilot | New audit script tests 15 named histories (three main, two boundary, four vertices, six edges), two directions and three solver/tolerance settings over N=-12 to 6. Density error stays below 2.14e-8 (target 1e-7); raw constraint drift below 2.15e-8. Independent dimensional Raychaudhuri solve in H0-normalised units loses scale-relative accuracy for very small H². No clipping or projection. |
| Paper 5 | Source-specific signs and inverse/absorption margins retained; derivative-based scalar curvature gradient is a conditional extension in irrotational class, not a new certified theorem. No assumption of metric stability, full angular isotropy or flatness follows. |
| P2 closure | Outstanding: improve scale-aware H² reconstruction, report convergence rather than only worst-case metrics; add density/q time histories and signed near-flat sensitivity. |
| Preprint | Actual APS PRD two-column preamble adopted. Local TeX installation lacks REVTeX 4.2; compilation and arXiv packaging pending. No preprint submission or PDF asserted. |
| Configuration control | Standard VERSION_POLICY.md adapted from the maintainer's general template; one VERSION, one NEXT.md, explicit configuration, source fingerprints, manifests, code and data. Private working archive retains all three source PDFs; repository template omits their bytes. |
| Repository | Existing empty private placeholder verified; initialise main only. No tag, release, licence, public visibility change, or source redistribution. |

## Numerical pilot detail

Run `python tests/audit_long_interval.py`. It evolves raw four densities and H/H0, and separately evolves physical density contributions (in units of 3H0² with κ=1) and H²/H0² from Raychaudhuri, not from the algebraically reconstructed density sum. The dimensional Friedmann residual is measured against the separately evolved H² and density contributions with exact H² scaling. See `diagnostics/P2-pilot.csv` for actual aggregate results.

At the radiation vertex by N=6, H²/H0²=e^-24 is tiny. Absolute tolerance contaminates the relative H² test: worst error ≈3.94e-4 at the initial tolerance, ≈2.82e-5 under tighter DOP853, ≈7.37e-5 in RK45. The absolute-scaled constraint residual alone cannot establish relative H accuracy. Raw forward normalisation also amplifies small constraint defects; increased precision does not uniformly decrease the maxima. Both are scientifically useful failure diagnostics, not failures of the analytic solution. Implement scale-aware variables or integration strategy and compare against exact controls without hiding constraint drift.

## Development path

1. Open v0.3.3 as an untagged, recoverable development baseline on main, with the P1 figure and explicit scope.
2. Close P2: reliable dimensionless and dimensional tests over the agreed range; report per-case convergence, scale-aware norms and reference curves; add density and q histories. Then test signed near-flatness within a verified positive-Friedmann domain.
3. Agree on an accepted computational milestone and prepare a clean-clone reproduction with REVTeX installed. The preprint remains a distinct working document.
4. Formulate transverse dynamics in the exact theory: specify geometric state, target, norms, constraints, regional solution assumptions and propagation of Paper 5 margins. Begin with conserved GR/trace-free null branch; no arbitrary finite-dimensional truncation.
5. Develop a separately motivated covariant coarse-grained closure and investigate IR dynamics; no emergence theorem asserted.

The point of opening main now is to preserve a controlled scientific baseline and continue development there, not to promote a numerical pilot to an accepted release. No unrelated repository has been modified.
