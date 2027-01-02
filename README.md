# Almost-FLRW dynamical systems

**Tim Gebbie · University of Cape Town · v1.11.0 · 2 January 2027 · under review**

**Dynamics of FLRW and almost-FLRW cosmologies in the exact $`1+3`$ covariant approach.** The calculations follow the density flow within FLRW and examine how shear, vorticity and the radiation multipoles evolve in restricted departures from it.

## Conceptual framework

```math
\underbrace{\text{Exact nonlinear GR}}_{\text{UV, }1+3\text{ covariant}}
\;\xrightarrow{\ \mathcal C_L\ }\;
\underbrace{\text{Almost-FLRW}}_{\text{Effective dynamics}}
\;\xrightarrow{\ \mathcal C_{L'}\ }\;
\underbrace{\text{FLRW}}_{\text{Proposed IR limit}}
```

At fixed proper length $`L`$ we follow the dust flow and ask whether the almost-EGS bounds persist. At different lengths we compare the same solution and ask which information survives [coarse-graining](PROJECT-PLAN.md#connection-to-the-covariant-rg-project). The arrows describe a proposed relation between theories. Composition of these maps and the infrared limit remain open.

[Two-length estimate](#which-way-does-the-state-move) · [Latest figure](#f24--what-a-vanishing-dipole-can-conceal) · [Current situation](#current-situation) · [Physical frame and smallness](#physical-frame-and-almost-egs-smallness) · [Linked phase space](#f19--from-the-fl-orbit-to-local-departures) · [Future situation](#future-situation) · [Version policy](#version-control-and-release-policy)

## Robertson–Walker geometry and Friedmann–Lemaître dynamics

We follow the [covariant CMBR conventions](https://github.com/timgebbie/frame-covariant-cmb-reproducibility/blob/9c87471e930c0da0f4bce37f7b2bcafad14109a4/supplementary-materials/part-II-physics/scope/conventions.tex).

- **Robertson–Walker (RW)** specifies spatially homogeneous and isotropic geometry. Spatial curvature can have either sign or vanish.
- **Friedmann–Lemaître (FL)** adds the Friedmann constraint and Raychaudhuri evolution for specified sources.
- **FLRW** denotes the combined model. The phase flow here follows from the exact covariant equations.

Almost-RW bounds the departures from spatial homogeneity and isotropy. Almost-FL also requires control of the dynamics and constraints. The almost-EGS argument gives conditional geometric bounds. Whether evolution preserves them is a further question. Observational near-flatness is a separate condition.

## Current situation

**Central question.** Can initially near-uniform matter develop nonlinear structure while the geometry at a specified proper length remains almost FLRW? The [Planck-normalised orbit](#f1--flrw-from-first-principles) describes motion within FL. The [proposed history comparison](PROJECT-PLAN.md#one-representation-of-the-history) follows the growth of density contrast between marked worldlines and the signed geometric departure at the same events. Existing plane estimates cover a common smooth interval under stronger initial assumptions.

**What keeps a solution close?** [Free streaming](#f5--can-initial-almost-egs-bounds-propagate) can destroy a radiation derivative bound while the geometry remains exactly FL. Conversely, [the plane estimate](#d18--which-bounds-persist) gives finite-time control if the initial frame and full radiation distribution obey stronger bounds on a common smooth interval.

**What does the phase portrait retain?** [Fig. 19](#f19--from-the-fl-orbit-to-local-departures) follows signed departures along one solution. Two admissible solutions can have the same mean profiles at both proper lengths and opposite flux rates at a marked crest. [Fig. 21](#f21--what-information-survives-averaging) shows this for the flux rate. [Fig. 24](#f24--what-a-vanishing-dipole-can-conceal) traces the hidden spatial variation to the dust expansion. The conditional estimate bounds the magnitude of the mixed derivatives while the means leave their signs undetermined.

| Physical question | Result | Where to start |
|---|---|---|
| What can the mean dipole hide? | Opposite spatial gradients of its time rate, fixed here by the underlying expansion profile. | [Fig. 24](#f24--what-a-vanishing-dipole-can-conceal) |
| What survives a change of length? | The resolved dipole can have opposite third derivatives at two lengths. Stronger initial bounds control both magnitudes for finite time. | [Fig. 23](#f23--how-a-hidden-octopole-reaches-the-dipole) and [interval estimate](#does-the-bound-persist) |
| When do the bounds persist? | Smooth, constraint-compatible plane solutions admit a conditional finite-time estimate. General rotating stability remains open. | [Estimate](#d18--which-bounds-persist) and [Fig. 19](#f19--from-the-fl-orbit-to-local-departures) |
| Which observations constrain geometry? | Regional radiation bounds and invertibility matter. A single sky can hide essential derivatives or shear components. | [Figs. 10–18](#f10--what-does-the-rotation-bound-control) |
| What can drive a departure? | Photon stress sources shear. Spatial gradients source flux and intrinsic curvature. Shear can stretch vorticity. | [Figs. 4–9](#f4--exact-axisymmetric-bianchi-i-trajectories) |
| What evolves within FL? | Density conservation fixes the invariant faces. Raychaudhuri’s equation fixes the acceleration transition. | [Figs. 1–3](#f1--flrw-from-first-principles) |

## Physical frame and almost-EGS smallness

The physical dust four-velocity $`u^a`$ defines the local rest space, its spatial derivative $`D_a`$ and the projected time derivative along each worldline. Expansion $`H=\Theta/3`$, shear $`\sigma_{ab}`$ and vorticity $`\omega_a`$ describe the congruence. The electric and magnetic Weyl tensors carry tidal and gravitomagnetic information. Initial frame data must satisfy the spatial constraints. Vorticity obstructs a foliation orthogonal to the dust. No global simultaneity surface is assumed.

The [nonlinear almost-EGS theorem](https://doi.org/10.5281/zenodo.24919391) relates regional radiation bounds to geometry in the expanding geodesic dust frame. Denote the normalised dipole, quadrupole and octopole by $`v_a,P_{ab},R_{abc}`$. With $`\mathcal D=D/H_*`$ and $`\mathcal T`$ the projected time derivative divided by the same constant $`H_*>0`$, the smallness condition is

```math
\sup_{\mathcal U}\|W X\|\le C_{W,X}\epsilon,\quad
X\in\{v,P,R\},\qquad W\in\{\mathcal D,\mathcal T\}^n,\quad 0\le n\le3.
```

The fourth moment and its derivatives through degree two need separate uniform bounds. Redshift, rotation regularity and the inverse and absorption margins also enter the [geometric estimate](supplementary-materials/STAGE-D-CONTRACT.md).

**What does $`\epsilon`$ control?** For a family of solutions on a common region, each of the [45 radiation norms](supplementary-materials/STAGE-D18-BOUNDS.md#1-what-is-being-counted) is required to obey a bound $`C_i\epsilon`$, with $`C_i`$ independent of the family member. This includes the values and every ordered spatial and projected time derivative through order three in units of a fixed expansion scale $`H_*`$. The initial brightness amplitude $`\eta`$ fixes one profile. It gives no numerical value for $`\epsilon`$.

At both [fixed proper lengths](PROJECT-PLAN.md#radiation-smallness-at-each-length) the stronger D18 initial regularity controls the full set of ordered radiation derivatives on the common smooth interval. The [proof](supplementary-materials/STAGE-E7-PROJECTION.md#2-resolution-and-the-physical-connection) uses the projected connection at the central dust event. Deriving an effective geometry from the means remains open.

For the argument from first principles, start with [density flow](#f1--flrw-from-first-principles), then [departures](#f4--exact-axisymmetric-bianchi-i-trajectories), [regional bounds](#d18--which-bounds-persist) and [proper lengths](#f20--one-radiation-field-at-two-proper-lengths).

## Which way does the state move?

A bound on a departure leaves its direction undetermined. Three pairs of constrained data separate the questions of flux, stress and shear. In each comparison the two phases $`s=\pm1`$ have the same retained coordinates at the marked event. The dots denote derivatives in dust time $`\tau`$.

| Projection | What agrees between phases | Which component differs |
|---|---|---|
| [E2 crest](#f21--what-information-survives-averaging) | Mean profiles at both lengths | The flux rates are $`s\,2k\alpha(1,-1)`$. Flux is absent from Fig. 19. |
| [E4 node](#f23--how-a-hidden-octopole-reaches-the-dipole) | Local $`(h,P,S,\Delta\Omega_r)=(1,0,0,0)`$ | An octopole gradient gives $`\dot P=s\,2kc/35`$ on the axes of Fig. 19. |
| [E6 node](#f24--what-a-vanishing-dipole-can-conceal) | Mean profiles, central longitudinal expansion and zero flux rate | The resolved shear rates are $`s(2\alpha/3)(-1,1)`$. |

The entries use $`k=16`$ and widths $`(\pi/8,\pi/4)`$ in that order. Here $`c`$ is the E4 octopole amplitude and $`\alpha=r_0\eta/(6k)`$ for the E2 and E6 dipole amplitude $`\eta`$. In E6 the two ends sample the same transverse expansion within each window. Its departure from the reference changes sign between widths. This changes the shear rate even though the flux rate vanishes.

[Equations (8) and (9)](supplementary-materials/STAGE-E7-PROJECTION.md#4-which-velocity-changes-in-the-linked-views) distinguish the local and resolved coordinates. The plotted surface in [Fig. 19](#f19--from-the-fl-orbit-to-local-departures) follows one solution. The wider class admits different tangents at the same projected point.

## F24 — What a vanishing dipole can conceal

![At the same marked dust worldline the dipole means vanish. The spatial slopes of their time rates have opposite signs for the two proper lengths.](figures/Mixed-dipole-panel.png)

**[Fig. 24.](supplementary-materials/FIGURE-EVIDENCE.md#fig-24)** At the purple node the two mean dipoles in A and their time rates in B all vanish. The slopes in B have opposite signs. By the [momentum constraint and Eq. (6)](supplementary-materials/STAGE-E6-MIXED-DIPOLE.md#3-equal-means-and-opposite-mixed-derivatives), those slopes retain information about the second spatial derivative of the dust expansion that the means have erased. A vanishing dipole on one worldline therefore cannot establish the mixed derivative bounds required by almost-EGS.

In the dust frame $`v_L=j_L/r_L`$ is the ratio of the mean photon flux to the mean photon energy at fixed proper length $`L`$. The initial brightness has amplitude $`\eta=0.012`$ and wavenumber $`k=16`$. The two lengths span one and two wavelengths. With $`\theta=\Theta/H_{\rm ref}`$, $`\nu=H_*/H_{\rm ref}=1/2`$ and longitudinal derivative $`D=\nu\mathcal D_1`$, the initial momentum constraint for these data gives $`D\theta=j`$. At the marked node $`D\theta=0`$, yet

```math
\mathcal D_1\mathcal T v_L
=-\frac{\cos(kL/2)}{r_0\nu^2}D^2\theta .
```

Here $`r_0`$ is the initial photon energy in reference units. The ends of the two windows sample opposite phases of the same field. Panels A and B show the exact initial profiles. C and D follow the same dust worldline numerically.

**Two operations have different physical meanings.** In C the solid curve is the gradient of the resolved dipole rate. The dotted curve is the mean of the [local rate gradient](supplementary-materials/STAGE-E6-MIXED-DIPOLE.md#4-why-resolving-the-local-derivative-gives-a-different-answer). Initially the former is $`-0.256`$ and the latter is zero. The ends of the window move through the dust as the universe expands.

**Derivative order is a separate question.** The [central frame commutator, Eq. (1)](supplementary-materials/STAGE-E6-MIXED-DIPOLE.md#2-the-central-commutator) in D depends on the longitudinal expansion $`X_c`$ of the dust at the centre.

```math
\mathcal T\mathcal D_1 v_L-\mathcal D_1\mathcal T v_L
=-\frac{X_c}{\nu}\,\mathcal D_1v_L .
```

At the initial node the commutator vanishes. Both ordered derivatives equal $`-0.256`$ at $`L=\pi/8`$ and $`+0.256`$ at $`L=\pi/4`$. Reversing the initial dipole reverses those signs while preserving the mean profiles. The [finite-time estimate, Eq. (8)](supplementary-materials/STAGE-E6-MIXED-DIPOLE.md#5-finite-time-control) controls both magnitudes by $`C\epsilon`$ for a smooth, constrained plane family with stronger initial bounds on the full distribution and frame. It gives no general stability threshold.

## F23 — How a hidden octopole reaches the dipole

![Opposite octopoles drive the stress response at a node and the third dipole derivative at a crest](figures/Stress-response-panel.png)

**[Fig. 23.](supplementary-materials/FIGURE-EVIDENCE.md#fig-23)** At the node in A, both octopoles vanish, yet their opposite gradients give opposite [initial rates of the stress response](supplementary-materials/STAGE-E4-STRESS-RESPONSE.md#3-equal-inputs-unequal-rates) in B. At the crest in D the gradient vanishes, but the [third derivative of the resolved dipole](supplementary-materials/STAGE-E4-STRESS-RESPONSE.md#4-which-almost-egs-derivative-is-affected) samples $`\mathcal D_1^2R_{111}`$ at the moving ends. Thus the mean moments and the initial flux and stress responses at both widths fail to determine even the sign of $`\mathcal T^3v_L`$.

We compare the photon flux divided by photon energy, $`v_L=j_L/r_L`$, in two windows of fixed proper length centred on a dust worldline. Here $`j_L`$ and $`r_L`$ are proper-volume means in the same dust frame. The initial radiation fields differ by the sign of a spatially varying octopole.

The two windows initially span one and two wavelengths, $`L=\pi/8`$ and $`\pi/4`$ in units of $`H_{\rm ref}^{-1}`$. Their mean radiation moments coincide with the FL values. In C, $`K_L=\partial_{\ln L}\Pi_L`$ measures how the mean longitudinal anisotropic stress changes with proper length. Panel D follows a different worldline. There the first two time derivatives of $`v_L`$ vanish initially.

For these periodic initial data with $`\nu=H_*/H_{\rm ref}=1/2`$, the initial momentum balance gives

```math
\mathcal T^3 v_L(0,x)=-\frac{3}{\nu}\,
\mathcal D_1^2 R_{111}(0,x+L/2).
```

The two endpoints sample the same phase. Open circles show half the initial amplitude. Reversing the phase reverses the sign, while halving the amplitude halves the initial magnitude. The right-hand side uses the underlying octopole. Its resolved mean vanishes at both widths.

### Does the bound persist?

**The same dust worldline can have opposite signs of $`\mathcal T^3v_L`$ at two proper lengths.** The table follows the initial positive octopole crest in Fig. 23D. Both signs reverse by $`\tau=0.12`$. The window ends move through the dust as it expands, so the initial cancellation of a full wavelength need not persist.

| Proper length in units of $`H_{\rm ref}^{-1}`$ | $`\tau=0`$ | $`\tau=0.12`$ | $`\tau=0.24`$ |
|---|---:|---:|---:|
| $`\pi/8`$ | −5.266 | +4.469 | +1.774 |
| $`\pi/4`$ | +5.266 | −4.734 | +0.562 |

Entries give the signed third derivative for initial brightness amplitude $`\eta=0.015`$, with $`\tau`$ the elapsed dust proper time in reference units. The sign refers to the third derivative. The photon flux itself vanishes initially.

For a smooth, constraint-compatible irrotational plane family satisfying the [stronger initial regularity condition](#d18--which-bounds-persist), the [fixed-length estimate](supplementary-materials/STAGE-E5-RESOLVED-DIPOLE.md) gives

```math
\sup_{0\le\tau\le T,\,x}|\mathcal T^3v_L|
\le C_T E(0)\le C_T C_0\epsilon
\quad\text{at both lengths}.
```

Here $`E(0)`$ controls the initial frame, dust and full radiation distribution through third derivatives. The estimate bounds the magnitude of one longitudinal component over a common regular interval. It supplies neither its sign nor a decay law. The example illustrates the sign change. Its amplitude alone cannot establish almost-EGS smallness.

## F22 — The pressure gradient hidden by a window

![Opposite quadrupole phases at the same centre give opposite flux responses and dipole derivatives](figures/Width-evolution-panel.png)

**[Fig. 22.](supplementary-materials/FIGURE-EVIDENCE.md#fig-22)** The two stresses in A average to zero over each window. Their opposite slopes at the marked node give opposite rates in B through the [stress gradient in the flux balance](supplementary-materials/STAGE-E3-WIDTH-EVOLUTION.md#2-a-pair-invisible-to-both-means-and-the-initial-flux-response) $`-D\partial_{\ln L}\Pi_L`$. The separation in D shows why the initial mean flux and its width response cannot determine $`\mathcal T^2v_L`$ once an independent quadrupole is admitted.

Both windows cover whole periods of the initial anisotropic stress. The blue line in A is the common mean. At the marked dust worldline the two local stresses also vanish, but their gradients have opposite signs. B shows the consequence for the rate of change of the flux response $`G_L=\partial_{\ln L}j_L`$. For either width at the initial event,

```math
G_L=0,\qquad \partial_\tau j_L=0,\qquad
\partial_\tau G_L=-D\left(\partial_{\ln L}\Pi_L\right).
```

C and D follow the same worldline at $`L=\pi/8`$. The blue forecast uses the initial means and flux response. The circles include the initial stress response and track the two signed histories. Both forecasts reconstruct initial fields and evolve the full plane system without later measurements. This identifies missing information in the reduced state. The opposite signs alone imply no growth of an almost-EGS norm.

## F21 — What information survives averaging?

![Two opposite dipoles have equal resolved flux and opposite initial rates. Predictions on two independent profiles improve with nearby widths. The largest measured radiation norm changes on profile B.](figures/Window-prediction-panel.png)

**[Fig. 21.](supplementary-materials/FIGURE-EVIDENCE.md#fig-21)** The coincident means in A give opposite initial flux rates in B. The [moving-boundary term](supplementary-materials/STAGE-E2-WINDOW-PREDICTION.md#2-two-indistinguishable-states) is proportional to $`\cos(kL/2)`$ and retains the phase erased by the mean. This pair rules out a unique instantaneous flux evolution on the two mean profiles alone. The width response carries the missing information at this event.

Can the same resolved state evolve in two different ways? **A** shows two signs of a photon dipole at a marked dust worldline. The orange and teal curves are the initial local fluxes across one period. A window of width $`L_1=\pi/8`$ covers a complete period and $`L_2=\pi/4`$ covers two. Both means lie on the blue line for every centre. The expansion and dust data satisfy both constraints. Their resolved profiles also agree.

**B** shows why the sign matters. For the longitudinal flux $`j`$ at the initial event,

```math
j_{\pm,L}=0,\qquad
\partial_\tau j_{\pm,L}=\mp j_0\cos(kx)\cos(kL/2),
\qquad k=16,\quad L\in\{L_1,L_2\}.
```

Here $`j_0>0`$ is the local amplitude. At the wider length the rates have opposite signs to the local fluxes. Expansion moves dust through the ends of the fixed proper window. Open circles use means at four nearby lengths to estimate the signed width derivative in Fig. 20.

**C** compares two independent quadrupole profiles. Nearby lengths improve the instantaneous prediction by sampling the change with width. Their later values require an evolution law.

**D** samples nine of the 45 radiation conditions, comprising the three moments and their first spatial and time derivatives. The largest sampled contribution on profile B shifts from the quadrupole gradient to the dipole time derivative. A smaller sampled maximum cannot establish a uniform bound on the missing derivatives.

## F20 — One radiation field at two proper lengths

![Signed quadrupole, difference of stress divergences, photon flux rate error and the remaining error after the width correction. The same dust labels span one initial period in all four panels.](figures/Proper-window-panel.png)

**[Fig. 20.](supplementary-materials/FIGURE-EVIDENCE.md#fig-20)** Increasing the proper width reduces the quadrupole amplitude in A while increasing the stress-divergence difference in B. The [projected divergence identity](supplementary-materials/STAGE-E1-PROPER-WINDOWS.md#2-spatial-commutator) leaves the covariance of stress with the spatial variation of transverse area. A smaller resolved quadrupole therefore need not reduce the error in the force driving the photon flux.

The solid and dashed curves compare the same dust worldlines as Fig. 19, now over a full period at $`\tau=0.20`$. The windows span one quarter and one half of the initial proper wavelength. Their proper lengths stay fixed as the dust expands. Each field is compared in the longitudinal dust triad and weighted by proper volume. Blue marks the FL value. The orange and teal lines mark the original quadrupole crest and trough.

**Does the radiation stress commute with this averaging procedure?** Write $`\Pi=rP`$ for physical longitudinal anisotropic stress in anchor units and $`b`$ for the spatial rate of change of the transverse log stretch. For the [specified transport and resolved connection](supplementary-materials/STAGE-E1-PROPER-WINDOWS.md#2-spatial-commutator), the answer is given by

```math
\mathcal R_{\pi,L}=(D\Pi+3b\Pi)_L-(D\Pi_L+3b_L\Pi_L)
=\mathrm{Cov}_L(b,\Pi).
```

**A** shows a smaller quadrupole in the wider window. **B** shows a larger divergence difference. Reflection makes that difference vanish at the original extrema. The intermediate sites are essential.

**What changes in the dynamics?** In **C**, $`M_L`$ measures the error in the longitudinal photon flux rate when the local equation is evaluated on the means. The dominant term arises because dust crosses the boundaries. For mean longitudinal expansion $`X_L`$ and energy flux $`j_L`$, **D** shows the remainder

```math
Q_L=M_L+X_L\,\partial_{\ln L}j_L .
```

The width derivative depends on fields at both ends. The two mean values alone cannot determine it.

For the smooth near-FL families in the [finite-time estimate](#d18--which-bounds-persist), the width term can be $`O(\epsilon)`$ while the remaining correlations are $`O(\epsilon^2)`$ at fixed lengths.

## F19 — From the FL orbit to local departures

![The FL reference and two views of the same plane solution. Positive initial quadrupole gives positive shear and a negative radiation fraction offset. The negative extremum gives the reverse signs.](figures/AlmostFLRW-Linked-Views.png)

**[Fig. 19.](supplementary-materials/FIGURE-EVIDENCE.md#fig-19)** The crest and trough in B leave the shear-free orbit in opposite directions although they have the same initial $`|P|`$. The [shear equation](supplementary-materials/STAGE-D19-LINKED-VIEWS.md#1-the-initial-data-and-their-signs) gives $`\partial_\tau S(0)=r_0P`$. Thus the almost-EGS norm measures the size of the departure, while the signed quadrupole fixes the initial direction in phase space. Panels B and C project the same family of dust worldlines at one resolution.

The principal representation uses the normalised expansion, radiation quadrupole and longitudinal shear in the geodesic dust frame. The blue trajectory denotes the Planck-normalised FL reference with Robertson–Walker geometry. The coloured surfaces join neighbouring dust worldlines in one plane-symmetric solution of the coupled nonlinear Einstein–Liouville equations. **A** marks the interval compared in **B** and **C**. Arrows follow the dust flow. Dashed coloured curves project the same worldlines onto the common $`(h,P)`$ plane.

**Crest and trough refer to the initial quadrupole.** The two sites start with equal radiation density and zero shear. At the orange crest the longitudinal radiation pressure exceeds $`\mu/3`$. At the teal trough it lies below $`\mu/3`$. In the geodesic dust frame,

```math
P(0,x)=P_0\cos(4x),\qquad P_0=\frac{2\eta}{15},\qquad
\left.\frac{dS}{d\tau}\right|_0=r_0P(0,x).
```

| Worldline | Initial $`P`$ | B. Initial shear rate | C. Radiation fraction relative to FL at $`\tau=0.6`$ |
|---|---:|---:|---:|
| Crest, orange | $`+P_0`$ | $`+4.36\times10^{-7}`$ | $`-2.85\times10^{-8}`$ |
| Trough, teal | $`-P_0`$ | $`-4.36\times10^{-7}`$ | $`+2.85\times10^{-8}`$ |

The ordering reverses in C because the initial pressure variation drives radiation away from the crest and towards the trough. Both offsets start at zero. Here $`r_0=\kappa\mu_0/H_{\rm ref}^2`$ and $`\tau`$ measures elapsed dust proper time in anchor units. The [energy balance](supplementary-materials/STAGE-D19-LINKED-VIEWS.md#2-why-the-radiation-fraction-has-the-opposite-ordering) explains why they first separate at second order in elapsed proper time.

**What does the figure establish about almost-EGS stability?** The two extrema contribute equally to the initial quadrupole norm. At the [nodes](#d17--which-local-states-evolve-differently), $`P=0`$ but $`|D_1P|`$ is greatest. The [regional bounds](#d18--which-bounds-persist) test both kinds of information. The amplitude $`\eta=0.02`$ specifies this initial sky. The smallness parameter $`\epsilon`$ controls a family of norms. Membership of the almost-FLRW class requires independent control of the regional almost-EGS conditions. The surface gives no threshold for $`\epsilon`$. [The streaming solution](supplementary-materials/STAGE-D3-REGIONAL.md) can follow the blue curve even when a uniform radiation derivative bound fails. Vorticity vanishes in this plane solution by symmetry.

<a id="d18--which-bounds-persist"></a>

## Which bounds persist?

The almost-EGS inequalities define a region of sufficient control. To decide whether a solution stays there, we need both the evolving fields and the margins in those inequalities. The [almost-EGS inventory](supplementary-materials/STAGE-D18-BOUNDS.md#1-what-is-being-counted) counts 45 small radiation norms, seven bounded ones and ten further diagnostics including the rotating comparison. Even a complete list of their values would lose signs, directions and spatial information. The exact state is a constrained set of fields. A finite dimension for a closed effective description remains to be determined.

For smooth, constrained, irrotational plane solutions near the expanding flat FL reference, let $`E`$ measure departures of the frame variables, dust and full brightness through three derivatives in the dust labels and photon direction. On a common regular interval the [estimate](supplementary-materials/STAGE-D18-BOUNDS.md) is

```math
E(\tau)\le E(0)\exp(C_T\tau),\qquad 0\le\tau\le T .
```

Sufficiently small initial data in this stronger norm preserve the regional bounds over that interval. The constant is uniform in the family. No decay or numerical threshold follows. [The streaming example](supplementary-materials/STAGE-D3-REGIONAL.md) shows why a test using only the initial low moments can fail even with exact FL geometry. Rotation remains open.

<a id="d17--which-local-states-evolve-differently"></a>

## Which local states evolve differently?

At two positions in the [plane model](#f6--spatial-photon-stress-and-the-local-geometry) the initial sky is isotropic. Both have the same local expansion, matter densities, shear and Weyl tensors as the flat FL reference. The radiation pressure changes across each position. The slopes have opposite signs.

At the anchor, the photon momentum balance in the dust frame gives

```math
\left.\frac{dv}{d\tau}\right|_0=-D_1P,\qquad
P(0,x)=\frac{2\eta}{15}\cos(4x),\qquad \eta=0.02 .
```

Here $`v`$ and $`P`$ are the longitudinal dipole and quadrupole, $`D_1`$ is the projected derivative in reference units and $`\tau`$ is elapsed dust proper time in the same units.

| Initial event | Dipole | Initial dipole rate | Dipole at $`\tau=0.02`$ |
|---|---:|---:|---:|
| Flat FL | 0 | 0 | 0 |
| Plane solution at $`x=\pi/8`$ | 0 | +0.010667 | +0.000211 |
| Plane solution at $`x=3\pi/8`$ | 0 | −0.010667 | −0.000211 |

The signs use one oriented spatial frame. Even the magnitude of the rate distinguishes the plane solution from FL. The local variables displayed here fail to determine a unique dipole rate. The two sites belong to a spatially varying solution. The comparison uses local fields before smoothing.

**Closure may change the phase space.** At physical resolution $`L`$, the effective state may include correlations, additional fields or information carried by past evolution. This pair gives a test for any proposed closure that aims to predict the dipole. It leaves the covariant RG programme and the stability question open. See [effective phase space and reconstruction](PROJECT-PLAN.md#effective-phase-space-and-reconstruction).

## F18 — Where do the missing shear components go?

![RMS response by rank and smallest singular values across five shear components](figures/Log-ranks-panel.png)

**[Fig. 18.](supplementary-materials/FIGURE-EVIDENCE.md#fig-18)** At $`a=7`$ the rank-two signal vanishes for a diagonal shear mode in (a), while rank four still responds. The [lower bound for the combined projection](supplementary-materials/STAGE-D16-LOG-RANKS.md#3-sharp-uniform-estimates) in (b) stays positive for all five shear modes. On this cubic family the missing shear information is recoverable from higher angular ranks, provided the required brightness derivatives are available.

Left, the two diagonal modes missed at $`a=7`$ each produce a rank-four signal and a larger rank-six signal. Right, the quadrupole also loses three off-diagonal modes at $`a=-21/2`$. The dotted lines give the sharp lower bounds for the combined projections.

Let $`A_J`$ project the local log shear response onto the angular ranks in $`J`$. Measure the shear in the spatial Frobenius norm and each angular signal by its RMS over the sphere. For every real amplitude of the cubic family in Fig. 17,

```math
\|A_{\{2,4\}}\sigma\|\ge\sqrt{\frac{288}{2555}}\,|\sigma|,\qquad
\|A_{\{2,4,6\}}\sigma\|\ge\sqrt{\frac{3712}{3885}}\,|\sigma| .
```

Cubic symmetry makes the rotation signal orthogonal to the shear response. It remains visible in the rank-four residual. The estimate requires horizontal derivatives of the log brightness. Small low moments alone do not provide these data.

## F17 — What can the logarithmic quadrupole miss?

![Eigenvalues of the two shear operators and angular mixing from a fourth harmonic](figures/Log-brightness-panel.png)

**[Fig. 17.](supplementary-materials/FIGURE-EVIDENCE.md#fig-17)** The sky remains positive at $`a=7`$, where two eigenvalues of the logarithmic quadrupole response vanish in (a). The [two shear equations](supplementary-materials/STAGE-D15-LOG-BRIGHTNESS.md#3-a-singular-log-projection-at-finite-brightness) explain why normalised brightness still detects those modes. A small logarithmic quadrupole residual alone can therefore hide shear even when the brightness inversion in [Gebbie (2026a), Sec. III](https://doi.org/10.5281/zenodo.24919391) remains regular.

Left, the shear operators for a positive cubic-symmetric sky. Right, a fourth harmonic in normalised brightness generates a quadrupole in its logarithm. Starting with a fourth harmonic in log brightness also generates a quadrupole on exponentiation. The dashed curves show the quadratic terms.

In a local orthonormal dust frame let $`C_4=e_1^4+e_2^4+e_3^4-3/5`$. For the normalised brightness $`F_a`$ below, the first three angular moments of both the brightness and its centred logarithm vanish. The log shear operator on the two trace-free diagonal modes has eigenvalue

```math
F_a=\frac{\exp(aC_4)}{\langle\exp(aC_4)\rangle},\qquad
\lambda_{\rm diag}=\frac8{15}\left(1-\frac a7\right).
```

At $`a=7`$ both modes disappear from the logarithmic quadrupole equation. The normalised shear operator in [Gebbie (2026a), Sec. III](https://doi.org/10.5281/zenodo.24919391) retains a lower bound of $`1/3`$ on this family. The sky is compatible with exact flat FL evolution. The zero eigenvalue indicates a loss of information in one projection and carries no implication of dynamical instability.

## F16 — When does rotation affect the shear estimate?

![Shear errors when angular transport is omitted and the response of two quadrupoles to rotation](figures/Residual-panel.png)

**[Fig. 16.](supplementary-materials/FIGURE-EVIDENCE.md#fig-16)** Omitting angular transport biases the inferred shear in (a). The [projected quadrupole equation](supplementary-materials/STAGE-D14-RESIDUAL.md#2-exact-quadrupole-identity) contains $`KR_2-R_2K`$, which vanishes for rotation about the symmetry axis in (b). For a misaligned quadrupole of order $`\epsilon`$, rotation of order $`1/\epsilon`$ leaves a finite term. Small quadrupole amplitude by itself cannot bound this contribution.

Left, the full angular transport recovers the known shear in a rotating geodesic frame for two different tilts of the entry plane. One tilt is shown. Right, in a separate algebraic test, rotation about a symmetry axis leaves the quadrupole unchanged. For the other quadrupole a rotation rate growing as $`1/\epsilon`$ offsets its decreasing amplitude.

Let $`\rho=r-\langle r\rangle`$ be the integrated log brightness residual with its sky mean removed. Write $`R_2`$ for its quadrupole, $`T`$ for the quadrupole of its horizontal derivative along the photon and $`K_{ab}=\varepsilon_{abc}\omega^c`$. If the shear operator has lower eigenvalue bound $`m>0`$, then

```math
\|\sigma\|\le\frac{\|T\|+\|K R_2-R_2 K\|}{m}.
```

With bounded rotation, regional smallness of the residual and its first horizontal derivatives already implies small shear. A single sky lacks this derivative information. The rotation term measures how the quadrupole changes with orientation. The calculation gives no dynamical instability rate.

## F15 — What must remain small?

![Third angular derivative of log redshift and a spatial derivative of the normalised dipole](figures/Third-panel.png)

**[Fig. 15.](supplementary-materials/FIGURE-EVIDENCE.md#fig-15)** The residual in (b) tends to zero in all three families. Only the $`k^{-4}`$ example keeps the [third dipole derivative](supplementary-materials/STAGE-D13-THIRD.md#5-controls-and-counterexample-to-an-amplitude-only-estimate) of order $`\epsilon=1/k`$. The distinction matters for almost-EGS because the local redshift integrand already contains the shear. Assuming that integrand small would assume part of the geometric conclusion.

Left, the third derivative of the entry time accounts for most of the angular response in the flat FL control. Right, a prescribed log brightness residual of amplitude $`k^{-p}`$ varies along a spatial direction with wavenumber $`k`$. For $`\epsilon=1/k`$, only the $`p=4`$ example keeps the third dipole derivative of order $`\epsilon`$ among the three cases shown. The right panel tests a regularity assumption.

A common brightness factor cancels on normalising the received sky. The directional part needs separate control. In the geodesic dust frame the local integrand $`P`$ of the log brightness residual has an exact quadrupole,

```math
P=-4(H+\sigma_{ab}e^ae^b)-(u+e)^a\nabla_a\ln J,\qquad
\langle e_{\langle a}e_{b\rangle}P\rangle=-\frac{8}{15}\sigma_{ab}.
```

Here $`J`$ is a positive, direction-independent reference brightness. A uniform smallness assumption on $`P`$ already bounds the shear. This matters when deciding which hypotheses can support a nonlinear almost-EGS argument.

## F14 — Does the order of variation matter?

![Log redshift at a curved FL entry and the commutator in a rotating geodesic frame](figures/Second-panel.png)

**[Fig. 14.](supplementary-materials/FIGURE-EVIDENCE.md#fig-14)** Interchanging the two ray variations in (b) changes the projected direction by the [projected curvature term](supplementary-materials/STAGE-D12-SECOND.md#1-two-variations-within-one-solution) $`\mathcal R^\perp(T_a,T_b)e_i`$, whereas the scalar log-redshift variations commute. Even in flat spacetime the observer rest spaces can have a curved projected connection. A scalar redshift calculation alone therefore misses a term in the ordered angular derivatives.

Left, the change in entry time accounts for most of the second angular derivative of the logarithmic redshift in this flat FL example. Right, horizontal marks give the curvature prediction for eight rays in a rotating geodesic frame. The circles in both panels come from independent ray intersections.

Let $`a,b`$ label commuting variations, $`T_a,T_b`$ their displacements at entry and $`A=\ln(E_i/E_o)`$. The measured direction $`e_i`$ belongs to the local rest space. Its projected derivatives obey

```math
\mathcal D_a\mathcal D_b e_i-\mathcal D_b\mathcal D_a e_i
=\mathcal R^\perp(T_a,T_b)e_i,\qquad
\partial_a\partial_b A-\partial_b\partial_a A=0 .
```

The rest spaces vary between events. Their connection can have curvature even in flat spacetime, as in the right panel. The difference between derivative orders measures this geometric effect. It supplies no growth rate for vorticity.

## F13 — How do neighbouring rays separate?

![Motion of the entry event and angular mixing under two sky maps](figures/Variation-panel.png)

**[Fig. 13.](supplementary-materials/FIGURE-EVIDENCE.md#fig-13)** The displacement of the entry event in (a) has both spatial and temporal parts. The [ray separation equation](supplementary-materials/STAGE-D11-VARIATION.md#1-separation-in-the-dust-frame) shows how vorticity can also generate a time component along a ray. In the separate angular example (b), only the direction-dependent remapping generates an octopole from rank four. A rigid rotation of the sky preserves angular rank.

Left, a change in the received direction shifts both the position and time at which a photon crossed the curved surface in Fig. 12. The circles come from independently traced rays. Right, rotating the entire sky through one angle leaves the octopole zero for the chosen fourth harmonic. A prescribed direction-dependent angle generates an octopole.

In the physical geodesic dust frame let $`X=\tau u+\xi`$ connect neighbouring rays at fixed dust length $`s`$. With spatial direction $`e`$ and rotation tensor $`K_{ab}=\varepsilon_{abc}\omega^c`$,

```math
\frac{d\tau}{ds}=2e^a K_{ab}\xi^b .
```

The separation can acquire a time component even when initially spatial. The full first variation also involves the curvature of the projected connection and the change in travel length. The right panel illustrates possible angular mixing. It does not estimate a cosmological vorticity growth rate.

## F12 — What does the received sky retain?

![Photon paths from a curved entry section and a comparison of the received octopole with the analytic solution](figures/Characteristics-panel.png)

**[Fig. 12.](supplementary-materials/FIGURE-EVIDENCE.md#fig-12)** Rays reaching the same observer in (a) sample different entry events. In (b) a finite fourth moment leaves the lower moments unchanged because [azimuthal symmetry cancels its projection](supplementary-materials/STAGE-D10-CHARACTERISTICS.md#4-an-exact-family-with-a-finite-fourth-moment) along the transported sky. The observed octopole therefore cannot determine the independent fourth-moment bound.

Left, photons reaching one event cross the entry surface at different times. Right, the octopole obtained by transporting the full brightness agrees with the analytic solution at successive receiving events. The fourth moment has a fixed nonzero component throughout. It cancels from the first three moments by azimuthal symmetry in this exact FL example.

The geodesic dust frame gives the exact transport law along each photon path. With $`s`$ the path length measured by the dust and $`e`$ the local photon direction,

```math
I(x,e)=I_{\rm in}(\Phi(x,e))
\exp\left[-4\int_{\rm in}^x(H+\sigma_{ab}e^ae^b)\,ds\right].
```

The entry map $`\Phi`$ returns both position and direction. Rotation changes the path on the sky. The redshift integral weights the brightness received along it. The [characteristic estimate](supplementary-materials/STAGE-D10-CHARACTERISTICS.md) keeps these two effects separate. It bounds three ordered derivatives under explicit conditions on the data, the map, the redshift and the received mean. A cancellation present on entry needs independent justification throughout the region.

## F11 — When is a bounded derivative small?

![Octopole response to free streaming and the third derivative relative to the smallness parameter](figures/Octopole-panel.png)

**[Fig. 11.](supplementary-materials/FIGURE-EVIDENCE.md#fig-11)** The rank-four flux in (a) sources an octopole whose [third spatial derivative](supplementary-materials/STAGE-D9-OCTOPOLE.md#3-sharp-test-in-the-d3-family) scales as $`A_k k^3`$ at fixed streaming phase. On the blue curve in (b) that derivative stays bounded while its ratio to $`\epsilon=1/k`$ diverges. A uniform bound of order unity falls short of the almost-EGS hypothesis.

Left, the rank-four photon flux generates the octopole by free streaming. Integrating the source gives the circles on the response curve. Right, the same angular profile is assigned three amplitudes $`A_k`$. All three use $`\epsilon=1/k`$ as the comparison parameter. At streaming phase one,

```math
\frac{\max_Z|\partial_Z^3 R_T|}{\epsilon K(1)}
=\frac{A_k k^3}{\epsilon}.
```

The orange curve is the family in Fig. 5. On the blue curve the third derivative has a fixed nonzero peak, so it stays bounded as the required smallness tends to zero. The green curve meets the required order. These are comoving derivatives in the exact FL example. Physical normalisation adds $`(aH_*)^{-3}`$ on the common regular interval.

In the general dust frame the direct rotation terms preserve the norm. Spatial derivatives of rotation, shear coupling to the fifth moment and projected curvature still enter the estimate. The threshold in Fig. 11 is specific to this family.

## F10 — What does the rotation bound control?

![Comparison margin and streaming control](figures/Absorption-panel.png)

**[Fig. 10.](supplementary-materials/FIGURE-EVIDENCE.md#fig-10)** The [comparison matrix](supplementary-materials/STAGE-D8-ABSORPTION.md#3-a-computable-conditional-test) permits absorption of the coupled rotation and gradient terms when $`\rho(A_s)<1`$, in the coupled inequalities of [Gebbie (2026a), Eq. (14)](https://doi.org/10.5281/zenodo.24919391). Panel (b) exhibits a separate obstruction. Even at zero rotation coupling, the third octopole derivative grows as its amplitude falls. The rotation margin alone cannot establish regional smallness.

[Gebbie (2026a), Eq. (14)](https://doi.org/10.5281/zenodo.24919391) couples the rotation and gradient bounds. The left panel shows where the [comparison matrix](supplementary-materials/STAGE-D8-ABSORPTION.md#3-a-computable-conditional-test) has spectral radius below unity. With the two combinations of source bounds labelled $`x,y`$,

```math
\rho(A_s)=\frac{3x+\sqrt{x^2+4y}}{2}.
```

In the streaming family of Fig. 5 the dipole and quadrupole vanish throughout, so the rotation coupling is zero. The right panel shows why this does not settle almost-EGS regularity. As the wavelength decreases, the octopole amplitude falls while its third derivative grows. The geometry remains FL.

## F9 — Vorticity along dust worldlines

![F9 shear and rotation](figures/Stretch-panel.png)

**[Fig. 9.](supplementary-materials/FIGURE-EVIDENCE.md#fig-9)** Shear increases the vorticity magnitude relative to pure expansion dilution in one part of (a) and decreases it in another. The [dust vorticity equation](supplementary-materials/STAGE-D7-STRETCH.md#exact-statement) requires $`\sigma_{ab}n^an^b>2H`$ for absolute growth. The positive correction in (d) is measured relative to dilution. It does not establish a rotational instability.

In the geodesic dust frame the exact propagation equation is

```math
\dot{\omega}_{\langle a\rangle}=-2H\omega_a+\sigma_{ab}\omega^b .
```

For one transverse mode the quadratic stretching vanishes. Two non-collinear modes give both signs of the correction to the magnitude and also change the direction. The maps show material phase labels at the present anchor after one background e-fold. The circles mark the worldline in panels (c) and (d) for both anchors. The response factors out linear dilution.

## F8 — Dust tilt, vorticity and magnetic Weyl curvature

![F8 vector trajectories and derivative tests](figures/Tilted-vector-panel.png)

**[Fig. 8.](supplementary-materials/FIGURE-EVIDENCE.md#fig-8)** Expansion damps the linear dust vorticity as $`a^{-2}`$ in (b). At fixed initial tilt, increasing $`k`$ from 1 to 8 multiplies the [third spatial derivative of the photon dipole](supplementary-materials/STAGE-D6-VECTOR.md#4-ordered-derivative-inventory) in (d) by 512. Decay of rotation on each worldline therefore gives no uniform almost-EGS derivative bound across wavelengths.

A transverse dust velocity varies along the periodic slice. The initial data satisfy both Einstein constraints at finite amplitude. The curves follow the **linear vector response** about FL. Filled circles mark initial values in the projection. The radiation-rich example appears in (a), (c) and (d). Panel (b) compares the two anchor epochs.

With $`a=1`$ initially, wave number $`k`$ and tilt amplitude $`V`$, the dust rotation and initial radiation dipole derivative obey

```math
|\widehat{\omega}_z|=\frac{k|V|}{2a^2},\qquad
|D^3\widehat{v}_y|_{a=1}=\frac{4}{3} k^3|V| .
```

The magnetic Weyl response accompanies the vector mode. Shear stretching first enters the vorticity propagation at quadratic order.

## F7 — Vorticity and nonlinear almost-EGS stability

![Projected orbits, derivative control, inverse margin and rotation](figures/Regularity-panel.png)

**[Fig. 7.](supplementary-materials/FIGURE-EVIDENCE.md#fig-7)** The shear inversion remains regular in (c) even as the photon gradient in (b) grows with wavenumber. The [normalised vorticity equation](supplementary-materials/STAGE-D5-REGULARITY.md#1-what-can-grow) explains the decay in (d) when $`q-1+\sigma_{ab}n^an^b/H<0`$. This is passive transport on an irrotational solution. It leaves the feedback of rotation on the radiation gradients undetermined.

Arrows track the projected worldlines starting at a crest of the longitudinal radiation quadrupole. The cross locates the FL projection. At right below, open circles indicate expansion-normalised passive rotation. The plane-symmetric dust itself remains irrotational.

For geodesic dust with nonzero vorticity and $`n^a=\omega^a/|\omega|`$,

```math
\frac{d\ln|\omega|}{dN}=-2+\frac{\sigma_{ab}n^an^b}{H},\qquad
\frac{d\ln(|\omega|/H)}{dN}=q-1+\frac{\sigma_{ab}n^an^b}{H}.
```

Both gains decay on the sampled backgrounds. Nonlinear almost-EGS bounds require ordered regional derivatives and, with rotation, a separate absorption estimate.

## F6 — Spatial photon stress and the local geometry

![F6 — Plane-symmetric response](figures/Plane-response-panel.png)

**[Fig. 6.](supplementary-materials/FIGURE-EVIDENCE.md#fig-6)** Starting with flat spatial geometry, the [plane propagation equations](supplementary-materials/STAGE-D4-PLANE.md#3-checked-balances) give $`\dot s(0)=r_0P`$ and $`\ddot{\mathcal K}(0)=k^2r_0P/3`$. The first response depends on the local quadrupole, the second on its spatial variation through the flux divergence. Equal initial stress amplitudes can consequently generate different curvature responses at different wavelengths.

An initially flat dust slice has homogeneous energy density, zero photon flux and a spatial quadrupole $`P=2\eta\cos(kx)/15`$. The initial shear rate and curvature response in anchor Hubble units are

```math
\dot s(0)=r_0P,\qquad \ddot{\mathcal{K}}(0)=k^2r_0P/3,
\qquad r_0=\kappa\mu_0/H_{\mathrm{ref}}^2 .
```

The pressure gradient generates a photon flux whose divergence sources intrinsic curvature. The left panels follow the crest of the initial longitudinal radiation quadrupole, where the pressure along the axis is greatest. The right panels show one wavelength at the final time. Each row uses its own scale. The radiation-rich example and the present reference start at different epochs. The change in local deceleration has no direct interpretation as a fitted or averaged acceleration.

## F5 — Can initial almost-EGS bounds propagate?

![F5 — Free streaming and the octopole derivative](figures/FL-streaming-panel.png)

**[Fig. 5.](supplementary-materials/FIGURE-EVIDENCE.md#fig-5)** At fixed streaming phase the octopole decreases as $`1/k`$, while its third spatial derivative grows as $`k^2`$ up to the common expansion factor. The [exact collisionless distribution](supplementary-materials/STAGE-D3-REGIONAL.md#2-a-distribution-with-spatial-structure-and-exactly-fl-stress) preserves an FL stress tensor throughout. This is a counterexample to propagating the regional radiation bounds from the initial low moments alone, even with exactly FL geometry.

A degree-seven mode of azimuthal order three initially leaves the low moments and their required ordered derivatives at the FL values. Its stress tensor stays isotropic. At fixed streaming phase $`k\Delta\eta=1`$ the octopole amplitude falls as its third spatial derivative grows.

```math
\max |R_T|=K(1)/k,\qquad
\max |D_{\hat{Z}}^3R_T|/H_{\ast}^3=k^2K(1)/(aH_{\ast})^3.
```

The [regional theorem](https://doi.org/10.5281/zenodo.24919391) assumes small derivatives throughout the region. Here the geometry stays exactly FL even when the family loses that uniform control.

## F4 — Exact axisymmetric Bianchi I trajectories

![F4 — signed transverse trajectories](figures/Bianchi-I-transverse-panel.png)

**[Fig. 4.](supplementary-materials/FIGURE-EVIDENCE.md#fig-4)** The dashed trajectories develop shear from a photon quadrupole, whereas the solid trajectories develop a quadrupole from shear. In the [coupled shear and radiation equations](supplementary-materials/STAGE-D2-BIANCHI-I.md#1-exact-reduction-and-angular-closure), $`S'=3\Omega_rP`$ at $`S=0`$ and $`P'=-8S/15`$ for initially isotropic radiation. Either departure can drive the other away from the FL subset.

Solid curves start with $`s_0/H_{\rm ref}=\pm0.01`$ and isotropic photons. Dashed curves start with zero shear and angular amplitude $`\eta=\pm0.02`$. Grey denotes flat FL. The two rows compare a present reference with an independently initialised radiation-rich collisionless model. The latter illustrates kinetic coupling before any interpretation in terms of recombination.

The exact reduction retains the full angular distribution via conserved Killing momenta. With $`S=s/H`$, $`P=P_{zz}`$, $`U=U_{zzzz}`$ and $`\Omega_r=\kappa\mu/(3H^2)`$,

```math
S'=(q-2)S+3\Omega_r P,\qquad
P'=-S\left(\frac{8}{15}+\frac{5}{7}P-\frac{3}{2} U-\frac{3}{2}P^2\right).
```

The present backward family reaches $`|S|\simeq0.352`$ despite small present values; the forward geometry approaches the flat null while photon anisotropy can persist. In the radiation-rich model, the photon stress can reverse the shear; at the formal radiation vertex the homogeneous transverse tangent eigenvalues are $`(-1\pm i\sqrt{27/5})/2`$. This is not a general inhomogeneous stability result.

## From FL evolution to inhomogeneous geometry

The FL equilibrium spectra concern motion tangent to the invariant subset. The transverse question is whether radiation anisotropy and its spatial variation generate appreciable shear, Weyl curvature or rotation.

### What sources intrinsic curvature?

The [covariant Einstein–Liouville equations](supplementary-materials/STAGE-D-CONTRACT.md) couple the physical radiation flux and stress to the geometry. This distinguishes isotropy of the full distribution from isotropy of its stress tensor.

For geodesic irrotational dust, let $`R^{(3)}`$ and $`S_{ab}^{(3)}`$ be the scalar and trace-free intrinsic spatial Ricci curvature, and $`\mathcal{K}=-R^{(3)}/(6H^2)`$. The local exact evolution is

```math
\mathcal{K}'=2q\mathcal{K}+
\frac{\sigma^{ab}S_{ab}^{(3)}+\kappa\,D^a q_a}{3H^3}.
```

Here prime denotes expansion time along a dust worldline and $`q_a`$ is the radiation flux, distinct from scalar deceleration $`q`$. The FL equation is recovered when the two sources vanish. This exhibits the coupling of the independent scalar-curvature budget to shear and radiation transport beyond FLRW; it is not a general smallness propagation theorem.

## F3 — Signed near-flatness within FLRW

![F3 — signed curvature and sensitivity](figures/FLRW-near-flat-panel.png)

**[Fig. 3.](supplementary-materials/FIGURE-EVIDENCE.md#fig-3)** Both signs of the curvature offset in (a) reach their largest magnitude at the acceleration transition because the [curvature evolution law](supplementary-materials/README.md#31-matter-model-and-autonomous-system) gives $`\Omega_k'=2q\Omega_k`$. The [signed family](supplementary-materials/README.md#65-signed-near-flatness-validation) stays exactly FL throughout. Near-flatness thus constrains the reference orbit independently of the almost-EGS bounds.

Keep the Planck-projected dust and photon densities and $`H_0`$ fixed. Vary $`\delta=\Omega_{k0}`$ and compensate with $`\Omega_{\Lambda0}=\Omega_{\Lambda0}^{\mathrm{flat}}-\delta`$. Negative $`\delta`$ means positive spatial curvature. The illustrative offsets $`|\delta|=0.001,0.002`$ shift both the deceleration in (b) and the expansion rate in (c).

For the illustrative shifts $`\delta=\pm0.002`$, $`|\Omega_k|`$ peaks near 0.0026. These histories remain exactly homogeneous and isotropic even as their expansion rates separate.

## F2 — Density and acceleration histories

![F2 — FLRW exact density histories and raw numerical samples](figures/FLRW-history-panel.png)

**[Fig. 2.](supplementary-materials/FIGURE-EVIDENCE.md#fig-2)** In each column the sign change of $`q`$ occurs when the vacuum fraction overtakes $`\Omega_m/2+\Omega_r`$ in the [Raychaudhuri equation](supplementary-materials/README.md#31-matter-model-and-autonomous-system). The Planck-normalised example already accelerates with constant $`\Lambda`$, so this transition alone cannot distinguish an additional source of acceleration.

The diamond marks $`q=0`$. For the flat Planck projection the transition occurs at $`N_{\rm acc}=-0.49168`$, or $`z_{\rm acc}\simeq0.635`$. The other two histories illustrate how the intervening matter and curvature fractions change the transition epoch.

For geodesic dust, photons and constant vacuum energy, the FL deceleration parameter is

```math
q=-\frac{a\ddot a}{\dot a^2}=-1-\frac{\dot H}{H^2}
=-1-\frac{H'}{H}
=\frac{1}{2}\Omega_m+\Omega_r-\Omega_\Lambda ,
```

where $`H=\dot a/a`$, prime denotes $`\mathrm{d}/\mathrm{d}N`$, and the final equality holds for the present dust–photon–constant-$`\Lambda`$ FLRW model. Positive $`q`$ denotes deceleration, negative $`q`$ acceleration, and $`q=-1`$ corresponds to $`\dot H=0`$ (the flat de Sitter limit has $`q=-1`$ identically). For the Planck-projected reference, $`q_0\simeq-0.5292`$ and $`q\to-1`$ in the future. This is the late-time return to accelerated expansion.

## F1b — Invariant faces

![FL orbits and invariant faces](figures/FL-invariant-faces.png)

**[Fig. 1b.](supplementary-materials/FIGURE-EVIDENCE.md#fig-1b)** The [invariant-face equations](supplementary-materials/README.md#33-domain-equilibria-and-invariant-sets) keep a vanishing density fraction zero. Panels (ii)–(v) therefore show actual lower-dimensional solutions of the same system. The construction follows [Ehlers and Rindler (1989), Fig. 2](https://academic.oup.com/mnras/article/238/2/503/1113997).

Panel (i) projects the expanding density tetrahedron. Dashed edges meet the projected Milne vertex K. R is radiation, M dust and D de Sitter. Arrows point towards increasing scale factor. Blue marks the flat Planck projection and its present point. Apparent crossings in projection do not imply intersecting orbits.

Panels (ii)–(v) show the exact radiation-free, dust-free, zero-vacuum and flat faces. In Ehlers and Rindler (1989) $`(\Omega,\omega,\lambda,\kappa)`$ correspond to $`(\Omega_m,\Omega_r,\Omega_\Lambda,-\Omega_k)`$ here. Their $`\omega`$ denotes radiation density. Our $`\omega_a`$ is vorticity. Their wider phase space includes families outside this simplex. The closed, bouncing and recollapsing sectors and global dividing surfaces remain outside this figure.

## F1 — FLRW from first principles

![F1 — invariant FLRW geometry and selected exact trajectories](figures/FLRW-baseline-panel.png)

**[Fig. 1.](supplementary-materials/FIGURE-EVIDENCE.md#fig-1)** The [density equations](supplementary-materials/README.md#31-matter-model-and-autonomous-system) make every face in (a) invariant because $`x_i'=(\bar n-n_i)x_i`$. For positive vacuum density the expanding orbits in (b) approach de Sitter as matter and radiation dilute. This establishes attraction within the displayed FL sector. It leaves the stability of transverse shear and radiation modes to be determined.

The shaded face is flat. The six edges follow increasing expansion time in the expanding flat and open sector. Radiation is a source, dust and Milne are saddles and de Sitter is a sink within this sector. Squares mark reference events. The dashed blue orbit uses the Planck projection below.

The exact flow follows from the separately conserved density laws and the Friedmann constraint. With $`N=\ln(a/a_0)`$, $`x=(\Omega_m,\Omega_r,\Omega_k,\Omega_\Lambda)`$ and $`n=(3,4,2,0)`$,

```math
x'_i=(\bar n-n_i)x_i,\qquad \bar n=n\cdot x,\qquad \sum_i x_i=1.
```

```math
x_i(N)=\frac{x_{i0}e^{-n_i(N-N_0)}}{\sum_j x_{j0}e^{-n_j(N-N_0)}}.
```

**Planck reference.** The dashed trajectory uses the neutrino-free CMBR v1.7.0 comparison model with $`h=0.6736`$, $`\Omega_b h^2=0.02237`$, $`\Omega_c h^2=0.1200`$, $`T_0=2.7255`$ K and $`(\Omega_m,\Omega_r,\Omega_k,\Omega_\Lambda)=(0.31377210,0.00005450,0,0.68617339)`$. This is the dust–photon projection of Planck 2018, not the full neutrino-inclusive Planck fit. $`N=0`$ is today for this curve. [Reference stamp](https://github.com/timgebbie/frame-covariant-cmb-reproducibility/blob/9c87471e930c0da0f4bce37f7b2bcafad14109a4/reference/REFERENCE-STAMP-v1.2.0.md).

The [reference record](source/README.md#background-reference-record) distinguishes this control from the proposed comparison with massless neutrinos. All current figures retain the original sources.

## Future situation

**Priority** Regional propagation of the almost-EGS bounds in the exact 1+3 system.

**Milestone** A single phase-space representation of the stability argument.

The [two-length estimate](supplementary-materials/STAGE-E7-PROJECTION.md) assumes regularity of the full initial brightness and frame. The [next comparison](PROJECT-PLAN.md#next-gate) starts with a small matter contrast and asks what changes if differential expansion makes it large. A successful description must account for the discarded matter and gravitational fields, predict the retained observables and propagate the constraints. The [epoch limits](PROJECT-PLAN.md#epochs-and-domain-of-validity) distinguish the dust test from a history through decoupling and stream crossing. General rotating stability and the infrared limit remain open.

### Physical time and scale

At fixed resolution we follow the exact 1+3 flow along matter worldlines. The [covariant RG question](PROJECT-PLAN.md#connection-to-the-covariant-rg-project) compares the same physical solution at different resolutions. An almost-FLRW effective description may retain unresolved stress even when the resolved shear is small. Test for RW geometry first, then ask whether the specified FL source dynamics follow. The exact FL subset provides a reference for both tests.

[Proper length, angular rank, redshift and conformal time](PROJECT-PLAN.md#time-scale-and-observation) · [Comparison with Buchert averaging](PROJECT-PLAN.md#buchert-comparison)

### Late-time acceleration and trace-free gravity

The constant-$`\Lambda`$ orbit in Fig. 2 already accelerates. In the trace-free formulation, [Gebbie (2026a), Sec. V, Eq. (25)](https://doi.org/10.5281/zenodo.24919391) gives $`\nabla_b\Lambda_{\rm eff}=\kappa J_b`$. For conserved sources $`J_b=0`$ the matched dynamics agree with GR. A distinct physical mechanism would require an independently justified stress or integrable exchange current, with consistent constraints and observable consequences.

[Gebbie (2026b), Eqs. (3) and (6)](https://doi.org/10.5281/zenodo.25784272) separate the local directional redshift rate from the angular selection of a sky sample. [Comparing observations](supplementary-materials/LOCAL-REDSHIFT.md) also requires the physical endpoints, optical distance and survey depth.

## Related projects

- [Nonlinear shear and the covariant CMBR hierarchy](https://github.com/timgebbie/NonlinearShear) supplies the radiation transport equations and almost-EGS hypotheses whose propagation is studied here.
- [Frame-covariant CMB reproducibility](https://github.com/timgebbie/frame-covariant-cmb-reproducibility) supplies the dust–photon Planck reference and independent calculations of angular observables.
- [CMBR Lean](https://github.com/timgebbie/frame-covariant-cmb-lean) formalises selected statements about the hierarchy. Its proofs do not certify the evolution or estimates in this project.

## Key references

- J. Ehlers and W. Rindler (1989), *A phase-space representation of Friedmann–Lemaître universes containing both dust and radiation and the inevitability of a big bang*, [MNRAS 238, 503–521](https://academic.oup.com/mnras/article/238/2/503/1113997), Fig. 2.
- R. Maartens, T. Gebbie and G. F. R. Ellis (1999), [Cosmic microwave background anisotropies: Nonlinear dynamics](https://doi.org/10.1103/PhysRevD.59.083506), Phys. Rev. D **59**, 083506.
- M. Goliath and G. F. R. Ellis (1999), [Homogeneous cosmologies with a cosmological constant](https://doi.org/10.1103/PhysRevD.60.023502), Phys. Rev. D **60**, 023502.
- T. Gebbie (2026a), [Nonlinear almost-Ehlers–Geren–Sachs limits](https://doi.org/10.5281/zenodo.24919391), Sec. III on regional geometric bounds and Sec. V on trace-free gravity.
- T. Gebbie (2026b), [Frame covariance and angular selection of the local Hubble rate](https://doi.org/10.5281/zenodo.25784272), Secs. II–V on local redshift and angular selection.

See [source provenance](source/README.md) for the frozen inputs and distribution boundary.

## Reproduce

[Figure data, numerical checks and assumptions](supplementary-materials/FIGURE-EVIDENCE.md) · [Build instructions](BUILD.md) · [Derivations](supplementary-materials/README.md) · [Responsibilities](CUSTODY.md) · [Theory correspondence](stream/README.md) · [Resume](NEXT.md)

<a id="version-control-policy"></a>

## Version-control and release policy

The [version policy](VERSION_POLICY.md) governs `vX.Y.Z`, release candidates and immutable tags. [VERSION](VERSION) identifies the working tree. Only v1.0.0 has been released.

**Review** E7 under review. E6 remains under separate review. E5 is accepted. New simulations remain paused.

| Version or stage | Verified change | Evidence / status | Release reference |
|---|---|---|---|
| v1.11.0 | Inherited radiation bounds and non-unique projected velocities | [Under review](AUDIT.md#e7-review) | [Working tree](VERSION), untagged |
| v1.10.1 | Correct the proper-window input checks. The physical results are unchanged. | [Under review](AUDIT.md#maintenance-review) | [1d62b9bc](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/1d62b9bce73c55a390a46c9c91dc8aada19ca374) |
| v1.10.0 | Mixed dipole derivatives and the expansion gradient | [Under review](AUDIT.md#e6-review) | [069eb5e0](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/069eb5e07619370ffd05eeafabac00c5d131ba84) |
| v1.9.0 | Finite-time bound on the resolved dipole derivative | [Accepted](AUDIT.md#e5-acceptance) | [`c88f177f`](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/c88f177f59e26bd4f325a7bba002d165f1655592) |
| v1.8.0 | Octopole source of the initial dipole response | [Accepted](AUDIT.md#e4-acceptance) | [`1864b930`](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/1864b930e15c0da47679d83c54551a9c63002a7b) |
| v1.7.0 | Evolution of the flux response to window width | [Accepted](AUDIT.md#e3-acceptance) | [`22083398`](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/2208339875b55e4f6d0b5e8a94f98b5c359e58f1) |
| v1.6.0 | Indistinguishable mean profiles with opposite flux rates | [Accepted](AUDIT.md#e1-and-e2-acceptance) | [`7c746191`](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/7c7461919277fb1b671d5f05a70e0cff8f4754f8) |
| v1.5.0 | Photon momentum at two proper lengths | [Accepted](AUDIT.md#e1-and-e2-acceptance) | [`a094e131`](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/a094e1314a6e29de41e42244ff189686527fcf4d) |
| v1.4.0 | Linked projections of the FL orbit and transverse motion | [Accepted](AUDIT.md#d19-acceptance) | [`f815c235`](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/f815c235c2db23d60f004e7b7184cd72a7cfcdbb) |
| v1.3.0 | Conditional regional bounds in plane symmetry | [Accepted](AUDIT.md#d18-acceptance) | [`28a17704`](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/28a17704aaf25e50fd02e3d542e813c627a626b4) |
| v1.2.0 | Local states with different spatial sources | [Accepted](AUDIT.md#d17-review) | [`e1c1abda`](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/e1c1abda6e9115d694e4a98559b968525ee6555c) |
| v1.1.0–v1.1.7 | Radiation transport, ordered derivatives and shear recovery | [Reconciled](AUDIT.md#version-reconciliation) | [`97e52efb`](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/97e52efbe4dd2a46ac3a2931ebaded8b6c124811)–[`016c49d1`](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/016c49d1995c288882a7529c5c2e6e48d594b067) |
| v1.0.0 | FL dynamics, restricted departures and rotation bounds | [Published](AUDIT.md#release-review) | [Release v1.0.0](https://github.com/timgebbie/almost-FLRW-dynamical-system/releases/tag/v1.0.0) |

Commit links identify untagged checkpoints. The [full ledger](VERSION_POLICY.md#4-historical-version-ledger) includes earlier versions and the individual v1.1 entries. The suffix `-rc.N` is reserved for final review before an intended release.

[Project plan](PROJECT-PLAN.md#version-roadmap) · [Audit](AUDIT.md) · [Resume](NEXT.md) · [Change log](CHANGELOG.md)

## Citation and licence

Tim Gebbie (2026), *Almost-FLRW dynamical systems*, [v1.0.0](https://github.com/timgebbie/almost-FLRW-dynamical-system/releases/tag/v1.0.0). [Stable citation](https://github.com/timgebbie/almost-FLRW-dynamical-system/blob/v1.0.0/CITATION.cff) · [Release notes](RELEASE-NOTES.md). For the [development snapshot](CITATION.cff) identify the exact commit.

The [MIT licence](LICENSE.md) covers original Python source code only. Text and figures are reserved.

## Contributors

| Contributor | Role |
|---|---|
| Tim Gebbie | Scientific direction, review and release decisions |
| OpenAI Codex | Assistance with derivations, Python implementation, tests, figures and documentation |

## AI disclaimer

OpenAI Codex, accessed through ChatGPT, assisted in preparing this repository. Numerical checks apply to the stated models and tolerances. Errors in the derivations or interpretation may remain. Scientific responsibility rests with the human author.
