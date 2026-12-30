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

The arrows ask whether coarse-grained evolution retains the radiation bounds needed for almost-RW geometry and recovers the FL equations at large length. The two windows used here act directly on the same underlying solution. Their composition has yet to be justified. We study [proposed coarse-graining](PROJECT-PLAN.md#connection-to-the-covariant-rg-project) at increasing physical lengths $`L<L'`$. At each fixed resolution we ask whether evolution along the matter worldlines preserves the almost-EGS bounds. [Fig. 19](#f19--from-the-fl-orbit-to-local-departures) follows the dust flow. [Fig. 20](#f20--one-radiation-field-at-two-proper-lengths) compares the same events at two proper lengths. [Fig. 21](#f21--what-information-survives-averaging) tests whether those profiles predict the next flux rate. The infrared test asks separately whether RW symmetry emerges and whether the effective sources give the specified FL dynamics.

[Current situation](#current-situation) · [Physical frame and smallness](#physical-frame-and-almost-egs-smallness) · [Linked phase space](#f19--from-the-fl-orbit-to-local-departures) · [Future situation](#future-situation) · [Version policy](#version-control-policy)

## Robertson–Walker geometry and Friedmann–Lemaître dynamics

We follow the [covariant CMBR conventions](https://github.com/timgebbie/frame-covariant-cmb-reproducibility/blob/main/supplementary-materials/part-II-physics/scope/conventions.tex).

- **Robertson–Walker (RW)** specifies spatially homogeneous and isotropic geometry. Spatial curvature can have either sign or vanish.
- **Friedmann–Lemaître (FL)** adds the Friedmann constraint and Raychaudhuri evolution for specified sources.
- **FLRW** denotes the combined model. The phase flow here follows from the exact covariant equations.

Almost-RW is a question of controlled departures in geometry; almost-FL concerns the additional dynamical and constraint conditions governing their evolution. The almost-EGS argument establishes conditional geometric bounds, not a dynamical stability theorem, and does not imply spatial flatness. The present project uses the exact FL sector as the tangential benchmark and asks whether almost-RW bounds are propagated by the exact dynamics. Near-flatness is a separate smallness requirement.

## Current situation

**Central question.** For which constraint-compatible data does an almost-FLRW universe remain close to the geometric FL subset as it expands? The [Planck-normalised orbit](#f1--flrw-from-first-principles) is a reference within that subset. The transverse problem concerns shear, rotation, both Weyl tensors, matter gradients and radiation. A trajectory may move away from the reference orbit while remaining exactly FL.

| Physical question | Result | Where to start |
|---|---|---|
| What evolves within FL? | Density conservation fixes the invariant faces. Raychaudhuri’s equation fixes the acceleration transition. | [Figs. 1–3](#f1--flrw-from-first-principles) |
| What can drive a departure? | Photon stress sources shear. Spatial gradients source flux and intrinsic curvature. Shear can stretch vorticity. | [Figs. 4–9](#f4--exact-axisymmetric-bianchi-i-trajectories) |
| Which observations constrain geometry? | Regional radiation bounds and invertibility matter. A single sky can hide essential derivatives or shear components. | [Figs. 10–18](#f10--what-does-the-rotation-bound-control) |
| When do the bounds persist? | Smooth, constraint-compatible plane solutions admit a conditional finite-time estimate. General rotating stability remains open. | [Estimate](#d18--which-bounds-persist) and [Fig. 19](#f19--from-the-fl-orbit-to-local-departures) |
| What survives a change of length? | Means and their width responses can hide the next radiation source. Independent spatial information still bounds an initial time derivative. | [Figs. 20–23](#f20--one-radiation-field-at-two-proper-lengths) |

## Physical frame and almost-EGS smallness

The physical dust four-velocity $`u^a`$ defines the local rest space, its spatial derivative $`D_a`$ and the projected time derivative along each worldline. Expansion $`H=\Theta/3`$, shear $`\sigma_{ab}`$ and vorticity $`\omega_a`$ describe the congruence. The electric and magnetic Weyl tensors carry tidal and gravitomagnetic information. Initial frame data must satisfy the spatial constraints. Vorticity obstructs a foliation orthogonal to the dust. No global simultaneity surface is assumed.

The [nonlinear almost-EGS theorem](https://doi.org/10.5281/zenodo.24919391) relates regional radiation bounds to geometry in the expanding geodesic dust frame. Denote the normalised dipole, quadrupole and octopole by $`v_a,P_{ab},R_{abc}`$. With $`\mathcal D=D/H_*`$ and $`\mathcal T`$ the projected time derivative divided by the same constant $`H_*>0`$, the smallness condition is

```math
\sup_{\mathcal U}\|W X\|\le C_{W,X}\epsilon,\quad
X\in\{v,P,R\},\qquad W\in\{\mathcal D,\mathcal T\}^n,\quad 0\le n\le3.
```

The fourth moment and its derivatives through degree two need separate uniform bounds. Redshift, rotation regularity and the inverse and absorption margins also enter the [geometric estimate](supplementary-materials/STAGE-D-CONTRACT.md).

**What does $`\epsilon`$ control?** For a family of solutions on a common region, each of the [45 radiation norms](supplementary-materials/STAGE-D18-BOUNDS.md#1-what-is-being-counted) is required to obey a bound $`C_i\epsilon`$, with $`C_i`$ independent of the family member. This includes the values and every ordered spatial and projected time derivative through order three in units of a fixed expansion scale $`H_*`$. The initial brightness amplitude $`\eta`$ fixes one profile. It gives no numerical value for $`\epsilon`$.

The [proposed regional diagnostic](PROJECT-PLAN.md#radiation-smallness-at-each-length) takes the maximum of those norms after resolving the fields at proper length $`L`$. A sampled subset has to identify its missing entries. Its largest value alone cannot certify the almost-EGS hypotheses.

The equations below start with the 1+3 split of Einstein’s equations and photon transport. A metric can represent a solution or provide a separate check of its embedding.

## F1 — FLRW from first principles

![F1 — invariant FLRW geometry and selected exact trajectories](figures/FLRW-baseline-panel.png)

**Fig. 1.** Separate conservation keeps an absent component absent. In the expanding FL sector $`x_i'=({\bar n}-n_i)x_i`$ directs orbits with positive vacuum density towards de Sitter. This describes evolution within the FL subset.

The shaded face is flat. The six edges follow increasing expansion time in the expanding flat and open sector. Radiation is a source, dust and Milne are saddles and de Sitter is a sink within this sector. Squares mark reference events. The dashed blue orbit uses the Planck projection below.

The exact flow follows from the separately conserved density laws and the Friedmann constraint. With $`N=\ln(a/a_0)`$, $`x=(\Omega_m,\Omega_r,\Omega_k,\Omega_\Lambda)`$ and $`n=(3,4,2,0)`$,

```math
x'_i=(\bar n-n_i)x_i,\qquad \bar n=n\cdot x,\qquad \sum_i x_i=1.
```

```math
x_i(N)=\frac{x_{i0}e^{-n_i(N-N_0)}}{\sum_j x_{j0}e^{-n_j(N-N_0)}}.
```

**Planck reference.** The dashed trajectory uses the identical neutrino-free CMBR comparison model: $`h=0.6736`$, $`\Omega_b h^2=0.02237`$, $`\Omega_c h^2=0.1200`$, $`T_0=2.7255`$ K; $`(\Omega_m,\Omega_r,\Omega_k,\Omega_\Lambda)=(0.31377210,0.00005450,0,0.68617339)`$. This is the dust–photon projection of Planck 2018, not the full neutrino-inclusive Planck fit. $`N=0`$ is today for this curve. [Reference stamp](https://github.com/timgebbie/frame-covariant-cmb-reproducibility/blob/main/reference/REFERENCE-STAMP-v1.2.0.md).

[Fig. 1 · derivation and evidence](supplementary-materials/FIGURE-EVIDENCE.md#fig-1)

### F1b — Invariant faces

![FL orbits and invariant faces](figures/FL-invariant-faces.png)

**Fig. 1b.** Each face $`x_i=0`$ is invariant under the density equation in Fig. 1. During the matter era, the orbit passes near the dust saddle.

Following the arrangement of [Ehlers & Rindler (1989), Fig. 2](https://academic.oup.com/mnras/article/238/2/503/1113997), panel (i) projects the expanding density tetrahedron. Dashed edges meet the projected Milne vertex K. R is radiation, M dust and D de Sitter. Arrows point towards increasing scale factor. Blue marks the flat Planck projection and its present point. Apparent crossings in projection do not imply intersecting orbits.

Panels (ii)–(v) show the exact radiation-free, dust-free, zero-vacuum and flat faces. In Ehlers and Rindler (1989) $`(\Omega,\omega,\lambda,\kappa)`$ correspond to $`(\Omega_m,\Omega_r,\Omega_\Lambda,-\Omega_k)`$ here. Their $`\omega`$ denotes radiation density. Our $`\omega_a`$ is vorticity. Their wider phase space includes families outside this simplex. The closed, bouncing and recollapsing sectors and global dividing surfaces remain outside this figure.
[Fig. 1b · derivation and evidence](supplementary-materials/FIGURE-EVIDENCE.md#fig-1b)

## F2 — Density and acceleration histories

![F2 — FLRW exact density histories and raw numerical samples](figures/FLRW-history-panel.png)

**Fig. 2.** Raychaudhuri’s equation gives acceleration once $`\Omega_\Lambda>\Omega_m/2+\Omega_r`$. The constant-$`\Lambda`$ reference already makes this transition.

The three histories share the radiation and de Sitter limits, with different intermediate matter and curvature fractions. The diamond marks $`q=0`$. For the flat Planck projection the transition occurs at $`N_{\rm acc}=-0.49168`$, or $`z_{\rm acc}\simeq0.635`$. The other two histories illustrate alternative compositions.

For geodesic dust, photons and constant vacuum energy, the FL deceleration parameter is

```math
q=-\frac{a\ddot a}{\dot a^2}=-1-\frac{\dot H}{H^2}
=-1-\frac{H'}{H}
=\frac{1}{2}\Omega_m+\Omega_r-\Omega_\Lambda ,
```

where $`H=\dot a/a`$, prime denotes $`\mathrm{d}/\mathrm{d}N`$, and the final equality holds for the present dust–photon–constant-$`\Lambda`$ FLRW model. Positive $`q`$ denotes deceleration, negative $`q`$ acceleration, and $`q=-1`$ corresponds to $`\dot H=0`$ (the flat de Sitter limit has $`q=-1`$ identically). For the Planck-projected reference, $`q_0\simeq-0.5292`$ and $`q\to-1`$ in the future. The curves in Fig. 2 model the late-time return to accelerated expansion, not a primordial inflationary epoch, nor do they constitute evidence of an additional gravitational mechanism.

[Fig. 2 · derivation and evidence](supplementary-materials/FIGURE-EVIDENCE.md#fig-2)

## F3 — Signed near-flatness within FLRW

![F3 — signed curvature and sensitivity](figures/FLRW-near-flat-panel.png)

**Fig. 3.** Within FL, $`\Omega_k'=2q\Omega_k`$ places the maximum of $`|\Omega_k|`$ at the change from deceleration to acceleration. Small curvature constrains the FL orbit independently of the almost-EGS radiation bounds.

Fixed Planck-projected dust, photon and $`H_0`$ reference; vary $`\delta=\Omega_{k0}`$ and compensate with $`\Omega_{\Lambda0}=\Omega_{\Lambda0}^{\mathrm{flat}}-\delta`$. Negative $`\delta`$ means positive spatial curvature. The outer curves have $`|\delta|=0.002`$ and inner curves $`|\delta|=0.001`$; these are illustrative offsets, not posterior samples. (a) Signed curvature; diamonds mark its extremal magnitude at $`q=0`$. (b) Difference in deceleration from the flat solution. (c) Fractional squared expansion-rate difference. (d) Errors of centred difference estimates relative to exact first derivatives. Open circles on (a)–(c) show independent numerical samples.

For the illustrative shifts $`\delta=\pm0.002`$, $`|\Omega_k|`$ peaks near 0.0026. These histories remain exactly homogeneous and isotropic even as their expansion rates separate.

[Fig. 3 · derivation and evidence](supplementary-materials/FIGURE-EVIDENCE.md#fig-3)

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

## F4 — Exact axisymmetric Bianchi I trajectories

![F4 — signed transverse trajectories](figures/Bianchi-I-transverse-panel.png)

**Fig. 4.** An initially shear-free Bianchi I model develops shear when the photon quadrupole is nonzero, since $`S'|_{S=0}=3\Omega_r P`$. Conversely, shear creates a quadrupole from initially isotropic radiation.

Solid curves start with $`s_0/H_{\rm ref}=\pm0.01`$ and isotropic photons. Dashed curves start with zero shear and angular amplitude $`\eta=\pm0.02`$. Grey denotes flat FL. The two rows compare a present reference with an independently initialised radiation-rich collisionless model. The latter illustrates kinetic coupling before any interpretation in terms of recombination.

The exact reduction retains the full angular distribution via conserved Killing momenta. With $`S=s/H`$, $`P=P_{zz}`$, $`U=U_{zzzz}`$ and $`\Omega_r=\kappa\mu/(3H^2)`$,

```math
S'=(q-2)S+3\Omega_r P,\qquad
P'=-S\left(\frac{8}{15}+\frac{5}{7}P-\frac{3}{2} U-\frac{3}{2}P^2\right).
```

The present backward family reaches $`|S|\simeq0.352`$ despite small present values; the forward geometry approaches the flat null while photon anisotropy can persist. In the radiation-rich model, the photon stress can reverse the shear; at the formal radiation vertex the homogeneous transverse tangent eigenvalues are $`(-1\pm i\sqrt{27/5})/2`$. This is not a general inhomogeneous stability result.

[Fig. 4 · derivation and evidence](supplementary-materials/FIGURE-EVIDENCE.md#fig-4)

## F5 — Can initial almost-EGS bounds propagate?

![F5 — Free streaming and the octupole derivative](figures/FL-streaming-panel.png)

**Fig. 5.** Free streaming can make $`\|\mathcal D^3R\|`$ large even with an exactly FL stress tensor. Small initial low moments alone cannot guarantee the almost-EGS derivative bound throughout a region.

A degree-seven mode of azimuthal order three initially leaves the low moments and their required ordered derivatives at the FL values. Its stress tensor stays isotropic. At fixed streaming phase $`k\Delta\eta=1`$ the octopole amplitude falls as its third spatial derivative grows.

```math
\max |R_T|=K(1)/k,\qquad
\max |D_{\hat{Z}}^3R_T|/H_{\ast}^3=k^2K(1)/(aH_{\ast})^3.
```

The [regional theorem](https://doi.org/10.5281/zenodo.24919391) assumes small derivatives throughout the region. Here the geometry stays exactly FL even when the family loses that uniform control.
[Fig. 5 · derivation and evidence](supplementary-materials/FIGURE-EVIDENCE.md#fig-5)

## F6 — Spatial photon stress and the local geometry

![F6 — Plane-symmetric response](figures/Plane-response-panel.png)

**Fig. 6.** In the plane solution, anisotropic stress sources shear immediately through $`\dot s(0)=r_0P`$. Its spatial variation drives flux and changes intrinsic curvature at second order in dust time.

An initially flat dust slice has homogeneous energy density, zero photon flux and a spatial quadrupole $`P=2\eta\cos(kx)/15`$. The initial shear rate and curvature response in anchor Hubble units are

```math
\dot s(0)=r_0P,\qquad \ddot{\mathcal{K}}(0)=k^2r_0P/3,
\qquad r_0=\kappa\mu_0/H_{\mathrm{ref}}^2 .
```

The pressure gradient generates a photon flux whose divergence sources intrinsic curvature. The left panels follow the crest of the initial longitudinal radiation quadrupole, where the pressure along the axis is greatest. The right panels show one wavelength at the final time. Each row uses its own scale. The radiation-rich example and the present reference start at different epochs. The change in local deceleration has no direct interpretation as a fitted or averaged acceleration.

[Fig. 6 · derivation and evidence](supplementary-materials/FIGURE-EVIDENCE.md#fig-6)

## F7 — Vorticity and nonlinear almost-EGS stability

![Projected orbits, derivative control, inverse margin and rotation](figures/Regularity-panel.png)

**Fig. 7.** A positive shear inversion margin leaves the spatial derivative bounds open. In the passive test, $`q-1+\sigma_{ab}n^an^b/H<0`$ gives decay of $`|\omega|/H`$ along the sampled worldlines.

Arrows track the projected worldlines starting at a crest of the longitudinal radiation quadrupole. The cross locates the FL projection. At right below, open circles indicate expansion-normalised passive rotation. The plane-symmetric dust itself remains irrotational.

For geodesic dust with nonzero vorticity and $`n^a=\omega^a/|\omega|`$,

```math
\frac{d\ln|\omega|}{dN}=-2+\frac{\sigma_{ab}n^an^b}{H},\qquad
\frac{d\ln(|\omega|/H)}{dN}=q-1+\frac{\sigma_{ab}n^an^b}{H}.
```

Both gains decay on the sampled backgrounds. Nonlinear almost-EGS bounds require ordered regional derivatives and, with rotation, a separate absorption estimate.
[Fig. 7 · derivation and evidence](supplementary-materials/FIGURE-EVIDENCE.md#fig-7)

## F8 — Dust tilt, vorticity and magnetic Weyl curvature

![F8 vector trajectories and derivative tests](figures/Tilted-vector-panel.png)

**Fig. 8.** In the linear vector response the dust vorticity decays as $`a^{-2}`$, while the initial third spatial derivative of the photon dipole scales as $`k^3|V|`$. Short wavelengths still matter for almost-EGS regularity.

A transverse dust velocity varies along the periodic slice. The initial data satisfy both Einstein constraints at finite amplitude. The curves follow the **linear vector response** about FL. Filled circles mark initial values in the projection. The radiation-rich example appears in (a), (c) and (d). Panel (b) compares the two anchor epochs.

With $`a=1`$ initially, wave number $`k`$ and tilt amplitude $`V`$, the dust rotation and initial radiation dipole derivative obey

```math
|\widehat{\omega}_z|=\frac{k|V|}{2a^2},\qquad
|D^3\widehat{v}_y|_{a=1}=\frac{4}{3} k^3|V| .
```

The magnetic Weyl response accompanies the vector mode. Shear stretching first enters the vorticity propagation at quadratic order.
[Fig. 8 · derivation and evidence](supplementary-materials/FIGURE-EVIDENCE.md#fig-8)

## F9 — Vorticity along dust worldlines

![F9 shear and rotation](figures/Stretch-panel.png)

**Fig. 9.** Shear can stretch or compress a rotating dust congruence. The sign of $`\sigma_{ab}n^an^b`$ sets the correction to expansion dilution, while growth of the magnitude requires that projection to exceed $`2H`$.

In the geodesic dust frame the exact propagation equation is

```math
\dot{\omega}_{\langle a\rangle}=-2H\omega_a+\sigma_{ab}\omega^b .
```

For one transverse mode the quadratic stretching vanishes. Two non-collinear modes give both signs of the correction to the magnitude and also change the direction. The maps show material phase labels at the present anchor after one background e-fold. The circles select the worldline used below for both anchors. The response factors out linear dilution. A positive correction can accompany continued decay.

[Fig. 9 · derivation and evidence](supplementary-materials/FIGURE-EVIDENCE.md#fig-9)

## F10 — What does the rotation bound control?

![Comparison margin and streaming control](figures/Absorption-panel.png)

**Fig. 10.** The condition $`\rho(A_s)<1`$ allows the coupled inequalities for $`\omega`$ and $`D\omega`$ to be solved for given source bounds. Even zero coupling leaves the octopole derivative condition independent.

[Gebbie (2026a), Eq. (14)](https://doi.org/10.5281/zenodo.24919391) couples the rotation and gradient bounds. The left panel shows where the [comparison matrix](supplementary-materials/STAGE-D8-ABSORPTION.md#3-a-computable-conditional-test) has spectral radius below unity. With the two combinations of source bounds labelled $`x,y`$,

```math
\rho(A_s)=\frac{3x+\sqrt{x^2+4y}}{2}.
```

In the streaming family of Fig. 5 the dipole and quadrupole vanish throughout, so the rotation coupling is zero. The right panel shows why this does not settle almost-EGS regularity. As the wavelength decreases, the octopole amplitude falls while its third derivative grows. The geometry remains FL.

[Fig. 10 · derivation and evidence](supplementary-materials/FIGURE-EVIDENCE.md#fig-10)

## F11 — When is a bounded derivative small?

![Octopole response to free streaming and the third derivative relative to the smallness parameter](figures/Octopole-panel.png)

**Fig. 11.** For this streaming family, the required derivative scales as $`A_k k^3`$. A bounded value can still exceed every fixed multiple of $`\epsilon=1/k`$ along the family.

Left, the rank-four photon flux generates the octopole by free streaming. Integrating the source gives the circles on the response curve. Right, the same angular profile is assigned three amplitudes $`A_k`$. All three use $`\epsilon=1/k`$ as the comparison parameter. At streaming phase one,

```math
\frac{\max_Z|\partial_Z^3 R_T|}{\epsilon K(1)}
=\frac{A_k k^3}{\epsilon}.
```

The orange curve is the family in Fig. 5. On the blue curve the third derivative has a fixed nonzero peak, so it stays bounded as the required smallness tends to zero. The green curve meets the required order. These are comoving derivatives in the exact FL example. Physical normalisation adds $`(aH_*)^{-3}`$ on the common regular interval.

In the general dust frame the direct rotation terms preserve the norm. Spatial derivatives of rotation, shear coupling to the fifth moment and projected curvature still enter the estimate. The threshold in Fig. 11 is specific to this family.

[Fig. 11 · derivation and evidence](supplementary-materials/FIGURE-EVIDENCE.md#fig-11)

## F12 — What does the received sky retain?

![Photon paths from a curved entry section and a comparison of the received octopole with the analytic solution](figures/Characteristics-panel.png)

**Fig. 12.** The received sky depends on both the ray entry map $`\Phi`$ and the integrated directional expansion $`H+\sigma_{ab}e^ae^b`$. A finite fourth moment can remain invisible in the lower moments when the symmetry is preserved.

Left, photons reaching one event cross the entry surface at different times. Right, the octopole obtained by transporting the full brightness agrees with the analytic solution at successive receiving events. The fourth moment has a fixed nonzero component throughout. It cancels from the first three moments by azimuthal symmetry in this exact FL example.

The geodesic dust frame gives the exact transport law along each photon path. With $`s`$ the path length measured by the dust and $`e`$ the local photon direction,

```math
I(x,e)=I_{\rm in}(\Phi(x,e))
\exp\left[-4\int_{\rm in}^x(H+\sigma_{ab}e^ae^b)\,ds\right].
```

The entry map $`\Phi`$ returns both position and direction. Rotation changes the path on the sky. The redshift integral weights the brightness received along it. The [characteristic estimate](supplementary-materials/STAGE-D10-CHARACTERISTICS.md) keeps these two effects separate. It bounds three ordered derivatives under explicit conditions on the data, the map, the redshift and the received mean. A cancellation present on entry needs independent justification throughout the region.

[Fig. 12 · derivation and evidence](supplementary-materials/FIGURE-EVIDENCE.md#fig-12)

## F13 — How do neighbouring rays separate?

![Motion of the entry event and angular mixing under two sky maps](figures/Variation-panel.png)

**Fig. 13.** Vorticity can give a connecting vector a time component through $`2e^aK_{ab}\xi^b`$. The separate sky example shows how a direction-dependent remapping can transfer power between angular ranks.

Left, a change in the received direction shifts both the position and time at which a photon crossed the curved surface in Fig. 12. The circles come from independently traced rays. Right, rotating the entire sky through one angle leaves the octopole zero for the chosen fourth harmonic. A prescribed direction-dependent angle generates an octopole.

In the physical geodesic dust frame let $`X=\tau u+\xi`$ connect neighbouring rays at fixed dust length $`s`$. With spatial direction $`e`$ and rotation tensor $`K_{ab}=\varepsilon_{abc}\omega^c`$,

```math
\frac{d\tau}{ds}=2e^a K_{ab}\xi^b .
```

The separation can acquire a time component even when initially spatial. The full first variation also involves the curvature of the projected connection and the change in travel length. The right panel illustrates possible angular mixing. It does not estimate a cosmological vorticity growth rate.

[Fig. 13 · derivation and evidence](supplementary-materials/FIGURE-EVIDENCE.md#fig-13)

## F14 — Does the order of variation matter?

![Log redshift at a curved FL entry and the commutator in a rotating geodesic frame](figures/Second-panel.png)

**Fig. 14.** The projected connection acts on a photon direction, so interchanging two variations measures $`\mathcal R^\perp(T_a,T_b)e_i`$. The corresponding scalar redshift variations commute even in this rotating frame.

Left, the change in entry time accounts for most of the second angular derivative of the logarithmic redshift in this flat FL example. Right, horizontal marks give the curvature prediction for eight rays in a rotating geodesic frame. The circles in both panels come from independent ray intersections.

Let $`a,b`$ label commuting variations, $`T_a,T_b`$ their displacements at entry and $`A=\ln(E_i/E_o)`$. The measured direction $`e_i`$ belongs to the local rest space. Its projected derivatives obey

```math
\mathcal D_a\mathcal D_b e_i-\mathcal D_b\mathcal D_a e_i
=\mathcal R^\perp(T_a,T_b)e_i,\qquad
\partial_a\partial_b A-\partial_b\partial_a A=0 .
```

The rest spaces vary between events. Their connection can have curvature even in flat spacetime, as in the right panel. The difference between derivative orders measures this geometric effect. It supplies no growth rate for vorticity.

[Fig. 14 · derivation and evidence](supplementary-materials/FIGURE-EVIDENCE.md#fig-14)

## F15 — What must remain small?

![Third angular derivative of log redshift and a spatial derivative of the normalised dipole](figures/Third-panel.png)

**Fig. 15.** A small brightness residual can still violate $`\|\mathcal D^3 v\|=O(\epsilon)`$. Its local quadrupole already contains the shear, so imposing smallness on that integrand would assume part of the desired geometric conclusion.

Left, the third derivative of the entry time accounts for most of the angular response in the flat FL control. Right, a prescribed log brightness residual of amplitude $`k^{-p}`$ varies along a spatial direction with wavenumber $`k`$. For $`\epsilon=1/k`$, only the $`p=4`$ example keeps the third dipole derivative of order $`\epsilon`$ among the three cases shown. The right panel tests a regularity assumption.

A common brightness factor cancels on normalising the received sky. The directional part needs separate control. In the geodesic dust frame the local integrand $`P`$ of the log brightness residual has an exact quadrupole,

```math
P=-4(H+\sigma_{ab}e^ae^b)-(u+e)^a\nabla_a\ln J,\qquad
\langle e_{\langle a}e_{b\rangle}P\rangle=-\frac{8}{15}\sigma_{ab}.
```

Here $`J`$ is a positive, direction-independent reference brightness. A uniform smallness assumption on $`P`$ already bounds the shear. This matters when deciding which hypotheses can support a nonlinear almost-EGS argument.

[Fig. 15 · derivation and evidence](supplementary-materials/FIGURE-EVIDENCE.md#fig-15)

## F16 — When does rotation affect the shear estimate?

![Shear errors when angular transport is omitted and the response of two quadrupoles to rotation](figures/Residual-panel.png)

**Fig. 16.** Recovering shear from a logarithmic brightness residual requires angular transport. The commutator $`KR_2-R_2K`$ vanishes for an aligned symmetry axis and can remain finite for a shrinking, misaligned quadrupole.

Left, the full angular transport recovers the known shear in a rotating geodesic frame for two different tilts of the entry plane. One tilt is shown. Right, in a separate algebraic test, rotation about a symmetry axis leaves the quadrupole unchanged. For the other quadrupole a rotation rate growing as $`1/\epsilon`$ offsets its decreasing amplitude.

Let $`\rho=r-\langle r\rangle`$ be the integrated log brightness residual with its sky mean removed. Write $`R_2`$ for its quadrupole, $`T`$ for the quadrupole of its horizontal derivative along the photon and $`K_{ab}=\varepsilon_{abc}\omega^c`$. If the shear operator has lower eigenvalue bound $`m>0`$, then

```math
\|\sigma\|\le\frac{\|T\|+\|K R_2-R_2 K\|}{m}.
```

With bounded rotation, regional smallness of the residual and its first horizontal derivatives already implies small shear. A single sky lacks this derivative information. The rotation term measures how the quadrupole changes with orientation. The calculation gives no dynamical instability rate.

[Fig. 16 · derivation and evidence](supplementary-materials/FIGURE-EVIDENCE.md#fig-16)

## F17 — What can the logarithmic quadrupole miss?

![Eigenvalues of the two shear operators and angular mixing from a fourth harmonic](figures/Log-brightness-panel.png)

**Fig. 17.** At $`a=7`$ the logarithmic quadrupole loses sensitivity to two shear components. The positive lower bound for the normalised brightness inverse shows that this degeneracy depends on the observable.

Left, the shear operators for a positive cubic-symmetric sky. Right, a fourth harmonic in normalised brightness generates a quadrupole in its logarithm. Starting with a fourth harmonic in log brightness also generates a quadrupole on exponentiation. The dashed curves show the quadratic terms.

In a local orthonormal dust frame let $`C_4=e_1^4+e_2^4+e_3^4-3/5`$. For the normalised brightness $`F_a`$ below, the first three angular moments of both the brightness and its centred logarithm vanish. The log shear operator on the two trace-free diagonal modes has eigenvalue

```math
F_a=\frac{\exp(aC_4)}{\langle\exp(aC_4)\rangle},\qquad
\lambda_{\rm diag}=\frac8{15}\left(1-\frac a7\right).
```

At $`a=7`$ both modes disappear from the logarithmic quadrupole equation. The normalised shear operator in [Gebbie (2026a), Sec. III](https://doi.org/10.5281/zenodo.24919391) retains a lower bound of $`1/3`$ on this family. The sky is compatible with exact flat FL evolution. The zero eigenvalue indicates a loss of information in one projection and carries no implication of dynamical instability.

[Fig. 17 · derivation and evidence](supplementary-materials/FIGURE-EVIDENCE.md#fig-17)

## F18 — Where do the missing shear components go?

![RMS response by rank and smallest singular values across five shear components](figures/Log-ranks-panel.png)

**Fig. 18.** On the cubic family, adding rank four gives $`\|A_{\{2,4\}}\sigma\|\geq\sqrt{288/2555}\,|\sigma|`$. This restores sensitivity to all five shear components even where the logarithmic quadrupole alone fails.

Left, the two diagonal modes missed at $`a=7`$ each produce a rank-four signal and a larger rank-six signal. Right, the quadrupole also loses three off-diagonal modes at $`a=-21/2`$. The dotted lines give the sharp lower bounds for the combined projections.

Let $`A_J`$ project the local log shear response onto the angular ranks in $`J`$. Measure the shear in the spatial Frobenius norm and each angular signal by its RMS over the sphere. For every real amplitude of the cubic family in Fig. 17,

```math
\|A_{\{2,4\}}\sigma\|\ge\sqrt{\frac{288}{2555}}\,|\sigma|,\qquad
\|A_{\{2,4,6\}}\sigma\|\ge\sqrt{\frac{3712}{3885}}\,|\sigma| .
```

Cubic symmetry makes the rotation signal orthogonal to the shear response. It remains visible in the rank-four residual. The estimate requires horizontal derivatives of the log brightness. Small low moments alone do not provide these data.

[Fig. 18 · derivation and evidence](supplementary-materials/FIGURE-EVIDENCE.md#fig-18)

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

<a id="d18--which-bounds-persist"></a>

## Which bounds persist?

The almost-EGS inequalities define a region of sufficient control. To decide whether a solution stays there, we need both the evolving fields and the margins in those inequalities. The [almost-EGS inventory](supplementary-materials/STAGE-D18-BOUNDS.md#1-what-is-being-counted) counts 45 small radiation norms, seven bounded ones and ten further diagnostics including the rotating comparison. Even a complete list of their values would lose signs, directions and spatial information. The exact state is a constrained set of fields. A finite dimension for a closed effective description remains to be determined.

For smooth, constrained, irrotational plane solutions near the expanding flat FL reference, let $`E`$ measure departures of the frame variables, dust and full brightness through three derivatives in the dust labels and photon direction. On a common regular interval the [estimate](supplementary-materials/STAGE-D18-BOUNDS.md) is

```math
E(\tau)\le E(0)\exp(C_T\tau),\qquad 0\le\tau\le T .
```

Sufficiently small initial data in this stronger norm preserve the regional bounds over that interval. The constant is uniform in the family. No decay or numerical threshold follows. [The streaming example](supplementary-materials/STAGE-D3-REGIONAL.md) shows why a test using only the initial low moments can fail even with exact FL geometry. Rotation remains open.

## F19 — From the FL orbit to local departures

![The FL reference and two views of the same plane solution. Positive initial quadrupole gives positive shear and a negative radiation fraction offset. The negative extremum gives the reverse signs.](figures/AlmostFLRW-Linked-Views.png)

**Fig. 19.** The sign of $`P=\pi_{11}/\mu`$ determines the initial direction of the shear response. Equal quadrupole norms at the crest and trough allow opposite motions away from the shear-free FL orbit.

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

[Fig. 19 · derivation and evidence](supplementary-materials/FIGURE-EVIDENCE.md#fig-19)

## F20 — One radiation field at two proper lengths

![Signed quadrupole, difference of stress divergences, photon flux rate error and the remaining error after the width correction. The same dust labels span one initial period in all four panels.](figures/Proper-window-panel.png)

**Fig. 20.** A wider window reduces the quadrupole here, yet the stress-divergence error grows. The commutator $`\mathcal R_{\pi,L}=\mathrm{Cov}_L(b,\Pi)`$ measures the correlation that the mean stress omits.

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

[Fig. 20 · derivation and evidence](supplementary-materials/FIGURE-EVIDENCE.md#fig-20)

## F21 — What information survives averaging?

![Two opposite dipoles have equal resolved flux and opposite initial rates. Predictions on two independent profiles improve with nearby widths. The largest measured radiation norm changes on profile B.](figures/Window-prediction-panel.png)

**Fig. 21.** The same two mean profiles admit opposite values of $`\partial_\tau j_L`$. Expansion carries radiation through the ends of a fixed proper window, so predicting the flux rate requires additional information.

Can the same resolved state evolve in two different ways? **A** shows two signs of a photon dipole at a marked dust worldline. The orange and teal curves are the initial local fluxes across one period. A window of width $`L_1=\pi/8`$ covers a complete period and $`L_2=\pi/4`$ covers two. Both means lie on the blue line for every centre. The expansion and dust data satisfy both constraints. Their resolved profiles also agree.

**B** shows why the sign matters. For the longitudinal flux $`j`$ at the initial event,

```math
j_{\pm,L}=0,\qquad
\partial_\tau j_{\pm,L}=\mp j_0\cos(kx)\cos(kL/2),
\qquad k=16,\quad L\in\{L_1,L_2\}.
```

Here $`j_0>0`$ is the local amplitude. At the wider length the rates have opposite signs to the local fluxes. Expansion moves dust through the ends of the fixed proper window. The two profiles alone do not determine the rate. Open circles use means at four nearby lengths to estimate the signed width derivative in Fig. 20.

**C** compares two independent quadrupole profiles. Nearby lengths improve the instantaneous prediction by sampling the change with width. Their later values require an evolution law.

**D** samples nine of the 45 radiation conditions, comprising the three moments and their first spatial and time derivatives. The largest sampled contribution on profile B shifts from the quadrupole gradient to the dipole time derivative. A smaller sampled maximum cannot establish a uniform bound on the missing derivatives.

[Fig. 21 · derivation and evidence](supplementary-materials/FIGURE-EVIDENCE.md#fig-21)

## F22 — The pressure gradient hidden by a window

![Opposite quadrupole phases at the same centre give opposite flux responses and dipole derivatives](figures/Width-evolution-panel.png)

**Fig. 22.** Even with $`G_L=\partial_{\ln L}j_L`$ supplied initially, the stress gradient $`-D\partial_{\ln L}\Pi_L`$ can give opposite rates of change. This affects the second time derivative of the normalised dipole.

Both windows cover whole periods of the initial anisotropic stress. The blue line in A is the common mean. At the marked dust worldline the two local stresses also vanish, but their gradients have opposite signs. B shows the consequence for the rate of change of the flux response $`G_L=\partial_{\ln L}j_L`$. For either width at the initial event,

```math
G_L=0,\qquad \partial_\tau j_L=0,\qquad
\partial_\tau G_L=-D\left(\partial_{\ln L}\Pi_L\right).
```

C and D follow the same worldline at $`L=\pi/8`$. The blue forecast uses the initial means and flux response. The circles include the initial stress response and track the two signed histories. Both forecasts reconstruct initial fields and evolve the full plane system without later measurements. This identifies missing information in the reduced state. The opposite signs alone imply no growth of an almost-EGS norm.

[Fig. 22 · derivation and evidence](supplementary-materials/FIGURE-EVIDENCE.md#fig-22)

## F23 — How a hidden octopole reaches the dipole

![Opposite octopoles drive the stress response at a node and the third dipole derivative at a crest](figures/Stress-response-panel.png)

**Fig. 23.** An unresolved spatial octopole gradient drives the stress response at a node. At a crest, the second spatial derivative of that octopole controls $`\mathcal T^3v_L`$ initially, linking two of the ordered almost-EGS derivatives.

Both phases have the same initial mean radiation moments and the same flux and stress responses as the FL control at the two chosen widths. A shows the underlying normalised octopole component $`R_{111}`$. At its node the gradient distinguishes the phases. B and C show how this drives the stress response $`K_L=\partial_{\ln L}\Pi_L`$. D follows a different worldline at the crest of the positive phase. There the first two time derivatives of the resolved dipole vanish initially. The third is sensitive to the curvature of the octopole profile.

For these periodic initial data, let $`\nu=H_*/H_{\rm ref}`$ and use the fixed expansion scale for both derivative operators. At the anchor,

```math
\mathcal T^3 v_L(0,x)=-\frac{3}{\nu}\,
\mathcal D_1^2 R_{111}(0,x+L/2).
```

The two endpoints sample the same phase. Open circles show half the initial amplitude. Reversing the phase reverses the sign, while halving the amplitude halves the initial magnitude. The right-hand side uses the underlying octopole. Its resolved mean vanishes at both widths.

[Fig. 23 · derivation and evidence](supplementary-materials/FIGURE-EVIDENCE.md#fig-23)

## Future situation

**Priority** Regional propagation of the almost-EGS bounds in the exact 1+3 system.

**Milestone** A single phase-space representation of the stability argument.

The immediate question is whether the initial derivative bound in Fig. 23 persists along the dust flow at fixed proper length. General rotation and an infrared limit require separate arguments.

### Physical time and scale

At fixed resolution we follow the exact 1+3 flow along matter worldlines. The [covariant RG question](PROJECT-PLAN.md#connection-to-the-covariant-rg-project) compares the same physical solution at different resolutions. An almost-FLRW effective description may retain unresolved stress even when the resolved shear is small. Test for RW geometry first, then ask whether the specified FL source dynamics follow. The existence of the exact FL subset alone establishes neither infrared limit.

[Proper length, angular rank, redshift and conformal time](PROJECT-PLAN.md#time-scale-and-observation) · [Comparison with Buchert averaging](PROJECT-PLAN.md#buchert-comparison)

### Late-time acceleration and trace-free gravity

The constant-$`\Lambda`$ orbit in Fig. 2 already accelerates. In the trace-free formulation, [Gebbie (2026a), Sec. V, Eq. (25)](https://doi.org/10.5281/zenodo.24919391) gives $`\nabla_b\Lambda_{\rm eff}=\kappa J_b`$. For conserved sources $`J_b=0`$ the matched dynamics agree with GR. A distinct physical mechanism would require an independently justified stress or integrable exchange current, with consistent constraints and observable consequences.

[Gebbie (2026b), Eqs. (3) and (6)](https://doi.org/10.5281/zenodo.25784272) separate the local directional redshift rate from the angular selection of a sky sample. [Comparing observations](supplementary-materials/LOCAL-REDSHIFT.md) also requires the physical endpoints, optical distance and survey depth.

## Related projects

- [1+3 covariant CMBR / nonlinear shear research](https://github.com/timgebbie/NonlinearShear): the manuscript programme studies exact radiation transport and the nonlinear kinematic couplings, including the almost-EGS geometric control problem. This project develops the dynamical-systems counterpart, using the exact covariant equations as the starting point; it does not duplicate the anisotropy calculations.
- [Frame-covariant CMB reproducibility](https://github.com/timgebbie/frame-covariant-cmb-reproducibility): computational evidence for the radiation hierarchy and observable CMB effects. The present project examines geometry, invariant sets and the evolution of departures rather than reproducing the angular spectrum.
- [CMBR Lean certification](https://github.com/timgebbie/frame-covariant-cmb-lean): formal certification of specified mathematical statements for the CMBR manuscript under explicit hypotheses. The present Python baseline is computationally checked, not Lean-certified; potential shared conventions or later proofs are complementary.

## Key references

- J. Ehlers and W. Rindler (1989), *A phase-space representation of Friedmann–Lemaître universes containing both dust and radiation and the inevitability of a big bang*, [MNRAS 238, 503–521](https://academic.oup.com/mnras/article/238/2/503/1113997), Fig. 2.

- R. Maartens, T. Gebbie and G. F. R. Ellis (1999), [Cosmic microwave background anisotropies: Nonlinear dynamics](https://doi.org/10.1103/PhysRevD.59.083506), Phys. Rev. D **59**, 083506.
- M. Goliath and G. F. R. Ellis (1999), [Homogeneous cosmologies with a cosmological constant](https://doi.org/10.1103/PhysRevD.60.023502), Phys. Rev. D **60**, 023502.
- T. Gebbie (2026a), [Nonlinear almost-Ehlers–Geren–Sachs limits](https://doi.org/10.5281/zenodo.24919391), Sec. III on regional geometric bounds and Sec. V on trace-free gravity.
- T. Gebbie (2026b), [Frame covariance and angular selection of the local Hubble rate](https://doi.org/10.5281/zenodo.25784272), Secs. II–V on local redshift and angular selection.

See [source provenance](source/README.md) for the frozen inputs and distribution boundary.

## Reproduce

[Figure data, numerical checks and assumptions](supplementary-materials/FIGURE-EVIDENCE.md) · [Build instructions](BUILD.md) · [Derivations](supplementary-materials/README.md)

## Version-control policy

**Review** E4 under review. E3 is accepted. The octopole gradient determines the initial rate of the stress response in the paired test.

The latest release is [v1.0.0](RELEASE-NOTES.md). The accepted scientific checkpoint is v1.7.0. Development uses `vX.Y.Z`. The suffix `-rc.N` is reserved for final review before an intended release.

[Project plan](PROJECT-PLAN.md#version-roadmap) · [Version policy](VERSION_POLICY.md) · [Audit](AUDIT.md) · [Resume](NEXT.md) · [Change log](CHANGELOG.md)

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
