# Project plan — Almost-FLRW dynamical systems

**Version:** v1.11.0 · 2 January 2027 · E7 under review

## Scientific objective

Determine the dynamical status of observationally constrained almost-FLRW geometry in the exact 1+3 covariant Einstein–matter equations. Establish the exact FLRW invariant subset first, then distinguish evolution within the subset from nonlinear departures from it. Smallness is imposed as a condition on solutions, not as an instruction to discard exact nonlinear terms.

RW denotes geometrical symmetry; FL adds the field equations and dynamics. The almost-EGS result supplies conditional almost-RW controls in the Einstein–Liouville class. This programme asks whether the exact dynamics propagate those controls, with empirical near-flatness a separate condition. See the README and supplement for the accepted distinction.

## Current situation

**Can matter cluster nonlinearly while the geometry resolved at a fixed proper length stays almost FLRW?** The classical effective theory has to account for the curvature, momentum and stress of the structure it omits. A growing short-scale derivative and a growing matter contrast can occur independently. Test both on constrained data and require one physical history before claiming that they coexist.

**Priority** Regional propagation of the almost-EGS bounds in the exact 1+3 system.

**Milestone** A single phase-space representation of the stability argument.

**Review** E7 under review. E6 remains under separate review. E5 is accepted. New simulations remain paused.

The [independent review](AUDIT.md#e7-review) of [T-B#2](stream/T-B.md) finds conditional inheritance of the full radiation inventory in the physical central frame. [E7](supplementary-materials/STAGE-E7-PROJECTION.md) distinguishes the local quadrupole and resolved shear velocities. The last accepted scientific result is [E5](AUDIT.md#e5-acceptance). The last release is [v1.0.0](RELEASE-NOTES.md).

[Next gate](#next-gate) · [Curvature](#curvature-at-fixed-resolution) · [History](#one-representation-of-the-history) · [Epochs](#epochs-and-domain-of-validity) · [Version roadmap](#version-roadmap) · [Backgrounds](#backgrounds-and-sources) · [Evidence by stage](#programme) · [Handoff](NEXT.md)

## Scientific deliverables

The target is **one history with a stated domain of validity**. Follow the fine and resolved descriptions of the same constrained solution. Mark where matter first becomes nonlinear, where the resolved estimates hold and where either description ceases to apply. Supply a bound or an explicit obstruction where a history cannot be continued.

| Physical question | Comparison | Evidence needed |
|---|---|---|
| What changes within FL? | [Figs. 1–3](README.md#f1--flrw-from-first-principles) give the density orbit, acceleration and signed curvature. | Recover the invariant family for the specified sources. Distinguish a shift along it from a departure. |
| What grows? | Follow marked matter at fixed initial wavelength. Separately vary the incoming wavelength at matched preparation. | Record the contrast, curvature tensors and their gradients with explicit dependence on amplitude, wavelength and duration. |
| What survives at length $`L`$? | Match the geometry, matter and radiation of each fine solution. | Identify the surviving source in each constraint and evolution law. Bound the error in independent long-scale observables. |
| What stays small and what predicts motion? | [D18](supplementary-materials/STAGE-D18-BOUNDS.md) and [E7](supplementary-materials/STAGE-E7-PROJECTION.md) give conditional inheritance. | Derive resolved bounds when a fine estimate is ineffective. Propagate them and check whether the displayed variables determine their own velocities. |

## Next gate

**Which matter and curvature data can a resolved description retain consistently?** Use the analytic comparison below. Specify a congruence, regional initial data, material marks, clocks, orientation, source model and expansion scale in advance. The same data must pass the matter and curvature tests before the combined history can be claimed. The [E7 review](AUDIT.md#e7-review) and [E6 review](AUDIT.md#e6-review) remain separate decisions. The [original E7 criteria](https://github.com/timgebbie/almost-FLRW-dynamical-system/blob/1d62b9bce73c55a390a46c9c91dc8aada19ca374/PROJECT-PLAN.md#next-gate) remain available.

### Growing matter contrast

Begin with the exact projected equations in a specified timelike congruence. In the geodesic, separately conserved dust class, label two material worldlines $`A,B`$ and specify their starting events physically. Compare equal elapsed proper times from those events. Until a caustic, in physical units,

```math
C_{\rm f}(\tau)=\ln\frac{\rho_{m,A}(\tau)}{\rho_{m,B}(\tau)},\qquad
C_{\rm f}(\tau)-C_{\rm f}(0)=-\int_0^\tau(\Theta_A-\Theta_B)\,dt .
```

This follows from dust conservation. It requires no background subtraction or global time slice. Near-uniform density at preparation controls the first term. The accumulated differential expansion controls the subsequent contrast. A uniform offset of the matter density on an FL orbit gives zero pair contrast.

**First proposed data.** In the [D4 plane frame](supplementary-materials/STAGE-D18-BOUNDS.md#2-constrained-evolution) use the expanding flat FL solution as the reference, a uniform isotropic photon sky and uniform initial expansion $`X=Y=1`$ in anchor units. Try longitudinal log stretch zero and transverse log stretch $`B(x)=b_0\cos(kx)`$ with $`k`$ a positive integer. The perturbed initial geometry has intrinsic curvature. Here $`B(x)`$ denotes a frame field. The two marks are at $`x=0,\pi/k`$. Solve the scalar constraint for dust, check momentum, both Weyl constraints, positivity and evolution, and compare with $`b_0=0`$. Carry the initial proper volume factor in the conserved comoving dust mass. Use Raychaudhuri to check the initial sign of the contrast acceleration. State the wavelength cost of every imposed smallness assumption. Do not assume a pure growing mode.

For the wavelength comparison, test whether $`|b_0|k^2`$ controls the leading dust contrast while $`|b_0|k^5`$ enters the third dust derivative in the [D18 norm](supplementary-materials/STAGE-D18-BOUNDS.md#3-finite-time-estimate). Include the quadratic terms in the constraint. The two extrema have separation $`\pi/k`$ in the initial frame. Account for this changing separation when comparing families. Hold the labels fixed as each member evolves.

Choose the initial amplitudes, separation, duration and nonlinear criterion in advance. A density ratio of two, $`|C_{\rm f}|=\ln 2`$, is a useful first comparison. It is neither a universal collapse threshold nor evidence of virialisation. Test the event against turnaround, first loss of smoothness and the end of the chosen interval. If the fine solution stays perturbatively small, record an inheritance control. A fixed-time estimate uniform as the amplitude tends to zero cannot also demonstrate order-one growth in that same norm. State which scale, norm or time interval changes.

### Curvature at fixed resolution

Use the [D1 balance](supplementary-materials/STAGE-D-CONTRACT.md#an-exact-sourced-curvature-evolution-law) in the geodesic irrotational class. With $`H=\Theta/3>0`$, $`q_{\rm dec}=-1-\dot H/H^2`$, $`q_{\rm tot}^a`$ the total energy flux and $`{}^{(3)}S_{ab}={}^{(3)}R_{\langle ab\rangle}`$,

```math
\mathcal K=-\frac{{}^{(3)}R}{6H^2},\qquad
\frac{\dot{\mathcal K}}{H}-2q_{\rm dec}\mathcal K
 =\frac{\sigma^{ab}{}^{(3)}S_{ab}+\kappa D_a q_{\rm tot}^a}{3H^3}.
```

Use this law on the fine solution and on a compatible reconstructed geometry with its own connection and total sources. Compare each signed term, its integral along the marked line and the initial curvature. In FL the right side vanishes for every curvature sign. [D4](supplementary-materials/STAGE-D4-PLANE.md#3-checked-balances) tests the generation of curvature from a flux divergence. For a transported measurement derive the extra transport and product terms before using a balance law. With rotation use the projected curvature and commutators appropriate to that frame. The intrinsic scalar above needs integrable rest spaces.

**Classical short-scale test.** Hold the proper length, long data, clocks and common smooth interval fixed. Increase the initial physical wavenumber $`k_{\rm phys}`$ in a declared family. First hold the amplitude fixed where admissible, then vary it with $`k_{\rm phys}/H_*`$ and check positivity and the constraints anew. Track $`k_{\rm phys}(\tau)L`$ and the first crossing of the chosen band. This varies the incoming solution. Changing $`L`$ on a given solution tests a different assertion.

- Compare Ricci sources, electric and magnetic Weyl curvature, intrinsic scalar and trace-free curvature in units of $`H_*^2`$. Test their relevant derivatives with one further $`H_*`$ per derivative. Keep the sign of the scalar. Large frame coefficients alone do not measure curvature.
- Identify the first unbounded quantity by an exact value or lower bound. A growing upper bound leaves the question open. [D3](supplementary-materials/STAGE-D3-REGIONAL.md) tests derivative loss with FL geometry. A family of increasingly short waves supplies no spectrum for a single universe.
- For each retained observable separate the error of the match from the size of the resolved departure. Check whether both stay controlled as the small-scale cutoff changes, after matching the effective sources. A claim of cutoff independence needs a convergence or error estimate for the matched observable.

### Matching the resolved matter and geometry

1. **Matter.** Check the two pointwise densities against the integral of $`|D\ln\rho_{m,L}|`$ on a specified connecting curve in the resolved rest space, allowing for both matching errors. State the length and lower matter fraction. Where the marks cannot be connected this way, leave that test open. If short contrast is discarded, try the mass current through cuts of a marked material tube with its boundary flux accounted for. Specify momentum and its errors independently. This measures matter content without averaging the field equations on a spatial section.
2. **Geometry.** Distinguish the original central connection of [E7](supplementary-materials/STAGE-E7-PROJECTION.md#2-resolution-and-the-physical-connection) from a reconstructed one. Derive the transport discrepancy, density, pressure, flux, anisotropic stress and exchange. Check Jacobi, Gauss, momentum, Ricci and Bianchi propagation and total conservation. Test the unforced expansion and signed flux response to a prescribed long quadrupole on the same marked lines.
3. **Bounds.** Estimate the [geometric terms](supplementary-materials/STAGE-D18-BOUNDS.md#1-what-is-being-counted), sourced radiation equations and ordered derivatives, with independent expansion, dilution, inverse and rotation margins. A failed sufficient radiation test leaves the direct geometric estimate open. Check the signed curvature balance separately from almost-RW smallness and the observational flatness tolerance.
4. **Joint decision.** Seek an interval containing nonlinear fine contrast with small resolved departures, compatible constraints and small errors in the chosen observables. Require estimates from incoming data and eliminated dynamics, uniform over the claimed family and stable under stated changes to the data. Record the first failed bound, missing source, scale crossing or physical endpoint. Two successful tests on unrelated solutions cannot establish coexistence.

**Interpretation.** Inheritance carries a strong input bound forward. Generation obtains a needed resolved bound that the corresponding fine estimate cannot supply. Persistence controls its evolution at fixed length. State which of these is proved, in which norm and for how long. Attraction requires further evidence.

### One representation of the history

Keep the [linked views](README.md#f19--from-the-fl-orbit-to-local-departures) on one event record. On the FL density orbit locate the reference epoch. For an admissible reconstructed geometry use the proposed coordinates

```math
\left(C_{\rm f}(\tau),\ \mathcal K_L(A,\tau),\
\frac{\sigma_{ab,L}n_L^a n_L^b}{H_L}(A,\tau)\right)
```

with a transported direction on the first mark. Show the matched FL curvature alongside the signed curvature, since curved FL solutions also have zero shear. Retain the signed quadrupole, radiation fraction offset, both Weyl fields, regional bounds and errors at the same event. If only a measurement is available, label it with its physical connection and leave the reconstructed coordinate unfilled. Mark preparation, first nonlinear contrast, loss of control and any change of matter model.

| View | What advances | What must remain fixed |
|---|---|---|
| Background history | $`N_{\rm ref}=\ln(a_{\rm ref}/a_0)`$ on the expanding FL solution | Source model and convention for matching clocks. This parameter belongs to the reference. |
| Motion at a given resolution | Proper time on a marked line or pair | Physical length, observer identification, projection and measurement prescription. |
| Comparison between resolutions | Proper length $`L`$ | Same physical events and underlying solution. Compare direct transfer with two successive changes of physical band, including inherited sources and histories. |

The proposed state contains the constrained frame and matter fields, the sky and whatever additional variables or past data are needed for prediction. The axes are projections. A regional supremum is a diagnostic and may change its maximising site. Plot labelled alternative velocities where the [prediction test](#prediction-test) fails. If a scaled variable becomes singular at turnaround, continue the regular dimensional equations or stop the plot. Do not identify a time sequence with a flow in resolution.

### Epochs and domain of validity

| Interval | Role in the comparison | Limit of the present model |
|---|---|---|
| Radiation domination through matter–radiation equality | Carry the FL comparator and specify the initial thermal and gravitational data. | A physical early history needs interacting species, collision terms and consistent matching through decoupling. |
| Free streaming with single-stream matter | First controlled comparison of small seeds, differential expansion and resolved evolution. | State the initial epoch, neglected interactions and region before caustics. A collisionless calculation cannot infer its own primordial preparation. |
| Nonlinear clustering | Seek finite density contrast while the resolved geometry stays controlled. | At stream crossing the single dust velocity fails. Continuing requires kinetic matter or a justified stress model and renewed frame and constraint checks. |
| Late acceleration | Compare expansion, signed curvature and the source of acceleration with the conserved FL control. | An isotropic residual can shift the FL trajectory. A change of expansion alone does not identify a new source. |

Use [Tsagas, Challinor and Maartens](https://arxiv.org/abs/0705.4397) for covariant evolution, [Maartens, Gebbie and Ellis](https://arxiv.org/abs/astro-ph/9808163) for interacting radiation, [Meures and Bruni](https://arxiv.org/abs/1103.0501) as a dust growth comparison and [Clarkson and Maartens](https://arxiv.org/abs/2610.04284) for the kinetic matter issue. A dust-only exact solution can check a growth law. The coupled photon calculation still needs its own constraint-compatible data and response test.

## Existing controls for the comparison

### Radiation smallness at each length

With $`E_0=E(0)\le C_0\epsilon`$ in the [D18 norm](supplementary-materials/STAGE-D18-BOUNDS.md#3-finite-time-estimate), the [conditional result](supplementary-materials/STAGE-E7-PROJECTION.md#2-resolution-and-the-physical-connection) is

```math
\max_{\widehat L\in\{\pi/8,\pi/4\}}
\left(\max_{m\in\{v,P,R\}}\lVert m_L\rVert_{3,L}+\lVert U_L\rVert_{2,L}\right)
\le C_T E_0 .
```

For each normalised moment form all ordered words in projected time and spatial derivatives scaled by the fixed expansion scale, including the identity. Take a regional supremum of the full tensor norm for each word. The [inventory](supplementary-materials/STAGE-D18-BOUNDS.md#1-what-is-being-counted) defines the counts.

| Moments | Through order | Almost-EGS requirement | E7 result under the stronger data |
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

The [matched data](outputs/E2-pair.csv) hold the orientation and marked centre fixed. At the E2 crest the two phases $`s=\pm1`$ yield $`(\dot j_{\pi/8},\dot j_{\pi/4})=s\,2k\alpha(1,-1)`$ in E2 units. The profiles therefore fail this test in the flux component. At the E6 node opposite mixed derivatives do not imply opposite instantaneous dipole rates. If additional variables restore a rate at one event, determine how those variables evolve and whether they preserve the constraints. The same test applies to any proposed enlargement.

### Accepted fixed-resolution representation

[Fig. 19](README.md#f19--from-the-fl-orbit-to-local-departures) follows the FL density orbit and displays shear and radiation fraction against expansion and signed quadrupole in one plane solution. Its two transverse views do not include the resolved flux as an axis. Opposite flux rates in E2 alone cannot justify opposite arrows in either view. The [velocity comparison](README.md#which-way-does-the-state-move) separates E2 from the local E4 and resolved E6 tests. Preserve the [signed controls](outputs/D19-views.csv), physical clock, camera and [visual conventions](supplementary-materials/PROJECT-EVIDENCE.md#accepted-fixed-resolution-representation).

## Future situation

### Version roadmap

This is the single schedule. [Version policy](VERSION_POLICY.md#13-current-and-future-situation) governs numbering. The [full ledger](VERSION_POLICY.md#4-historical-version-ledger) and [stage record](#programme) retain earlier decisions.

| Version | Physical or technical question | Decision |
|---|---|---|
| v1.9.0 · accepted | Does the third longitudinal dipole derivative stay controlled? | Conditional E5 estimate on a common smooth interval. |
| v1.10.0 · under review | What does a vanishing dipole conceal? | Review the E6 constraints, derivative orders and signed slopes independently. |
| v1.10.1 · under review | Do invalid window inputs and stale review fields fail the checks? | Preserve the [regressions and reproduction evidence](AUDIT.md#maintenance-review). |
| v1.11.0 · under review | Which resolved bounds and velocities follow in the plane class? | [Conditional estimate and projection test](AUDIT.md#e7-review). No closed evolution follows from the two mean profiles. |

The [next comparison](#next-gate) tests matter growth and the curvature balance in one resolved description. Start analytically. New simulations remain paused. No further component survey or new version is scheduled. The following comparisons depend on their own physical prerequisites.

| Later question | Prerequisite | Required output |
|---|---|---|
| How sensitive is the FL reference to the source content? | Reproduce the photon-only control with the original normalisation. | Separate, labelled FL comparison with massless neutrinos and recorded equality, curvature and acceleration checks. |
| Can the description change physical band? | A successful fixed-length match with propagated sources and constraints. | Test what enters or leaves the retained state as wavelengths cross a physical cutoff. Compare the effects on the same observables. |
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

Require an estimate or a precise obstruction for the history comparison, independent checks and one reproducible representation of its domain and limits. An obstruction must name the failed matching assumption and observable. The maintainer decides acceptance and release separately. No candidate, release date or new tag is scheduled.
