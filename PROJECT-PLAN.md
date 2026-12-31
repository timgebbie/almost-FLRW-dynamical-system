# Project plan — Almost-FLRW dynamical systems

**Version:** v1.10.1 · 31 December 2026 · E6 under review

## Scientific objective

Determine the dynamical status of observationally constrained almost-FLRW geometry in the exact 1+3 covariant Einstein–matter equations. Establish the exact FLRW invariant subset first, then distinguish evolution within the subset from nonlinear departures from it. Smallness is imposed as a condition on solutions, not as an instruction to discard exact nonlinear terms.

RW denotes geometrical symmetry; FL adds the field equations and dynamics. The almost-EGS result supplies conditional almost-RW controls in the Einstein–Liouville class. This programme asks whether the exact dynamics propagate those controls, with empirical near-flatness a separate condition. See the README and supplement for the accepted distinction.

## Current situation

**What is the dynamical status of an almost-FLRW universe?** Start from a constrained family near the geometric FL subset. Which departures remain small, which grow, and which approach zero as the universe expands? Which of these conclusions survive a change of physical resolution? See [time, scale and observation](#time-scale-and-observation) and the [Buchert comparison](#buchert-comparison).

**Priority** Regional propagation of the almost-EGS bounds in the exact 1+3 system.

**Milestone** A single phase-space representation of the stability argument.

**Review** E6 under review. E5 is accepted. Development is paused. The two mean profiles leave the direction of motion undetermined.

The [FL reference](README.md#f1--flrw-from-first-principles) fixes the background flow. The [plane estimate](supplementary-materials/STAGE-D18-BOUNDS.md) controls a restricted family at fixed resolution. [Fig. 23](README.md#f23--how-a-hidden-octopole-reaches-the-dipole) links the resolved third dipole derivative to an underlying spatial derivative at the initial event. The [fixed-length estimate](supplementary-materials/STAGE-E5-RESOLVED-DIPOLE.md) controls that longitudinal component on the same regular interval. [Fig. 24](README.md#f24--what-a-vanishing-dipole-can-conceal) gives a longitudinal mixed derivative bound and an example where the mean profiles fail to determine the signed values. Extending the argument to all tensor components requires a specified connection.

[Next gate](#next-gate) · [Audit procedure](AUDIT-PLAN.md) · [Version roadmap](#version-roadmap) · [Evidence by stage](#programme)

## Scientific deliverables

| Question | Required result | Evidence and gap |
|---|---|---|
| How does the universe evolve within FL? | An invariant state space with equilibria, invariant faces, directed trajectories, a Planck-normalised orbit, signed curvature and local deceleration. | [F1](figures/FLRW-baseline-panel.png)–[F3](figures/FLRW-near-flat-panel.png) establish the reference on their stated domains. The spectrum within FL says nothing by itself about transverse stability. |
| What can move away from FL? | A constrained 1+3 state, exact evolution and a class of admissible data. Show how the FL subset is recovered. Identify independent degrees of freedom, constrained quantities and observables. | [D1](supplementary-materials/STAGE-D-CONTRACT.md) specifies the state. D2 and D4 give restricted nonlinear trajectories. D6–D8 supply partial rotating evidence. Their union is not a closed system. |
| What keeps a solution close, or allows departure? | For a stated class and interval, bound transverse geometric quantities from independent data or demonstrate exactly where the argument fails. Test the radiation hypotheses and the geometry separately. | [D3](supplementary-materials/STAGE-D3-REGIONAL.md) gives an exact obstruction to propagation from initial low moments alone. D9–D16 inform the assumptions. [D18](supplementary-materials/STAGE-D18-BOUNDS.md) uses stronger initial data. A general nonlinear stability result remains open. |
| How is the argument seen in phase space? | **One reproducible representation** connecting the FL reference, transverse trajectories, domain of control and failures. Every curve must identify its equations, initial data, constraints and limitations. | Use the [linked views](#accepted-fixed-resolution-representation) with the D17 comparison, D18 estimate and D3 counterexample. A view of the fields alone cannot decide membership of the almost-FLRW class. |
| What remains after coarse-graining? | A matched description at more than one physical resolution. Test separately whether RW geometry emerges and whether the surviving sources give the specified FL dynamics. | [E1](README.md#f20--one-radiation-field-at-two-proper-lengths) tests the momentum equation at two lengths. In [E2](README.md#f21--what-information-survives-averaging) the two sets of means can hide opposite flux rates. [E3](README.md#f22--the-pressure-gradient-hidden-by-a-window) exposes a hidden stress even with the initial flux response. [E4](README.md#f23--how-a-hidden-octopole-reaches-the-dipole) identifies an independent spatial octopole contribution. A closed scale flow and infrared attraction remain open. |
| Can resolved radiation still support an almost-EGS argument? | Compare the same [ordered norms and margins](#radiation-smallness-at-each-length) and the geometric response on a common region. Identify which variables must be added to predict them. | The [D18 inventory](diagnostics/D18-inventory.csv) gives the requirements. [E2](diagnostics/E2-inventory.csv) samples nine of the 45 smallness entries. [E5](README.md#does-the-bound-persist) bounds one third-order time component from stronger data. [E6](supplementary-materials/STAGE-E6-MIXED-DIPOLE.md) separates mixed longitudinal components from the full tensor norms. Effective transport and constraints still need justification. |

**How to advance the physical argument.** Each new result should identify which 1+3 equation propagates a stated almost-EGS condition, which independent data it needs, or which counterexample prevents that inference. State what changes for the geometric response. A calculation of a resolved moment alone cannot settle geometric stability.

In the README, put the latest result first. A caption should identify the physical contrast in the panels, link the governing equation or hypothesis and explain the inference and its limit. Use a table when a few signed values make the comparison more directly. Keep numerical precision, run details and decisions with the supporting evidence.

The [division of responsibilities](CUSTODY.md) separates physical assumptions, mathematical verification, numerical implementation, visualisation and validation. Keep derivations in the [supplement](supplementary-materials/README.md), histories and checks with the calculation and claim limits in the [audit](AUDIT.md#claim-status). The [preprint](preprint/README.md) is a dated P1 draft. The analytical Letter belongs to a separate stream.

## Future situation

### Version roadmap

This is the single forward plan under [Secs. 2 and 13 of the version policy](VERSION_POLICY.md#13-current-and-future-situation). **v1.9.0 is the latest accepted scientific checkpoint.** The v1.10.0 study and its v1.10.1 correction are under review. Scientific development is [paused](AUDIT.md#project-audit-and-pause) at this point. Proposed versions indicate a possible sequence of compatible contributions. No future version, tag or candidate is authorised by this table.

| Version | Decision | Evidence required before advancing |
|---|---|---|
| v1.1.7 · accepted | Retain the FL reference, restricted trajectories and local estimates. | Use the [accepted evidence](AUDIT.md#claim-status) with its original limits. |
| v1.2.0 · accepted | Can the existing solutions be compared in a common constrained state space? | Reconstruct the FL limit and at least one nonzero transverse family. Compare with the exact D3 control. Identify any missing variables or inequivalent clocks. Report the first obstruction if matching fails. |
| v1.3.0 · accepted | Which transverse departures stay controlled in the matched class? | Supply an estimate uniform across the family on a common regular interval or a precise obstruction. Compare geometry with radiation regularity. Identify what changes when rotation is admitted. |
| v1.4.0 · accepted | Can the complete argument for that class be read in one phase-space representation? | Reproduce the agreed linked views. Test the signs at the extrema and the missing gradients at the nodes. State the conditional estimate alongside the counterexample. Review the scientific result separately from release readiness. |
| v1.5.0 · accepted | Can the same class provide a controlled test for the covariant RG work? | Compare the same solution at two physical resolutions. Specify the trial fields, their constraints and the two maps from the same solution. Test whether the resolved data define a map between lengths. Test RW geometry and FL dynamics separately. |
| v1.6.0 · accepted | Can a resolved state predict the photon flux rate without consulting the underlying solution at the window ends? | Compare a single-length prediction with one retaining additional spatial or scale information on independent initial data. Test area evolution, constraints and the measured part of the radiation inventory. |
| v1.7.0 · accepted | Does the extra information required for prediction itself evolve in a controlled way? | Follow the first missing variable on independent data. Test its balance and the constraint and area residuals. Establish an estimate for the affected ordered radiation derivatives or isolate the next missing term. |
| v1.8.0 · accepted | Does the stress response admit a predictive balance? | Test a matched pair with the stress response supplied. Bound the next source or exhibit its independent effect on the ordered dipole derivatives. |
| v1.9.0 · accepted | Does a bound on the resolved third dipole derivative persist on a common interval? | Use the D18 assumptions and both proper lengths. Control motion of the ends, area, energy and the constraints or identify the first missing estimate. |
| v1.10.0 · under review | How does the order of spatial and time differentiation affect the resolved dipole? | Use the central dust frame. Derive both orders, test the commutator at the same lengths and recover FL. Identify any additional connection data needed. |
| v1.10.1 · under review | Can invalid data or missing review fields pass the checks? | Reject non-finite data and undefined normalisations. Verify the newest audit entry independently. Preserve the valid physical outputs. |
| v1.11.0 · proposed | What part of a resolved trajectory is controlled and what determines its velocity? | Verify the returned tensor estimate or obstruction for this model. Confront the linked views with the FL control and the paired profiles. Identify which directions need more state information. |

Use the next patch on the active line for corrections, for example v1.10.2 after v1.10.1. An unforeseen compatible investigation can take the next minor number if it resolves a named obstruction. Record the reason, test and affected proposals in [AUDIT](AUDIT.md), then move only unopened proposals. A major scientific milestone does not by itself warrant v2.0.0. A different accepted baseline requires a separate decision. The RG project has its own version sequence.

## Next gate

**Review v1.10.0 with the [v1.10.1 maintenance findings](AUDIT.md#maintenance-review).** Which derivatives can be recovered from a dipole that vanishes on a dust worldline? Read [Fig. 24](README.md#f24--what-a-vanishing-dipole-can-conceal) with the [derivation](supplementary-materials/STAGE-E6-MIXED-DIPOLE.md) and [E5 acceptance](AUDIT.md#e5-acceptance).

| Physical test | Evidence to review |
|---|---|
| Can either mixed derivative be inferred from the means and their commutator? | Check the constraints of Eq. (4) at fixed longitudinal expansion. Recover the opposite signs in Eq. (6), the FL zero and the short-wavelength example. |
| What changes with the order of operations? | Compare Eq. (3) with a spatial derivative of the time rate. Test Eq. (1) and the independent local averages in Eq. (7) at both lengths. |
| What does the estimate assume? | Check Eq. (8) against the common smooth interval, positive radiation energy and full D18 norm. The two components do not exhaust the tensor conditions. |

**Paused after E6.** [B-T#1](stream/B-T.md) records the open question under [CUSTODY](CUSTODY.md). [T-B#1](stream/T-B.md) confirms receipt and the E2 sign check. The separate theory stream addresses the 45 ordered smallness norms of the resolved dipole, quadrupole and octopole and the seven bounded fourth-moment norms together. The question requires a stated comparison connection acting on every index, including [the transverse term](supplementary-materials/STAGE-E6-MIXED-DIPOLE.md#6-which-geometry-enters). The two mean profiles already fail to determine the evolution. No further component survey is needed to decide that issue.

**Proposed v1.11.0.** Reopen with an explicit argument or obstruction as described in [NEXT](NEXT.md#when-to-resume). Check its hypotheses in the plane model. Determine the effect on the [linked phase-space representation](#accepted-fixed-resolution-representation) at the two lengths. Identify the controlled departures and distinguish a projection with multiple possible velocities from a state with a determined evolution law. Use one comparison with the FL control and paired solutions. Preserve any missing term and its geometric consequence. A closed effective system requires consistent transport and constraints as well as the radiation bounds.

### Prediction test

These criteria apply to a specified proposed state. The [two mean profiles](supplementary-materials/STAGE-E2-WINDOW-PREDICTION.md#2-two-indistinguishable-states) already admit different rates under criterion 2. The criteria below are retained for comparison if the state changes.

1. Fix the D4 dust frame, the two E1 lengths, the domain and the units. Give the predictor only instantaneous resolved fields and the central distance measure. Keep the original endpoint fields, time derivatives and later samples for evaluation. Compare substitution at one length with prediction using additional resolved means at nearby lengths.
2. Seek distinct constraint-compatible data with equal retained fields and unequal rates. Also test independent spatial profiles. Use the resolved area and the scalar and momentum constraints to check whether the proposed fields can describe one geometry.
3. Report the [radiation inventory](#radiation-smallness-at-each-length) beside the errors. Compare with an FL control. Check spatial, temporal and width resolution independently. Separate numerical uncertainty from loss of information in projection.
4. A matched pair with different rates rules out deterministic prediction from that state. Quantify any improvement from additional data. Before claiming closure, show how to obtain those data at later times and how they affect the constraints.

### Accepted fixed-resolution representation

[Fig. 19](figures/AlmostFLRW-Linked-Views.pdf) and the [D19 derivation](supplementary-materials/STAGE-D19-LINKED-VIEWS.md) are the accepted reference. Preserve the [signed data](outputs/D19-views.csv) and [checks](diagnostics/D19-checks.txt).

| View | What the reader follows | What must be checked |
|---|---|---|
| A. FL density flow | The flat Planck-normalised orbit in the FL invariant subset. Mark the matched interval on the orbit. | RW describes symmetry. FL supplies the dynamics for the stated sources. Keep the independent curvature test. |
| B. Signed shear | The longitudinal quadrupole $`P=\pi_{11}/\mu`$ and shear $`S=\sigma_{11}/H`$ against $`h=H/H_{\rm ref}`$. | Crest and trough label the initial extrema of **P** in one D4 solution. Equal initial magnitudes and zero shear give opposite initial shear rates. Compare the two homogeneous [D2 histories](outputs/D17-comparison.csv). |
| C. Radiation fraction | Keep the same $`(h,P)`$ plane and replace the height by the local radiation fraction minus the FL value at equal elapsed dust proper time. | Follow each colour from B. Both initial offsets vanish. Check the subsequent signs against a second numerical formulation. |

**Visual conventions.** Blue follows the FL reference. Orange follows the positive initial quadrupole extremum and teal the negative one. Give the sign in the label so that colour is optional. Open and filled circles delimit the interval. Arrows follow increasing proper time. B and C share a camera, axis scales on their common plane and dashed projections onto it. The mesh joins nearby dust worldlines. It is a sampled family within one solution. Use the same meaning for each symbol across figures and label all scale factors.

**Checks to preserve.**

1. Recover the [D17 sites](outputs/D17-sites.csv) from the signed fields. At the nodes the initially isotropic skies have opposite dipole rates. A local match to FL cannot determine the spatial stress gradient.
2. Relate the quadrupole to one radiation input and the shear to a geometric consequence. State the [D18 assumptions](supplementary-materials/STAGE-D18-BOUNDS.md), including the full initial brightness and a common smooth interval. The amplitude $`\eta`$ and wavenumber $`k`$ specify the data. The family parameter $`\epsilon`$ controls regional norms. No numerical threshold is known for this run.
3. Contrast the [D3 and D9 control](outputs/D9-scaling.csv), where a uniform radiation derivative bound fails while the geometry remains FL. Do not draw a stability boundary from the mesh. Require a fresh reconstruction from the checked inputs and a review of the caption with the figure.

**Rotating extension.** D4 has zero vorticity by symmetry. Once constraint-compatible rotating histories exist, compare a linked $`(h,S,W)`$ view with B on their shared $`(h,S)`$ plane, with $`W=|\omega|/H`$. Retain $`\omega^a/|\omega|`$ where defined, the derivative bounds and magnetic Weyl constraints. Keep this conditional study separate from the fixed-resolution figure and the physical scale comparison.

**How many dimensions?** Identify the signed data required to evolve a solution, the [regional diagnostics](diagnostics/D18-inventory.csv) used to test its almost-EGS bounds and the coordinates used to display it. Each bound needs a domain, normalisation, margin and source of evidence. Track what is measured, proved, imposed by symmetry or unavailable. The number of diagnostics gives no minimal dimension for a predictive model.

The [D17 spatial profiles](functions/state_comparison.py) remain available for independent tests. The [header diagram](README.md#conceptual-framework) describes a proposed change of resolution. Fig. 19 follows time at fixed resolution. Fig. 20 compares two fixed lengths. Fig. 21 tests prediction and identifies the largest of the sampled radiation norms. No autonomous scale flow or finite closure is established.

### D17 comparison criteria

Use the [physical frame](#physical-frame-and-almost-egs-smallness) and a common definition of the target. No new angular calculation or wavelength survey is scheduled.

1. **State and constraints.** Start with the D1 geodesic dust frame, dust, collisionless photons and constant cosmological term. Retain kinematics, both Weyl tensors, the full radiation distribution and the spatial information needed by the constraints. Distinguish geometric FL with compatible stress from the smaller isotropic-distribution subset. Identify each symmetry reduction and any omitted modes.
2. **Comparison.** Match a reference event, expansion scale, sources and interval for each admissible comparison. Recover the FL orbit and compare D2 homogeneous shear and D4 spatial photon stress with their respective FL limits. Keep the early toy model distinct from the Planck-normalised reference. Test the matching before overlaying any curves.
3. **Evidence.** Track signed departures where available and normalised bounds on shear, rotation, Weyl curvature and gradients. Record expansion, local deceleration and signed curvature separately. Respect the domain of intrinsic spatial curvature. Label each quantity as evolved, derived, supplied, zero by symmetry or unavailable. Distinguish growth away from the FL set from drift along it.
4. **Falsification.** D3 must remain geometrically FL even when its radiation derivative loses uniform control. D2 must retain its nonzero shear. Check the Einstein constraints and FL limit independently. If different states share displayed coordinates but have different projected velocities, document the missing information. A projection need not define an autonomous flow.

**First check using existing data.** The [D2 histories](outputs/D2-histories.csv) use expansion time, whereas [D4](outputs/D4-plane.csv) uses scaled dust proper time. Both have a present anchor. Their early anchors differ ($`N_a=-10`$ and $`-8`$). Match physical sources and reference expansion without forcing identical local expansion in the presence of shear. Use $`dN=H\,dt`$ along each expanding worldline.

In [D4](supplementary-materials/STAGE-D4-PLANE.md), the events at $`x=0`$ and $`x=\pi/4`$ start with identical densities, expansion, deceleration, scalar curvature and zero shear. Their photon quadrupoles have opposite signs. The initial shear equation gives $`\dot s(0)=r_0 P`$ in D4 units. Dropping the stress and associated Weyl information would assign opposite shear velocities to the same displayed point. This gives a concrete test of what a phase portrait hides.

**Stop** if the states, constraints, clocks or norms cannot be compared. The next intervention must name the missing term, how it affects the stability conclusion and how a control will detect it. A derivative survey is justified only if it resolves that specific gap. Preserve a failure as evidence.

### Radiation smallness at each length

[Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) uses a family parameter $`\epsilon`$. Fix a common connected region $`\mathcal U`$, the physical congruence, an orthonormal frame for reporting components and one constant $`H_*>0`$ with $`1\le H/H_*\le h_*`$. Use the normalised physical brightness moments $`v,P,R`$ of [D1](supplementary-materials/STAGE-D-CONTRACT.md). Take all ordered compositions of the projected spatial and time derivatives scaled by $`H_*^{-1}`$, including the identity. Retain the derivative indices. The [45 regional norms](supplementary-materials/STAGE-D18-BOUNDS.md#1-what-is-being-counted) must each be bounded by a constant times $`\epsilon`$ uniformly as $`\epsilon\to0`$. Geometry is a separate consequence to test.

For a specified map $`\mathcal C_L`$, transport the physical moments and divide by the resolved energy density. Declare the comparison connection, time derivative at fixed proper length, domain and units. The proposed full diagnostic is

```math
\epsilon_{\rm EGS}(L;\mathcal U)=
\max_{\substack{X\in\{v,P,R\}\\0\le n\le3\\
W_L\in\{\mathcal D_L,\mathcal T_L\}^n}}
\sup_{p\in\mathcal U}\|W_L X_L(p)\|.
```

| Quantity | What a result must specify |
|---|---|
| Family parameter $`\epsilon`$ | Independent data, common interval and constants uniform across the family. The brightness amplitude, empirical curvature budget and scale $`L`$ are separate. |
| Full regional diagnostic | All 45 norms, their locations or bounds and the derivative conventions. A bound at one length needs its own constants. Uniformity over lengths needs proof. |
| Sampled subset $`\widehat e_I(L)`$ | Index set $`I`$, sampled events, maximum for each entry, largest contributor and numerical sensitivity. Leave missing entries blank. Finite sampling supplies no upper bound on the regional supremum. |
| Other hypotheses | Record the seven bounded fourth-moment norms separately. Check the energy and expansion budgets, radiation dilution, rotation regularity and inverse and absorption margins. Reassess the source and transport equations before applying [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391). |
| Geometric response | Compare shear, rotation, Weyl curvature, gradients and constraint propagation with the radiation controls. A failure of a sufficient hypothesis leaves the geometric conclusion open. |

Use one set of events and normalisations across lengths. At fixed length follow time evolution. At fixed events compare lengths. Keep the individual norms when the maximum changes hands. A maximum can have a corner even for smooth fields. Use finite differences or one-sided bounds until differentiability is justified. The derivative of a flux with respect to log width is a separate observable. Neither two measurements nor a falling maximum establishes an autonomous RG equation or an infrared fixed point.

### Stability test

[Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) gives conditional regional bounds. To establish dynamical persistence, derive the required bounds from independent admissible data, with constants independent of the smallness parameter. Retain the ordered derivatives, fixed expansion scale, redshift, energy and inverse margins. Test D3/D9 against any proposed estimate. Avoid assuming a small directional residual which already bounds the shear. Follow the geometric response even when a sufficient radiation condition fails.

For rotation, separate stretching from dilution, test the magnetic Weyl and remaining Ricci and Bianchi constraints, and check the vorticity derivative and absorption hypotheses. Include terms generated by vector products. A vector first variation or an irrotational solution cannot decide the rotating problem. State separately what is established for finite time, what suggests attraction, and what remains untested. A finite collection of numerical trajectories cannot establish a uniform theorem.

## Next release milestone

The maintainer accepted the [fixed-resolution representation](#accepted-fixed-resolution-representation) at v1.4.0 for the stated plane class. The scale studies have a separate scientific review. Neither acceptance nor a version number schedules a release.

Identify the constrained covariant state, invariant FL family, Planck reference orbit, transverse evolution and regional almost-EGS hypotheses. Distinguish a proven family estimate from a sample whose margins remain unresolved. Keep the independent curvature budget visible in the argument. Record any degrees of freedom lost in projection. A projected trajectory need not define an autonomous flow. One representation of the stability argument does not require the same phase space at every physical resolution. Do not interpret a missing derivative estimate as a physical instability.

For release review, require a substantive propagation result or precise obstruction in the declared class, independent checks, reproducible trajectories or counterexamples and a single agreed representation linking the evidence. State the limits of the result against [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391). A local angular inversion or a version repair alone is insufficient.

Only after that scientific review and a decision to tag and release would a release candidate be useful. The release number, date and decision remain open.

Preserve the [accepted evidence](AUDIT.md) and use [NEXT.md](NEXT.md) for the live handoff.

## Connection to the covariant RG project

**Stage E.** The [supplement, Sec. 4.5](supplementary-materials/README.md#45-future-direction-covariant-coarse-graining-and-infrared-cosmological-dynamics) identifies the classical UV theory with the resolved nonlinear 1+3 equations. Scale-dependent almost-FLRW dynamics are a proposed intermediate description. The exact FL invariant subset supplies a reference against which to test the proposed IR limit.

| Keep fixed | Vary | Question |
|---|---|---|
| Physical resolution | Proper time along the specified congruence | Do departures from FL remain small, grow or decay? |
| Underlying solution and matched physical events | Proper coarse-graining length | Which resolved departures and unresolved correlations persist as the resolution changes? |

**Angular control for Stage E.** Use [Gebbie (2026b), Eqs. (3) and (6)](supplementary-materials/LOCAL-REDSHIFT.md) at a fixed event in the physical frame. Vary the sky weights with the fields and length fixed, then hold the weights fixed when comparing lengths. Recover the expansion monopole for a uniform sky and the longitudinal and transverse eigenvalues for the respective directions in D4. The sky window cannot supply a missing width response.

**Shared output.** Record the fields, signed components, normalisations, frame, domain and constraint residuals with each time trajectory. The RG investigation must specify tensor transport, the averaging domain and effective sources. Reassess the almost-EGS hypotheses at each resolution. If induced sources change the equations, derive their contributions to the estimates before using a geometric bound. Compare evolution followed by coarse-graining with coarse-graining followed by effective evolution. Retain any difference, including its contribution to the constraints. Grid refinement tests numerical accuracy. Varying a wavelength changes the data. Neither operation supplies that comparison.

**Three controls.** Preserve exact FL. Test whether a smoothing prescription that preserves parallel homogeneous fields retains homogeneous Bianchi I shear. Use the D3 sky to check for information hidden by the stress tensor. A small resolved shear can coexist with a finite shear variance in the expansion equation. Track both before inferring an effective dynamics.

**Separate infrared questions.** First require compatible homogeneous and isotropic geometry, including reconstruction and spatial curvature. Then test the Friedmann and Raychaudhuri equations with the specified matter content. Surviving isotropic correlations may change the effective source even if the RW test succeeds. Attraction under expansion and attraction under coarse-graining are independent claims.

### Effective phase space and reconstruction

**What must a state predict at resolution L?** Begin with a specified observable, time interval and error tolerance. Distinguish the constrained 1+3 fields, the quantities a projection displays, and the variables a closed effective theory needs. The latter may form a new phase space at each resolution. Closure can require new correlation variables, effective sources or a history even when the resolved description retains fewer spatial modes.

| Stage | Test | Decision |
|---|---|---|
| D17 and D18 | Use the opposite dipole rates and the D3 geometric degeneracy to identify lost information. | Separate a missing state variable from a failure of a regional bound or a geometric instability. |
| v1.4.0 linked views | Identify each projected trajectory, hidden degrees of freedom and the type of boundary supported by the evidence. | Distinguish the edge of a sufficient almost-EGS estimate from a dynamical separatrix or an invariant transport barrier. |
| v1.5.0 scale comparison | At matched events compare resolved evolution with the effective prediction, including the effects of noncommutation. | Report residuals, constraints and uncertainty at each scale. Allow different effective variables and specify how shared observables are matched. |
| v1.6.0 prediction | Withhold endpoint information. State exactly which resolved fields, neighbouring lengths or correlations enter the prediction. | Check the flux rate and constraints on independent profiles before proposing an effective state. |
| v1.7.0 evolution | Withhold later neighbouring profiles and test evolution of the signed width response. | Check the first missing term against the dipole time derivative and area evolution. |
| v1.8.0 stress response | Match both initial responses and vary the octopole. | Separate the signed prediction problem from an estimate in terms of spatial derivative bounds. |
| v1.9.0 interval estimate | Keep the same dust centre and physical lengths. | Control the moving window and energy denominator from stronger initial data. |
| v1.10.0 mixed derivatives | Fix the initial longitudinal expansion and vary the sign of the dipole. | Compare the two orders after resolution and the means of both local derivatives. Identify the geometric datum hidden by the means. |

[Delay reconstruction under uncertainty](supplementary-materials/STAGE-D17-STATE-COMPARISON.md#5-reconstruction-and-closure) is a possible way to identify predictive variables. A [KAM interpretation](supplementary-materials/STAGE-D17-STATE-COMPARISON.md#6-which-boundary) requires a suitable dynamical sector and evidence for invariant tori and their role in transport. Both are deferred. No new milestone is assigned.

After the prediction test, require an evolution equation or a controlled error for any additional field. If the effective equations change, rederive their contribution to the [radiation and geometric estimates](#radiation-smallness-at-each-length). Only then test a family of maps for composition, dependence on the chosen window, stability across a range of lengths and separate RW and FL limits. These remain conditional research questions.

### Time, scale and observation

| Quantity | Role in the comparison |
|---|---|
| Dust proper time $`t`$ and local expansion $`N`$ | Follow the constrained trajectory along a specified congruence. Compare matched events. Rotating dust admits no orthogonal dust foliation. |
| Proper length $`L`$ | Specify the physical resolution of a proposed covariant map $`X_L=\mathcal C_L[X]`$. Compare the same solution at matched events as $`\ln(L/L_0)`$ varies. Distinguish a fixed proper length from a comoving window which expands. |
| Wavenumber $`k`$ | Describes a mode of the input solution. On flat FL, its proper wavelength is $`2\pi a/k`$ for comoving $`k`$. The ratio $`kL/a`$ compares that mode with a proper window. The periodic D4 mode label needs its own physical calibration. |
| Radiation rank $`\ell`$ | Resolves direction on the local sky of a specified observer. The dipole, quadrupole, octopole and rank four enter [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391). Their projected spatial derivatives are independent information. Truncating the angular hierarchy does not define a spatial average. |
| Redshift $`z`$ | Along a null ray $`1+z=E_{\rm em}/E_{\rm obs}`$ with $`E=-u_a p^a`$ in the respective physical frames. This differs from the local radiation dilution rate $`d=-\dot{\ln\mu}`$ used by [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391). In D4 the symbol $`z`$ denotes direction cosine. |
| Conformal time $`\eta`$ | In the FL comparison $`d\eta=dt/a`$. In flat FL with $`c=1`$, radial comoving distance is $`\chi=\eta_{\rm obs}-\eta_{\rm em}`$. D3 uses conformal time for streaming. No common conformal clock is assumed for general data. |

For a narrow source shell on the flat FL reference, the small-angle estimate $`\ell\simeq k_\perp\chi`$ uses a transverse comoving wavenumber. Equivalently a feature of angular size $`\theta`$ subtends proper length $`D_A(z)\theta`$. The [radiation projection described by Hu and Dodelson (2001)](https://arxiv.org/abs/astro-ph/0110414) weights a range of modes and source events. No unique identification of $`L`$ with $`\ell`$ follows. Measurements on one past light cone cannot by themselves certify the regional derivative bounds.

### Buchert comparison

In the [irrotational dust problem of Buchert (1999)](https://arxiv.org/abs/gr-qc/9906015), a comoving spatial domain has volume scale factor $`a_{\mathcal D}=(V_{\mathcal D}/V_{\mathcal D,0})^{1/3}`$. Its averaged scalar equations retain the curvature and kinematical backreaction

```math
Q_{\mathcal D}=\frac{2}{3}\left(\langle\Theta^2\rangle_{\mathcal D}
-\langle\Theta\rangle_{\mathcal D}^2\right)-2\langle\sigma^2\rangle_{\mathcal D},
\qquad \sigma^2=\tfrac12\sigma_{ab}\sigma^{ab}.
```

This is a scalar benchmark in its dust limit with the same domain and averaging prescription. The transported volume of one domain may grow even if no comparison between resolutions has been made. [Buchert and Carfora (2002)](https://arxiv.org/abs/gr-qc/0210037) also address scale dependence and geometrical smoothing.

Our proposed comparison asks which signed shear and Weyl components, radiation moments and correlations must be retained to evolve the resolved state and propagate its constraints. A domain expansion history and $`Q_{\mathcal D}`$ alone cannot recover those quantities. Recheck the almost-EGS hypotheses at each resolution, including the effects of smoothing on derivatives and normalisation. Effective stress or modified radiation transport may take the resolved equations outside the hypotheses of [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391). In that case identify the extra terms before applying any geometric bound.

## Later investigations

The general fourth harmonic of log brightness is parked. Reconsider it only for an identified failure of the physical moment estimate. General rotating closure and unrestricted spatial dependence need their own evidence. The following acceleration programme has no allocated version.

**Stage F — late-time reacceleration in the trace-free formulation.** The constant-Λ FLRW model already passes from deceleration ($q>0$) to acceleration ($q<0$); this is the null result, not a prediction unique to TFG. The project will investigate a physically distinct mechanism for the late-time acceleration, not introduce an ad hoc time dependence in $\Lambda$. Use the preferred trace-free formulation of [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391), Sec. V, and retain the following order:

1. Fix the physical source split, congruence and observational reference, preserving the dust/photon assumptions wherever claimed. The conserved TFG branch with the same integration constant is GR; test exact agreement first.
2. Determine whether a Stage E effective stress or exchange current follows from a stated physical hypothesis and covariant coarse-graining. A varying $\Lambda_{\rm eff}$ needs $\nabla_b\Lambda_{\rm eff}=\kappa J_b$ with integrable $J_b$, and total effective stress conservation. A conserved additional stress is another candidate. A pure trace reshuffle is physically degenerate.
3. Require a closed, constraint-compatible FL and transverse system, with the Stage D geometric, radiation and derivative controls. Recover the accepted reference in the null limit before investigating deviations. Do not weaken the almost-EGS hypotheses silently when effective flux or anisotropic stress is present.
4. Compare the onset redshift, $q_0$, $q\to-1$ versus other admissible asymptotics, $H(z)$ and distances; later test growth, shear/Weyl and radiation effects against independent observations. A change in $q$ alone is not enough to identify gravity, source physics or coarse-graining; a small $q<-1$ excursion in a curved constant-Λ control is not evidence of phantom matter. The Planck-projected background is a comparison reference, not a refit of the new model.

**Observational control for Stage F.** Include [the fixed-endpoint test](supplementary-materials/LOCAL-REDSHIFT.md#stage-f) in the identifiability proposal. Under an intermediate threading change, retain both physical endpoint factors and require the same observed redshift. Compare source models under matched sky selection, depth, optical distance and estimator. Vary selection on the conserved reference before attributing a shift to dynamics. Keep the local expansion, deceleration and a fitted Hubble constant separate.

Stages E and F may inform one another, but the closure and physical source identification are separate gates. The first deliverable for F will be a mathematical consistency and identifiability proposal, not a fitted model.

**Deferred:** general positive-curvature compactification, contracting or bouncing models, general spatially inhomogeneous closure, observational calibration and implementation of new trace-free source physics (Stage F). The project is not an f(R) model, nor a claim to solve quantum gravity.

## Programme

Record through the review of v1.10.1. The [roadmap](#version-roadmap) governs proposed work. Earlier experiment specifications below are retained for reproducibility.

| Stage | Scope | Evidence at the checkpoint |
|---|---|---|
| A / P1 | Exact FLRW mathematics | Accepted with the v0.3.3 consolidation |
| B / P3 | Visual grammar | F1 paired geometry and flow; F2 density/deceleration histories; F3 signed curvature response; F4 signed Bianchi trajectories, F5 free streaming and F6 spatial response; optional alternative projection deferred |
| C / P2 | Verified trajectories | Accepted in v0.4.0: full interval, solver sensitivity, independent dimensional reconstruction |
| C / signed control | Near-flatness within FL | Accepted v0.5.0: signed domain, two-system sweep, analytic sensitivity and F3 |
| P4 | Repository migration | Accepted v0.5.0 integrated on main |
| D1 | Exact almost-FLRW transverse contract | Accepted v0.6.0: state, constraints, Almost-EGS source comparison, local projection/curvature and homogeneous initial-data checks |
| D2 | First exact transverse trajectories | v0.7.0 accepted: axisymmetric Bianchi I, exact brightness characteristics, independent energy/Weyl integration, tangent sensitivities and F4 |
| D3 | Regional dynamics | v0.8.0 accepted with conditional estimates and exact streaming obstruction. Rotating case open |
| D4 | Plane-symmetric photon stress | v0.9.0 accepted, 18 resolution runs and six controls |
| D5 | Regional regularity | v0.10.0 accepted. Longitudinal components, inversion margins, passive rotation, F7 |
| D6 | Tilted dust and vector dynamics | v0.11.0 accepted with exact initial constraints, first variation and F8 |
| D7 | Dust-frame stretching | v0.12.0 accepted, F9 |
| D8 | Rotation constraints and regional comparison | v0.13.0 accepted, F10 |
| RC1 | Software release review | v1.0.0-rc.1 accepted |
| v1.0.0 | First software baseline | 65 reference files through D8 |
| D9 | Rank-three transport and derivative estimates | v1.1.0 accepted, F11 |
| D10 | Full brightness on photon characteristics | v1.1.1 accepted, F12 |
| D11 | Projected ray variations | v1.1.2 accepted, F13 |
| D12 | Ordered second variations | v1.1.3 accepted, F14 |
| D13 | Ordered third variations | v1.1.4 accepted, F15 |
| D14 | Integrated directional residual | v1.1.5 accepted, F16 |
| D15 | Logarithmic and brightness moments | v1.1.6 accepted, F17 |
| D16 | Higher angular projections | v1.1.7 accepted, F18 |
| D17 | Matched states and projection limits | v1.2.0 accepted, [histories](outputs/D17-comparison.csv) |
| D18 | Regional propagation in smooth plane symmetry | v1.3.0 accepted, [estimate](supplementary-materials/STAGE-D18-BOUNDS.md) |
| D19 | Linked projections of the FL orbit, signed shear and radiation fraction | v1.4.0 accepted, [analysis](supplementary-materials/STAGE-D19-LINKED-VIEWS.md) |
| E1 | Physical resolution of the longitudinal photon momentum balance | v1.5.0 accepted, [proper windows](supplementary-materials/STAGE-E1-PROPER-WINDOWS.md) |
| E2 | Predicting flux and testing the sampled radiation norms | v1.6.0 accepted, [paired phases](supplementary-materials/STAGE-E2-WINDOW-PREDICTION.md) |
| E3 | Evolution of the flux response and hidden stress | v1.7.0 accepted, [width evolution](supplementary-materials/STAGE-E3-WIDTH-EVOLUTION.md) |
| E4 | Stress response and the ordered third dipole derivative | v1.8.0 accepted, [octopole control](supplementary-materials/STAGE-E4-STRESS-RESPONSE.md) |
| E5 | Resolved longitudinal dipole on a common regular interval | v1.9.0 accepted, [finite-time bound](supplementary-materials/STAGE-E5-RESOLVED-DIPOLE.md) |
| E6 | Derivative order and longitudinal expansion | v1.10.0 under review with [v1.10.1 maintenance](AUDIT.md#maintenance-review), [mixed dipole derivatives](supplementary-materials/STAGE-E6-MIXED-DIPOLE.md) |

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
- $q'=-\tfrac12\mathrm{Var}_x(n)\le0$ on the compact nonnegative sector; locate $q=0$ where a crossing occurs;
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

Use the almost-EGS hypotheses of [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) when an estimate requires smallness. Bound the normalised photon dipole, quadrupole and octopole and their ordered derivatives through degree three uniformly over a region. Bound the rank-four moment and its derivatives through degree two separately. Keep redshift, rotation regularity, inversion and absorption margins explicit. Geometrical bounds must be derived. Neither near-flatness nor a small input tilt supplies these hypotheses.

A metric may represent a solution or check an embedding. Avoid assuming a metric solution, a global time foliation or a gauge-invariant perturbation scheme as the starting point. Declare every restricted model and the terms it omits.

## D6 — constrained vector dynamics

[D6](supplementary-materials/STAGE-D6-VECTOR.md) constructs exact tilted data. The first variation retains the photon vector stress and magnetic Weyl constraints. The inventory covers 52 derivative orderings for selected coefficients. Fig. 8 distinguishes passive D5 gains from the constrained linear solution.

## Evidence from D7–D16

[D7](supplementary-materials/STAGE-D7-STRETCH.md) isolates the quadratic vorticity response. [D8](supplementary-materials/STAGE-D8-ABSORPTION.md) propagates the radiation-gradient curl and rotation divergence and separates absorption from regularity. [D9](supplementary-materials/STAGE-D9-OCTOPOLE.md) isolates the differentiated rank-four flux, the rank-five shear term and the projected commutators. D10 transports the full brightness from a transverse section. D11 gives the first variation of ray direction and redshift in the physical frame. D12 retains both orders of differentiation and identifies the curvature gradient. D13 gives a third derivative bound conditional on regularity of curvature, kinematics and the section. D14 shows that regional first derivative smallness of the integrated residual implies a conditional shear bound. D15 compares the received log and normalised brightness moments and identifies a singular log projection. Retain the normalised variables of [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) for the primary estimate. D16 resolves the cubic singularity without imposing a moment closure. The general fourth-harmonic extension remains a separate local question. The rotating extension still requires the remaining Ricci and Bianchi constraints, induced scalar and tensor terms, and the independent envelopes in [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) Eq. (14).

## First software release

The [release record](RELEASE-READINESS.md) and [tagged build instructions](https://github.com/timgebbie/almost-FLRW-dynamical-system/blob/v1.0.0/BUILD.md) describe the first release. [BUILD](BUILD.md) follows the current development tree. The software and the dated P1 template have separate scientific scopes. The [change log](CHANGELOG.md) preserves earlier checkpoints.
