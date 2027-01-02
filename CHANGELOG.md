# Change log

## v1.11.0 — 2 January 2027 · E7 under review

- [Figure and equation guide](AUDIT.md#figure-and-equation-guide). Align the two reading guides around Fig. 19 and separate the proposed coordinates from existing evidence. Documentation only.
- [Classical curvature and matter growth](AUDIT.md#classical-curvature-and-matter-growth). Link signed curvature and contrast in the proposed history. Separate evolution, sensitivity to the incoming wavelength and a change of proper length. Planning amendment under Sec. 2.5.
- [History comparison](AUDIT.md#history-comparison). Reorder the plan around growing fine matter contrast and the persistence of resolved geometry at fixed length. Separate the physical epochs, the change of band and the FL source test. Planning amendment under Sec. 2.5.

- Derive the conditional [two-length estimate](supplementary-materials/STAGE-E7-PROJECTION.md) for the ordered radiation tensors in the physical central frame.
- Distinguish the E2 flux rate, the local quadrupole rate from E4 and the resolved shear rate from E6. Keep the original Fig. 19 and photon-only reference.
- Add an [algebraic check](scripts/verify_projection.py) to the reference build. Only the P1 report version changes among the 156 generated files.

## v1.10.1 — 31 December 2026 · E6 under review

- 2 January 2027 · [Planning amendment](AUDIT.md#planning-review). Put the independent review of T-B#2 first, retain the detailed stage record in the supplement and distinguish the two CMBR background versions.
- Reject non-finite inputs and results in the [proper-window calculation](functions/proper_window.py). Check invalid data and undefined normalisation alongside the FL control. The valid numerical results are unchanged.
- Prevent earlier audit entries from supplying missing current fields in the [control check](scripts/check_control.py). Exercise each field independently.
- Correct the scope and reproduction instructions in the [supplement](supplementary-materials/README.md) and connect the physical inferences in the [README](README.md#current-situation).
- Document the [audit procedure](AUDIT-PLAN.md) and the [findings](AUDIT.md#maintenance-review). Define the [three correspondence channels](stream/README.md). The scientific pause remains in place.

## v1.10.0 — 31 December 2026 · E6 under review

- Record acceptance of the finite-time estimate in v1.9.0, including the caption, equation display and version summary amendments.
- Derive the two longitudinal mixed derivatives in the central dust frame. Compare differentiation of a resolved dipole with resolution of a differentiated dipole.
- Add Fig. 24 and supplementary edition v0.30.0. Test both proper lengths with opposite phases, a fixed initial longitudinal expansion, half amplitude, the FL limit and spatial, angular, quadrature and time refinement.
- Record the project audit and scientific pause. Add [CUSTODY](CUSTODY.md) and update the [existing handoff](NEXT.md) with the test for resuming the phase-space work.

## v1.9.0 — 30 December 2026 · E5 accepted

- 31 December 2026. Restore the vertical version summary from the README template. Keep proposed work in Future situation.
- 31 December 2026. Repair equation display in nine supplementary documents linked from the captions. Scientific version unchanged.
- Record E4 acceptance. Present results in reverse order in the README, retaining the original figure identifiers. Complete the source citation in the D1 report and its generator.
- Bound the third projected time derivative of the resolved dipole on a common regular interval. Add supplementary edition v0.29.0, the fixed-offset comparison and the FL control.

## v1.8.0 — 30 December 2026 · E4 accepted

- Documentation amendment. Lead each figure with its physical conclusion, consolidate numerical evidence in the supplement and identify sources by author and title.
- Record acceptance of v1.7.0, including the almost-EGS and local Hubble rate documentation amendment.
- Derive the resolved stress equation, test the first independent source and relate the third dipole derivative to spatial octopole data at the anchor. Add Fig. 23 and supplementary edition v0.28.0.
- Retain both time discretisations and the independent flux-rate check. Regional propagation remains open.

## v1.7.0 — 30 December 2026 · E3 under review

- Documentation amendment under Sec. 2.5. Record the two Zenodo references and separate angular selection from physical resolution and survey depth. No change to the calculations.
- Record acceptance of E1 and E2 at their reviewed commits. Preserve both reference studies.
- Differentiate the proper-window momentum balance. Test initial reconstruction against independent evolution, including a hidden stress pair. Add Fig. 22 and supplementary edition v0.27.0.
- Preserve the coarse onset discrepancy and its refinement. The new result concerns prediction in the plane sector. No regional estimate or release is added.

## v1.6.0 — 30 December 2026 · E2 under review

- Exhibit two phases with identical resolved inputs at both E1 lengths and opposite photon flux rates. Test joining adjacent windows and adding nearby resolved profiles on independent data.
- Sample nine of the 45 smallness norms and the rank-four value separately. Record missing evidence, the area and constraint checks, Fig. 21 and supplementary edition v0.26.0.
- Allow compatible initial data in D4 and extra transported moments in E1. No evolution equation or dependency changes. Preserve all earlier outputs apart from the P1 version heading.
- Check the first live review record and reject duplicate roadmap numbers. Keep both scale studies under scientific review. No tag.

## v1.5.0 — 30 December 2026 · E1 under review

- Clarify the family parameter, proposed regional diagnostic and sampled entries in the plan. Specify what the prediction test may use. This documentation amendment changes no results.

- Compare the same D4 events at two proper lengths. Derive the spatial covariance, motion of the boundaries and the width derivative in the normalised volume integral.
- Check the photon flux rate, constraint and area corrections, almost-EGS orders and numerical limitations. Retain the FL, homogeneous shear and D3 controls.
- Add Fig. 20, two tables, two diagnostics and supplementary edition v0.25.0. Earlier outputs retain their contents apart from the P1 version heading. The existing evolution code and software dependencies are unchanged.

## v1.4.0 — 29 December 2026 · D19 accepted

- Record scientific acceptance on 30 December 2026. The release decision remains separate.

- Close the visual workshop. Reproduce the linked density, shear and radiation fraction views in Python as Fig. 19. Label the worldlines by the sign of their initial radiation quadrupole.
- Derive the initial radiation fraction response and compare both signs with the plane solution. Preserve the missing node, full period and the distinction between a signed component and a regional bound.
- Add one table, one diagnostic, PNG and PDF figures and supplementary edition v0.24.0. Only the P1 version heading changes among the previous outputs. No changes to the governing equations, dependencies, licence or release status.

## v1.3.0 — 29 December 2026 · D18 accepted

- Record acceptance of the restricted estimate. Add the conceptual framework to the README and open the joint phase-space workshop. The scientific results and version are unchanged.
- Derive a finite-time estimate near flat FL for smooth irrotational plane solutions with stronger initial regularity. Preserve the D3 obstruction and the rotating question.
- Record the regional almost-EGS diagnostics separately from dynamical dimension. Check the ordered derivatives against D6.
- Verify the constraint identities and replay D4 with a second formulation. Add two diagnostics, one table and supplementary edition v0.23.0. Only the P1 version heading changes in earlier outputs.

## v1.2.0 — 29 December 2026 · D17 accepted

- Clarify the distinction between local projection, closure in a potentially different effective phase space and delay reconstruction. Record conditions for investigating KAM barriers. No calculations change in this clarification.
- Match the present FL, D2, D3 and D4 solutions using elapsed dust proper time. Check D5 at common samples. Demonstrate the loss of the spatial stress gradient in a local state projection.
- Retain signed spatial data and make the sampled D4 sky available on replay for later coarse-graining. No window or effective source is selected.
- Check that the current roadmap entry matches the active version and review status, and that proposed numbers are later three-part versions.
- Add three tables, one check report and supplementary edition v0.22.0. The P1 version heading is the only change among the earlier outputs.

## v1.1.7 — 29 December 2026 · D16 accepted

- Record D16 acceptance and [triage the project plan](AUDIT.md#project-plan-triage) under Sec. 2.5. Restore the link between the stability question, the common phase-space representation and the later physical scale comparison. Future version numbers are proposals. No computational changes.

- Restore the three-part project convention and separate review status. See the [version reconciliation](AUDIT.md#version-reconciliation) for original D9–D16 identities. Relabel the P1 and D9–D11 diagnostic headings, add the control check and restore regional propagation as the priority. No scientific result or release status changes.
- Record D15 acceptance. Resolve both quadrupole degeneracies of the cubic log sky.
- Derive sharp joint bounds and separate the rank-four rotation residual from shear.
- Add Fig. 18, two tables and the verification record. In the original D16 calculation only the P1 heading changed among the earlier 106 outputs.

## v1.1.6 — 29 December 2026 · D15 accepted

- Record D14 acceptance. Compare the normalised and logarithmic projections of the same received brightness.
- Derive the two-dimensional kernel of the log shear operator for the cubic family. Test angular rank mixing, rotation and the small brightness floor.
- Add Fig. 17, four tables and the D15 verification record. Among the earlier 99 outputs only the P1 version heading changes.

## v1.1.5 — 29 December 2026 · D14 accepted

- Record D13 acceptance. Derive the conditional shear estimate from the integrated directional residual and its first horizontal derivatives.
- Isolate rotation acting on the quadrupole. Check direct angular differentiation, integration by parts, two tilted sections and the D2 homogeneous model.
- Add Fig. 16, three tables and the D14 verification record. Among the earlier 93 outputs only the P1 version heading changes.

## v1.1.4 — 29 December 2026 · D13 accepted

- Record D12 acceptance. Derive ordered third variations of the ray map, intersection and log redshift.
- Check six permutations, the fourteen lower-limit terms and the local shear projection. Separate a common log brightness shift from the directional residual.
- Add Fig. 15, three tables and the D13 verification record. Among the earlier 87 outputs only the P1 version heading changes.

## v1.1.3 — 28 December 2026 · D12 accepted

- Record D11 acceptance. Derive the ordered second variations of the photon path, local direction and log redshift, including the variation of the crossing.
- Compare both derivative orders against ray intersections. Test the projected curvature gradient and the redshift boundary terms separately.
- Add Fig. 14, two tables and the D12 verification record. Of the earlier 82 outputs only the P1 version heading changes.

## v1.1.2 — 28 December 2026 · D11 accepted

- Record D10 acceptance. Derive the first projected ray variation and a conditional bound in the physical geodesic dust frame.
- Check the D10 entry derivative, the changing rest spaces of a rotating frame and the redshift boundary term. Compare rigid and direction-dependent sky rotations.
- Add Fig. 13, three tables and the D11 verification record. Of the earlier 76 outputs only the P1 version heading changes.

## v1.1.1 — 28 December 2026 · D10 accepted

- Record the accepted D9 checkpoint and derive sufficient full-sky bounds along characteristics through three ordered derivatives.
- Retain a finite fourth moment, test the curved entry section and recover all three D9 scalings. Add separate angular and redshift controls.
- Add Fig. 12, three tables and the verification record. Of the 70 prior outputs only the P1 version heading changes.

## v1.1.0 — 28 December 2026 · D9 accepted

- Derive the normalised rank-three equation in the geodesic dust frame and give conditional estimates for ordered derivatives.
- Compare direct sky integration with the projected equation. Test the rank-four flux and three amplitude scalings of the D3 sky in Fig. 11.
- Add five outputs. Of the original 65 files, only the P1 report version heading changes. Preserve the v1.0.0 tag, release notes, preprint and source papers.

## v1.0.0 — 28 December 2026 · first software baseline

- Retain the calculations, figures and numerical checks of the accepted candidate.
- Remove an obsolete visual reference from the README, supplementary materials and source notes.
- Separate accepted results from future work and align the version policy, audit, release record and handoff.
- Update software citation metadata and the P1 verification heading. The historical manuscript is unchanged.

## v1.0.0-rc.1 — 28 December 2026 · accepted candidate

- Consolidate the accepted D8 scope and record the public disclosure review.
- Apply MIT to original Python source code only. Reserve text and figures.
- Add validated software citation metadata and the fully pinned Python environment.
- Check all 65 outputs from empty directories, including the archived accuracy pilot. Run the tilted embedding check separately within the same command.
- Preserve the accepted scientific output apart from the P1 verification version heading.

## v0.13.0 — 28 December 2026 · D8 accepted

- Derive two constraint transport laws and a conditional bound for second spatial derivatives of rotation.
- Add the almost-EGS comparison test, D3 control, Fig. 10 and audit index.
- Remove volatile timestamps from three P1 PDFs, add an isolated rebuild command and document the proposed first public release.

## v0.12.0 — 28 December 2026 · D7 accepted

- Derive a dust-frame stretching bound, isolate the mixed response and add F9.
- Record the almost-EGS smallness criteria and main-branch workflow.

## v0.11.0 — 28 December 2026 · D6 accepted

- Construct finite tilted initial data and evolve the linear vector response using two treatments of the momentum constraint.
- Check the dust-frame Weyl constraints, inventory 52 derivative orderings and plot F8.

## v0.10.0 — 28 December 2026 · D5 accepted

- Add the Ehlers–Rindler four-face companion to F1 and a projected transverse phase plot in F7.
- Compare longitudinal regularity and passive vorticity gains on two grids. Add a read-only diagnostic callback to the D4 solver.
- Audit the limits of nonlinear almost-EGS stability claims against the NonlinearShear manuscripts.

## v0.9.0 — 21 December 2026 (D4 accepted)

- Add the plane-symmetric nonlinear dust and photon system, quadrupole data, independent resolution checks, F6 and D5 regularity plan. Preserve the accepted numerical baselines.

## v0.8.0 — 20 December 2026 (D3 accepted)

- Derive conditional regional bounds and constraint energy for a specified evolution.
- Construct a free-streaming family with exact FL stress and loss of uniform derivative bounds. Add F5, configuration, tests and diagnostics.

## v0.7.0 — 20 December 2026 (Stage D2 accepted)
- Integrate accepted v0.6.0 D1 at a6bd91019637c30847404e73cd736426c4379a93; retain all earlier kernels, config, data and figures.
- Implement exact homogeneous axisymmetric Bianchi I trajectories with full collisionless brightness in two angular direction charts and independently evolved normalised and scaled physical states including radiation and electric Weyl.
- Verify 180 paired directional cases, raw constraints, angular/solver agreement and FL reference including a centred homogeneous tangent control. No projection, finite multipole closure or observational fit.
- Add F4, present-reference and independently anchored early collisionless toy; document departures, sign response and limits. D3 regional propagation formulation next; E and F unchanged. Accepted for main.

## v0.6.0 — 17 December 2026 (Stage D1 accepted checkpoint)
- Open D1 on accepted v0.5.1 main (ea0ef2d5752d23b9b964134c9d721835219b9024). Retain all FL equations, configurations, figures and numerical evidence.
- Add exact covariant transverse state/constraint contract, audit the signs and coefficients in Maartens, Gebbie and Ellis (1999) and [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391), document ordered gradient and redshift dependencies.
- Derive and symbolically verify the sourced irrotational spatial-curvature law reducing to the FL signed control.
- Check 12 manufactured angular jets, 21 exact zonal shear coefficients, rotation-flux component and restricted Hamiltonian/electric-Weyl identities. Select exact axisymmetric Bianchi I photon sector; verify 15 homogeneous initial conditions.
- D2 time integration with exact full angular quadrature remains next. No general transverse stability, regional absorption propagation, or non-null trace-free result. Maintainer accepted D1; integrate on main; no tag.

## v0.5.1 — 17 December 2026 (documentation patch)
- Add the definition and interpretation of the deceleration parameter below F2, including the present value and future limit of the Planck-projected reference.
- Integrate accepted v0.5.0 at f5b55af11db3a227b2be776304c531902a86e010.
- Record Stage F: physically motivated late-time trace-free-gravity research, linked to Stage E, with conserved null, integrability, effective-stress conservation and source-split identifiability. Extend the supplement with the local Raychaudhuri diagnostic and [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) Sec. V crosswalk.
- No changes to the simulation kernels, configuration inputs, figure files, numerical values or frozen sources. Stage D remains next; no non-null source model or new stability result. No tag or release.

## v0.5.0 — 17 December 2026 (signed near-flatness accepted checkpoint)
- Integrate accepted v0.4.0 on main at 35c1ed2b28b91acf399896a6da3b9871b2d5a519; preserve its nonnegative kernels and earlier evidence.
- Add signed curvature control at fixed Planck-projected dust, photon and H0 with compensating Lambda, finite expanding-domain certificate, 72 directional cases with two independent ODE systems each, and F3.
- Report signed curvature extrema, acceleration epochs, exact first-order sensitivity and centred-difference convergence. Do not impose nonnegative-sector q monotonicity, log negative components, or extrapolate through H=0.
- Consolidate the independent FL near-flatness budget and prepare Stage D exact transverse state and constraint work. No transverse stability, posterior inference or general closed-branch claim.
- Maintainer accepted v0.5.0 and authorised the next planning refinement; no tag or release.

## v0.4.0 — 17 December 2026 (P2 accepted development checkpoint)
- Continue from accepted v0.3.3, commit ffcddf583b693a101008f30d5e99bbd5b5a804d0; preserve earlier outputs and sources.
- Introduce independent exponentially scaled physical Raychaudhuri integration, logarithmic Hubble evolution in the four raw normalised densities, explicit P2 solver/tolerance settings and verification gates.
- Verify 120 directional cases over N=-12 to 6, including all vertices/edges and boundary cases; retain raw constraint drift, tiny supported components and scale-relative physical errors.
- Add F2 density and deceleration panel; record acceleration transitions, solver sensitivity and reproducible SI histories.
- Retain previous pilot and initial audit; distinguish bounded numerical convergence from monotone error reduction. Signed near-flatness remains the next experiment; no transverse stability or release claim.
- P1 exact equations, initial conditions and F1 unchanged. Maintainer accepted v0.4.0 and authorised integration on main; no tag or release.

## v0.3.3 — 17 December 2026 (initial development checkpoint)
- Refactor to established repository conventions: standard VERSION_POLICY.md, figure-led README, single NEXT.md handoff, functions/scripts/tests/config/outputs/diagnostics.
- Consolidate P1 notes and scientific derivation/future physics into supplementary-materials/README.md.
- Add F1 side-by-side with same camera, geometry and exact flow; no change to equations; replace the prior illustrative flat flow with the stamped CMBR Planck 2018 photon-only comparison. Open histories unchanged.
- Externalise P1 illustrative inputs; rerun P1; aggregate reported errors unchanged despite the flat control update. No P2 completion claimed.
- Add APS double-column preprint scaffold based on actual CMBR arXiv v1.2.5 source conventions. No submitted or released manuscript.
- Record the accepted FL/RW distinction using the CMBR supplementary conventions and extend the almost-EGS physics crosswalk.
- Record near-flatness as an independent curvature smallness condition and a proposed signed curvature sensitivity control, not a completed closed-sector implementation.
- Final project audit, long-interval numerical pilot and documented relative-H² limitation. Initial private repository population authorised; no stable tag or release. Preserve frozen source fingerprints.

## v0.3.2
First working P1 prototype, analytic figures and short numerical checks.

## v0.3.1
Record UV/intermediate/IR research direction; no change to initial scope.

## v0.3.0
Accepted Python-first plan, draft README and version policy.

## v0.2.0
Refine exact baseline, transverse question and source hierarchy; include [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391).

## v0.1.0
Initial proposal and two supplied 1999 references.
