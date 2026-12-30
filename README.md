# Almost-FLRW dynamical systems

**Tim Gebbie · University of Cape Town · v1.8.0 · 30 December 2026 · under review**

**Dynamics of FLRW and almost-FLRW cosmologies in the exact $`1+3`$ covariant approach.** The calculations follow the density flow within FLRW and examine how shear, vorticity and the radiation multipoles evolve in restricted departures from it.

## Conceptual framework

```math
\underbrace{\text{Exact nonlinear GR}}_{\text{UV, }1+3\text{ covariant}}
\;\xrightarrow{\ \mathcal C_L\ }\;
\underbrace{\text{Almost-FLRW}}_{\text{Effective dynamics}}
\;\xrightarrow{\ \mathcal C_{L'}\ }\;
\underbrace{\text{FLRW}}_{\text{Proposed IR limit}}
```

The arrows describe a research question. The two windows used here act directly on the same underlying solution. Their composition has yet to be justified. We study [proposed coarse-graining](PROJECT-PLAN.md#connection-to-the-covariant-rg-project) at increasing physical lengths $`L<L'`$. At each fixed resolution we ask whether evolution along the matter worldlines preserves the almost-EGS bounds. [Fig. 19](#f19--from-the-fl-orbit-to-local-departures) follows the dust flow. [Fig. 20](#f20--one-radiation-field-at-two-proper-lengths) compares the same events at two proper lengths. [Fig. 21](#f21--what-information-survives-averaging) tests whether those profiles predict the next flux rate. The infrared test asks separately whether RW symmetry emerges and whether the effective sources give the specified FL dynamics.

[Resume on main](NEXT.md) · [Project plan](PROJECT-PLAN.md) · [Supplementary materials](supplementary-materials/README.md) · [Audit](AUDIT.md) · [Version policy](VERSION_POLICY.md) · [Reproduce](#reproduce) · [Release notes](RELEASE-NOTES.md)

## Robertson–Walker geometry and Friedmann–Lemaître dynamics

Following the [notation conventions in the CMBR supplementary materials](https://github.com/timgebbie/frame-covariant-cmb-reproducibility/blob/main/supplementary-materials/part-II-physics/scope/conventions.tex):

- **RW (Robertson–Walker):** spatial homogeneity and isotropy of the geometry; no field equations, matter model or expansion history have yet been specified. Spatial curvature may have either sign or vanish.
- **FL (Friedmann–Lemaître):** the RW geometry equipped with its Einstein–matter dynamics, including the Friedmann constraint and Raychaudhuri equation for the stated sources.
- **FLRW:** the conventional compound name. Here the dynamical half is essential: we derive the phase flow from the exact covariant equations.

Almost-RW is a question of controlled departures in geometry; almost-FL concerns the additional dynamical and constraint conditions governing their evolution. The almost-EGS argument establishes conditional geometric bounds, not a dynamical stability theorem, and does not imply spatial flatness. The present project uses the exact FL sector as the tangential benchmark and asks whether almost-RW bounds are propagated by the exact dynamics. Near-flatness is a separate smallness requirement.

## Current situation

**Central question.** For which constraint-compatible data does an almost-FLRW universe remain close to the geometric FL subset as it expands? The [Planck-normalised orbit](#f1--flrw-from-first-principles) is a reference within that subset. The transverse problem concerns shear, rotation, both Weyl tensors, matter gradients and radiation. A trajectory may move away from the reference orbit while remaining exactly FL.

[v1.0.0](https://github.com/timgebbie/almost-FLRW-dynamical-system/releases/tag/v1.0.0) is the software release through D8. Development is accepted through [E3 at 2208339875b55e4f6d0b5e8a94f98b5c359e58f1](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/2208339875b55e4f6d0b5e8a94f98b5c359e58f1). [E4](#f23--how-a-hidden-octopole-reaches-the-dipole) is under review. The [reference build](BUILD.md#reference-build) reproduces 148 files.

**What is established?** The exact FL flow and restricted transverse trajectories are available. [D3](supplementary-materials/STAGE-D3-REGIONAL.md) shows why loss of a sufficient radiation bound alone cannot diagnose geometric instability. [D16](AUDIT.md#d16-review) recovers local shear information on a particular sky. [D18](#d18--which-bounds-persist) gives a finite-time estimate for smooth plane solutions. General regional stability remains open.

[Scientific deliverables](PROJECT-PLAN.md#scientific-deliverables) · [Version roadmap](PROJECT-PLAN.md#version-roadmap) · [Future situation](#future-situation) · [Claim status](AUDIT.md#claim-status)

| Calculation | Result | Evidence |
|---|---|---|
| Evolving the stress response | Identical initial flux and stress responses can hide opposite octopole gradients. | [F23](#f23--how-a-hidden-octopole-reaches-the-dipole) · [Checks](diagnostics/E4-checks.txt) |
| Evolving the flux response | Two stress phases give identical initial flux responses and opposite rates of change. | [F22](#f22--the-pressure-gradient-hidden-by-a-window) · [Checks](diagnostics/E3-checks.txt) |
| Predicting the flux | Two phases have identical resolved fields at both widths and opposite initial rates. Additional widths distinguish them. | [F21](#f21--what-information-survives-averaging) · [Checks](diagnostics/E2-checks.txt) |
| Physical resolution | Holding the proper width fixed changes the photon flux rate even when the divergence correction is small. | [F20](#f20--one-radiation-field-at-two-proper-lengths) · [Checks](diagnostics/E1-checks.txt) |
| Linked views | Two initial radiation quadrupoles of equal magnitude and opposite sign source opposite shear rates. | [F19](#f19--from-the-fl-orbit-to-local-departures) · [Checks](diagnostics/D19-checks.txt) |
| Almost-EGS bounds | Sufficient initial regularity controls the radiation and geometry in a restricted class. | [D18](#d18--which-bounds-persist) · [Checks](diagnostics/D18-checks.txt) |
| Matched states | An initially isotropic local sky can develop a dipole through the spatial stress gradient. | [D17](#d17--which-local-states-evolve-differently) · [Checks](diagnostics/D17-checks.txt) |
| FL density flow | Fifteen histories, four solver settings and both directions give 120 comparisons over $`-12\le N\le 6`$. The signed near-flat study adds 72 cases. | [P2](diagnostics/P2-checks.txt) · [Curvature](diagnostics/near-flat-checks.txt) |
| Shear and radiation | Two formulations of the axisymmetric Bianchi I model agree. A plane-symmetric calculation follows the response to photon stress. | [D2](diagnostics/D2-checks.txt) · [D4](diagnostics/D4-checks.txt) |
| Dust rotation | The linear vector mode decays. Two non-collinear modes give a quadratic correction of either sign to the magnitude of the rotation. | [D6](diagnostics/D6-checks.txt) · [D7](diagnostics/D7-checks.txt) |
| Almost-EGS regularity | In an exact FL example the rotation comparison matrix vanishes while third spatial derivatives of the octopole have no uniform bound across the family. | [D3](diagnostics/D3-checks.txt) · [D8](diagnostics/D8-checks.txt) |
| Octopole transport | Even a bounded third derivative can fail the almost-EGS smallness requirement. | [D9](diagnostics/D9-checks.txt) · [Fig. 11](#f11--when-is-a-bounded-derivative-small) |
| Photon characteristics | A finite fourth moment can coexist with small lower moments. Deflection and redshift can upset that cancellation. | [D10](diagnostics/D10-checks.txt) · [Fig. 12](#f12--what-does-the-received-sky-retain) |
| Neighbouring rays | Rotation can change the time component of ray separation. A common rotation of the sky preserves angular rank. | [D11](diagnostics/D11-checks.txt) · [Fig. 13](#f13--how-do-neighbouring-rays-separate) |
| Second variations | Derivative order matters for the projected photon direction. The redshift derivatives commute. | [D12](diagnostics/D12-checks.txt) · [Fig. 14](#f14--does-the-order-of-variation-matter) |
| Third variations | A small directional redshift residual can have large spatial derivatives. | [D13](diagnostics/D13-checks.txt) · [Fig. 15](#f15--what-must-remain-small) |
| Integrated residual | Its first regional derivatives constrain shear when angular transport is controlled. | [D14](diagnostics/D14-checks.txt) · [Fig. 16](#f16--when-does-rotation-affect-the-shear-estimate) |
| Received brightness | A fourth harmonic can make the logarithmic quadrupole insensitive to shear in two directions. | [D15](diagnostics/D15-checks.txt) · [Fig. 17](#f17--what-can-the-logarithmic-quadrupole-miss) |
| Higher angular ranks | Ranks two and four recover all shear components on the cubic family. | [D16](diagnostics/D16-checks.txt) · [Fig. 18](#f18--where-do-the-missing-shear-components-go) |

The [supplement](supplementary-materials/README.md) has its own edition, v0.28.0 for E4. The [historical APS draft](preprint/README.md) covers Fig. 1. Its account of outstanding verification predates P2.

## Physical frame and almost-EGS smallness

Start with the exact projected equations and constraints in the specified physical congruence. Carry the local rest spaces and projected derivatives along the flow. An event on each worldline can set its proper-time origin. Equal readings need not define a global simultaneity surface. Vorticity obstructs hypersurfaces orthogonal to the flow. A frame specifies how to resolve fields at events. A well-posed spacetime evolution also needs compatible data, including spatial information and constraints.

Use the almost-EGS hypotheses of Paper 5 when an estimate requires smallness. Bound the normalised photon dipole, quadrupole and octopole and their ordered derivatives through degree three uniformly over a region. Bound the rank-four moment and its derivatives through degree two separately. Keep redshift, rotation regularity, inversion and absorption margins explicit. Geometrical bounds must be derived. Neither near-flatness nor a small input tilt supplies these hypotheses.

**What does $`\epsilon`$ control?** For a family of solutions on a common region, each of the [45 radiation norms](supplementary-materials/STAGE-D18-BOUNDS.md#1-what-is-being-counted) is required to obey a bound $`C_i\epsilon`$, with $`C_i`$ independent of the family member. This includes the values and every ordered spatial and projected time derivative through order three in units of a fixed expansion scale $`H_*`$. The initial brightness amplitude $`\eta`$ fixes one profile. It gives no numerical value for $`\epsilon`$.

The [proposed regional diagnostic](PROJECT-PLAN.md#radiation-smallness-at-each-length) takes the maximum of those norms after resolving the fields at proper length $`L`$. A sampled subset has to identify its missing entries. Its largest value alone cannot certify the almost-EGS hypotheses.

A metric may represent a solution or check an embedding. Avoid assuming a metric solution, a global time foliation or a gauge-invariant perturbation scheme as the starting point. Declare every restricted model and the terms it omits.

## F1 — FLRW from first principles

![F1 — invariant FLRW geometry and selected exact trajectories](figures/FLRW-baseline-panel.png)

**Fig. 1.** (a) The constrained density tetrahedron in $`(\Omega_m,\Omega_r,\Omega_\Lambda)`$, with Milne at the origin, the flat face shaded, and the six directed invariant edges. Radiation is a source, matter and Milne are saddles, and de Sitter is a sink in the reduced FLRW system. (b) Selected analytic trajectories on the same geometry; arrows indicate increasing expansion time and squares mark reference states. Dashed blue is the stamped Planck 2018 flat background from the CMBR reproducibility repository; the open cases are illustrative. The visual vocabulary separates the invariant geometry from selected trajectories. The domain is the expanding nonpositive-curvature sector, not the entire FLRW solution family.

The exact flow follows from the separately conserved density laws and the Friedmann constraint. With $`N=\ln(a/a_0)`$, $`x=(\Omega_m,\Omega_r,\Omega_k,\Omega_\Lambda)`$ and $`n=(3,4,2,0)`$,

```math
x'_i=(\bar n-n_i)x_i,\qquad \bar n=n\cdot x,\qquad \sum_i x_i=1.
```

```math
x_i(N)=\frac{x_{i0}e^{-n_i(N-N_0)}}{\sum_j x_{j0}e^{-n_j(N-N_0)}}.
```

**Planck reference.** The dashed trajectory uses the identical neutrino-free CMBR comparison model: $`h=0.6736`$, $`\Omega_b h^2=0.02237`$, $`\Omega_c h^2=0.1200`$, $`T_0=2.7255`$ K; $`(\Omega_m,\Omega_r,\Omega_k,\Omega_\Lambda)=(0.31377210,0.00005450,0,0.68617339)`$. This is the dust–photon projection of Planck 2018, not the full neutrino-inclusive Planck fit. $`N=0`$ is today for this curve. [Reference stamp](https://github.com/timgebbie/frame-covariant-cmb-reproducibility/blob/main/reference/REFERENCE-STAMP-v1.2.0.md).

Generated by [scripts/make_panel.py](scripts/make_panel.py) from [functions/flrw.py](functions/flrw.py), with inputs in [config/p1.json](config/p1.json) and reproducible [trajectory data](outputs/P1-trajectories.csv). [PDF](figures/FLRW-baseline-panel.pdf) · [Verification](diagnostics/P1-checks.txt).

### F1b — Invariant faces

![FL orbits and invariant faces](figures/FL-invariant-faces.png)

**Fig. 1b.** Following the arrangement of [Ehlers & Rindler (1989), Fig. 2](https://adsabs.harvard.edu/pdf/1989MNRAS.238..503E), panel (i) projects the expanding nonnegative density tetrahedron. Dashed edges meet the projected Milne vertex K. R is radiation, M dust and D de Sitter. Arrows point towards increasing scale factor. Blue marks the flat Planck projection and its present point. It passes close to M without reaching it. Apparent crossings in projection do not imply intersecting orbits.

Panels (ii)–(v) show the exact radiation-free, dust-free, zero-vacuum and flat faces. In the paper $`(\Omega,\omega,\lambda,\kappa)`$ correspond to $`(\Omega_m,\Omega_r,\Omega_\Lambda,-\Omega_k)`$ here. Their $`\omega`$ denotes radiation density. Our $`\omega_a`$ is vorticity. Their wider phase space includes families outside this simplex. The closed, bouncing and recollapsing sectors and global dividing surfaces remain outside this figure. [Vector PDF](figures/FL-invariant-faces.pdf).

## F2 — Density and acceleration histories

![F2 — FLRW exact density histories and raw numerical samples](figures/FLRW-history-panel.png)

**Fig. 2.** The analytic solution (lines) and raw DOP853 integration (open markers) agree over the displayed interval. The flat, open and curvature-dominated examples share the radiation and de Sitter asymptotic vertices but differ in their intermediate matter and curvature fractions. The diamond marks the exact deceleration-to-acceleration transition $`q=0`$. In the Planck-projected flat model $`N_{\mathrm{acc}}=-0.49168`$, or $`z_{\mathrm{acc}}\simeq0.635`$. The other two $`N=0`$ states are illustrative, not fits to today's Universe.

The deceleration parameter is

```math
q=-\frac{a\ddot a}{\dot a^2}=-1-\frac{\dot H}{H^2}
=-1-\frac{H'}{H}
=\frac{1}{2}\Omega_m+\Omega_r-\Omega_\Lambda ,
```

where $`H=\dot a/a`$, prime denotes $`\mathrm{d}/\mathrm{d}N`$, and the final equality holds for the present dust–photon–constant-$`\Lambda`$ FLRW model. Positive $`q`$ denotes deceleration, negative $`q`$ acceleration, and $`q=-1`$ corresponds to $`\dot H=0`$ (the flat de Sitter limit has $`q=-1`$ identically). For the Planck-projected reference, $`q_0\simeq-0.5292`$ and $`q\to-1`$ in the future. The curves in Fig. 2 model the late-time return to accelerated expansion, not a primordial inflationary epoch, nor do they constitute evidence of an additional gravitational mechanism.

The independent physical integration evolves four density/curvature contributions and $`H^2`$ via Raychaudhuri, using a common exponential scale to resolve tiny late-time $`H^2`$. It does not derive $`H^2`$ from the Friedmann constraint or project the normalised orbit. The worst observed relative $`H^2`$ error is $`1.22\times10^{-10}`$, versus $`3.94\times10^{-4}`$ in the earlier unscaled pilot. The worst raw simplex drift is $`9.40\times10^{-8}`$; amplification of roundoff is expected in the unconstrained extension and is reported rather than suppressed. [PDF](figures/FLRW-history-panel.pdf) · [Verification](diagnostics/P2-checks.txt) · [Per-case evidence](diagnostics/P2-cases.csv) · [Solver sensitivity](diagnostics/P2-summary.csv).

## F3 — Signed near-flatness within FLRW

![F3 — signed curvature and sensitivity](figures/FLRW-near-flat-panel.png)

**Fig. 3.** Fixed Planck-projected dust, photon and $`H_0`$ reference; vary $`\delta=\Omega_{k0}`$ and compensate with $`\Omega_{\Lambda0}=\Omega_{\Lambda0}^{\mathrm{flat}}-\delta`$. Negative $`\delta`$ means positive spatial curvature. The outer curves have $`|\delta|=0.002`$ and inner curves $`|\delta|=0.001`$; these are illustrative offsets, not posterior samples. (a) Signed curvature; diamonds mark its extremal magnitude at $`q=0`$. (b) Difference in deceleration from the flat solution. (c) Fractional squared expansion-rate difference. (d) Errors of centred difference estimates relative to exact first derivatives. Open circles on (a)–(c) show independent numerical samples.

At $`\delta=\pm0.002`$ the peak $`|\Omega_k|`$ is approximately $`0.0026`$, about 30% above its reference-epoch magnitude; the maximum relative change in $`H^2`$ across the sweep is $`0.2915\%`$. The 72 directional cases (nine offsets, two directions, four solver settings) each include both numerical systems. The maximum raw density error is $`9.37\times10^{-11}`$, constraint drift $`1.78\times10^{-15}`$ and physical $`H^2`$ relative error $`1.22\times10^{-10}`$. The analytic denominator-positive domain is certified before normalisation. The signed extension is separate from the tetrahedron of Fig. 1; evolution across $`H=0`$ is not attempted.

[PDF](figures/FLRW-near-flat-panel.pdf) · [Verification](diagnostics/near-flat-checks.txt) · [Model summaries](diagnostics/near-flat-models.csv) · [Sensitivity](diagnostics/near-flat-sensitivity.csv) · [Derivation](supplementary-materials/README.md#65-signed-near-flatness-validation).

## The physics

The exact equations are the starting point. The equilibrium spectra describe dynamics **within** the FLRW invariant subset; they establish no stability result for the transverse, inhomogeneous problem. The conditional nonlinear almost-EGS results of Paper 5 motivate geometric control through the radiation hierarchy, subject to regional derivative, redshift and regularity conditions. Their propagation is an open problem. Spatial near-flatness is a separate empirical condition within FLRW: the exact curvature flow is normal to the flat face, while the almost-EGS bounds concern departures from FLRW geometry. The supplement distinguishes these two smallness budgets.

## Stage D1 — Beyond the FL invariant subset

The [exact transverse contract](supplementary-materials/STAGE-D-CONTRACT.md) specifies the physical dust congruence, full collisionless angular state, exact evolution and constraints, Paper 5 derivative/inverse budgets and the distinction between geometric and distribution isotropy. It records the source sign and shear coefficient corrections, with direct angular and symbolic checks. A homogeneous, axisymmetric Bianchi I sector is the first exact dynamical test; no multipole truncation is needed.

For geodesic irrotational dust, let $`R^{(3)}`$ and $`S_{ab}^{(3)}`$ be the scalar and trace-free intrinsic spatial Ricci curvature, and $`\mathcal{K}=-R^{(3)}/(6H^2)`$. The local exact evolution is

```math
\mathcal{K}'=2q\mathcal{K}+
\frac{\sigma^{ab}S_{ab}^{(3)}+\kappa\,D^a q_a}{3H^3}.
```

Here prime denotes expansion time along a dust worldline and $`q_a`$ is the radiation flux, distinct from scalar deceleration $`q`$. The FL equation is recovered when the two sources vanish. This exhibits the coupling of the independent scalar-curvature budget to shear and radiation transport beyond FLRW; it is not a general smallness propagation theorem.

Twelve manufactured angular jets, 21 rational shear coefficient projections, symbolic curvature and restricted Gauss/Weyl identities, and 15 constraint-compatible homogeneous initial states pass. The maximum direct angular pressure check error is $`3.41\times10^{-15}`$. [Check report](diagnostics/D1-checks.txt) · [Angular evidence](diagnostics/D1-angular.csv) · [Initial states](diagnostics/D1-initial-states.csv). The D1 contract remains the baseline for the first transverse integration below.

## F4 — Exact axisymmetric Bianchi I trajectories

![F4 — signed transverse trajectories](figures/Bianchi-I-transverse-panel.png)

**Fig. 4.** Signed shear eigenvalue $`s/H`$, physical photon quadrupole $`P_{zz}`$, and local deceleration response $`q-q_{\mathrm{FL}}`$ for exact homogeneous spatially flat data. Solid curves start with $`s_0/H_{\mathrm{ref}}=\pm0.01`$ and isotropic photons; dashed start with zero shear and signed angular amplitude $`\eta=\pm0.02`$. Grey is the exact flat isotropic null; open markers check independent system B. The present reference is integrated over $`-2\le N\le3`$ (symlog axes); the second, independently initialised **early collisionless toy** spans $`-10\le N\le-6`$ (linear axes). Dotted verticals: present anchor and photon-only equality for the toy. The latter is a kinetic mathematical test, not a prediction before photon decoupling.

The exact reduction retains the full angular distribution via conserved Killing momenta. With $`S=s/H`$, $`P=P_{zz}`$, $`U=U_{zzzz}`$ and $`\Omega_r=\kappa\mu/(3H^2)`$,

```math
S'=(q-2)S+3\Omega_r P,\qquad
P'=-S\left(\frac{8}{15}+\frac{5}{7}P-\frac{3}{2} U-\frac{3}{2}P^2\right).
```

Angular moments follow directly from characteristics, not a truncated hierarchy. The present backward family reaches $`|S|\simeq0.352`$ despite small present values; the forward geometry approaches the flat null while photon anisotropy can persist. In the radiation-rich toy, the photon stress can reverse the shear; at the formal radiation vertex the homogeneous transverse tangent eigenvalues are $`(-1\pm i\sqrt{27/5})/2`$. This is not a general inhomogeneous stability result.

All 180 directional cases (45 at each of four solver/quadrature settings, two independent integrations each) pass. Raw Hamiltonian residual $`\le2.13\times10^{-8}`$ and independent normalised electric Weyl discrepancy $`\le3.81\times10^{-9}`$ across all settings. The high-accuracy reference yields $`6.82\times10^{-12}`$ and $`8.03\times10^{-13}`$ respectively. Centred shear-sensitivity errors decrease by approximately a factor of 100 with tenfold step reduction. [D2 derivation](supplementary-materials/STAGE-D2-BIANCHI-I.md) · [Verification](diagnostics/D2-checks.txt) · [Per-case evidence](diagnostics/D2-cases.csv) · [Tangent checks](diagnostics/D2-tangent.csv) · [PDF](figures/Bianchi-I-transverse-panel.pdf).

## F5 — Can initial almost-EGS bounds propagate?

![F5 — Free streaming and the octupole derivative](figures/FL-streaming-panel.png)

**Fig. 5.** An exact collisionless photon distribution with angular degree seven and azimuthal order three initially leaves all the low moments and ordered derivatives specified in Paper 5 at their FL values. The stress tensor stays exactly isotropic. Free streaming generates a spatially varying octupole. At fixed phase $`k\Delta\eta=1`$ its amplitude falls with increasing wavenumber while its third spatial derivative grows.

```math
\max |R_T|=K(1)/k,\qquad
\max |D_{\hat{Z}}^3R_T|/H_{\ast}^3=k^2K(1)/(aH_{\ast})^3.
```

The initial low-moment bounds alone cannot ensure uniform regional bounds. Paper 5 assumes those bounds throughout the region. The geometry in this example remains exactly FL. [Derivation and conditional estimates](supplementary-materials/STAGE-D3-REGIONAL.md) · [Checks](diagnostics/D3-checks.txt) · [Data](diagnostics/D3-streaming.csv).

## F6 — Spatial photon stress and the local geometry

![F6 — Plane-symmetric response](figures/Plane-response-panel.png)

**Fig. 6.** An initially flat dust slice has homogeneous energy density, zero photon flux and a spatial quadrupole $`P=2\eta\cos(kx)/15`$. The initial shear rate and curvature response in anchor Hubble units are

```math
\dot s(0)=r_0P,\qquad \ddot{\mathcal{K}}(0)=k^2r_0P/3,
\qquad r_0=\kappa\mu_0/H_{\mathrm{ref}}^2 .
```

The pressure gradient generates a photon flux whose divergence sources intrinsic curvature. The left panels follow the crest of the initial longitudinal radiation quadrupole, where the pressure along the axis is greatest. The right panels show one wavelength at the final time. Each row uses its own scale. The early collisionless toy and the present anchor are independent experiments. The change in local deceleration has no direct interpretation as a fitted or averaged acceleration.

[Equations and limits](supplementary-materials/STAGE-D4-PLANE.md) · [Checks](diagnostics/D4-checks.txt) · [Resolution study](diagnostics/D4-resolution.csv) · [F6 PDF](figures/Plane-response-panel.pdf).

## F7 — Vorticity and nonlinear almost-EGS stability

![Projected orbits, derivative control, inverse margin and rotation](figures/Regularity-panel.png)

**Fig. 7.** Arrows track the projected worldlines starting at a crest of the longitudinal radiation quadrupole. The cross locates the FL projection. A positive shear inversion margin can coexist with rapid growth of derivative norms across wavelengths. At right below, open circles indicate expansion-normalised passive rotation. The D4 dust itself remains irrotational.

For geodesic dust with nonzero vorticity and $`n^a=\omega^a/|\omega|`$,

```math
\frac{d\ln|\omega|}{dN}=-2+\frac{\sigma_{ab}n^an^b}{H},\qquad
\frac{d\ln(|\omega|/H)}{dN}=q-1+\frac{\sigma_{ab}n^an^b}{H}.
```

Both gains decay on the sampled backgrounds. Nonlinear almost-EGS bounds require ordered regional derivatives and, with rotation, a separate absorption estimate. [D5 analysis](supplementary-materials/STAGE-D5-REGULARITY.md) · [Audit](AUDIT.md) · [Checks](diagnostics/D5-checks.txt) · [Cases](diagnostics/D5-cases.csv).

## F8 — Dust tilt, vorticity and magnetic Weyl curvature

![F8 vector trajectories and derivative tests](figures/Tilted-vector-panel.png)

**Fig. 8.** A transverse dust velocity varies along the periodic slice. The initial data satisfy both Einstein constraints at finite amplitude. The curves follow the **linear vector response** about FL. Filled circles mark initial values in the projection. The early collisionless toy appears in (a), (c) and (d). Panel (b) compares the two anchor epochs.

With $`a=1`$ initially, wave number $`k`$ and tilt amplitude $`V`$, the dust rotation and initial radiation dipole derivative obey

```math
|\widehat{\omega}_z|=\frac{k|V|}{2a^2},\qquad
|D^3\widehat{v}_y|_{a=1}=\frac{4}{3} k^3|V| .
```

Damping of rotation leaves a separate sensitivity to wavelength. The shear–vorticity product enters beyond first order. [D6 derivation](supplementary-materials/STAGE-D6-VECTOR.md) · [Checks](diagnostics/D6-checks.txt) · [Derivative inventory](diagnostics/D6-words.csv) · [PDF](figures/Tilted-vector-panel.pdf).

## F9 — Vorticity along dust worldlines

![F9 shear and rotation](figures/Stretch-panel.png)

**Fig. 9.** In the geodesic dust frame the exact propagation equation is

```math
\dot{\omega}_{\langle a\rangle}=-2H\omega_a+\sigma_{ab}\omega^b .
```

For one transverse mode the quadratic stretching vanishes. Two non-collinear modes give both signs of the correction to the magnitude and also change the direction. The maps show material phase labels at the present anchor after one background e-fold. The circles select the worldline used below for both anchors. The response factors out linear dilution. A positive correction can accompany continued decay.

[D7 derivation and assumptions](supplementary-materials/STAGE-D7-STRETCH.md) · [Checks](diagnostics/D7-checks.txt) · [PDF](figures/Stretch-panel.pdf)

## F10 — What does the rotation bound control?

![Comparison margin and streaming control](figures/Absorption-panel.png)

**Fig. 10.** Paper 5 Eq. (14) bounds rotation and its first projected spatial derivative when the required regional estimates hold. The left panel shows the strict comparison boundary for synthetic inputs. With $`x,y`$ as labelled, the spectral radius is

```math
\rho(A_s)=\frac{3x+\sqrt{x^2+4y}}{2}.
```

In the exact D3 family the dipole and quadrupole vanish throughout, so the rotation coupling is zero. The right panel shows why this does not settle almost-EGS regularity. As the wavelength decreases, the octopole amplitude falls while its third derivative grows. The geometry remains FL.

[D8 derivation](supplementary-materials/STAGE-D8-ABSORPTION.md) · [Test results](diagnostics/D8-checks.txt) · [Figure PDF](figures/Absorption-panel.pdf) · [Claim status](AUDIT.md#claim-status)

## F11 — When is a bounded derivative small?

![Octopole response to free streaming and the third derivative relative to the smallness parameter](figures/Octopole-panel.png)

**Fig. 11.** Left, the rank-four photon flux generates the octopole by free streaming. Integrating the source gives the circles on the response curve. Right, the same angular profile is assigned three amplitudes $`A_k`$. All three use $`\epsilon=1/k`$ as the comparison parameter. At streaming phase one,

```math
\frac{\max_Z|\partial_Z^3 R_T|}{\epsilon K(1)}
=\frac{A_k k^3}{\epsilon}.
```

The orange curve is the D3 family. On the blue curve the third derivative has a fixed nonzero peak, so it stays bounded as the required smallness tends to zero. The green curve meets the required order. These are comoving derivatives on the exact FL example. Physical normalisation adds $`(aH_*)^{-3}`$ on the common regular interval.

In the general dust frame the direct rotation terms preserve the norm. Spatial derivatives of rotation, shear coupling to the fifth moment and projected curvature still enter the estimate. The threshold in Fig. 11 is specific to this family.

[D9 derivation](supplementary-materials/STAGE-D9-OCTOPOLE.md) · [Test results](diagnostics/D9-checks.txt) · [Mode table](outputs/D9-scaling.csv) · [Figure PDF](figures/Octopole-panel.pdf)

## F12 — What does the received sky retain?

![Photon paths from a curved entry section and a comparison of the received octopole with the analytic solution](figures/Characteristics-panel.png)

**Fig. 12.** Left, photons reaching one event cross the entry surface at different times. Right, the octopole obtained by transporting the full brightness agrees with the analytic solution at successive receiving events. The fourth moment has a fixed nonzero component throughout. It cancels from the first three moments by azimuthal symmetry in this exact FL example.

The geodesic dust frame gives the exact transport law along each photon path. With $`s`$ the path length measured by the dust and $`e`$ the local photon direction,

```math
I(x,e)=I_{\rm in}(\Phi(x,e))
\exp\left[-4\int_{\rm in}^x(H+\sigma_{ab}e^ae^b)\,ds\right].
```

The entry map $`\Phi`$ returns both position and direction. Rotation changes the path on the sky. The redshift integral weights the brightness received along it. The D10 estimate keeps these two effects separate. It bounds three ordered derivatives under explicit conditions on the data, the map, the redshift and the received mean. A cancellation present on entry needs independent justification throughout the region.

[D10 derivation](supplementary-materials/STAGE-D10-CHARACTERISTICS.md) · [Checks](diagnostics/D10-checks.txt) · [Ordered derivatives](outputs/D10-ordered.csv) · [Figure PDF](figures/Characteristics-panel.pdf)

## F13 — How do neighbouring rays separate?

![Motion of the entry event and angular mixing under two sky maps](figures/Variation-panel.png)

**Fig. 13.** Left, a change in the received direction shifts both the position and time at which a photon crossed the curved surface in Fig. 12. The circles come from independently traced rays. Right, rotating the entire sky through one angle leaves the octopole zero for the chosen fourth harmonic. A prescribed direction-dependent angle generates an octopole.

In the physical geodesic dust frame let $`X=\tau u+\xi`$ connect neighbouring rays at fixed dust length $`s`$. With spatial direction $`e`$ and rotation tensor $`K_{ab}=\varepsilon_{abc}\omega^c`$,

```math
\frac{d\tau}{ds}=2e^a K_{ab}\xi^b .
```

The separation can acquire a time component even when initially spatial. The full first variation also involves the curvature of the projected connection and the change in travel length. The right panel illustrates possible angular mixing. It does not estimate a cosmological vorticity growth rate.

[D11 derivation](supplementary-materials/STAGE-D11-VARIATION.md) · [Checks](diagnostics/D11-checks.txt) · [Ray comparisons](outputs/D11-rays.csv) · [Figure PDF](figures/Variation-panel.pdf)

## F14 — Does the order of variation matter?

![Log redshift at a curved FL entry and the commutator in a rotating geodesic frame](figures/Second-panel.png)

**Fig. 14.** Left, the change in entry time accounts for most of the second angular derivative of the logarithmic redshift in this flat FL example. Right, horizontal marks give the curvature prediction for eight rays in a rotating geodesic frame. The circles in both panels come from independent ray intersections.

Let $`a,b`$ label commuting variations, $`T_a,T_b`$ their displacements at entry and $`A=\ln(E_i/E_o)`$. The measured direction $`e_i`$ belongs to the local rest space. Its projected derivatives obey

```math
\mathcal D_a\mathcal D_b e_i-\mathcal D_b\mathcal D_a e_i
=\mathcal R^\perp(T_a,T_b)e_i,\qquad
\partial_a\partial_b A-\partial_b\partial_a A=0 .
```

The rest spaces vary between events. Their connection can have curvature even in flat spacetime, as in the right panel. The difference between derivative orders measures this geometric effect. It supplies no growth rate for vorticity.

[D12 derivation](supplementary-materials/STAGE-D12-SECOND.md) · [Checks](diagnostics/D12-checks.txt) · [FL table](outputs/D12-entry.csv) · [Ray comparisons](outputs/D12-rays.csv) · [Figure PDF](figures/Second-panel.pdf)

## F15 — What must remain small?

![Third angular derivative of log redshift and a spatial derivative of the normalised dipole](figures/Third-panel.png)

**Fig. 15.** Left, the third derivative of the entry time accounts for most of the angular response in the flat FL control. Right, a prescribed log brightness residual of amplitude $`k^{-p}`$ varies along a spatial direction with wavenumber $`k`$. For $`\epsilon=1/k`$, only the $`p=4`$ example keeps the third dipole derivative of order $`\epsilon`$ among the three cases shown. The right panel tests a regularity assumption.

A common brightness factor cancels on normalising the received sky. The directional part needs separate control. In the geodesic dust frame the local integrand $`P`$ of the log brightness residual has an exact quadrupole,

```math
P=-4(H+\sigma_{ab}e^ae^b)-(u+e)^a\nabla_a\ln J,\qquad
\langle e_{\langle a}e_{b\rangle}P\rangle=-\frac{8}{15}\sigma_{ab}.
```

Here $`J`$ is a positive, direction-independent reference brightness. A uniform smallness assumption on $`P`$ already bounds the shear. This matters when deciding which hypotheses can support a nonlinear almost-EGS argument.

[D13 derivation and audit](supplementary-materials/STAGE-D13-THIRD.md) · [Checks](diagnostics/D13-checks.txt) · [Six orders](outputs/D13-rays.csv) · [Sky integral](outputs/D13-sky.csv) · [Figure PDF](figures/Third-panel.pdf)

## F16 — When does rotation affect the shear estimate?

![Shear errors when angular transport is omitted and the response of two quadrupoles to rotation](figures/Residual-panel.png)

**Fig. 16.** Left, the full angular transport recovers the known shear in a rotating geodesic frame for two different tilts of the entry plane. One tilt is shown. Right, in a separate algebraic test, rotation about a symmetry axis leaves the quadrupole unchanged. For the other quadrupole a rotation rate growing as $`1/\epsilon`$ offsets its decreasing amplitude.

Let $`\rho=r-\langle r\rangle`$ be the integrated log brightness residual with its sky mean removed. Write $`R_2`$ for its quadrupole, $`T`$ for the quadrupole of its horizontal derivative along the photon and $`K_{ab}=\varepsilon_{abc}\omega^c`$. If the shear operator has lower eigenvalue bound $`m>0`$, then

```math
\|\sigma\|\le\frac{\|T\|+\|K R_2-R_2 K\|}{m}.
```

With bounded rotation, regional smallness of the residual and its first horizontal derivatives already implies small shear. A single sky lacks this derivative information. The rotation term measures how the quadrupole changes with orientation. The calculation gives no dynamical instability rate.

[D14 derivation](supplementary-materials/STAGE-D14-RESIDUAL.md) · [Checks](diagnostics/D14-checks.txt) · [Rotating frame](outputs/D14-rays.csv) · [Bianchi I](outputs/D14-bianchi.csv) · [Figure PDF](figures/Residual-panel.pdf)

## F17 — What can the logarithmic quadrupole miss?

![Eigenvalues of the two shear operators and angular mixing from a fourth harmonic](figures/Log-brightness-panel.png)

**Fig. 17.** Left, the shear operators for a positive cubic-symmetric sky. Right, a fourth harmonic in normalised brightness generates a quadrupole in its logarithm. Starting with a fourth harmonic in log brightness also generates a quadrupole on exponentiation. The dashed curves show the quadratic terms.

In a local orthonormal dust frame let $`C_4=e_1^4+e_2^4+e_3^4-3/5`$. For the normalised brightness $`F_a`$ below, the first three angular moments of both the brightness and its centred logarithm vanish. The log shear operator on the two trace-free diagonal modes has eigenvalue

```math
F_a=\frac{\exp(aC_4)}{\langle\exp(aC_4)\rangle},\qquad
\lambda_{\rm diag}=\frac8{15}\left(1-\frac a7\right).
```

At $`a=7`$ both modes disappear from the logarithmic quadrupole equation. The normalised shear operator of Paper 5 retains a lower bound of $`1/3`$ on this family. The sky is compatible with exact flat FL evolution. The zero eigenvalue indicates a loss of information in one projection and carries no implication of dynamical instability.

[D15 derivation](supplementary-materials/STAGE-D15-LOG-BRIGHTNESS.md) · [Checks](diagnostics/D15-checks.txt) · [Cubic sky](outputs/D15-cubic.csv) · [Brightness floor](outputs/D15-floor.csv) · [Figure PDF](figures/Log-brightness-panel.pdf)

## F18 — Where do the missing shear components go?

![RMS response by rank and smallest singular values across five shear components](figures/Log-ranks-panel.png)

**Fig. 18.** Left, the two diagonal modes missed at $`a=7`$ each produce a rank-four signal and a larger rank-six signal. Right, the quadrupole also loses three off-diagonal modes at $`a=-21/2`$. The dotted lines give the sharp lower bounds for the combined projections.

Let $`A_J`$ project the local log shear response onto the angular ranks in $`J`$. Measure the shear in the spatial Frobenius norm and each angular signal by its RMS over the sphere. For every real amplitude of the cubic family in Fig. 17,

```math
\|A_{\{2,4\}}\sigma\|\ge\sqrt{\frac{288}{2555}}\,|\sigma|,\qquad
\|A_{\{2,4,6\}}\sigma\|\ge\sqrt{\frac{3712}{3885}}\,|\sigma| .
```

Cubic symmetry makes the rotation signal orthogonal to the shear response. It remains visible in the rank-four residual. The estimate requires horizontal derivatives of the log brightness. Small low moments alone do not provide these data.

[D16 derivation](supplementary-materials/STAGE-D16-LOG-RANKS.md) · [Checks](diagnostics/D16-checks.txt) · [Rank scan](outputs/D16-ranks.csv) · [Rotated trials](outputs/D16-local.csv) · [Figure PDF](figures/Log-ranks-panel.pdf)

## D17 — Which local states evolve differently?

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
| D4 at $`x=\pi/8`$ | 0 | +0.010667 | +0.000211 |
| D4 at $`x=3\pi/8`$ | 0 | −0.010667 | −0.000211 |

The signs use one oriented spatial frame. Even the magnitude of the rate distinguishes the plane solution from FL. The local variables displayed here fail to determine a unique dipole rate. The two sites belong to a spatially varying solution. D17 has applied no spatial filter.

**Closure may change the phase space.** At physical resolution $`L`$, the effective state may include correlations, additional fields or information carried by past evolution. D17 gives a test for any proposed closure that aims to predict the dipole. It leaves the covariant RG programme and the stability question open. See [effective phase space and reconstruction](PROJECT-PLAN.md#effective-phase-space-and-reconstruction).

[Derivation](supplementary-materials/STAGE-D17-STATE-COMPARISON.md) · [Matched histories](outputs/D17-comparison.csv) · [Four sites](outputs/D17-sites.csv) · [D3 control](outputs/D17-streaming.csv) · [Audit](AUDIT.md#d17-review)

## D18 — Which bounds persist?

The almost-EGS inequalities define a region of sufficient control. To decide whether a solution stays there, we need both the evolving fields and the margins in those inequalities. The [inventory](diagnostics/D18-inventory.csv) counts 45 small radiation norms, seven bounded ones and ten further diagnostics including the rotating comparison. Even a complete list of their values would lose signs, directions and spatial information. The exact state is a constrained set of fields. A finite dimension for a closed effective description remains to be determined.

For smooth, constrained, irrotational plane solutions near the expanding flat FL reference, let $`E`$ measure departures of the frame variables, dust and full brightness through three derivatives in the fixed D4 labels and photon direction. On a common regular interval the [estimate](supplementary-materials/STAGE-D18-BOUNDS.md) is

```math
E(\tau)\le E(0)\exp(C_T\tau),\qquad 0\le\tau\le T .
```

Sufficiently small initial data in this stronger norm preserve the regional bounds over that interval. The constant is uniform in the family. No decay or numerical threshold follows. [D3](supplementary-materials/STAGE-D3-REGIONAL.md) shows why a test using only the initial low moments can fail even with exact FL geometry. Rotation remains open.

[Constraint identities](tests/check_window.py) · [Two numerical formulations](outputs/D18-replay.csv) · [Audit](AUDIT.md#d18-review)

## F19 — From the FL orbit to local departures

![The FL reference and two views of the same plane solution. Positive initial quadrupole gives positive shear and a negative radiation fraction offset. The negative extremum gives the reverse signs.](figures/AlmostFLRW-Linked-Views.png)

**Fig. 19. Projected nonlinear dynamics in the neighbourhood of the FL invariant subset.** The principal representation uses the normalised expansion, radiation quadrupole and longitudinal shear in the geodesic dust frame. The blue trajectory denotes the Planck-normalised FL reference with Robertson–Walker geometry. The coloured surfaces join neighbouring dust worldlines in one plane-symmetric solution of the coupled nonlinear Einstein–Liouville equations. **A** marks the interval compared in **B** and **C**. Arrows follow the dust flow. Dashed coloured curves project the same worldlines onto the common $`(h,P)`$ plane.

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

**What does the figure establish about almost-EGS stability?** The two extrema contribute equally to the initial quadrupole norm. At the [nodes](#d17--which-local-states-evolve-differently), $`P=0`$ but $`|D_1P|`$ is greatest. The [regional bounds](#d18--which-bounds-persist) test both kinds of information. The amplitude $`\eta=0.02`$ specifies this initial sky. The smallness parameter $`\epsilon`$ controls a family of norms. Membership of the almost-FLRW class requires independent control of the regional almost-EGS conditions. The surface gives no threshold for $`\epsilon`$. [D3](supplementary-materials/STAGE-D3-REGIONAL.md) can follow the blue curve even when a uniform radiation derivative bound fails. Vorticity vanishes throughout D4 by symmetry.

[Derivation and limits](supplementary-materials/STAGE-D19-LINKED-VIEWS.md) · [One period](outputs/D19-views.csv) · [Checks](diagnostics/D19-checks.txt) · [F19 PDF](figures/AlmostFLRW-Linked-Views.pdf) · [Audit](AUDIT.md#d19-review)

## F20 — One radiation field at two proper lengths

![Signed quadrupole, difference of stress divergences, photon flux rate error and the remaining error after the width correction. The same dust labels span one initial period in all four panels.](figures/Proper-window-panel.png)

**Fig. 20.** The solid and dashed curves compare the same dust worldlines as Fig. 19, now over a full period at $`\tau=0.20`$. The windows span one quarter and one half of the initial proper wavelength. Their proper lengths stay fixed as the dust expands. Each field is compared in the longitudinal dust triad and weighted by proper volume. Blue marks the FL value. The orange and teal lines mark the original quadrupole crest and trough.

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

At the larger width, the largest absolute error across all sampled times and centres falls from $`6.23\times10^{-8}`$ to $`3.12\times10^{-15}`$ after this correction. The derivative uses the fields at the window ends. The two mean values alone cannot determine it.

For the smooth near-FL families of [D18](#d18--which-bounds-persist), the width term can be $`O(\epsilon)`$ while the remaining correlations are $`O(\epsilon^2)`$ at fixed lengths. The [derivation](supplementary-materials/STAGE-E1-PROPER-WINDOWS.md#4-constraints-and-the-almost-egs-test) identifies corrections to the constraints below the numerical resolution of this run. Whether a resolved state can predict the missing information and propagate the regional bounds remains open.

[Proper windows and balances](supplementary-materials/STAGE-E1-PROPER-WINDOWS.md) · [Quarter wavelength](outputs/E1-quarter.csv) · [Half wavelength](outputs/E1-half.csv) · [Checks](diagnostics/E1-checks.txt) · [F20 PDF](figures/Proper-window-panel.pdf) · [Audit](AUDIT.md#e1-review)

## F21 — What information survives averaging?

![Two opposite dipoles have equal resolved flux and opposite initial rates. Predictions on two independent profiles improve with nearby widths. The largest measured radiation norm changes on profile B.](figures/Window-prediction-panel.png)

**Fig. 21.** Can the same resolved state evolve in two different ways? **A** shows two signs of a photon dipole at a marked dust worldline. The orange and teal curves are the initial local fluxes across one period. A window of width $`L_1=\pi/8`$ covers a complete period and $`L_2=\pi/4`$ covers two. Both means lie on the blue line for every centre. The expansion and dust data satisfy both constraints. Their resolved profiles also agree.

**B** shows why the sign matters. For the longitudinal flux $`j`$ at the initial event,

```math
j_{\pm,L}=0,\qquad
\partial_\tau j_{\pm,L}=\mp j_0\cos(kx)\cos(kL/2),
\qquad k=16,\quad L\in\{L_1,L_2\}.
```

Here $`j_0>0`$ is the local amplitude. At the wider length the rates have opposite signs to the local fluxes. Expansion moves dust through the ends of the fixed proper window. The two profiles alone do not determine the rate. Open circles use means at four nearby lengths to estimate the signed width derivative in Fig. 20.

**C** compares the peak absolute flux rate error on two independent quadrupole profiles over the same proper-time interval. The predictions with neighbouring widths use additional observations at each instant. Predicting those observations at later times remains open.

**D** gives the sampled maxima for the dipole, quadrupole and octopole and their first spatial and time derivatives in units of the same $`H_*`$. On profile B the largest entry changes from the spatial derivative of the quadrupole to the time derivative of the dipole. The maximum falls from 0.03085 to 0.01315. Only nine of the 45 smallness entries are sampled. These values give no upper bound on the full regional diagnostic and assign no value to the family parameter $`\epsilon`$.

[Derivation](supplementary-materials/STAGE-E2-WINDOW-PREDICTION.md) · [Paired data](outputs/E2-pair.csv) · [Time histories](outputs/E2-time.csv) · [Inventory](diagnostics/E2-inventory.csv) · [Precision](diagnostics/E2-resolution.csv) · [F21 PDF](figures/Window-prediction-panel.pdf) · [Audit](AUDIT.md#e2-review)

## F22 — The pressure gradient hidden by a window

![Opposite quadrupole phases at the same centre give opposite flux responses and dipole derivatives](figures/Width-evolution-panel.png)

**Fig. 22.** Both windows cover whole periods of the initial anisotropic stress. The blue line in A is the common mean. At the marked dust worldline the two local stresses also vanish, but their gradients have opposite signs. B shows the consequence for the rate of change of the flux response $`G_L=\partial_{\ln L}j_L`$. For either width at the initial event,

```math
G_L=0,\qquad \partial_\tau j_L=0,\qquad
\partial_\tau G_L=-D\left(\partial_{\ln L}\Pi_L\right).
```

C and D follow the same worldline at $`L=\pi/8`$. The blue forecast uses the initial means and flux response. The circles include the initial stress response and track the two signed histories. Both forecasts reconstruct initial fields and evolve the full plane system without later measurements. This identifies missing information in the reduced state. The opposite signs alone imply no growth of an almost-EGS norm.

[Derivation](supplementary-materials/STAGE-E3-WIDTH-EVOLUTION.md) · [Histories](outputs/E3-histories.csv) · [Scores](diagnostics/E3-scores.csv) · [Refinement](diagnostics/E3-refinement.csv) · [F22 PDF](figures/Width-evolution-panel.pdf) · [Audit](AUDIT.md#e3-review)

## F23 — How a hidden octopole reaches the dipole

![Opposite octopoles drive the stress response at a node and the third dipole derivative at a crest](figures/Stress-response-panel.png)

**Fig. 23.** Both phases have the same initial mean radiation moments and the same flux and stress responses as the FL control at the two chosen widths. A shows the underlying normalised octopole component $`R_{111}`$. At its node the gradient distinguishes the phases. B and C show how this drives the stress response $`K_L=\partial_{\ln L}\Pi_L`$. D follows a different worldline at the crest of the positive phase. There the first two time derivatives of the resolved dipole vanish initially. The third is sensitive to the curvature of the octopole profile.

For these periodic initial data, let $`\nu=H_*/H_{\rm ref}`$ and use the fixed expansion scale for both derivative operators. At the anchor,

```math
\mathcal T^3 v_L(0,x)=-\frac{3}{\nu}\,
\mathcal D_1^2 R_{111}(0,x+L/2).
```

The endpoints of each window sample the same phase. The open circles halve the initial amplitude. The two signs reverse the derivative while halving the amplitude halves its initial magnitude. This connects a missing signed prediction to a spatial bound already required by almost-EGS. Persistence of the bound needs a separate argument.

[Derivation](supplementary-materials/STAGE-E4-STRESS-RESPONSE.md) · [Histories](outputs/E4-histories.csv) · [Balance](diagnostics/E4-balance.csv) · [Initial derivatives](diagnostics/E4-onset.csv) · [F23 PDF](figures/Stress-response-panel.pdf) · [Audit](AUDIT.md#e4-review)

## Future situation

**Priority** Regional propagation of the almost-EGS bounds in the exact 1+3 system.

**Milestone** A single phase-space representation of the stability argument.

**Review** E4 under review. E3 is accepted. The octopole gradient determines the initial rate of the stress response in the paired test.

The [current review](PROJECT-PLAN.md#next-gate) asks which almost-EGS information controls the third dipole derivative at the initial event. The next proposed test extends the estimate over a common time interval in the D18 plane class. General rotating stability remains open.

The [version roadmap](PROJECT-PLAN.md#version-roadmap) allows additional patches and compatible studies. The numbers are provisional. No candidate or release is scheduled.

### Physical time and scale

At fixed resolution we follow the exact 1+3 flow along matter worldlines. The [covariant RG question](PROJECT-PLAN.md#connection-to-the-covariant-rg-project) compares the same physical solution at different resolutions. An almost-FLRW effective description may retain unresolved stress even when the resolved shear is small. Test for RW geometry first, then ask whether the specified FL source dynamics follow. The existence of the exact FL subset alone establishes neither infrared limit.

[Proper length, angular rank, redshift and conformal time](PROJECT-PLAN.md#time-scale-and-observation) · [Comparison with Buchert averaging](PROJECT-PLAN.md#buchert-comparison)

### Late-time acceleration and trace-free gravity

The constant-$`\Lambda`$ FLRW history in Fig. 2 is the null benchmark. The preferred future investigation of late-time reacceleration is through the trace-free gravitational formulation of Paper 5, Sec. V. With conserved physical sources it is dynamically equivalent to GR with constant $`\Lambda`$; a distinct effective acceleration mechanism requires independent physics, e.g. an additional stress or a justified integrable effective exchange current $`J_b=\nabla^a T_{ab}`$ with $`\nabla_b\Lambda_{\mathrm{eff}}=\kappa J_b`$. A time-dependent trace reassignment alone changes neither geometry nor observables. The linked Stage E–F programme will examine whether covariant coarse-graining supplies such a physical closure, holding fixed the null benchmark and the geometric controls. It will compare $`H(z)`$, $`q(z)`$, transition epochs and geometric/radiation diagnostics; a successful closure must also propagate constraints. No varying-$`\Lambda`$ model, new acceleration prediction or observational discrimination is claimed yet. See [project plan](PROJECT-PLAN.md#future-situation) and [supplement](supplementary-materials/README.md#44-trace-free-gravity-and-late-time-acceleration).

[Local expansion and observational selection](supplementary-materials/LOCAL-REDSHIFT.md) gives the comparison proposed for Stages E and F. A sky window can change the measured directional rate at fixed geometry. The proper length in Figs. 20–22 and the depth of a distance survey are independent choices.

## Related projects

- [1+3 covariant CMBR / nonlinear shear research](https://github.com/timgebbie/NonlinearShear): the manuscript programme studies exact radiation transport and the nonlinear kinematic couplings, including the almost-EGS geometric control problem. This project develops the dynamical-systems counterpart, using the exact covariant equations as the starting point; it does not duplicate the anisotropy calculations.
- [Frame-covariant CMB reproducibility](https://github.com/timgebbie/frame-covariant-cmb-reproducibility): computational evidence for the radiation hierarchy and observable CMB effects. The present project examines geometry, invariant sets and the evolution of departures rather than reproducing the angular spectrum.
- [CMBR Lean certification](https://github.com/timgebbie/frame-covariant-cmb-lean): formal certification of specified mathematical statements for the CMBR manuscript under explicit hypotheses. The present Python baseline is computationally checked, not Lean-certified; potential shared conventions or later proofs are complementary.

## Key references

- J. Ehlers and W. Rindler (1989), [MNRAS 238, 503–521](https://adsabs.harvard.edu/pdf/1989MNRAS.238..503E), Fig. 2 and invariant-plane classification.

- Maartens, Gebbie and Ellis (1999), [Phys. Rev. D 59, 083506](https://doi.org/10.1103/PhysRevD.59.083506): exact nonlinear radiation and geometric equations.
- Goliath and Ellis (1999), [Phys. Rev. D 60, 023502](https://doi.org/10.1103/PhysRevD.60.023502): FLRW and homogeneous dynamical-systems reference.
- Gebbie (2026), *Nonlinear almost-Ehlers–Geren–Sachs limits*, Paper 5, [10.5281/zenodo.24919391](https://doi.org/10.5281/zenodo.24919391). Conditional regional bounds on the geometry.
- Gebbie (2026), *Frame covariance and angular selection of the local Hubble rate*, Paper 6, [10.5281/zenodo.25784272](https://doi.org/10.5281/zenodo.25784272). Local redshift and angular selection.

See [source provenance](source/README.md) for the frozen inputs and distribution boundary.

## Scientific boundary

The FL equilibrium spectra describe the invariant subset. The rotating calculations establish a conditional dilution bound and a restricted response. General nonlinear almost-EGS stability remains open. The Planck trajectory is a dust–photon projection. No new parameters have been fitted to observations.

## Repository structure

| Path | Contents |
|---|---|
| [config](config/CONFIGURATION-POLICY.md) | Physical inputs, solver settings and verification criteria |
| [functions](functions/) · [tests](tests/) | Covariant reductions, analytic checks and numerical comparisons |
| [scripts](scripts/) | Reproduction commands and figure generation |
| [diagnostics](diagnostics/) · [outputs](outputs/) · [figures](figures/) | Test records, numerical histories and figures |
| [supplementary-materials](supplementary-materials/README.md) | Derivations, conventions and limits of the models |
| [source](source/README.md) · [preprint](preprint/README.md) | Source fingerprints and historical APS template |

## Reproduce

From the repository root, use Python 3.12.16 in a fresh virtual environment. The complete run checks the snapshot and compares 148 regenerated files byte for byte. See [BUILD](BUILD.md) for the reference environment and the separate manuscript build.

```sh
python -m pip install -r requirements-lock.txt
python scripts/reproduce.py
```

<details>
<summary>Individual checks and figure commands</summary>

Set `OPENBLAS_NUM_THREADS=1` for the reference runs.

    python tests/check_flrw.py
    python tests/check_p2.py
    python tests/check_near_flat.py
    python tests/check_transverse.py
    python tests/check_bianchi.py
    python tests/check_regional.py
    python tests/check_plane.py
    python tests/check_regular.py
    python tests/check_vector.py
    python tests/check_stretch.py
    python tests/check_absorption.py
    python tests/check_octopole.py
    python tests/check_characteristics.py
    python tests/check_variation.py
    python tests/check_second.py
    python tests/check_third.py
    python tests/check_residual.py
    python tests/check_log_brightness.py
    python tests/check_log_ranks.py
    python tests/check_state_comparison.py
    python tests/check_window.py
    python tests/check_views.py
    python tests/check_windows.py
    python tests/check_windows_prediction.py
    python tests/check_width_evolution.py
    python tests/check_stress_response.py
    python scripts/explore_flrw.py
    python scripts/make_panel.py
    python scripts/make_histories.py
    python scripts/make_near_flat.py
    python scripts/make_bianchi.py
    python scripts/make_regional.py
    python scripts/make_plane.py
    python scripts/make_faces.py
    python scripts/make_regular.py
    python scripts/make_vector.py
    python scripts/make_stretch.py
    python scripts/make_margin.py
    python scripts/make_octopole.py
    python scripts/make_characteristics.py
    python scripts/make_variation.py
    python scripts/make_second.py
    python scripts/make_third.py
    python scripts/make_residual.py
    python scripts/make_log_brightness.py
    python scripts/make_log_ranks.py
    python scripts/make_linked_views.py
    python scripts/make_proper_window.py
    python scripts/make_window_prediction.py
    python scripts/make_width_evolution.py
    python scripts/make_stress_response.py

</details>

## Verification status

The [E4 review](AUDIT.md#e4-review) records the octopole test and initial bound. The [E3 review](AUDIT.md#e3-review) records the stress pair and initial forecasts. The [E2 review](AUDIT.md#e2-review) records the paired phases, numerical checks and incomplete radiation inventory. The [E1 review](AUDIT.md#e1-review) records the physical window tests and numerical limits. The [D19 review](AUDIT.md#d19-review) records the linked projections and signed checks. The [D18 review](AUDIT.md#d18-review) records the conditional estimate and replay. The [D17 review](AUDIT.md#d17-review) records the clock, constraints and projection tests. The [D16 review](AUDIT.md#d16-review) records the joint estimates, rotation test and limits of the cubic example. The [v1.0.0 audit](AUDIT.md#release-review) records the reference environment, the prior accuracy failure and the scope of the checks. The [current and future work](VERSION_POLICY.md#13-current-and-future-situation) follows the same scientific boundary as the [handoff](NEXT.md).

## Version-control policy

[VERSION](VERSION) identifies the software tree. Ordinary checkpoints use `vX.Y.Z`. A release candidate is reserved for the final evaluation before an intended tag and release. D9–D16 use the [version reconciliation](AUDIT.md#version-reconciliation). The original commits retain their original identifiers. [CITATION.cff](CITATION.cff) records the version for citation. Release tags are immutable. See the [version policy](VERSION_POLICY.md), [release record](RELEASE-READINESS.md) and [change log](CHANGELOG.md).

| Version | Scope | Status |
|---|---|---|
| v0.3.0 | Python-first scientific and prototype plan | Accepted planning baseline |
| v0.3.1 | Record covariant coarse-graining as future Stage E | Documentation patch |
| v0.3.2 | First working P1 prototype | Delivered; positively reviewed |
| v0.3.3 | Combined F1, consolidated supplement and repository structure | Accepted development baseline; no Git tag or release |
| v0.4.0 | P2 long-interval validation, scale-aware reconstruction and F2 | Accepted development checkpoint on main |
| v0.5.0 | Signed near-flatness, certified domain, sensitivity and F3 | Accepted development checkpoint on main |
| v0.5.1 | Clarify q and plan late-time trace-free-gravity investigation | Accepted documentation patch on main |
| v0.6.0 | D1 exact transverse contract, sourced curvature law, initial checks | Accepted development checkpoint on main |
| v0.7.0 | D2 exact Bianchi I trajectories, independent kinetic and Weyl checks, F4 | Accepted on main |
| v0.8.0 | D3 regional estimates and exact free-streaming obstruction, F5 | Accepted on main |
| v0.9.0 | D4 spatial photon stress, curvature and F6 | Accepted on main |
| v0.10.0 | D5 regularity, passive vorticity, F1b and F7 | Accepted on main |
| v0.11.0 | D6 tilted initial data, linear vector dynamics and F8 | Accepted on main |
| v0.12.0 | D7 dust-frame stretching and F9 | Accepted on main |
| v0.13.0 | D8 constraint propagation, regional comparison and F10 | Accepted on main |
| v1.0.0-rc.1 | Reproducible study through D8 | [Accepted candidate](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/64fbc0771ec70ffb99814097df9852fe260b6c66) |
| v1.0.0 | First software baseline through D8 | Published as [v1.0.0](https://github.com/timgebbie/almost-FLRW-dynamical-system/releases/tag/v1.0.0) |
| v1.1.0 | D9 octopole transport and F11 | Accepted on main |
| v1.1.1 | D10 photon characteristics and F12 | Accepted on main |
| v1.1.2 | D11 projected ray variations and F13 | Accepted on main |
| v1.1.3 | D12 ordered second variations and F14 | Accepted on main |
| v1.1.4 | D13 ordered third variations and F15 | Accepted on main |
| v1.1.5 | D14 integrated residual and F16 | Accepted on main |
| v1.1.6 | D15 received brightness and F17 | Accepted on main |
| v1.1.7 | D16 higher angular ranks and F18 | Accepted on main, untagged |
| v1.2.0 | D17 matched states and projection limits | Accepted on main, untagged |
| v1.3.0 | D18 conditional regional bounds in plane symmetry | Accepted on main, untagged |
| v1.4.0 | D19 linked phase portrait and F19 | Accepted on main, untagged |
| v1.5.0 | E1 photon momentum at two proper lengths and F20 | Accepted on main, untagged |
| v1.6.0 | E2 prediction and partial radiation inventory with F21 | Accepted on main, untagged |
| v1.7.0 | E3 width evolution and F22 | Accepted on main, untagged |
| v1.8.0 | E4 stress response and F23 | Under review on main, untagged |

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
