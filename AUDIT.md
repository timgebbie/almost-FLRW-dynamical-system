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
