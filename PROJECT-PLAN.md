# Project plan — Almost-FLRW dynamical systems

**Version:** v1.10.1 · 2 January 2027 · E6 under review

## Scientific objective

Determine the dynamical status of observationally constrained almost-FLRW geometry in the exact 1+3 covariant Einstein–matter equations. Establish the exact FLRW invariant subset first, then distinguish evolution within the subset from nonlinear departures from it. Smallness is imposed as a condition on solutions, not as an instruction to discard exact nonlinear terms.

RW denotes geometrical symmetry; FL adds the field equations and dynamics. The almost-EGS result supplies conditional almost-RW controls in the Einstein–Liouville class. This programme asks whether the exact dynamics propagate those controls, with empirical near-flatness a separate condition. See the README and supplement for the accepted distinction.

## Current situation

**Which departures from FL remain small, and what determines their motion?** The exact equations constrain the data on neighbouring dust worldlines. At a chosen physical resolution the same measured profiles can arise from different underlying solutions. A bound on the departure and a prediction of its velocity therefore require separate arguments.

**Priority** Regional propagation of the almost-EGS bounds in the exact 1+3 system.

**Milestone** A single phase-space representation of the stability argument.

**Review** E6 under review. E5 is accepted. Theory has returned T-B#2 for independent review. New simulations remain paused.

[Theory’s second reply](stream/T-B.md#t-b2--2027-01-02--inheritance-at-two-proper-widths-and-the-missing-flux-phase) supplies a conditional argument for the two proper widths. Bundle can now review it. The last accepted scientific result is [E5](AUDIT.md#e5-acceptance). The current maintenance revision is [v1.10.1](AUDIT.md#maintenance-review) and the last release is [v1.0.0](RELEASE-NOTES.md).

[Next gate](#next-gate) · [Version roadmap](#version-roadmap) · [Backgrounds](#backgrounds-and-sources) · [Evidence by stage](#programme) · [Handoff](NEXT.md)

## Scientific deliverables

| Question | Evidence in hand | What must be established |
|---|---|---|
| Which changes stay within FL? | [Figs. 1–3](README.md#f1--flrw-from-first-principles) give the exact dust–photon flow, acceleration and signed curvature controls. | Recover the invariant subset for each specified source model. A change along the FL orbit is distinct from a transverse departure. |
| Do the regional hypotheses propagate? | [D3](supplementary-materials/STAGE-D3-REGIONAL.md) loses a radiation derivative bound in exact FL. [D18](supplementary-materials/STAGE-D18-BOUNDS.md) obtains finite-time control from stronger data in plane symmetry. | State the independent data, interval, constraints, margins and geometric consequences for each class. Keep the rotating case open. |
| Which bounds survive resolution? | [E5](supplementary-materials/STAGE-E5-RESOLVED-DIPOLE.md) and [E6](supplementary-materials/STAGE-E6-MIXED-DIPOLE.md) address longitudinal components. | Test the complete tensor argument in T-B#2. Identify any dependence on the underlying connection. |
| Do the displayed variables determine a trajectory? | [E2](supplementary-materials/STAGE-E2-WINDOW-PREDICTION.md#2-two-indistinguishable-states) gives equal profiles with opposite flux rates. [E3–E4](README.md#f23--how-a-hidden-octopole-reaches-the-dipole) expose further missing data. | Show what the [linked views](#accepted-fixed-resolution-representation) retain. Identify unresolved velocities and the extra information a predictive state would require. |

## Next gate

**Bundle review of T-B#2.** Use the [dated proposition](https://github.com/timgebbie/almost-FLRW-dynamical-system/blob/911b773883f89a1ef50fba4dc7401e66430b4a7c/stream/T-B.md) and [the E6 equations](supplementary-materials/STAGE-E6-MIXED-DIPOLE.md). Record separate findings on inheritance, prediction and geometry. Keep E6 acceptance separate from review of the proposed extension.

1. **Recover the constrained class.** Start in a specified timelike frame. Specialise to irrotational geodesic dust, collisionless photons and constant Λ on the regular plane domain of [D18, Secs. 2–4](supplementary-materials/STAGE-D18-BOUNDS.md#2-constrained-evolution). Check the initial constraints, their propagation and the third-order frame and full brightness norm. Assume common smooth existence on $`[0,T]`$ before caustics and regularity at the angular poles. Fix $`H_*`$ strictly below the minimum reference expansion rate. Check positive stretch, area and photon energy margins and that both lengths remain below the proper period.
2. **Check every tensor index.** At proper lengths π/8 and π/4 in units of $`c/H_{\rm ref}`$, transport physical moments, integrate them with the [E1 measure](supplementary-materials/STAGE-E1-PROPER-WINDOWS.md), then divide by the transported energy. Check differentiation of the moving ends, weight and denominator through the required order. Include the projected central connection on all earlier indices and the [transverse term](supplementary-materials/STAGE-E6-MIXED-DIPOLE.md#6-which-geometry-enters). Record the first uncontrolled coefficient if the argument fails.
3. **Test what a velocity means.** At fixed k = 16 scale the amplitude with ε. Recover zero in FL, the two opposite flux rates at the E2 crest and the zero rate with opposite mixed derivatives at the E6 node. Compare both orders in E6 Eqs. (1)–(8) and distinguish differentiation after resolution from resolving a local derivative. Keep the high-frequency counterexample outside the uniform strong-data assumption.
4. **State the consequence for the display.** Specify the projection, its retained coordinates and the component whose velocity differs. Test the proposed identification with Fig. 19 explicitly. Record a conditional estimate with its constants, or a precise obstruction with an admissible example. Document each finding in [AUDIT](AUDIT.md). Proceed to a new figure only if the physical inference changes.

### Radiation smallness at each length

With $`E_0=E(0)\le C_0\epsilon`$ in the [D18 norm](supplementary-materials/STAGE-D18-BOUNDS.md#3-finite-time-estimate), the proposed bound to verify is

```math
\max_{\widehat L\in\{\pi/8,\pi/4\}}
\left(\max_{m\in\{v,P,R\}}\lVert m_L\rVert_{3,L}+\lVert U_L\rVert_{2,L}\right)
\le C_T E_0 .
```

For each normalised moment form all ordered words in projected time and spatial derivatives scaled by the fixed expansion scale, including the identity. Take a regional supremum of the full tensor norm for each word. The [inventory](supplementary-materials/STAGE-D18-BOUNDS.md#1-what-is-being-counted) defines the counts.

| Moments | Through order | Almost-EGS requirement | T-B#2 proposes under the stronger data |
|---|---:|---|---|
| Dipole, quadrupole, octopole | 3 | 45 norms of order ε | Each bounded by a constant times the initial D18 norm |
| Fourth moment | 2 | 7 uniformly bounded norms | The same smallness estimate, a stronger conclusion |

Allow $`C_T`$ to depend on the reference, units, interval, two lengths and regularity margins. Require uniformity over all centres, times and family members. Track the small anisotropic factor in every differentiated numerator and bound the inverse energy independently.

**Geometric inference.** Identify which equations the transported fields satisfy and derive any additional sources from the window operation. Without these equations the estimate controls observables on the original geometry. It does not supply an autonomous geometry at either length. The [nine sampled entries](diagnostics/E2-inventory.csv) cannot certify a supremum. Check dilution, energy, inverse margins, rotation and any additional sources separately before drawing a geometric conclusion from [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391).

### Prediction test

Let $`\Phi`$ map a full state to its retained profiles, and let $`X_1,X_2`$ denote two solutions at a common initial time. With the window motion included in the time derivative, a necessary condition for a single-valued projected flow is

```math
\Phi(X_1(0))=\Phi(X_2(0)) \quad\Longrightarrow\quad
\left.\frac{d}{d\tau}\Phi(X_1(\tau))\right|_0
=\left.\frac{d}{d\tau}\Phi(X_2(\tau))\right|_0 .
```

Use the [matched data](outputs/E2-pair.csv) with the orientation and marked centre fixed. At the E2 crest the two phases $`s=\pm1`$ yield $`(\dot j_{\pi/8},\dot j_{\pi/4})=s\,2k\alpha(1,-1)`$ in E2 units. The profiles therefore fail this test in the flux component. At the E6 node opposite mixed derivatives do not imply opposite instantaneous dipole rates. If additional variables restore a rate at one event, determine how those variables evolve and whether they preserve the constraints. The same test applies to any proposed enlargement.

### Accepted fixed-resolution representation

[Fig. 19](README.md#f19--from-the-fl-orbit-to-local-departures) follows the FL density orbit and displays shear and radiation fraction against expansion and signed quadrupole in one plane solution. Its two transverse views do not include the resolved flux as an axis. Opposite flux rates in E2 alone cannot justify opposite arrows in either view. Show the ambiguity in a labelled flux projection, or derive the difference in a displayed velocity from the field equations. Preserve the [signed controls](outputs/D19-views.csv), physical clock, camera and [visual conventions](supplementary-materials/PROJECT-EVIDENCE.md#accepted-fixed-resolution-representation).

## Future situation

### Version roadmap

This is the single schedule. [Version policy](VERSION_POLICY.md#13-current-and-future-situation) governs numbering. The [full ledger](VERSION_POLICY.md#4-historical-version-ledger) and [stage record](#programme) retain earlier decisions.

| Version | Physical or technical question | Decision |
|---|---|---|
| v1.9.0 · accepted | Does the third longitudinal dipole derivative stay controlled? | Conditional E5 estimate on a common smooth interval. |
| v1.10.0 · under review | What does a vanishing dipole conceal? | Review the E6 constraints, derivative orders and signed slopes independently. |
| v1.10.1 · under review | Do invalid window inputs and stale review fields fail the checks? | Preserve the [regressions and reproduction evidence](AUDIT.md#maintenance-review). |
| v1.11.0 · proposed | Which resolved bounds and velocities follow in the plane class? | Apply the [four checks](#next-gate) to T-B#2. Give the inference or obstruction for a named projection. |

The proposal is unopened. No further component survey is scheduled. The following work depends on its own physical prerequisites and carries no allocated version.

| Later question | Prerequisite | Required output |
|---|---|---|
| How sensitive is the FL reference to the source content? | Reproduce the photon-only control with the original normalisation. | Separate, labelled FL comparison with massless neutrinos and recorded equality, curvature and acceleration checks. |
| Can the coupled dynamics produce the required bounds? | A scale map with matched observables, effective sources and propagated constraints. | An estimate from independent data or a failure mechanism. State what must be retained to predict motion. |
| Does control extend to rotation? | Compatible spatial data, vorticity and magnetic Weyl constraints, inverse and absorption margins. | A nonlinear estimate or obstruction including the terms generated by rotation. |
| Can an effective source change the acceleration history? | A closed, identifiable source model and conserved GR comparison. | A distinct prediction for a specified observable with degeneracies tested. |

## Backgrounds and sources

The local [configuration](config/p1.json) fixes the existing figures. Use the upstream version, file and reference stamp together. The version numbers in this table belong to the CMBR reproducibility project.

| Use | Upstream source | Matter–radiation equality |
|---|---|---|
| Existing dust–photon control, all current results | [v1.7.0 model](https://github.com/timgebbie/frame-covariant-cmb-reproducibility/blob/9c87471e930c0da0f4bce37f7b2bcafad14109a4/functions/background/flrw.py) and [photon-only stamp](https://github.com/timgebbie/frame-covariant-cmb-reproducibility/blob/9c87471e930c0da0f4bce37f7b2bcafad14109a4/reference/REFERENCE-STAMP-v1.2.0.md) | Redshift about 5756 |
| Proposed additional FL comparison | [v1.8.0 model](https://github.com/timgebbie/frame-covariant-cmb-reproducibility/blob/e16698e67106af91b738e206dcb4851cd492275e/functions/background/flrw.py) and [v1.8.0 stamp](https://github.com/timgebbie/frame-covariant-cmb-reproducibility/blob/e16698e67106af91b738e206dcb4851cd492275e/reference/REFERENCE-STAMP-v1.8.0.md), massless neutrinos with $`N_{\rm eff}=3.044`$ | Redshift about 3403 |

The input is a homogeneous background at order zero. It carries no choice of perturbative threading. Preserve the photon-only orbit and each accepted result. Recover the old limit by setting the additional radiation density to zero. At fixed matter and photon densities, recompute the total radiation and the cosmological term required by flatness. Check the density sum, equality redshift and the zero of the deceleration parameter against the exact FL solution. A replacement of the accepted baseline requires a separate decision.

A transverse extension also needs the neutrino flux, anisotropic stress and stress divergence. Evolve the second distribution or state independent source bounds and their propagation. If these are missing, stop at the FL comparison. A photon sky alone cannot supply them. [Reference identities](source/README.md#background-reference-record) record the imports.

## Connection to the covariant RG project

The central open question is whether eliminating short variations of the **coupled** nonlinear system can generate and propagate almost-FLRW conditions. Begin with the exact 1+3 equations for a general timelike congruence. Compare matched observables at different physical resolutions. The proper windows test loss of information in the plane class. They do not define a general coarse-graining prescription or a common spatial slice.

### Effective phase space and reconstruction

Distinguish the full constrained state, displayed coordinates and the state needed for prediction. A change of resolution may require new correlations, effective stresses or memory. Require compatibility of the induced sources with transport and constraint propagation. First test the RW geometric limit, then the FL equations for the specified sources. The proposed FLRW infrared limit, attraction and the dimension of a predictive state remain open. [Detailed tests](supplementary-materials/PROJECT-EVIDENCE.md#effective-phase-space-and-reconstruction) include the FL, Bianchi I and free-streaming controls.

### Time, scale and observation

Follow proper time at fixed length and compare lengths at matched events. Vary angular rank, input wavelength, sky selection and numerical resolution separately. [Gebbie (2026b)](supplementary-materials/LOCAL-REDSHIFT.md) supplies the angular control on local expansion. A direction-dependent Hubble measurement uses its own observer, redshift range and selection. Report regional derivative bounds as hypotheses wherever CMB observables are used to infer geometry.

### Buchert comparison

A comoving scalar domain average is a useful dust comparator. It cannot recover signed tensor transport or close the resolved equations. Keep the [domain, backreaction and comparison conditions](supplementary-materials/PROJECT-EVIDENCE.md#buchert-comparison) explicit.

## Later investigations

Stage F retains the conserved trace-free gravity and GR equivalence at fixed integration constant. The existing FL solution already accelerates. A distinct mechanism requires an identified effective stress or integrable exchange with consistent conservation and constraints. Compare expansion, distances, growth and radiation observables before proposing a new background for use elsewhere. The [detailed criteria](supplementary-materials/PROJECT-EVIDENCE.md#later-investigations) remain deferred.

## Programme

[Stage record and original test specifications](supplementary-materials/PROJECT-EVIDENCE.md#programme) · [Figure evidence](supplementary-materials/FIGURE-EVIDENCE.md) · [Claims and limits](AUDIT.md#claim-status) · [Reproduction](BUILD.md)

## Next release milestone

Require a substantive propagation result or a precise obstruction, independent checks and one reproducible representation showing the domain and limits of the result. The maintainer decides acceptance and release separately. No candidate, release date or new tag is scheduled.
