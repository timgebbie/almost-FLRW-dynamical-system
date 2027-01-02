# Almost-FLRW dynamical systems · v1.11.0

[Reading guide](#figure-and-equation-guide) · [Planning decision](#classical-curvature-and-matter-growth) · [E7 review](#e7-review) · [Maintenance](#maintenance-review) · [E6 review](#e6-review) · [Project audit](#project-audit-and-pause) · [Responsibilities](CUSTODY.md) · [Claim status](#claim-status) · [Audit index](#audit-index) · [Resume](NEXT.md)

## Figure and equation guide

**2 January 2027 · v1.11.0 · presentation amendment under [Sec. 2.5](VERSION_POLICY.md#25-documentation-only-amendments).** [Previous presentation](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/2c7710a2d50d714bf41e85a63553ed722cb7b061)

**Priority** Regional propagation of the almost-EGS bounds in the exact 1+3 system.

**Milestone** A single phase-space representation of the stability argument.

**Review** E7 under review. E6 remains under separate review. E5 is accepted. New simulations remain paused.

The [figure guide](README.md#current-situation) starts with Fig. 19. The [supplement](supplementary-materials/README.md#1-scope) follows the same five questions and locates the equations and limits of each comparison. The [edition history](supplementary-materials/README.md#edition-history) follows the evidence. The proposed three coordinates have no inferred trajectories.

Checked links, local maths rendering, project controls, manifest and file inventory. The figure sequence, captions, supplementary derivations, inputs and all 156 outputs are unchanged. No numerical rerun or change to the supplementary edition.

## Classical curvature and matter growth

**2 January 2027 · v1.11.0 · planning amendment under [Sec. 2.5](VERSION_POLICY.md#25-documentation-only-amendments).** [Previous plan](https://github.com/timgebbie/almost-FLRW-dynamical-system/blob/0405a462fef1fe0ccbcb7400c2b568be04f213d7/PROJECT-PLAN.md)

**Priority** Regional propagation of the almost-EGS bounds in the exact 1+3 system.

**Milestone** A single phase-space representation of the stability argument.

**Review** E7 under review. E6 remains under separate review. E5 is accepted. New simulations remain paused.

**Finding.** A contrast history alone leaves the gravitational effect of discarded matter unspecified. [D1](supplementary-materials/STAGE-D-CONTRACT.md#an-exact-sourced-curvature-evolution-law) separates the signed FL term from shear coupled to trace-free curvature and the divergence of the energy flux. [D3](supplementary-materials/STAGE-D3-REGIONAL.md) permits loss of radiation regularity in FL. [D4](supplementary-materials/STAGE-D4-PLANE.md#3-checked-balances) supplies an independent flux test.

**Decision.** Use the [same history](PROJECT-PLAN.md#one-representation-of-the-history) for matter growth, signed curvature and resolved shear. Distinguish an increasing incoming wavenumber from a change of resolution or elapsed proper time. Require a direct check of any claimed divergence, a matter and momentum match and an error bound on retained observables. This refines the existing comparison. No additional checkpoint or claim of nonlinear stability is introduced.

**Checks.** Project controls, E7 algebra, links, local mathematical rendering, hashes and file inventory. The planning change preserves the scientific files, correspondence and all 156 reference outputs byte for byte. No numerical histories were rerun.

## History comparison

**2 January 2027 · v1.11.0 · planning amendment under [Sec. 2.5](VERSION_POLICY.md#25-documentation-only-amendments).** [Scientific baseline](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/50a4e5954739d6c868cbffa62edac49500464f8d)

**Priority** Regional propagation of the almost-EGS bounds in the exact 1+3 system.

**Milestone** A single phase-space representation of the stability argument.

**Review** E7 under review. E6 remains under separate review. E5 is accepted. New simulations remain paused.

**Finding.** The [previous plan](https://github.com/timgebbie/almost-FLRW-dynamical-system/blob/50a4e5954739d6c868cbffa62edac49500464f8d/PROJECT-PLAN.md) separated propagation from prediction but did not require the same fine solution to develop a nonlinear matter contrast. Its next step could therefore be passed by a smooth small-data family throughout. This would leave the question of structure formation unanswered.

**Decision.** The [first proposed comparison](PROJECT-PLAN.md#next-gate) relates the matter contrast on two marked lines to differential expansion. It tests the matter match before inferring a geometry from radiation. The [representation](PROJECT-PLAN.md#one-representation-of-the-history) separates proper time at fixed length from a change of resolution at matched events. Require an explicit endpoint for the dust model and distinguish fixed-length persistence, recovery of RW symmetry and recovery of FL dynamics. The proposed data and contrast criterion are research choices, with no claim of a nonlinear solution reaching the criterion.

**Scope and checks.** Reviewed the plan against D4, D18, the two-window results and the earlier [stability criteria](supplementary-materials/PROJECT-EVIDENCE.md#stability-test). Verified project controls, the analytic projection check, local mathematical rendering, internal links, file inventory and hashes. No code, inputs, evidence files, correspondence, figures, manuscript or scientific version changed. All 156 reference outputs are unchanged. No new build of the numerical histories or live rendering check is claimed.

## E7 review

**Priority** Regional propagation of the almost-EGS bounds in the exact 1+3 system.

**Milestone** A single phase-space representation of the stability argument.

**Review** E7 under review. E6 remains under separate review. E5 is accepted. New simulations remain paused.

**2 January 2027 · v1.11.0 · supplementary edition v0.31.0.** [Planning baseline](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/1d62b9bce73c55a390a46c9c91dc8aada19ca374) · [T-B#2](stream/T-B.md) · [Derivation](supplementary-materials/STAGE-E7-PROJECTION.md) · [Checks](scripts/verify_projection.py)

**Decision on the estimate.** The conditional argument holds for the two specified lengths on the original plane spacetime. [E7, Eqs. (1)–(5)](supplementary-materials/STAGE-E7-PROJECTION.md#1-what-supplies-the-derivatives) reconstruct the constraint reduction and the mixed estimates from D18. The endpoint map needs no fourth derivative, the energy integral per unit length has a positive floor, and the physical central connection acts on earlier derivative indices. At each length the 45 smallness norms through degree three are bounded by $`C_T E_0`$. The seven fourth-moment norms through degree two obey the same bound, stronger than required. Smooth existence on a common interval and small full initial data are hypotheses. The proof supplies neither a numerical stability threshold nor a derivation of these hypotheses by changing resolution.

**Decision on prediction.** The E2 crest rules out a single flux rate on the stated mean profiles. The E6 fixed-expansion data satisfy both initial constraints. At the node $`D^2\theta=Dj`$ sets the sign in [Eq. (7)](supplementary-materials/STAGE-E7-PROJECTION.md#3-what-the-paired-data-test). The two mixed derivatives of the resolved dipole agree initially while both means of the local mixed derivatives vanish. The initial flux rate also vanishes there. Increasing the mode number with amplitude $`1/k`$ violates the uniform D18 hypothesis.

**Decision on the display.** The E2 flux result alone cannot determine a velocity difference on the axes of Fig. 19. Two independent calculations [identify the affected components](supplementary-materials/STAGE-E7-PROJECTION.md#4-which-velocity-changes-in-the-linked-views). In the local coordinates the E4 node admits opposite quadrupole rates from the octopole gradient. In the resolved coordinates the E6 node admits opposite shear rates from the transverse expansion at the moving ends. Retain the common quadratic terms in the expansion and radiation fraction rates. All departures vanish in the FL control. The [velocity table](README.md#which-way-does-the-state-move) distinguishes these data from the plotted D19 family. No trajectories were added to Fig. 19.

**Verification.** The [new check](scripts/verify_projection.py) enumerates the inventory independently, projects the angular transport equation and uses the unreduced expansion equations. Integrating at fixed offset reproduces the endpoint derivation of Eq. (9) for both lengths. The largest absolute discrepancies are below $`2\times10^{-20}`$ over [256 E2 flux rates](outputs/E2-pair.csv) and $`4.2\times10^{-15}`$ over both mixed orders in [12 initial E6 cases](outputs/E6-node.csv). The node commutator residual stays below $`1.5\times10^{-10}`$ on the saved histories. In the [eight grid comparisons](diagnostics/E6-comparison.csv) the constraint residual stays below $`2.7\times10^{-12}`$. These checks test the algebra and reference tables. The continuum estimate rests on the proof.

**Reproduction and limits.** The [locked build](BUILD.md) regenerated all 156 files byte for byte against the v1.11.0 references. Only the P1 report heading differs from v1.10.1. The 54 figure files, 44 result tables, solver, input parameters and photon-only reference are unchanged. The control self-test, manifest, internal links and local mathematical rendering were checked. Live rendering was not checked. No new simulation, change to the separate Letter, acceptance of E6, tag or release is part of this review. The coupled coarse-graining problem, rotating case and effective geometry remain open.

## Planning review

**2 January 2027 · v1.10.1 · documentation amendment under [Sec. 2.5](VERSION_POLICY.md#25-documentation-only-amendments).** The [incoming revision](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/911b773883f89a1ef50fba4dc7401e66430b4a7c) adds Theory’s conditional argument to the [maintenance baseline](#maintenance-review). This entry records its receipt and the review design. The mathematical claim remains unverified by Bundle.

**Priority** Regional propagation of the almost-EGS bounds in the exact 1+3 system.

**Milestone** A single phase-space representation of the stability argument.

**Review** E6 under review. E5 is accepted. Theory has returned T-B#2 for independent review. New simulations remain paused.

**Decision.** [Review T-B#2](PROJECT-PLAN.md#next-gate) for the two fixed proper lengths. The proposed estimate assumes the strong D18 norm. The seven rank-four bounds are proposed to be small in this class, beyond the boundedness required in the inventory. Test the full connection, uniformity and the source of the missing phase. Different flux velocities alone do not decide the direction in the shear or radiation-fraction views. The general problem of generating the bounds by changing resolution remains open.

**Records.** The [plan](PROJECT-PLAN.md) gives the decision sequence. The [technical record](supplementary-materials/PROJECT-EVIDENCE.md) retains the existing evidence, controls and limitations. Pinned the [background inputs](source/README.md#background-reference-record) to identifiable upstream revisions. The neutrino comparison is prospective. No model, scientific output, version, tag or acceptance decision changed.

**Checks.** The E2 crest and fixed-expansion E6 node in the saved tables reproduce the sign changes at both lengths. This checks the examples only. All 156 output files are unchanged. Local checks cover the manifest, project controls, internal links and mathematical rendering. No numerical regeneration or live rendering check was performed for this amendment.

## Maintenance review

**v1.10.1 · 31 December 2026 · under review.** This [project audit](AUDIT-PLAN.md) covers the change from [accepted E5](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/c88f177f59e26bd4f325a7bba002d165f1655592) to [E6](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/069eb5e07619370ffd05eeafabac00c5d131ba84) on main and the [Letter handover](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/ef1a7f57a080b14cdd17e76c1215412126aa6c80). The correction to input handling falls under [Sec. 2.3](VERSION_POLICY.md#23-patch-versions). The separate correspondence amendment retained the scientific version under Sec. 2.5.

**Priority** Regional propagation of the almost-EGS bounds in the exact 1+3 system.

**Milestone** A single phase-space representation of the stability argument.

**Review** E6 under review. E5 is accepted. Development is paused. The two mean profiles leave the direction of motion undetermined.

### What the phase portrait can show

The [D18 estimate](supplementary-materials/STAGE-D18-BOUNDS.md#3-finite-time-estimate) assumes common smooth existence and controls the full initial frame and brightness in a third-order norm. In [E6, Eq. (4)](supplementary-materials/STAGE-E6-MIXED-DIPOLE.md#3-equal-means-and-opposite-mixed-derivatives) the dust density enforces the scalar constraint. The momentum constraint gives $`2DY=j`$. Since the longitudinal expansion is initially constant, $`D^2\theta=Dj`$. Its sign at the node changes with the phase. The two window lengths introduce opposite endpoint signs in Eq. (6). Both ordered derivatives can therefore satisfy Eq. (8) and still have undetermined signs when only the means are supplied.

At the node the dipole rate itself vanishes. The [E2 crest](supplementary-materials/STAGE-E2-WINDOW-PREDICTION.md#2-two-indistinguishable-states) gives the distinct rates that rule out a single velocity on the specified mean profiles. [Fig. 19](README.md#f19--from-the-fl-orbit-to-local-departures) remains a view of one solution. The central transverse connection in [E6, Sec. 6](supplementary-materials/STAGE-E6-MIXED-DIPOLE.md#6-which-geometry-enters) depends on local fields. A collective estimate for the 45 smallness norms and seven fourth-moment bounds after resolution remains open, as does general rotating stability.

### Implementation and validation

**Failure reproduced.** At the flat anchor, replacing one longitudinal expansion sample by NaN in the v1.10.0 [window routine](https://github.com/timgebbie/almost-FLRW-dynamical-system/blob/069eb5e07619370ffd05eeafabac00c5d131ba84/functions/proper_window.py) returned 19 fields with non-finite entries. Setting both expansion rates to zero left the normalised shear undefined. A finite but extreme connection coefficient overflowed quadratic terms. These were invalid numerical inputs to the diagnostic.

**Correction.** [Window evaluation](functions/proper_window.py) checks finiteness, window vectors, quadrature order, photon energy, volume, mean expansion and returned fields. The [regression](tests/check_windows.py) includes the flat control, both signs of infinity, NaN, invalid widths and orders, missing centres, zero energy, zero expansion and overflow. This guards the numerical diagnostic. Constraint compatibility and physical regularity still require independent checks.

**Independent comparison.** Recomputed Eq. (6) from [the inputs](config/e2.json) using the phase and lengths in the [node table](outputs/E6-node.csv). Across 12 initial cases the largest absolute discrepancy for either order was below $`4.2\times10^{-15}`$. The [eight full-grid comparisons](diagnostics/E6-comparison.csv) have initial error below $`3.8\times10^{-14}`$ and constraint residual below $`2.7\times10^{-12}`$. Traced the [two differentiation routes](tests/check_mixed_dipole.py) through the [plot](scripts/make_mixed_dipole.py) to [Fig. 24](README.md#f24--what-a-vanishing-dipole-can-conceal). The methods share one plane solver. These comparisons test the signs, normalisation and discretisation on the sampled family. They supply no independent continuum proof or observational test.

**Control failure.** When the two newest reviews had identical status, removing the first status line still passed validation. The [self-test](scripts/check_control.py) exposed the fallback to E6. The check now stops before the previous review. Deleting the current priority, milestone or status fails independently.

**Reproduction.** The [locked build](BUILD.md#reference-build) reproduced 156 outputs byte for byte against the patch references in a clean extraction. Compared with v1.10.0, 155 files are identical and only the first line of [the P1 report](diagnostics/P1-checks.txt) changes to record the version. All 54 figure files and 44 result tables are unchanged. Checked the control self-test, the tracked inventory and the manifest before and after reproduction.

### Records and next decision

The [supplement](supplementary-materials/README.md#1-scope) still described transverse work as future, and Sec. 7 stopped at D2. It now identifies the restricted results and links the complete build. Reconciled the roadmap, custody, configuration, version and handoff. Rechecked the three private source digests against [the frozen list](source/SHA256SUMS). The published v1.0.0 tag remains at [da8a99ed](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/da8a99ed4494786e18e060fbec30714d86005ddd). Reviewed the figure sequence locally, including Fig. 24 in detail, and checked internal links and local mathematics. A local rendering check cannot establish GitHub display on every page.

**Letter handover.** Theory [acknowledged B-T#1](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/12de7e9a8e2aefdb5f649fe918edd6f44c066b38) and supplied [the E2 sign check](stream/T-B.md). At the marked crest the endpoint term gives $`s(a r_0/3)(1,-1)`$ for the two flux rates. Using the [configured amplitude](config/e2.json) and flat photon density gives magnitude $`6.540288\times10^{-7}`$. Across both phases and widths the largest absolute discrepancy against the [computed rates](outputs/E2-pair.csv) at that crest is below $`1.6\times10^{-20}`$. This confirms the existing counterexample. It leaves the question of tensor bounds open.

**Decision.** The [first task](stream/B-T.md) for Theory is the proposition, hypotheses and proof outline of the analytical Letter. Bundle will compare a checkable estimate or obstruction with the FL control and the paired states under the [restart criteria](NEXT.md#when-to-resume). The proposed v1.11.0 remains unopened. No acceptance, tag or release follows from this review.

## E6 review

**v1.10.0 · 31 December 2026 · under review.** The [mixed dipole calculation](supplementary-materials/STAGE-E6-MIXED-DIPOLE.md) completes the current comparison at two proper lengths. Scientific development pauses here for review. No new line, candidate or release has been opened.

**Priority** Regional propagation of the almost-EGS bounds in the exact 1+3 system.

**Milestone** A single phase-space representation of the stability argument.

**Review** E6 under review. E5 is accepted. Development is paused. The two mean profiles leave the direction of motion undetermined.

### Project audit and pause

**Finding.** The physical objective is intact. The risk is that a succession of correct component calculations never establishes what can be inferred about a trajectory. The [linked views](README.md#f19--from-the-fl-orbit-to-local-departures) describe a restricted solution. The sign pairs in [E2](supplementary-materials/STAGE-E2-WINDOW-PREDICTION.md#2-two-indistinguishable-states) and [E6](supplementary-materials/STAGE-E6-MIXED-DIPOLE.md#3-equal-means-and-opposite-mixed-derivatives) already decide a substantive question. Two sets of instantaneous mean profiles can agree while the physical flow assigns different velocities to them. A plot of these means cannot carry a unique vector field for this class.

| Question | Evidence | Limit |
|---|---|---|
| Are the physics and scope consistent? | [D3](supplementary-materials/STAGE-D3-REGIONAL.md) defeats propagation from the initial low moments alone, even in FL. [D18](supplementary-materials/STAGE-D18-BOUNDS.md#3-finite-time-estimate) controls a smooth plane family from stronger initial data. | Different hypotheses explain the difference. A radiation bound can fail while the geometry stays FL. General rotating stability remains open. |
| What has been verified mathematically? | For the fixed longitudinal expansion in E6, Eq. (4) satisfies the initial constraints. The momentum constraint gives $`D\theta=j`$. The nonzero $`D^2\theta`$ fixes both signed slopes at the marked node. Eq. (8) bounds these longitudinal components conditionally. | A common smooth interval and the stronger full initial norm are assumed. The 45 resolved smallness norms and seven fourth-moment bounds have no collective proof here. The count is not a phase-space dimension. |
| What is implemented? | [Plane evolution](functions/plane.py) and [moving proper windows](functions/proper_window.py) use the same solution at both lengths. The [test](tests/check_mixed_dipole.py) evaluates a derivative from the moving ends and the other from spatial changes of the resolved rate. | The two evaluations share the underlying solver. They test differentiation, without constituting independent solutions of the field equations. |
| What is seen? | [Fig. 24](README.md#f24--what-a-vanishing-dipole-can-conceal) distinguishes the exact initial profiles in A and B from computed histories in C and D. [Fig. 19](README.md#f19--from-the-fl-orbit-to-local-departures) remains the fixed-resolution reference. | Neither a vanishing commutator nor an apparently narrow projected trajectory establishes regional smallness. No fitted stability surface is justified. |
| What has been validated? | The FL control, phase reversal, amplitude change, constraint residuals and finer calculations check the implementation against analytic predictions. [Figure evidence](supplementary-materials/FIGURE-EVIDENCE.md#fig-24) identifies each comparison. | The Planck projection supplies reference parameters. There is no observational validation of the inferred stability or of a closure. A repeatable run cannot supply a continuum estimate. |

**Checks.** Recomputed the signed initial magnitude $`\eta k/(3\nu^2)=32/125`$ from the inputs and checked both orders for all twelve stored combinations of initial data and length. In the [eight comparisons](diagnostics/E6-comparison.csv) the initial error is below $`4\times10^{-14}`$, the largest constraint residual below $`3\times10^{-12}`$ and both disagreements with time differencing below $`1.5\times10^{-10}`$. In the finer fixed-expansion run the commutator residual is $`4.02\times10^{-14}`$. Substituting the mean expansion changes the prediction by up to $`1.27\times10^{-9}`$. The refinement changes several resolutions together. It establishes consistency at those settings, without measuring a separate convergence order for each. The [clean rebuild](BUILD.md) reproduced all 156 outputs byte for byte, comprising 54 figure files, 58 diagnostics and 44 result tables.

**Decision for the next investigation.** Pause additions to the component series. The [division of responsibilities](CUSTODY.md) keeps the analytical Letter in a separate theory stream. Reconsider [v1.11.0](PROJECT-PLAN.md#next-gate) when a checkable argument gives the tensor bounds in a specified connection or identifies the obstruction and its bearing on the displayed state. A concrete obstruction is sufficient. Publication is unnecessary. The first repository task will be to verify the consequence for the linked phase space, with an FL control and the indistinguishable initial means. Preserve the existing failures. No assumption of a closed resolved Einstein–Liouville system, a scale flow or infrared attraction enters this checkpoint.

## E5 acceptance

**v1.9.0 · accepted 31 December 2026.** The maintainer accepted the [conditional interval estimate](supplementary-materials/STAGE-E5-RESOLVED-DIPOLE.md) and the display and version-summary amendments. The scientific calculation is at [0f2b32f33b41bb74224f25877b31c284dcb5afab](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/0f2b32f33b41bb74224f25877b31c284dcb5afab) and the accepted tree at [c88f177f59e26bd4f325a7bba002d165f1655592](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/c88f177f59e26bd4f325a7bba002d165f1655592). No tag. The original review follows.

## E5 review

**31 December 2026 · README version summary.** Restored the four columns of the project README template with one version or stage per row, newest first. The horizontal status comparison was an editorial departure. The summary distinguishes the scientific commit, accepted checkpoints and the published release. The next proposed version belongs in Future situation. See the [complete historical ledger](VERSION_POLICY.md#4-historical-version-ledger).

**31 December 2026 · Display amendment under Sec. 2.5.** GitHub displayed the 24 figures in reverse order and rendered 236 expressions in the [README](README.md). Following the links from Figs. 5 and 23 exposed literal TeX on older supplementary pages. Converted the supplementary overview and D1–D8 to the same inline and display conventions. Compared the mathematical content before and after the conversion. No inputs, equations of motion or numerical results changed. All 151 outputs of the [scientific checkpoint](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/0f2b32f33b41bb74224f25877b31c284dcb5afab) reproduced byte for byte.

**v1.9.0 · 30 December 2026 · under review.** This compatible investigation under [Sec. 2.2](VERSION_POLICY.md#22-minor-versions) tests whether control at the initial event persists. The [estimate](supplementary-materials/STAGE-E5-RESOLVED-DIPOLE.md) and [comparison](tests/check_resolved_dipole.py) form the new result. No candidate or tag.

**Priority** Regional propagation of the almost-EGS bounds in the exact 1+3 system.

**Milestone** A single phase-space representation of the stability argument.

**Review** E5 under review. E4 is accepted. The third time derivative of the resolved longitudinal dipole is conditionally bounded at both lengths.

**Physics.** D18 provides mixed derivatives through total order three on a common smooth interval. The proper-offset map and area weight have bounded derivatives of that order. The flux vanishes in FL and the area-weighted photon energy has a positive lower bound. The quotient therefore inherits the smallness order in the longitudinal third time derivative. This relies on the full initial norm. The test is insufficient for general rotation, a closed scale flow or certification of all 45 resolved norms.

**Numerical audit.** The [eight comparisons](diagnostics/E5-bounds.csv) use 97 times and 16 sites per wavelength. Across both widths the largest discrepancy with the E4 onset is below $`3\times10^{-6}`$. The two routes to the third derivative agree within $`4\times10^{-7}`$ and doubling the output stride changes it by less than $`10^{-5}`$. The FL third difference is below $`2\times10^{-6}`$. The [histories](outputs/E5-histories.csv) show sign changes while halving the amplitude approximately halves the sampled peak. A sampled triangle estimate cannot establish a continuum supremum. See the [check record](diagnostics/E5-checks.txt).

**Reproduction and reading order.** The [build](BUILD.md) now expects 151 files, comprising the 148 prior outputs and three E5 records. The only earlier output changes are the P1 version stamp and the D1 source wording. The [README](README.md#current-situation) presents the newest results first, retains the original figure numbers and links the numerical records from the [supplement](supplementary-materials/FIGURE-EVIDENCE.md). The first table after Fig. 23 samples the same crest at both lengths. The proposed next comparison concerns mixed derivative order.

### Does the development still address nonlinear almost-EGS stability?

| Step | What follows | What would overstate the result |
|---|---|---|
| [Exact streaming example](README.md#f5--can-initial-almost-egs-bounds-propagate) | A regional derivative hypothesis can fail even with FL geometry. | Equating loss of that sufficient condition with geometric instability. |
| [Plane estimate](supplementary-materials/STAGE-D18-BOUNDS.md#3-finite-time-estimate) | Full initial regularity controls a restricted family for a common finite interval. | Deducing this from one sky, from low initial moments or for rotating families. |
| [Two proper lengths](README.md#f23--how-a-hidden-octopole-reaches-the-dipole) | The mean state misses a spatial source. The underlying solution still bounds one time derivative. | Treating sampled peaks as a stability boundary or the means as a closed effective geometry. |

The earlier captions separated the observation from its physical warrant. Rechecked 24 panels or panel groups and 19 repeated placements against their equations. The caption now links directly to the governing derivation. The figure number links to the numerical record. Preserved original numbering while reversing the order of presentation. Legacy stage headings D19 and E1–E4 now point to their acceptance decisions. Earlier audit entries retain their original dates and review states.

Further work on mixed derivatives must explain how the choice of projected connection enters the regional hypothesis. If the required information is missing, record the obstruction before expanding the numerical inventory.

## E4 acceptance

**30 December 2026.** The maintainer accepted v1.8.0 at [1864b930e15c0da47679d83c54551a9c63002a7b](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/1864b930e15c0da47679d83c54551a9c63002a7b). Acceptance covers the stress balance, paired initial obstruction and spatial control of the initial third dipole derivative in the stated class. The [figure and citation amendment](#physics-and-figure-audit) at [a24ac61c84666d1d2972284a00e922fe4360bb2f](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/a24ac61c84666d1d2972284a00e922fe4360bb2f) leaves the physics and all 148 outputs intact. The earlier [review](#e4-review) is retained.

## Physics and figure audit

**30 December 2026 · Documentation amendment to v1.8.0 under Sec. 2.5.** Reviewed all 24 figures including Fig. 1b, the two single-panel exports of Fig. 1 and the 19 repeated figure placements in the supplement. Read each caption against its plotted variables, hypotheses and governing equation. See the [figure index](supplementary-materials/FIGURE-EVIDENCE.md) for the original numerical evidence. The graphics, equations of motion and numerical outputs remain unchanged. The project’s historical APS template now cites the source of the regional conditions and explains its density figure. Its original computational scope is preserved.

| Figures | Physical question and limit |
|---|---|
| 1–3, including 1b | Density conservation, invariant faces and Raychaudhuri acceleration within FL. Curvature smallness is independent of the almost-EGS hypotheses. |
| 4–6 | Anisotropic stress, free streaming and spatial sources of curvature. A loss of uniform derivative control need not change FL geometry. |
| 7–11 | Separate passive rotation, linear vector response, quadratic stretching and conditional absorption. These have different domains of validity. |
| 12–18 | Distinguish redshift, direction transport, projected derivatives and local shear inversion. Algebraic recovery supplies no stability rate. |
| 19–23 | Keep the sign of stress, the physical window and the underlying radiation gradients explicit. A bound can be available without a unique reduced velocity. |

Replaced private manuscript numbers with names or author–date citations. Verified the titles of the linked lensing, trace-free gravity and polarisation manuscripts against their pinned first pages. The two Gebbie citations use the supplied preprints and identifiers in [source provenance](source/README.md). Older links and commit identifiers retain their provenance. The release review describes its original snapshot.

## E4 review

**v1.8.0 · 30 December 2026 · under review.** The [stress study](supplementary-materials/STAGE-E4-STRESS-RESPONSE.md) adds a compatible comparison under [Sec. 2.2](VERSION_POLICY.md#22-minor-versions). The preceding [E3 acceptance](#e3-acceptance) authorises this investigation. No tag or candidate.

**Priority** Regional propagation of the almost-EGS bounds in the exact 1+3 system.

**Milestone** A single phase-space representation of the stability argument.

**Review** E4 under review. E3 is accepted. The octopole gradient determines the initial rate of the stress response in the paired test.

**Result.** At both widths the two phases and half amplitude have the same E3 inputs as the FL control. Only the spatial octopole term separates their initial stress response rates. [Fig. 23](README.md#f23--how-a-hidden-octopole-reaches-the-dipole) uses a node for the gradient and a crest for the second derivative. The latter controls the initial third time derivative of the normalised dipole. The half-amplitude case changes the magnitude as well as the signed prediction. This is an estimate using independent spatial data. It supplies no new regional supremum.

**Numerical audit.** The [balance](diagnostics/E4-balance.csv) includes a mixed control, area and constraints. The direct third difference on the positive phase gave relative errors of 7.45 × 10⁻⁷ and 1.46 × 10⁻⁶ on the original and finer grids. Both pass 10⁻⁵. Refinement did not improve this estimate. Twice differencing the independently projected flux rate gives errors below 1.2 × 10⁻⁸ across the [onset checks](diagnostics/E4-onset.csv). Retain both. Verify the [148 outputs](BUILD.md) from clean inputs and inspect the live rendering separately.

**Decision ahead.** Review the restricted initial estimate. The [next proposal](PROJECT-PLAN.md#next-gate) returns to persistence on a common interval. Leave effective closure, general rotation and scale attraction open.

## E3 acceptance

**30 December 2026.** The maintainer accepted [E3 at 2208339875b55e4f6d0b5e8a94f98b5c359e58f1](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/2208339875b55e4f6d0b5e8a94f98b5c359e58f1), including the [scientific study](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/8e7d7dcb50bef572d180d8fdd20400c8832ae5ae) and [source amendment](#source-amendment-for-stages-e-and-f). This covers the differentiated flux balance and the initial reconstruction in the restricted class. Earlier entries preserve their decision status at the time.

## Source amendment for Stages E and F

**30 December 2026 · v1.7.0 · documentation only.** Following [Sec. 2.5](VERSION_POLICY.md#25-documentation-only-amendments), record the author's two Zenodo references in [source provenance](source/README.md). The supplied almost-EGS preprint agrees with the frozen SHA-256 digest. [Gebbie (2026b)](https://doi.org/10.5281/zenodo.25784272) supplies a [local angular control and a fixed-endpoint comparison](supplementary-materials/LOCAL-REDSHIFT.md). The proposed tests leave the stress question first. Neither manuscript has been copied into the repository. No change to the accepted data, equations of motion, figure files, review status or release record.

## E3 review

**v1.7.0 · 30 December 2026 · under review.** Starting from [E2 at 7c7461919277fb1b671d5f05a70e0cff8f4754f8](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/7c7461919277fb1b671d5f05a70e0cff8f4754f8), this compatible investigation follows [Sec. 2.2](VERSION_POLICY.md#22-minor-versions). No candidate or tag.

**Priority** Regional propagation of the almost-EGS bounds in the exact 1+3 system.

**Milestone** A single phase-space representation of the stability argument.

**Review** E3 under review. E1 and E2 are accepted. The stress response limits prediction of the dipole.

**Finding.** The [balance](supplementary-materials/STAGE-E3-WIDTH-EVOLUTION.md) eliminates a second width derivative for the proper top hat when the volume response is known. The two stress phases agree on the retained profiles, the initial flux rate and the flux response. Their initial response rates differ by 1.04644608 × 10⁻⁵ at a marked node. The second dipole time derivatives have opposite signs and equal magnitude. This obstructs deterministic prediction from those inputs. It does not disprove a norm bound or the possibility of an enlarged effective phase space.

**Independent checks.** Compare the [initial-only replays](diagnostics/E3-scores.csv) to the full D4 solution. The added stress input is a control on a restricted initial family. Compare the [grid and width refinements](diagnostics/E3-refinement.csv). The initial nine-point time differences at spacing 0.01 missed the relative targets of 10⁻⁸ and 10⁻⁶. Reducing the spacing to 0.0025 brought errors below 1.8 × 10⁻¹¹ and 4 × 10⁻⁹ respectively. [Both results](diagnostics/E3-balance.csv) remain visible. The 61-event histories are unchanged.

**Scope.** See [Fig. 22](README.md#f22--the-pressure-gradient-hidden-by-a-window) and the [next gate](PROJECT-PLAN.md#next-gate). E2 sampled nine of 45 radiation smallness entries. This onset calculation adds no regional certification. Check [142 outputs](BUILD.md) on a fresh tree. Local equation checks and live GitHub rendering are separate.

## E1 and E2 acceptance

**30 December 2026.** The maintainer accepted [E1 at a094e1314a6e29de41e42244ff189686527fcf4d](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/a094e1314a6e29de41e42244ff189686527fcf4d) and [E2 at 7c7461919277fb1b671d5f05a70e0cff8f4754f8](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/7c7461919277fb1b671d5f05a70e0cff8f4754f8) and authorised the next investigation. This covers the two proper lengths, balance, instantaneous prediction and partial inventory in the restricted plane sector. The original review entries below record the position at each commit. No general closure, rotating stability, release or change to the scientific objective follows.

## E2 review

**v1.6.0 · 30 December 2026 · under review.** The [planning amendment](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/c9bd3d3f39f26ea83aea68ac397c1d4fe5498420) precedes this compatible prediction study under [Sec. 2.2](VERSION_POLICY.md#22-minor-versions). The instruction to proceed covers the investigation. No release, candidate or acceptance is inferred.

**Priority** Regional propagation of the almost-EGS bounds in the exact 1+3 system.

**Milestone** A single phase-space representation of the stability argument.

**Review** E2 under review. E1 and E2 await scientific acceptance. D19 remains the last accepted checkpoint.

**Result for review.** The [derivation](supplementary-materials/STAGE-E2-WINDOW-PREDICTION.md) distinguishes joining adjacent proper windows from predicting their time derivatives. Two phases of a constraint-compatible mode give identical retained profiles at both widths. Their initial photon flux rates at a marked antinode differ by 1.30806 × 10⁻⁶ in model units. The distinct signs are physically relevant at a fixed centre. The phases are related by translation. No claim about inequivalent global spacetimes follows.

**Independent tests.** [Fig. 21](README.md#f21--what-information-survives-averaging) shows the two phases and two independent initial profiles. The [predictor](functions/window_prediction.py) takes resolved fields and the central distance measure. It receives no original endpoint values or later samples. Four extra resolved profiles are supplied at each instant. The [precision report](diagnostics/E2-resolution.csv) tests the rate, area, spatial reconstruction and both constraints. The flux and area comparisons improve, but the direct gravitational residuals still exceed the covariance corrections.

**Almost-EGS interpretation.** The [inventory](diagnostics/E2-inventory.csv) retains all 62 D18 rows per profile and width. Nine of the 45 smallness entries and the separate rank-four value are sampled. On profile B the largest sampled entry switches from the spatial quadrupole derivative to the dipole time derivative. The latter is computed from histories for diagnosis. It is unavailable to the predictors. No numerical family parameter, regional supremum, stability boundary or autonomous scale evolution has been established.

**Additional checks outside the standard build.** Repeat the two E2 profiles at 13 equally spaced times on the same 64 centres, varying one resolution at a time. Relative to 128 spatial labels, 32 angular nodes and 960 steps, the maximum absolute change in the prediction was below 5.3 × 10⁻¹⁹ at 256 labels, 5.0 × 10⁻¹⁹ at 40 angular nodes and 7.1 × 10⁻¹⁸ at 1,920 steps. A separate Cartesian component calculation rotated the axial tensors of ranks one to three along two transverse directions. The combined squared derivatives for unit longitudinal amplitude were 2, 9 and 30 to within 10⁻⁹, as used in the diagnostic.

**Failures and repairs.** A first replay grid of 192 labels did not contain the 128 requested centres. Using 256 labels restored exact matching. Direct time differentiation of the log area missed the 10⁻¹² tolerance by up to a factor of 5.49. Removing the common expansion before taking the logarithm helped but the first integration still missed the tolerance. Doubling the E2 step counts, retaining the original tolerance and checking increments independently brought the maximum derivative discrepancy below 4.28 × 10⁻¹³. Independent time differences do not measure the smallest corrected residuals reliably. The examples stay in the irrotational plane class.

**Configuration.** E1 at [a094e13](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/a094e1314a6e29de41e42244ff189686527fcf4d) reproduced 128 files. Its live figure and 369 mathematical expressions across four pages passed the rendering check. E2 adds seven files to the reference output set, bringing the total to 135. The [build](BUILD.md) runs 24 check scripts, 23 data and figure scripts and two additional audits. The previous output changes only in the P1 version heading. The preflight now checks the first review entry so that an older audit record cannot mask a stale current decision. It also rejects duplicate roadmap numbers. The objective and version convention retain their protected digests.

**Decision ahead.** Review [E1](#e1-review) and [E2](#e2-review) with the [next gate](PROJECT-PLAN.md#next-gate). Withhold later neighbouring profiles before claiming that the added information can be predicted. A reconstruction failure concerns the specified projection. It does not rule out an enlarged effective state.

## Radiation diagnostic and plan audit

**30 December 2026 · planning amendment at v1.5.0.** The maintainer requested alignment with the almost-EGS smallness argument and continuation of the work. [Sec. 2.5](VERSION_POLICY.md#25-documentation-only-amendments) applies. This decision authorises the next comparison. It leaves the scientific review of E1 and the release decision separate. The previous explicitly accepted checkpoint is D19.

| Self-consistency check | Amendment |
|---|---|
| [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) and D18 | Separate the uniform family parameter, the proposed regional maximum and a sampled subset. Record derivative ordering, missing entries and all independent hypotheses. Correct a possible inference from a single sky or a small quadrupole. |
| E1 and the conceptual diagram | Both windows act on the same solution. The old roadmap requested a map between the resolved states before establishing that one exists. Make its existence a question. |
| Dynamics and prediction | Keep the radiation momentum rate as the first observable. The derivative with respect to width already used in E1 requires endpoint information. Withhold it, test independent data and compare geometry and constraints separately. |
| Version sequence | [v1.6.0](PROJECT-PLAN.md#prediction-test) tests prediction and records measured bounds. The proposed v1.7.0 concerns the time evolution of the first missing information. No new release or change to the protected objective. |

The [plan](PROJECT-PLAN.md#radiation-smallness-at-each-length) also records the possible loss of differentiability when the largest norm changes. A decrease with width does not establish propagation along the dust flow. The signed curvature test, rotating problem, D3 control and independent RW and FL questions remain in scope. No scientific output changes in this amendment.

## E1 review

**v1.5.0 · 30 December 2026 · under review.** The maintainer accepted [D19](#d19-acceptance) and authorised the two-length investigation. E1 begins the planned scale comparison under [Sec. 2.2](VERSION_POLICY.md#22-minor-versions). The objective, numbering convention and original evolution equations are unchanged.

**Priority** Regional propagation of the almost-EGS bounds in the exact 1+3 system.

**Milestone** A single phase-space representation of the stability argument.

**Review** E1 under review. The fixed-resolution milestone was accepted at D19. The first scale comparison tests the photon momentum balance.

**Question and choices.** Can the resolved stress predict the resolved photon flux rate? The [operator](functions/proper_window.py) uses projected longitudinal parallel transport, plane symmetry and the proper volume per unit transverse coordinate area in the D4 dust frame. The two fixed full widths are one quarter and one half of the initial model wavelength. This choice and the instantaneous comparison connection are part of the experiment. They have no unique observational status.

**Result for review.** [E1](supplementary-materials/STAGE-E1-PROPER-WINDOWS.md) gives a stress covariance and an independent contribution from relative motion at the ends of the window. [Fig. 20](README.md#f20--one-radiation-field-at-two-proper-lengths) shows their different spatial dependence. At the larger width the maximum absolute photon flux rate error drops from 6.23 × 10⁻⁸ to 3.12 × 10⁻¹⁵ when the leading width term is retained. Its evaluation uses the original boundary data. Under the D18 assumptions the width term may be first order in the smallness parameter, with second-order residual correlations at these fixed lengths. The statement concerns this projected balance only.

**Checks.** The [test](tests/check_windows.py) preserves FL and homogeneous shear and keeps the D3 stress degeneracy. A manufactured relabelling initially compared different physical centres. Matching the mapped centres gave a maximum difference below 3.11 × 10⁻¹⁵. The [comparisons](diagnostics/E1-resolution.csv) cover D4 refinement, independent D18 evolution and three integration orders. Analytic onset, an amplitude check and independent time and width differences support the [reported identities](diagnostics/E1-checks.txt). The reference build has 23 checks, 22 data and plotting scripts, two further audits and 128 outputs. Live rendering is checked separately from the build.

**Limits and stopping condition.** The two means alone do not provide the width derivative. The comparison area need not evolve with the mean transverse rate. In the direct constraints numerical residuals exceed the covariance corrections. No effective constraint propagation, almost-EGS threshold, rotating extension or autonomous scale flow is inferred. The [next proposed test](PROJECT-PLAN.md#version-roadmap) withholds the underlying endpoint data. Scientific acceptance and publication are separate decisions.

## D19 acceptance

**v1.4.0 · 30 December 2026 · accepted.** The maintainer accepted [D19 at f815c235c2db23d60f004e7b7184cd72a7cfcdbb](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/f815c235c2db23d60f004e7b7184cd72a7cfcdbb) with the [scope of the review](#d19-review). This covers Fig. 19, its signed interpretation and derivation in the stated irrotational class. A clean reconstruction matched all 122 files. GitHub displayed the figure and 178 README expressions without a rendering error. The plan, D19 supplement and audit also passed the live rendering check. The conditional D18 assumptions remain in force. No release candidate or tag.

## D19 review

**v1.4.0 · 29 December 2026 · under review.** The [workshop decision](#workshop-decision) and [starting audit](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/5113a145d34f3045f9676bfbffc961c37cc3214a) precede this comparison. The signed spatial data, analytic response and reproducible projections constitute a compatible reporting and analysis extension under [Sec. 2.2](VERSION_POLICY.md#22-minor-versions). The maintainer accepted the visual design. The scientific review remains open.

**Priority** Regional propagation of the almost-EGS bounds in the exact 1+3 system.

**Milestone** A single phase-space representation of the stability argument.

**Review** D19 under review. The linked design is agreed. The comparison concerns a smooth irrotational plane solution at fixed resolution.

**Question.** How do opposite quadrupoles of equal initial norm source shear, and which conditions are lost in projection? [Fig. 19](README.md#f19--from-the-fl-orbit-to-local-departures) retains the selected camera and common expansion–quadrupole plane. The initial signs now appear on both surfaces. The [energy balance](supplementary-materials/STAGE-D19-LINKED-VIEWS.md#2-why-the-radiation-fraction-has-the-opposite-ordering) predicts the opposite ordering of the radiation fraction for these initial data. The radiation gradient is initially greatest at the two nodes. A projection on which their skies coincide hides their opposite dipole rates.

**Evidence.** The [test](tests/check_views.py) reproduces four D17 histories from all 128 sites. It checks the D2 matches, D3 geometry, D9 derivative scaling, both constraints, reflection and translation. The [signed period](outputs/D19-views.csv) retains 32 sites at 31 times. The 17 displayed tracks cover both extrema and one node. The [diagnostics](diagnostics/D19-checks.txt) give a peak density constraint residual below $`10^{-12}`$ and agreement in radiation fraction with the second D18 formulation to $`1.11\times10^{-16}`$. The initial second derivative agrees with a six-sample difference to $`1.34\times10^{-11}`$ in absolute units. This last check does not resolve the small quadratic shear work. Differentiating the fraction symbolically with the D18 principal expansion rates recovers the full expression independently, including its quadratic term.

**Limits.** D18 assumes full initial brightness control and common smooth existence. A finite set of samples cannot certify regional margins. The [D3 counterexample](supplementary-materials/STAGE-D3-REGIONAL.md) survives the projection. An almost-EGS threshold for these data, geometric instability, attraction, a rotating extension and a physical scale flow have not been established.

**Reproduction.** The isolated [reference build](BUILD.md#reference-build) reproduced all 122 outputs byte for byte with 22 checks, 21 data and plotting scripts and two further audits. Outputs include the [PDF](figures/AlmostFLRW-Linked-Views.pdf) and [PNG](figures/AlmostFLRW-Linked-Views.png). No solver, dependency or previously accepted numerical field changed. The only previous output with a new digest is the P1 version heading. The original workshop rendering remains separate. All three projections agree with its coordinates to the ten decimal places retained in display units. The revised labels were inspected in both formats. Local MathJax checks covered the README, plan and D19 supplement. Live GitHub rendering is checked separately after integration.

**Decision.** Review the comparison against [the agreed tests](PROJECT-PLAN.md#next-gate) before the proposed two-resolution experiment. No release candidate or tag.

## Workshop decision

**29 December 2026 · v1.3.0 · planning amendment.** The maintainer accepted the *AlmostFLRW-Linked-Views* design and requested clearer labels and a caption relating its two extrema to almost-EGS smallness. The [plan](PROJECT-PLAN.md#next-gate), [handoff](NEXT.md) and current policy now reflect that decision. This closes the workshop under [Sec. 2.5](VERSION_POLICY.md#25-documentation-only-amendments). The scientific comparison and any release decision remain separate.

**Audit of the starting point.** At [9a3bd14](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/9a3bd1494b5031f0a2ec69c33ae30580832c82f2) the manifest, version and scope checks passed. A fresh isolated run regenerated all 118 outputs byte for byte. The protected objective and three-part convention are unchanged. The prior handoff still asked for a choice of projection. The accepted visual design resolves that question.

**Scientific audit.** Rechecked the [four sites](outputs/D17-sites.csv) and matched [histories](outputs/D17-comparison.csv). The two extrema agree in initial energy density, expansion, zero shear and quadrupole magnitude. The longitudinal pressure deviations have opposite signs. The largest initial absolute stress gradients occur instead at the two nodes where the quadrupole vanishes. Thus neither a colour nor a local point can label the domain of the [regional estimate](supplementary-materials/STAGE-D18-BOUNDS.md). The [D3 control](outputs/D9-scaling.csv) retains FL geometry while a radiation derivative grows across the family. No change to the dynamics or accepted data is required.

**Decision to proceed.** Reconstruct the linked projections from the existing exact equations. Compare the signed trajectories and the omitted information before assessing the scope of the stability conclusion. Leave rotation beyond plane symmetry, physical coarse-graining and release approval open.

## D18 acceptance

**v1.3.0 · 29 December 2026 · accepted.** The maintainer accepted [D18 at 28a17704aaf25e50fd02e3d542e813c627a626b4](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/28a17704aaf25e50fd02e3d542e813c627a626b4). This covers the conditional result in the [original review](#d18-review). Common smooth existence, stronger initial control of the full brightness and irrotational plane symmetry remain assumptions. General rotating stability and the infrared limit remain open.

**Priority** Regional propagation of the almost-EGS bounds in the exact 1+3 system.

**Milestone** A single phase-space representation of the stability argument.

**Review** D18 accepted. The finite-time estimate assumes smooth plane solutions and small initial departures in the full brightness.

**Documentation under [Sec. 2.5](VERSION_POLICY.md#25-documentation-only-amendments).** The [README framework](README.md#conceptual-framework) separates the proposed change of physical resolution from evolution at fixed resolution. The [workshop brief](PROJECT-PLAN.md#next-gate) compares candidate readings of the accepted trajectories, including the coincident states and the exact FL control. The projection remains open. No new scientific stage, computation, figure number, candidate or tag. The 118 reference outputs are unchanged.

## D18 review

**v1.3.0 · 29 December 2026 · under review.** Proceeding from the accepted restricted comparison at [D17 at e1c1abda6e9115d694e4a98559b968525ee6555c](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/e1c1abda6e9115d694e4a98559b968525ee6555c). D18 implements the next compatible investigation under Sec. 2.2. The objective, priority, milestone and numbering convention are unchanged.

**Priority** Regional propagation of the almost-EGS bounds in the exact 1+3 system.

**Milestone** A single phase-space representation of the stability argument.

**Review** D18 under review. The finite-time estimate assumes smooth plane solutions and small initial data for the full brightness.

**Alignment.** The maintainer confirmed the exact 1+3 starting point. The [plan](PROJECT-PLAN.md#next-gate) ties the dimension question to the sufficient regional conditions and to the later display of trajectories. The [inventory](diagnostics/D18-inventory.csv) counts 52 radiation norms and ten further entries. It imposes no dimension on the state. Reconstruction and invariant barriers remain conditional questions. No release, choice of projection or coarse-graining operation follows.

**Result under review.** In [smooth plane symmetry](supplementary-materials/STAGE-D18-BOUNDS.md), the constraints remove spatial derivatives from the frame evolution. Their homogeneous propagation and transport of the full brightness yield an estimate uniform in a small family on a common regular interval. The initial norm is stronger than the assumptions in [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391). This does not prove common existence, future attraction, general rotation control or persistence from low moments alone. Retain D3 and D9 as tests of those distinctions.

**Checks.** [Symbolic identities](tests/check_window.py) cover the two angular balances, two expansion equations and three residuals. The [replay](outputs/D18-replay.csv) compares two formulations at 31 times on two grids for four amplitudes. The largest field and brightness differences were below 1.08 × 10⁻¹¹ and 3.03 × 10⁻¹¹ respectively. Both calculations use spectral discretisation. Samples cannot certify continuum bounds. The isolated build regenerated 118 outputs byte for byte with 21 checks, 20 data and plotting scripts and two further audits. Local MathJax checks covered the README, plan and D18 supplement. Only the version heading changes among previous outputs.

**Decision.** Review the independent data, derivative count and uniformity before the joint workshop. Keep the proposed two-resolution comparison separate.

## D17 review

**v1.2.0 · 29 December 2026 · under review.** Compared with the [aligned plan at a9d7f0cf0602aab01af41709fe652d1f02b23b08](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/a9d7f0cf0602aab01af41709fe652d1f02b23b08). The maintainer accepted retaining spatial information for later coarse-graining in the matched comparison. This is a compatible method under Sec. 2.2. The earlier derivative survey and the proposed angular extension remain outside this work.

**Priority** Regional propagation of the almost-EGS bounds in the exact 1+3 system.

**Milestone** A single phase-space representation of the stability argument.

**Review** D17 under review. The comparison retains spatial data for later coarse-graining.

**Interpretation clarified · 29 December 2026.** The [original comparison](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/96384b13d0e4ad8d5202dd70d7341923c9ee0765) tests the local projection before any coarse-graining. Its failure to close does not exclude a different effective phase space. The [planning clarification](PROJECT-PLAN.md#effective-phase-space-and-reconstruction) records the roles and limits of delay reconstruction, uncertainty and possible invariant barriers. Documentation only under [Sec. 2.5](VERSION_POLICY.md#25-documentation-only-amendments). The computational evidence and review status are unchanged.

**Question.** Do the [matched local variables](supplementary-materials/STAGE-D17-STATE-COMPARISON.md) determine a velocity? The [site table](outputs/D17-sites.csv) shows that equal local geometry and isotropic brightness permit different dipole rates if the stress gradient is omitted. At the two extrema, even matching the first gradient to the homogeneous case does not ensure a common later quadrupole. D3 independently retains FL geometry with an evolving octopole.

**Verification.** The [ten histories](outputs/D17-comparison.csv) cover 31 proper times per case. The [checks](diagnostics/D17-checks.txt) include the D2 shear control, stress of both signs, FL limits, the D3 phase-one [streaming control](outputs/D17-streaming.csv), all 128 D4 sites and the D5 origin. Maximum clock refinement change across the D2 observables was below 1.51 × 10⁻¹³. D4 agrees exactly with the stored eight fields. The maximum D4 balance or constraint residual was below 4.49 × 10⁻¹¹. The two electric Weyl reconstructions use the same solution. The sampled FL cancellation in D3 is checked separately from the analytic argument. The only earlier output change is the P1 version heading.

**Failed check and repair.** The first comparison failed by 0.54849 in the directional log stretches. The new recorder had retained mutable views of the evolving D4 arrays. Copying both stretches at observation time fixed the history. The test now checks the directional sum against three times local expansion at every site and sample. The original solver and tolerances are unchanged.

**Reproduction.** The isolated build regenerated 115 outputs byte for byte with 20 check scripts, 20 data and plotting scripts and the two additional audits. The control tests rejected a stale proposal, a development suffix and a mismatched approval label. Scientific acceptance remains separate.

**Limits and next decision.** These are irrotational solutions. No uniform stability claim, angular closure, smoothing operation or new phase portrait follows. The proposed [next gate](PROJECT-PLAN.md#next-gate) must distinguish an uncontrolled stress divergence from an actual growth of the geometry. Review D17 before proceeding.

## Project plan triage

**29 December 2026 · v1.1.7 · documentation only.** The maintainer accepted [D16 at 016c49d1995c288882a7529c5c2e6e48d594b067](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/016c49d1995c288882a7529c5c2e6e48d594b067). At this point the proposed roadmap awaited review.

**Priority** Regional propagation of the almost-EGS bounds in the exact 1+3 system.

**Milestone** A single phase-space representation of the stability argument.

**Review** D16 accepted. The next scientific checkpoint is proposed.

**Finding.** The objective in the early project plans, the [released plan](https://github.com/timgebbie/almost-FLRW-dynamical-system/blob/v1.0.0/PROJECT-PLAN.md) and the accepted development tree agrees. The work list gave local angular inversions and derivative estimates a succession of checkpoints without requiring a comparison of transverse trajectories. The previous next step named a new computation before identifying the missing part of that comparison. The [supplement](supplementary-materials/README.md#45-future-direction-covariant-coarse-graining-and-infrared-cosmological-dynamics) retained the time and scale questions. They were too remote from the development decisions.

**Disposition.** Keep F1–F3 as the invariant reference. Use D1–D8 for the dynamical examples, restrictions and rotation tests. Use D9–D16 to test assumptions. D3 must remain geometrically FL under the proposed comparison. D13–D14 warn against assuming a bound which already controls shear. D15–D16 supply local information only. Hold both the general fourth harmonic and the exploratory plane-family derivative survey outside the committed scientific work. Neither is a required milestone. No D17 result is adopted.

**Corrective action.** The [deliverables](PROJECT-PLAN.md#scientific-deliverables) now determine the [forward sequence](PROJECT-PLAN.md#version-roadmap). A new calculation needs a named missing estimate, an independent control and a decision it can change. Carry the state and constraints into a later resolution comparison. The RG work must supply a physical scale map. The phase-space workshop and any later release remain separate decisions.

**Existing comparison.** At both D4 anchors the [stored histories](outputs/D4-plane.csv) at positions 0 and π/4 have equal initial expansion, curvature and deceleration, zero shear, and opposite quadrupoles. At the next sample (scaled proper time 0.02) the shear signs differ, as the initial shear equation predicts. The [plan](PROJECT-PLAN.md#next-gate) uses this example to test a projection. It does not establish instability. The early D2 and D4 reference epochs differ.

**Boundary.** Only planning, status, documentation, citation wording and integrity metadata change. The exact equations, model inputs, tests, all 111 reference outputs, frozen sources, preprint and released tag are retained. This review establishes scope and provenance. It supplies no new physics proof or general stability claim. The historical sections below record status at the time of each review.

## Configuration and scope review

**v1.1.7 · 29 December 2026 · configuration correction only.** At the time of this correction, scientific acceptance extended through D15 and D16 was under review. The [v1.0.0 tag](https://github.com/timgebbie/almost-FLRW-dynamical-system/releases/tag/v1.0.0) is unchanged.

### Version reconciliation

At [the opening of D9](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/a9cb785fc7e5202bbfdc7b793611a904efb01152) the development suffix and the rule permitting it were introduced together. The implementation treated permission to continue the science as approval to change the convention. The change lacked separate review. The maintainer directed restoration of three-part checkpoint versions and reserved candidates for final evaluation just before a tag and release.

The project labels below reconcile the ledger. Cite original work by its actual commit and original identifier. The first seven reconciled labels are cross-references, never retrospective tags or claims that the historical files bore those numbers. The current correction uses v1.1.7. No original commit, archive or tag is rewritten.

| Stage | Original identifier | Reconciled label | Original checkpoint commit | Scientific status |
|---|---|---|---|---|
| D9 | `v1.1.0-dev.1` | v1.1.0 | [97e52efbe4dd2a46ac3a2931ebaded8b6c124811](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/97e52efbe4dd2a46ac3a2931ebaded8b6c124811) | Accepted |
| D10 | `v1.1.0-dev.2` | v1.1.1 | [d22a3e17ea86a2a7ff1abfd433207db14232022e](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/d22a3e17ea86a2a7ff1abfd433207db14232022e) | Accepted |
| D11 | `v1.1.0-dev.3` | v1.1.2 | [9c45dcaa0215a5123ac486454e618bad7bb13465](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/9c45dcaa0215a5123ac486454e618bad7bb13465) | Accepted |
| D12 | `v1.1.0-dev.4` | v1.1.3 | [601973cb8dff11cce63591d33c9136c748842167](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/601973cb8dff11cce63591d33c9136c748842167) | Accepted |
| D13 | `v1.1.0-dev.5` | v1.1.4 | [ab9b1600407bd4b4b54f6aa51dc015701f8bf479](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/ab9b1600407bd4b4b54f6aa51dc015701f8bf479) | Accepted |
| D14 | `v1.1.0-dev.6` | v1.1.5 | [6b6fc1175938bb92e2695572229ab39f3189ec4e](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/6b6fc1175938bb92e2695572229ab39f3189ec4e) | Accepted |
| D15 | `v1.1.0-dev.7` | v1.1.6 | [be6fec625d25ceefef487317913ef2d98f890fa6](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/be6fec625d25ceefef487317913ef2d98f890fa6) | Accepted |
| D16 | `v1.1.0-dev.8` | v1.1.7 | [bbecb9e55c8660b8d29fe9cd159f91f406549d16](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/bbecb9e55c8660b8d29fe9cd159f91f406549d16) | Under review |

### Scope review

**Priority** Regional propagation of the almost-EGS bounds in the exact 1+3 system.

**Milestone** A single phase-space representation of the stability argument.

At the correction, D16 was under review and the general fourth harmonic was deferred.

The [objective](PROJECT-PLAN.md#scientific-objective) agrees with the [released plan](https://github.com/timgebbie/almost-FLRW-dynamical-system/blob/v1.0.0/PROJECT-PLAN.md#scientific-objective). The open question is whether constraint-compatible data retain the regional bounds under evolution. [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391), Sec. III B, assumes those bounds throughout the region. D1 distinguishes an exactly isotropic distribution from FL geometry with compatible higher angular structure. Keep that distinction when interpreting a phase portrait.

| Evidence | What it supports | Limit for the main problem |
|---|---|---|
| P1–P2, signed curvature | Invariant FL trajectories and a Planck-normalised reference | Near-flatness alone leaves anisotropy and gradients unconstrained |
| D1–D5 | [Restricted evolution](supplementary-materials/STAGE-D4-PLANE.md) with stress feedback and [an exact obstruction](supplementary-materials/STAGE-D3-REGIONAL.md) | In D3 the octopole third derivative grows across a high-frequency family while the stress stays FL. The geometry remains FL |
| D6–D8 | Tilted data, a vector first variation, stretching and [two propagated relations](supplementary-materials/STAGE-D8-ABSORPTION.md) | The conditional rotation comparison does not propagate the full set of constraints |
| D9–D12 | [Derivative threshold](supplementary-materials/STAGE-D9-OCTOPOLE.md) and characteristic transport | Additional regularity of the data and geometry enters the estimates |
| D13–D14 | [Circularity test](supplementary-materials/STAGE-D13-THIRD.md#4-independent-smallness-audit) for directional redshift | Small local directional residual already controls shear. A proposed propagation proof must avoid assuming its conclusion |
| D15–D16 | Local loss and recovery of shear information for a positive cubic sky | Projected derivatives are supplied at one event. Even a uniform angular inverse gives no independent evolution estimate |

The maintainer selected a single phase-space representation of the stability argument as the major milestone. The design is reserved for joint review at that gate. The proposed generalisation to arbitrary fourth harmonics is deferred. It had displaced the dynamical question in the handoff. Retain it as an optional diagnostic if a missing estimate calls for it. [The next study](PROJECT-PLAN.md#next-gate) returns to the normalised quantities and geometric response. Stages E and F remain future work. No new source, global slicing or perturbation scheme is introduced.

### Integrity and limitations

Compared the manifest blobs on GitHub at the release and all eight original checkpoint commits with the local manifests and verified their listed files. All nine matched. The original scientific objective, all released functions, numerical configurations and tests are intact in D16. Of the 65 released reference outputs, 64 are byte-identical and one differs in the P1 version heading.

Compared with the original D16 snapshot, the correction leaves all functions, numerical inputs, figure generators, figures, numerical tables, source fingerprints and manuscript files unchanged. Four of 111 reference outputs have version-only changes on line one (P1, D9, D10, D11). The three D9–D11 test scripts differ only in the report labels. All other reference outputs match. The [build](BUILD.md) regenerates the corrected set and checks it byte for byte.

On the first browser pass all 146 README expressions rendered. GitHub rejected the variance macro in the P2 section of the project plan. The follow-up uses upright letters for the same variance. The equation and all calculation inputs are unchanged.

This audit tests provenance, computational repeatability and the scope of the claims. It does not independently prove every equation. The rotating Weyl terms in D1 retain their original transcription qualification. General nonlinear stability remains open. The [control check](scripts/check_control.py) detects a changed objective, convention or inconsistent live status. Scientific decisions still require review.

## D16 review

**v1.1.7 · 29 December 2026 · subsequently accepted.** Comparison with the accepted [D15 at be6fec625d25ceefef487317913ef2d98f890fa6](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/be6fec625d25ceefef487317913ef2d98f890fa6). The v1.0.0 tag remains at da8a99e. GitHub rendered 141 README and 66 supplementary expressions at D15.

### Current situation

The [angular calculation](supplementary-materials/STAGE-D16-LOG-RANKS.md) uses the spatial Frobenius norm and uniform angular RMS. It accounts for the two missing diagonal modes at seven and the three missing off-diagonal modes at −10.5. Symbolic integration gives sharp uniform smallest singular values of 0.33574 for ranks two and four and 0.97748 with rank six added. [Fig. 18](figures/Log-ranks-panel.png) distinguishes the individual gains from the minimum across all five directions.

**Verification.** The [direct projection](outputs/D16-ranks.csv) used 185 signed amplitudes, 12 and 24 polar nodes and twice as many azimuths. The maximum resolution change was below 3.376 × 10⁻¹⁴. Both singular quadrupole solves were rejected. The [48 local trials](outputs/D16-local.csv) include eight orientations, both degeneracies and the isotropic control on each grid. Maximum shear errors were below 2.816 × 10⁻¹⁴ for two ranks and 1.697 × 10⁻¹⁴ for three. Omitting rotation left a residual as large as 13.4011 in test units. Orthogonality protected the cubic shear estimate.

**Scope.** The [checks](diagnostics/D16-checks.txt) concern a local inverse. The regional derivative data, propagation of the coupled constraints and nonlinear almost-EGS stability remain open. The normalised formulation of [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) stays primary.

**Reproduction.** Nineteen check scripts, twenty generation scripts and two additional audits reproduced all 111 outputs byte for byte. Only the P1 version heading changed among earlier outputs. The stable release, draft and frozen sources remain unchanged.

### Future situation

The original D17 proposal concerned ranks two and six for a general fourth harmonic. It is deferred by the [scope review](#scope-review).

## D15 review

**v1.1.6 · 29 December 2026 · accepted.** Comparison with the accepted [D14 at 6b6fc1175938bb92e2695572229ab39f3189ec4e](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/6b6fc1175938bb92e2695572229ab39f3189ec4e). The stable v1.0.0 tag remains at da8a99e. GitHub rendered 136 README and 63 supplementary expressions at D14.

### Current situation

The [received log brightness](supplementary-materials/STAGE-D15-LOG-BRIGHTNESS.md) needs no incoming section. Its quadrupole removes the density gradient but requires its own inverse bound. The [cubic family](outputs/D15-cubic.csv) extends the angular pattern of [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391), Sec. VI. Its positive, homogeneous sky is compatible with flat FL dynamics. At amplitude seven the log shear operator has two zero eigenvalues while the ordinary shear operator has minimum eigenvalue 0.42198 and analytic lower bound one third. This is a property of the projection.

**Checks.** Two local diagonal unit shear inputs at that amplitude gave log quadrupole rate norms below 1.044 × 10⁻¹⁴. The ordinary rates had norm 0.42198. The [24 regular local examples](outputs/D15-local.csv) at two resolutions recovered the input shear within 6.263 × 10⁻¹⁴ in the coupled inversion and 4.880 × 10⁻¹⁴ in the log inversion. Suppressing the log rotation term raised the maximum error to 0.4224 in test units. These are prescribed local data. The exact homogeneous FL example itself has vanishing shear.

**Limits of the comparison.** [Fig. 17](figures/Log-brightness-panel.png) shows the two zero modes and the [induced quadrupoles](outputs/D15-mixing.csv). Smallness of the first three angular ranks alone does not transfer in either direction. The [floor test](outputs/D15-floor.csv) isolates unbounded sensitivity of a log derivative as brightness tends to zero. The normalised variables of [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) remain primary.

**Resolution.** The initial 32 and 64 polar node comparison failed the 2 × 10⁻⁹ criterion in the axial log example, with a change of 1.742 × 10⁻⁸. Increasing the grids to 48 and 96 polar nodes with twice as many azimuths reduced the maximum change across the compared tables to 1.096 × 10⁻¹¹ or less. The tolerance was unchanged.

**Reproduction.** The [reference build](BUILD.md) ran eighteen check scripts, nineteen generation scripts and two additional audits. All 106 outputs matched byte for byte. The P1 version heading is the only change to earlier outputs. The release, manuscript and frozen sources remain unchanged.

### Future situation

D16 should determine where the missing log shear components enter the higher angular projections. The coupled Ricci and Bianchi constraints and nonlinear almost-EGS stability remain open.

## D14 review

**v1.1.5 · 29 December 2026 · accepted.** Comparison with the accepted [D13 at ab9b1600407bd4b4b54f6aa51dc015701f8bf479](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/ab9b1600407bd4b4b54f6aa51dc015701f8bf479). The stable v1.0.0 tag remains at da8a99e. GitHub rendered 129 README and 90 supplementary expressions at D13.

### Current situation

The [integrated residual calculation](supplementary-materials/STAGE-D14-RESIDUAL.md) answers the question raised by D13. Under bounded rotation the D10 regional smallness hypothesis on the directional log residual already controls the shear through first order in the derivatives of that residual. The exact forcing contains the rotation commutator. A symmetry axis can make it zero. The result requires a consistent incoming section and a uniform inverse margin. Neither a single sky nor a sliding integration window supplies those hypotheses.

**Angular tests.** Direct angular differentiation, the weak form and the rank-four decomposition agreed within 8.575 × 10⁻¹⁵ on 32 prescribed fields at two resolutions. The positive branch rejects nonpositive test matrices. [Fig. 16](figures/Residual-panel.png) includes [40 algebraic cases](outputs/D14-spin.csv) with two alignments and two rotation laws. The rapidly increasing rate tests the need to control the product. It lies outside the uniformly bounded rotation hypothesis.

**Ray tests.** In the [rotating geodesic frame](outputs/D14-rays.csv) both tilts and 40 offsets at two resolutions recovered the reference shear to within 3.357 × 10⁻¹³ at the finer step. The smallest sampled eigenvalue was 0.49984. Suppressing rotation raised the peak error to 0.05214, suppressing shear drift to 0.00609. These numbers are specific to a flat test frame with shear norm 0.09443.

**Coupled control.** The [D2 comparison](outputs/D14-bianchi.csv) has 726 rows over three initial shears and two sky resolutions. The maximum error against the second integration was below 8.866 × 10⁻¹⁵. The initial residual vanishes in all three cases. Its derivative distinguishes the three shears. The model is homogeneous and irrotational.

**Reproduction.** The [reference build](BUILD.md) ran seventeen check scripts, eighteen generation scripts and two additional audits. All 99 outputs matched byte for byte. Among the earlier 93 outputs only the P1 heading changed. The manuscript, frozen sources and release are unchanged.

### Future situation

D15 should compare the logarithmic and normalised moments of a positive received sky. An independent estimate on the radiation data, propagation of the remaining constraints and nonlinear almost-EGS stability remain open.

## D13 review

**v1.1.4 · 29 December 2026 · accepted.** Comparison with the accepted [D12 at 601973cb8dff11cce63591d33c9136c748842167](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/601973cb8dff11cce63591d33c9136c748842167). The v1.0.0 tag remains at da8a99e. GitHub rendered 120 README and 85 supplementary expressions at D12.

### Current situation

The [third variation](supplementary-materials/STAGE-D13-THIRD.md) gives the last of the three conditional entry map bounds in D10. It requires regular geometry, finite flight lengths, transverse sections and control of the receiving frames. The radiation hypotheses remain independent obligations.

**Tests.** [Fig. 15](figures/Third-panel.png) shows the [FL entry test](outputs/D13-entry.csv) and the manufactured sky. The maximum FL error across 121 cosines fell from 1.676 × 10⁻⁵ to 6.795 × 10⁻⁸ or less. The [rotating frame](outputs/D13-rays.csv) tests eight rays and all six derivative orders at three steps. The finest maximum component error was below 7.932 × 10⁻⁹. The direction and adjacent swap residuals were below 3.331 × 10⁻¹⁶. Individual differences can reach a round-off floor. These comparisons test endpoints in two restricted settings. They do not integrate the general third-order curved-spacetime system.

**Moving entry.** The integral and endpoint log redshift derivatives agreed within 5.552 × 10⁻¹⁷ in the rotating test. Omitting the lower-limit terms changed the result by up to 0.4042. The third shift term alone reached 0.1158 in these units.

**Smallness audit.** A common factor drops out of the normalised sky. The [24 prescribed residuals](outputs/D13-sky.csv) show that amplitude alone cannot guarantee third derivative smallness. The local residual integrand already contains shear in its quadrupole. Two quadratures recovered its coefficient on five independent tensors with component errors below 1.666 × 10⁻¹⁵. Assuming this integrand small to infer small shear would be circular.

**Reproduction.** The [reference build](BUILD.md) ran sixteen check scripts, seventeen generation scripts and two additional audits. All 93 outputs matched byte for byte. The P1 version heading is the only change to the earlier 87 outputs. The stable release, manuscript and frozen sources remain unchanged.

### Future situation

D14 should examine how the regional derivatives of the integrated directional residual constrain shear. Include angular transport and the section dependence. The audit leaves general almost-EGS stability and the remaining coupled constraints open.

## D12 review

**v1.1.3 · 28 December 2026 · accepted.** Comparison with the accepted [D11 at 9c45dcaa0215a5123ac486454e618bad7bb13465](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/9c45dcaa0215a5123ac486454e618bad7bb13465). The v1.0.0 tag remains at da8a99e.

### Current situation

The [second variation](supplementary-materials/STAGE-D12-SECOND.md) retains the projected curvature gradient, spacetime curvature and the changing flight length. At entry the direction commutator acts on the actual displacements along the section. The scalar log redshift is symmetric under exchange of the parameters. Symmetry alone would miss a common boundary error.

**Tests.** The tests behind [Fig. 14](figures/Second-panel.png) compare independent intersections at two difference steps. The circles show the finer step. The [FL control](outputs/D12-entry.csv) checks nine ordered pairs at 121 direction cosines. The maximum absolute error across position, time and logarithmic redshift was 2.767 × 10⁻⁸ or less. In the [rotating frame](outputs/D12-rays.csv) the largest component error over 24 pairs tested in both orders fell from 5.579 × 10⁻⁹ to 3.239 × 10⁻¹⁰. The symmetry, crossing and commutator residuals were below 1.627 × 10⁻¹⁴. The [checks](diagnostics/D12-checks.txt) also test the twice differentiated unit direction constraint.

**Sensitivity and scope.** The largest change from suppressing the curvature gradient was 0.01182. The largest redshift boundary correction was 0.05672. These figures depend on the test frame and units. The flat kinematic test exercises changing rest spaces with zero spacetime curvature. The curved FL section tests the reduced endpoint formula. A general self-gravitating rotating solution remains outside these controls.

**Reproduction.** The [reference build](BUILD.md) ran fifteen check scripts, sixteen generation scripts and two additional audits. All 87 outputs matched byte for byte. Among the earlier 82 outputs only the P1 version heading changed. The release, manuscript and frozen sources are unchanged.

### Future situation

D13 should track the third variation and compare permutations. The conditional second derivative estimate assumes bounds on the kinematics through order two and on projected curvature through order one. It does not establish the independent smallness of the brightness residual, propagate all remaining constraints or prove nonlinear almost-EGS stability.

## D11 review

**v1.1.2 · 28 December 2026 · accepted.** Comparison with the accepted [D10 at d22a3e17ea86a2a7ff1abfd433207db14232022e](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/d22a3e17ea86a2a7ff1abfd433207db14232022e). The stable v1.0.0 tag remains at da8a99e. GitHub rendered 110 README and 109 supplementary expressions at D10.

### Current situation

The [first variation](supplementary-materials/STAGE-D11-VARIATION.md) follows neighbouring photons in one geodesic dust frame. It retains the time component of separation, the projected curvature and the variation of the entry parameter. The positive comparison bounds a first derivative given independent geometric and transverse margins. It does not supply the third derivative or the small directional redshift required in D10.

**Tests.** [Fig. 13](figures/Variation-panel.png) includes the D10 crossing derivative. Three variations at each of 121 direction cosines agreed with independent intersections to 2.622 × 10⁻¹². In the flat kinematic control, [24 variations](outputs/D11-rays.csv) of receiving direction, position and time agreed with directly intersected null lines to 2.093 × 10⁻¹² across two difference steps. The largest tangency, projection or null pairing residual was 5.196 × 10⁻¹⁴. The 128 local comparison tests sample the norm algebra.

**Negative controls.** Suppressing the projected curvature raised the peak error to 0.03165. The largest absolute redshift endpoint correction was 0.3885 in the chosen units. Neither number is an observational estimate. In the independent [angular test](outputs/D11-sky.csv), a common rotation preserved rank while the direction-dependent map generated an octopole. Doubling both sky resolutions changed that projection by less than 3 × 10⁻¹⁶. The manufactured map does not follow from dust vorticity alone.

**Reproduction.** The [reference build](BUILD.md) ran fourteen checks, fifteen generation scripts and two additional audits. All 82 outputs matched byte for byte. The D10 comparison changed only the P1 version heading among the earlier 76 outputs. The release notes, manuscript, frozen sources and earlier figures remain unchanged. No hosted CI or formal proof claim.

### Future situation

D12 should differentiate the ray equations and the entry condition again. Test independent second variations and track curvature gradients. General nonlinear stability and the remaining constraints require further work.

## D10 review

**v1.1.1 · 28 December 2026 · accepted.** Comparison with the accepted [D9 at 97e52efbe4dd2a46ac3a2931ebaded8b6c124811](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/97e52efbe4dd2a46ac3a2931ebaded8b6c124811). The stable v1.0.0 tag remains at da8a99e. GitHub rendered 106 README and 102 supplementary expressions on the accepted D9 revision.

### Current situation

The [full-sky estimate](supplementary-materials/STAGE-D10-CHARACTERISTICS.md) uses the projected geodesic dust equations. It requires regular transverse entry, bounded derivatives of the entry map, a controlled directional redshift residual and a positive received mean. A nonconstant reference sky must retain its low-rank cancellation along the flow. The conditional argument avoids differentiating the moment flux four times. It leaves geometric regularity and constraint propagation open.

**Exact control.** [Fig. 12](figures/Characteristics-panel.png) shows the curved incoming section and the transported octopole. A finite fourth moment leaves the lower projections unchanged in this family. At 121 phases the largest absolute difference from the Bessel kernel was 3.233 × 10⁻¹⁵. The [ordered comparison](outputs/D10-ordered.csv) covers twelve modes and all fifteen words through degree three in the longitudinal and time operators. The largest error after division by mode to the derivative order was 2.343 × 10⁻¹⁸ per unit input amplitude. Both calculations use the same Planck-projected scale factor. This is a test of differentiation and projection, not a second integration of the background.

**Failures and limits.** The first angular slope prediction omitted the direct derivative of the fourth-degree harmonic. It predicted −0.101587 instead of +0.126984. Including the tangential derivative gives the two exact averages in Sec. 5 and agrees with the numerical test at the original tolerance. The angular map and redshift weighting are manufactured controls. The [128 scalar tests](diagnostics/D10-checks.txt) check the derivative arithmetic on two rays. They do not certify a general flow.

**Configuration.** The first rebuild compared the original legend with a shortened legend introduced during the run. Only the two Fig. 12 files differed. The fixed tree reproduced all 76 outputs byte for byte with thirteen check scripts, fourteen generation scripts and two further audits. Of the 70 D9 files, only the P1 version heading changes. The [build](BUILD.md) uses the existing fourteen pins. Hosted CI and formal certification are outside this check.

### Future situation

Derive a first projected variation in the physical frame and check it on the curved entry geometry. Bounds on the variation and directional redshift must be established independently of the desired almost-EGS conclusion. Preserve the distinction between a rotation of the sky and genuine transfer across ranks.

## D9 review

**v1.1.0 · 28 December 2026 · accepted.** The published baseline is [v1.0.0](https://github.com/timgebbie/almost-FLRW-dynamical-system/releases/tag/v1.0.0) at [da8a99ed4494786e18e060fbec30714d86005ddd](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/da8a99ed4494786e18e060fbec30714d86005ddd). The stable tag and main agreed before this extension. The stable README rendered all 102 expressions on GitHub.

### Current situation

The [derivation](supplementary-materials/STAGE-D9-OCTOPOLE.md) starts from [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) Eq. (21). The rank-four flux, shear coupling to rank five and projected curvature prevent closure at the octopole. Direct skew actions preserve the norm. Spatial derivatives of the rotation tensor remain. The sufficient estimate for ordered words requires independent source and coefficient bounds.

[Fig. 11](figures/Octopole-panel.png) uses the exact D3 sky and a common smallness parameter. The intermediate amplitude gives bounded third derivatives that fail the required order despite small rank-four derivatives through degree two. The sharp amplitude threshold applies to this family alone. The stress and geometry remain FL.

**Evidence.** The [test](tests/check_octopole.py) checks 24 manufactured local skies, including pure rotation and shear. The largest component residual was 1.561 × 10⁻¹⁵. It verifies a positive analytic lower bound for the kernel derivative divided by phase cubed. A separate rank-four projection checks the sign. Integrated flux agrees with the kernel at 201 phases. [Twelve modes](outputs/D9-scaling.csv) compare three amplitudes. The [diagnostics](diagnostics/D9-checks.txt) report the residuals. These checks do not evolve an arbitrary rotating region.

**Reproduction.** Twelve check scripts, thirteen generation scripts and two additional audits reproduce 70 reference files. The only change to a previous output is the P1 version heading. The v1.0.0 release documents, all earlier figures, the historical TeX draft and frozen sources are retained. Local MathJax rendered 106 README and 102 D9 expressions. On [the first D9 commit](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/a9cb785fc7e5202bbfdc7b793611a904efb01152) GitHub rendered all 106 README expressions but treated six inline expressions in the supplement as ordinary Markdown. The supplement now uses the README inline delimiters. The calculation and figure are unchanged. No hosted CI or formal proof is claimed.

### Future situation

Test a sufficient characteristic estimate against each D9 family. Track angular and horizontal derivatives of the photon flow and redshift. Retain the open constraint propagation and nonlinear stability questions.

## Release review

**v1.0.0 · 28 December 2026.** The maintainer accepted [RC1](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/64fbc0771ec70ffb99814097df9852fe260b6c66) and authorised the tag and release. [Scope](RELEASE-NOTES.md) · [Version policy](VERSION_POLICY.md#13-current-and-future-situation) · [Reproduce](BUILD.md#reference-build).

### Current situation

The accepted science runs through D8. The FL equilibrium results are internal to the invariant subset. The rotation estimates require regional hypotheses, and the D3 example obstructs a uniform estimate from initial low moments alone. The [claim table](#claim-status) identifies the exact and conditional statements.

The code, model inputs, manuscript and figure scripts are unchanged from RC1. Of the 65 reference files, only the P1 version heading changes. The reference build uses Python 3.12.16, fourteen pinned packages, eleven check scripts and two further audits. The [distribution review](RELEASE-READINESS.md) separates the private papers from the curated archive.

### Style and version audit

The [Lean handoff](https://github.com/timgebbie/frame-covariant-cmb-lean/blob/f62ceba4e37bde37087ab92f04a4870dfbd6f35d/NEXT.md) and its [version policy](https://github.com/timgebbie/frame-covariant-cmb-lean/blob/f62ceba4e37bde37087ab92f04a4870dfbd6f35d/VERSION_POLICY.md) provide the reporting convention. The [reproducibility README](https://github.com/timgebbie/frame-covariant-cmb-reproducibility/blob/00a39f8d9fa6c09b483bc428173e7a458942481e/README.md) separates software, supplement and manuscript identities.

Completed D1–D8 results now sit in the current record. The future sections identify the remaining estimates. The version policy records the accepted candidate and the separate authority for public distribution. The README retains the FL and RW distinction, the figure order and the scientific boundary. The unused visual reference was removed from all three current documents. Earlier audit evidence is retained.

### Future situation

The next calculation must derive a sufficient bound for the ordered octopole derivatives or identify the missing terms. Test the proposed conditions against D3 before extending the numerical study. Propagation of the remaining constraints and a general nonlinear almost-EGS stability theorem remain open.

## Candidate review

**v1.0.0-rc.1 · 28 December 2026 · accepted.** The maintainer accepted [D8](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/23e277d1aac00bbfefb1dbc019d3c997bdeba64c). [Release notes](RELEASE-NOTES.md) delimit the scientific scope. The [claim table](#claim-status) and prior qualifications remain applicable.

**Source and results.** Functions, model parameters, scientific tests, figure scripts and historical TeX sources are unchanged. The complete run rebuilt the 65 reference files in empty output directories. The D8 comparison changed only the P1 version heading. The embedding audit is an additional consistency check. The earlier P2 pilot retains its original numerical shortcomings.

**Environment and checks.** A fresh CPython 3.12.16 virtual environment passed the dependency check and [reconstruction](scripts/reproduce.py) with the [14 package pins](requirements-lock.txt). The verifier now checks both the expected and actual inventories. The [software citation](CITATION.cff) passed CFF 1.2.0 validation. The README was checked with local MathJax. Live rendering and a hosted CI run are unverified.

**Authority.** The maintainer approved MIT for original Python code only. Project text and figures are reserved. The [public disclosure review](RELEASE-READINESS.md) remains separate from scientific acceptance. The candidate is untagged.

## D8 review

**v0.13.0 · accepted · 28 December 2026.** [D7 accepted baseline](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/6d8fac2a5d33b4af0444b15059ecee688d72fb1e). The physical question is whether controlling rotation suffices to propagate almost-EGS regularity.

**Derivation.** [D8 Secs. 1–2](supplementary-materials/STAGE-D8-ABSORPTION.md) use geodesic dust and smooth fields. Lie transport of a horizontal two-form propagates the curl residual. The spatial volume equation gives the divergence law. The second ordered derivative estimate still requires independent curvature and kinematic bounds.

**Counterexample.** In the [D3 family](supplementary-materials/STAGE-D3-REGIONAL.md) the comparison matrix vanishes. Its third octopole derivative is unbounded across the family. [F10](figures/Absorption-panel.png) separates this exact example from the synthetic comparison grid.

**Checks.** All eleven check scripts passed, including [D8](diagnostics/D8-checks.txt). The optional D7 embedding audit passed separately. The matrix tests cover 8,181 synthetic inputs. The prescribed transport history checks signs and volume factors. It is independent of the algebraic comparison. Neither test solves the full Einstein–radiation problem. Prior live GitHub rendering attempts reached a signed-out 404. Browser review is deferred by the maintainer. No CI or formal proof claim.

**Release checks.** [Proposed scope](RELEASE-READINESS.md). The first isolated regeneration differed in three P1 PDFs solely in creation times. The exporters now omit those timestamps. The prior and revised pages rasterised identically. A [fresh build from inputs](scripts/reproduce.py) regenerated 65 files byte for byte, including the earlier P2 pilot. Python 3.12.16 and the pinned direct dependencies were used in the same environment. No authenticated network clone was attempted. The unchanged P1 template compiled with Tectonic 0.17.0 and BibTeX. It has underfull lines and a separate figure page. It predates the P2 results. The initial local math check lacked AMS support. Loading that extension allowed all 103 README and 76 D8 expressions to render locally.

## Claim status

| Claim | Status | Evidence and outstanding work |
|---|---|---|
| Two-length radiation inventory | [E7 under review](#e7-review) | Conditional inheritance from the strong D18 data in the physical central frame. |
| Projected velocities | [E7 under review](#e7-review) | The E4 local quadrupole and E6 resolved shear give distinct tangents for equal projected states. |
| Proper-window numerical domain | [v1.10.1 maintenance](#maintenance-review) | Invalid inputs and non-finite results are rejected in the tested cases. Valid reference values are unchanged. |
| Mixed longitudinal dipole derivatives | [E6 under review](#e6-review) | Conditional finite-time control. Equal mean profiles can conceal different mixed derivatives at a node. |
| Third time derivative of the resolved longitudinal dipole | [E5 accepted](#e5-acceptance) | Conditional bound on a common interval under D18 hypotheses. |
| Stress response and third dipole derivative | [E4 accepted](#e4-acceptance) | A spatial octopole derivative controls an initial component. |
| Evolution of the flux response | [E3 accepted](#e3-acceptance) | A hidden stress changes the rate at fixed initial flux response. |
| Resolved prediction and radiation norms | [E2 accepted](#e1-and-e2-acceptance) | Opposite rates are possible at equal retained profiles. Nine smallness entries sampled. |
| Proper-window comparison | [E1 accepted](#e1-and-e2-acceptance) | Endpoint information explains the leading flux rate correction. Closure remains open. |
| Linked projections | [D19 accepted](#d19-acceptance) | Signed pressure and its gradient have different roles. The mesh gives no boundary of the almost-EGS region. |
| Regional persistence | [Accepted conditional plane estimate](#d18-acceptance) | [D18](#d18-review) requires stronger data and common smooth existence. |
| Common local state | Accepted restricted comparison | [D17](#d17-review) identifies the missing stress gradient. Closure remains open. |
| Higher angular ranks | Accepted cubic estimate | [D16](supplementary-materials/STAGE-D16-LOG-RANKS.md) and [checks](diagnostics/D16-checks.txt) |
| Log brightness and shear | Accepted projection comparison | [D15](supplementary-materials/STAGE-D15-LOG-BRIGHTNESS.md) and [checks](diagnostics/D15-checks.txt) |
| Integrated residual and shear | Accepted conditional estimate | [D14](supplementary-materials/STAGE-D14-RESIDUAL.md) and [checks](diagnostics/D14-checks.txt) |
| Ordered third variations | Accepted conditional estimate | [D13](supplementary-materials/STAGE-D13-THIRD.md) and [checks](diagnostics/D13-checks.txt) |
| Ordered second variations | Accepted conditional estimate | [D12](supplementary-materials/STAGE-D12-SECOND.md) and [checks](diagnostics/D12-checks.txt) |
| Projected first variation | Accepted conditional estimate | [D11](supplementary-materials/STAGE-D11-VARIATION.md) and [checks](diagnostics/D11-checks.txt) |
| Transported brightness | Accepted conditional estimate | [D10](supplementary-materials/STAGE-D10-CHARACTERISTICS.md) and [sky projection](outputs/D10-sky.csv) |
| Rank-three brightness equation | Accepted checkpoint | [Independent projection](diagnostics/D9-checks.txt) and [derivation](supplementary-materials/STAGE-D9-OCTOPOLE.md) |
| Third octopole derivatives | Conditional | [Sharp scaling in the D3 family](figures/Octopole-panel.png). Full brightness and geometry estimates remain open. |
| Curl and divergence transport | Derived under stated hypotheses | [Sec. 1](supplementary-materials/STAGE-D8-ABSORPTION.md#1-the-dust-frame) and [algebra checks](tests/check_absorption.py) |
| Uniform rotation regularity | Conditional | Sec. 2 requires bounds on derivatives of the expansion tensor and connection curvature |
| Comparison threshold | Algebra checked | [Eq. (14) calculator](functions/absorption.py) requires independent inverse and redshift controls |
| Propagation of radiation smallness from initial low moments alone | Fails uniformly | [D3 streaming test](diagnostics/D3-checks.txt) |
| Full rotating almost-EGS stability | Open | Radiation regularity and the other constraint propagation equations remain outstanding |

## Audit index

[Reading guide](#figure-and-equation-guide) · [Curvature and matter](#classical-curvature-and-matter-growth) · [History comparison](#history-comparison) · [v1.11.0 review](#e7-review) · [Planning review](#planning-review) · [v1.10.1 maintenance](#maintenance-review) · [v1.10.0 review](#e6-review) · [E5 acceptance](#e5-acceptance) · [v1.9.0 review](#e5-review) · [E4 acceptance](#e4-acceptance) · [Figure audit](#physics-and-figure-audit) · [v1.8.0 review](#e4-review) · [E3 acceptance](#e3-acceptance) · [Source amendment](#source-amendment-for-stages-e-and-f) · [v1.7.0 review](#e3-review) · [E1 and E2 acceptance](#e1-and-e2-acceptance) · [v1.6.0 review](#e2-review) · [Radiation diagnostic and plan audit](#radiation-diagnostic-and-plan-audit) · [v1.5.0 review](#e1-review) · [v1.4.0 acceptance](#d19-acceptance) · [v1.4.0 review](#d19-review) · [Workshop decision](#workshop-decision) · [v1.3.0 acceptance](#d18-acceptance) · [v1.3.0 review](#d18-review) · [v1.2.0](#d17-review) · [Plan triage](#project-plan-triage) · [Configuration correction](#configuration-and-scope-review) · [v1.1.7](#d16-review) · [v1.1.6](#d15-review) · [v1.1.5](#d14-review) · [v1.1.4](#d13-review) · [v1.1.3](#d12-review) · [v1.1.2](#d11-review) · [v1.1.1](#d10-review) · [v1.1.0](#d9-review) · [v1.0.0](#release-review) · [v1.0.0-rc.1](#candidate-review) · [v0.13.0](#d8-review) · [v0.12.0](#review-v0-12-0) · [v0.11.0](#review-v0-11-0) · [v0.10.0](#review-v0-10-0) · [v0.9.0](#review-v0-9-0) · [v0.8.0](#review-v0-8-0) · [v0.7.0](#review-v0-7-0) · [v0.6.0](#review-v0-6-0) · [v0.5.1](#review-v0-5-1) · [v0.5.0](#review-v0-5-0) · [v0.4.0](#review-v0-4-0) · [v0.3.3](#review-v0-3-3)

---

<a id="review-v0-12-0"></a>

# D7 audit — v0.12.0 accepted · 28 December 2026

Accepted [D6 integration](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/da449f327d2655c178febe9130e4ffdaaa0ad41d). The [exact estimate](supplementary-materials/STAGE-D7-STRETCH.md) uses geodesic dust. A shear bound is sufficient for physical dilution. The regional assumptions in [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) remain conditional.

- [Checks](diagnostics/D7-checks.txt) verify zero self-stretching and the signed mixed contraction. Dust shear reconstructed from the D6 electric Weyl and radiation histories agrees within 5.5e-14. This is a shared-source check. [Fig. 9](figures/Stretch-panel.png) uses phase labels and no global time foliation.
- The two-mode response omits full induced matter, Weyl and radiation evolution. Scalar and PSTF sources have been checked only at the origin. The separate embedding audit found initial Hamiltonian and momentum residuals below 4.5e-15 and 2.7e-16 respectively.
- All ten check scripts passed. D1–D6 numerical records are retained. The P1 heading follows VERSION. No stable release or tag.

---

<a id="review-v0-11-0"></a>

# D6 audit — v0.11.0 accepted · 28 December 2026

Accepted [D5 on main](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/ebd17860141206591f516aaa8eef5840f71be70b). The exact initial-data calculation and the linear evolution have different scopes.

- [Initial data](supplementary-materials/STAGE-D6-VECTOR.md) use a periodic transverse tilt with normal-isotropic photons. The Hamiltonian identity was checked symbolically. Fourier differentiation checks momentum and the initial physical vorticity. Across 32 inputs, maximum initial constraint residuals are below 3.6e-15.
- [Vector tests](diagnostics/D6-checks.txt) include 128 main integrations and 16 derivative repeats. Both formulations share the angular system. Dust-frame residuals share a constraint identity. These checks do not constitute independent physical validation or a second nonlinear code.
- [Order inventory](diagnostics/D6-words.csv) includes each temporal and spatial ordering. The [416 measured coefficients](diagnostics/D6-ordered.csv) are linear vector components. The rotating absorption condition in [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) remains unmeasured. No finite-amplitude growth inference is possible here.
- [Fig. 8](figures/Tilted-vector-panel.png) inspected. Projections and signed phase conventions are specified. Early data remain a toy. Existing D1–D5 numerical files preserved apart from the P1 version heading. The APS P1 source is unchanged.
- Next derive the nonlinear terms and test for symmetry cancellations before attributing any instability to shear stretching. No release or tag.

---

<a id="review-v0-10-0"></a>

# Project audit — v0.10.0 · D5 · 28 December 2026

**Decision.** D5 is accepted as a finite, plane-symmetric regularity study. The evidence supports passive rotational damping on these backgrounds. Nonlinear almost-EGS stability for general rotating solutions remains open. Retain the baseline [D4 on main](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/c3f9bb2b3796d82c608a2fc800b6e4ac7d30e1d3).

## What the figures establish

| Figure | Physical question | Audit finding |
|---|---|---|
| F1 and [F1b](figures/FL-invariant-faces.png) | How do FL histories fit together? | F1 pairs the constraint geometry with trajectories. F1b now resolves all four invariant faces and direction of increasing scale factor. The three-dimensional projection can obscure crossings. The four faces resolve boundary membership. |
| F2 and F3 | How do acceleration and signed curvature evolve? | Time histories and independent near-flat sensitivity support the benchmark. Neither establishes transverse stability. |
| F4 | Does shear decay imply isotropic radiation? | Separate geometry and distribution diagnostics answer this within Bianchi I. Different axis scales require care. |
| F5 | Can low initial derivatives suffice? | Exact counterexample with isotropic stress. It concerns loss of uniform estimates across a family and leaves the FL geometry intact. |
| F6 | Does pressure generate spatial geometry? | Local response in two independent domains, with different physical scales. The coarse early grid failure remains recorded. |
| [F7](figures/Regularity-panel.png) | Can a positive margin coexist with increasing gradients? | Yes. Directed trajectories in the pressure–shear projection accompany a derivative comparison, slice minimum and two measures of rotational gain. These projected orbits cannot define a closed phase flow. |

**Visual requirement.** The supplied photograph reproduces the organisation of [Ehlers & Rindler (1989), Fig. 2](https://adsabs.harvard.edu/pdf/1989MNRAS.238..503E). The new plot evaluates the exact P1 flow independently. Since each density derivative is proportional to that density, zero components remain zero. On each face the largest dilution exponent gives the past vertex and the smallest the future vertex for interior data. Every plotted orbit is checked for unit sum, zero support and non-increasing deceleration. The article uses M for Milne, while here M denotes matter and K denotes Milne. Their radiation variable is unrelated to physical rotation. Our expanding simplex omits negative Lambda, the closed exterior and the global separating surfaces. A faithful global extension needs regular charts across vanishing expansion. The present visual requirement is met for the restricted sector only.

## Nonlinear almost-EGS evidence

Reviewed [NonlinearShear, arxiv directory at 70cee05](https://github.com/timgebbie/NonlinearShear/tree/70cee052c8ecc7591ab2948daa65f757ad01669f/arxiv). The following crosswalk uses the manuscript versions stored there. The nonlinear almost-EGS PDF matches the private frozen source byte-for-byte. These files were read without modifying the source repository.

| Manuscript | Consequence for this project |
|---|---|
| [T. Gebbie, Frame covariance of CMBR lensing in the exact 1+3 covariant radiation hierarchy, v1.2.5](https://github.com/timgebbie/NonlinearShear/blob/70cee052c8ecc7591ab2948daa65f757ad01669f/arxiv/paper1/TG-FrameCovariantCMBR-v1.2.5-arxiv.pdf) | Rank-enhanced angular drift is a transport effect. An angular derivative growing with rank cannot by itself diagnose exponential rotation or geometrical instability. Keep the dust congruence fixed. |
| [T. Gebbie, Emergent trace-free gravity from geometric degrees of freedom, v0.5.1](https://github.com/timgebbie/NonlinearShear/blob/70cee052c8ecc7591ab2948daa65f757ad01669f/arxiv/paper3/ETFG-preprint-v0.5.1.pdf) | The minimal conserved trace-free sector supplies the GR control. Local vorticity in Raychaudhuri alone gives no averaging law or independent effective source for Stage F. |
| [T. Gebbie, Polarisation in the exact 1+3 covariant radiation multipole hierarchy, v1.0.0](https://github.com/timgebbie/NonlinearShear/blob/70cee052c8ecc7591ab2948daa65f757ad01669f/arxiv/paper4/Paper4-Polarisation-v1.0.0.pdf) | Polarisation involves screen transport, spin mixing and collision data. The present brightness experiments cover scalar intensity only. Screen basis rotation and dust vorticity have distinct meanings. |
| [T. Gebbie, Nonlinear almost-Ehlers–Geren–Sachs limits, v1.0.0](https://github.com/timgebbie/NonlinearShear/blob/70cee052c8ecc7591ab2948daa65f757ad01669f/arxiv/paper5/Paper5-Almost-EGS-v1.0.0.pdf) | Eqs. (8)–(14) and the derivative estimates make the hypothesis gap explicit. The theorem uses regional inputs. A time-evolution estimate for those inputs is a different result. |

The [Implementation plan for nonlinear almost-EGS bounds](https://github.com/timgebbie/NonlinearShear/blob/70cee052c8ecc7591ab2948daa65f757ad01669f/arxiv/paper5/Paper5-Almost-EGS-Stage-C-repository-implementation-plan-v1.0.0.md) assigns its Stage C to the separate reproducibility project. This comparison does not certify or deliver that programme.

```mermaid
flowchart TD
    A["D1 angular identities and D5 sampled margins"] --> B["Conditional shear and density-gradient inverse"]
    C["Full ordered regional bounds missing"] --> B
    B --> D["Curl commutator and positive redshift"]
    D --> E["Rotating absorption estimate untested"]
    E --> F["Conditional nonlinear geometric bounds"]
    G["D3 initial-data obstruction"] --> C
    H["D4 and D5 selected spatial derivatives"] --> C
```

| Almost-EGS requirement | Present evidence | Remaining work |
|---|---|---|
| C1. Normalised moments and inverse | D1 tensor tests, D2 axial eigenvalues, D5 sampled Schur lower margin | Recover shear against independent geometry on general angular fields with controlled errors. |
| C2. Ordered derivatives and redshift | D5 follows selected longitudinal components through rank four, volume and redshift ratio | Bound every required projected index and ordering, photon budget, spatial redshift derivative and independent regularity constants over a common region. |
| C2. Rotation | D5 transports passive seeds. The zero background is invariant. | Supply compatible tilted initial data, second spatial derivatives of rotation, the differentiated inverse envelopes and a uniform absorption gap. No numerical value of the rotating spectral radius is inferred. |
| C3. Angular tail | Exact restricted D2 and D3 distributions, finitely resolved D4–D5 | Quantify tail and derivative errors and rank conditioning. Test isotropic and axial rotation degeneracies separately. |
| C4. Observation | Planck-projected FL reference | A single sky cannot supply regional derivative bounds without an additional model. |
| C5. Visual evidence | Directed plots, conditional dependency map and component diagnostics | A coercivity and rank-conditioning study requires verified angular examples. Keep this separate from dynamical portraits. |

## Execution and next decision

All eight Python tests passed. [D5](supplementary-materials/STAGE-D5-REGULARITY.md) records 48 integrations including the shared unit-wavenumber control. Comparing the two grids checks consistency, with no independent spatial implementation. The smallest sampled inversion margin was 0.330667. A positive margin and damping of passive rotation do not ensure small derivatives. Earlier numerical files are preserved except for the P1 version header. The D4 observer is optional and inactive in the existing regression. The APS preprint remains at its earlier P1 baseline.

The next stage should complete the irrotational derivative inventory and formulate the rotating constraint problem. A claim of nonlinear attraction would further require a norm, admissible data family, time interval and a uniform estimate or failure example for the geometric variables themselves. Stages E and F remain research directions.

---

<a id="review-v0-9-0"></a>

# Stage D4 audit — v0.9.0 accepted

21 December 2026 · Accepted baseline [v0.8.0](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/a2fd1c2f2ea024c9f07b63832ee82eb59002d1df).

[Equations](supplementary-materials/STAGE-D4-PLANE.md) · [Results](diagnostics/D4-checks.txt) · [Resolution](diagnostics/D4-resolution.csv) · [F6](figures/Plane-response-panel.png)

- Selected periodic plane symmetry, a spatial quadrupole, two independent epochs and finite proper time to isolate the pressure source. The initial FL constraints permit nonzero electric Weyl. Exact symmetry reduction and numerical collocation are distinct.
- All six earlier test scripts passed. D4 covers 18 resolution runs plus six controls. The exploratory 16-point early grid exceeds the working Hamiltonian limit. Retain this failure as resolution evidence. Base and reference grids pass. The maximum reference momentum residual is below 2.7e-12. Both projected photon balances are below 8e-15 and the scalar curvature identity below 4.5e-11 in the recorded units.
- FL, homogeneous D2 and signed spatial translation checks pass. D3 has a separate azimuthal dependence and is tested separately. Fig. 6 inspected. There is no second independent spatial solver or proof of uniform propagation. The analytic reduction requires independent scientific review.
- No new source papers, changes to the APS P1 preprint, release or tag. Next work concerns a family of wavelengths and regularity bounds. No effective acceleration source has been introduced.

---

<a id="review-v0-8-0"></a>

# Stage D3 audit — v0.8.0 accepted

20 December 2026 · Accepted D2 commit 392f3ac61ef29924c88b559e4ee1bf73724a00df. Handoff corrected on main at c36233e6c44ccddd154edc8387a9162307a8a64c. D3 accepted on 20 December 2026. Scientific source commit 40df0fdeeb6395f7ba00cf92d5d1a77a3c66ec12.

- [D3](supplementary-materials/STAGE-D3-REGIONAL.md) uses the frozen almost-EGS derivative orders, irrotational dust and a fixed positive reference scale. The degree-seven construction is a new project calculation requiring scientific review. It addresses initial sufficiency. The regional theorem is unaffected.
- Exact polynomial moments and Taylor remainder give a strictly positive streaming coefficient. An independent associated Legendre quadrature gives the same value to within 1e-13. The maximum sampled stress perturbation residual is below 5e-18. [Report](diagnostics/D3-checks.txt) and [table](diagnostics/D3-streaming.csv).
- Symbolic checks cover the energy algebra and integrating factor. The covariant projections and ordered derivative argument are analytic, without formal certification. The ADM residual estimate assumes periodic slices, conserved matter and the spatial trace-reversed equations.
- All six test scripts pass. The D2 comparison covers 5,445 samples. Prior numerical evidence was preserved apart from the P1 version heading. F5 inspected with comoving derivatives explicitly labelled.
- No gravitational feedback from this mode. General inhomogeneous stability, rotating absorption, scale closure and a new late-time source remain open. Earlier APS preprint unchanged.

---

<a id="review-v0-7-0"></a>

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

<a id="review-v0-6-0"></a>

# Stage D1 audit — v0.6.0 accepted checkpoint

**Date:** 17 December 2026. Accepted baseline: private main v0.5.1, commit `ea0ef2d5752d23b9b964134c9d721835219b9024`. The maintainer accepted the late-time acceleration planning patch and requested continuation. The maintainer accepted v0.6.0 D1 and authorised main integration and D2 continuation.

| Area | Finding |
|---|---|
| Scope | Exact geodesic physical dust-frame Einstein–Liouville state/constraint contract; fixed constant Lambda (matched GR/conserved TFG). Distinguish geometrical and angular-distribution targets, local and fitted q. No general PDE solver. |
| Sources | All three frozen source fingerprints pass. MGE printed Eq. (89) quadrupole shear coefficient and Eq. (90) lower-rank sign inspected, compared with [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) App. A; rotation/flux sign component of App. C checked. General Weyl terms transcribed from MGE in stated convention, not all independently rederived. |
| Regional geometry | Derived and symbolically checked exact sourced irrotational scalar-curvature law, reducing to previous signed FL control when sources vanish. Conditional order estimates require the bounds in [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391); no proof those budgets propagate. |
| Angular consistency | 12 positive manufactured nonaxisymmetric jets; primitive brightness differentiation versus normalised moments and conservation. Maximum monopole 4.45e-16, dipole 2.16e-16, quadrupole 2.78e-16. Weak shear bilinear and matrix/Schur checks pass. Min m=0.329533, c0=0.329473, delta=0.329448, measured min singular M=0.530323. No spatial regional or time evolution inferred from constructed jets. |
| Coefficients | 21 exact rational zonal shear projections for output ranks 2–8 and three input ranks. Agreement with App. A, not a full independent proof at arbitrary tensor rank. |
| Restricted transverse sector | Axisymmetric Bianchi I with positive even photons and exact proposed angular closure from spatial Killing momenta. Hamiltonian derivative and electric-Weyl residual symbolically verified on the constraint; 15 initial states with max Hamiltonian residual 1.75e-16, trace-free Gauss residual 3.05e-19 and direct angular pressure error 3.41e-15. No time integration or kinetic closure convergence tested yet. |
| Previous baseline | All accepted P1/P2/signed code, configurations, histories, data, figures and preprint source unchanged. P1 check header updated; numerical values unchanged. |
| Reproduction | Independent fresh copy, pinned environment: reran P1, P2, near-flat, D1 and all figure scripts. All reports, CSVs, PNGs, F2/F3 PDFs reproduced byte-for-byte. Prior P1 PDFs preserved rather than regenerate timestamp metadata. Relative Markdown links checked and ZIP hashes independently verified. |
| Configuration | Deterministic seed, angular quadrature, amplitudes, rational rank range and absolute gate in config/d1.json; no tuning to observational data. Curated snapshot excludes frozen source PDFs; private bundle includes them. |
| Status | D1 accepted for main integration. D2 exact restricted transverse integration next; D3 regional derivative and constraint propagation; Stage E scale flow and Stage F late-time trace-free branch remain future. No tag or stable release. Earlier APS P1 preprint retained; REVTeX not locally available. |

[D1 contract](supplementary-materials/STAGE-D-CONTRACT.md) · [D1 report](diagnostics/D1-checks.txt) · [Angular cases](diagnostics/D1-angular.csv) · [Initial states](diagnostics/D1-initial-states.csv) · [NEXT](NEXT.md).

---

<a id="review-v0-5-1"></a>

# Documentation amendment audit — v0.5.1

**Date:** 17 December 2026. Accepted v0.5.0 integrated on private main at `f5b55af11db3a227b2be776304c531902a86e010`. This patch implements the maintainer's explicit requests to define q under F2 and incorporate late-time acceleration via the trace-free research programme. It does not advance the numerical model.

- The FL deceleration formula follows from the exact Raychaudhuri equation and present inputs; q0 = -0.52923284. The local covariant q identity is stated in the supplement with the geodesic-congruence hypothesis.
- [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) Sec. V, Eq. (25) provides the conserved TFG null, integrability, effective conservation and trace-reassignment degeneracy. The homogeneous exchange equation has the signs implied by that source. A varying Lambda is not assumed or implemented.
- Stage F is a planned non-null research question, informed by Stage E closure; Stage D is still the next scientific task. No inference of a new acceleration mechanism from the accepted curves.
- All simulation kernels, data, figures, input configurations and frozen sources are unchanged. P1 report version heading is refreshed; numerical evidence is unchanged. Relative Markdown links and manifest checked. No stable tag or release.

---

<a id="review-v0-5-0"></a>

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

<a id="review-v0-4-0"></a>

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

<a id="review-v0-3-3"></a>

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
| [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) | Source-specific signs and inverse/absorption margins retained; derivative-based scalar curvature gradient is a conditional extension in irrotational class, not a new certified theorem. No assumption of metric stability, full angular isotropy or flatness follows. |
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
4. Formulate transverse dynamics in the exact theory: specify geometric state, target, norms, constraints, regional solution assumptions and propagation of the margins in [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391). Begin with conserved GR/trace-free null branch; no arbitrary finite-dimensional truncation.
5. Develop a separately motivated covariant coarse-grained closure and investigate IR dynamics; no emergence theorem asserted.

The point of opening main now is to preserve a controlled scientific baseline and continue development there, not to promote a numerical pilot to an accepted release. No unrelated repository has been modified.
