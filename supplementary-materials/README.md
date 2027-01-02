# Supplementary materials — Almost-FLRW dynamical systems

**Edition v0.31.0 · 2 January 2027 · Bundle v1.11.0** · [E7](STAGE-E7-PROJECTION.md) and [E6](STAGE-E6-MIXED-DIPOLE.md) under separate review · [E5](STAGE-E5-RESOLVED-DIPOLE.md) accepted

[Figures](../README.md#current-situation) · [Numerical evidence](FIGURE-EVIDENCE.md) · [Stage records](PROJECT-EVIDENCE.md) · [Sources](../source/README.md) · [Edition history](#edition-history) · [Current plan](../PROJECT-PLAN.md#next-gate)

## 1. Scope

[Fig. 19](../README.md#f19--from-the-fl-orbit-to-local-departures) uses one set of dust worldlines. Read the [initial signs](STAGE-D19-LINKED-VIEWS.md#1-the-initial-data-and-their-signs) before comparing the two projections. Each row below follows the corresponding [question in the README](../README.md#current-situation).

| Physical question | Equations and checks | Limit of the inference |
|---|---|---|
| **History** | [FL system](#31-matter-model-and-autonomous-system) and [signed control](#65-signed-near-flatness-validation) | The FL reference fixes the epoch. It gives no matter contrast between worldlines. |
| **Curvature** | [D1 balance](STAGE-D-CONTRACT.md#an-exact-sourced-curvature-evolution-law) and [D4 flux divergence](STAGE-D4-PLANE.md#3-checked-balances) | In the irrotational case separate the signed scalar, trace-free spatial Ricci and Weyl tensors. Test [near-flatness](#46-spatial-near-flatness-as-an-independent-smallness-condition) independently. |
| **Stability** | [D3 counterexample](STAGE-D3-REGIONAL.md) and [D18 estimate](STAGE-D18-BOUNDS.md#3-finite-time-estimate) | The plane estimate assumes strong initial norms and a common smooth interval. A failed radiation test alone leaves the geometry undecided. |
| **Resolution** | [E1 proper lengths](STAGE-E1-PROPER-WINDOWS.md) and [E7 derivative bounds](STAGE-E7-PROJECTION.md#2-resolution-and-the-physical-connection) | Transport physical moments before normalising. The central derivatives still use the physical connection. |
| **Prediction** | [E2 paired data](STAGE-E2-WINDOW-PREDICTION.md#2-two-indistinguishable-states), [E6 node](STAGE-E6-MIXED-DIPOLE.md) and [E7 velocities](STAGE-E7-PROJECTION.md#4-which-velocity-changes-in-the-linked-views) | A flux rate, its gradient, a local quadrupole rate and a resolved shear rate have different tests. |

The [proposed comparison](../PROJECT-PLAN.md#one-representation-of-the-history) needs a material contrast history and a match of curvature and momentum at each length. No existing figure supplies that joint result.

### Geometry versus dynamics

Adopt the RW/FL distinction of the [CMBR supplementary conventions](https://github.com/timgebbie/frame-covariant-cmb-reproducibility/blob/9c87471e930c0da0f4bce37f7b2bcafad14109a4/supplementary-materials/part-II-physics/scope/conventions.tex): RW is the homogeneous and isotropic spatial geometry without the field equations; FL is its Einstein–matter dynamics. The exact EGS geometric conclusion is RW; in the stipulated Einstein–Liouville class the field equations also impose FL dynamics. Almost-RW control, almost-FL evolution and near-flatness are three distinct questions. The exact reductions below use the field equations; the future effective theory must justify not only a RW-like geometry but also its effective Friedmann and Raychaudhuri equations.

## 2. Source hierarchy and conventions

The abbreviations MGE and GE refer to Maartens, Gebbie and Ellis (1999) and Goliath and Ellis (1999), respectively. Three frozen source PDFs are supplied in the private archive’s `source/`; their hashes are recorded in `source/SHA256SUMS`.

| Source | Role and required use |
|---|---|
| R. Maartens, T. Gebbie and G. F. R. Ellis (1999), *Cosmic microwave background anisotropies: Nonlinear dynamics*, Phys. Rev. D **59**, 083506. `PhysRevD.59.083506.pdf` | Foundational exact 1+3 evolution and constraint equations, multifluids and radiation hierarchy. Sec. II, Eqs. (6)–(17), supplies the covariant starting point; relevant multifluid/kinetic equations must be checked before any transverse implementation. |
| M. Goliath and G. F. R. Ellis (1999), *Homogeneous cosmologies with a cosmological constant*, Phys. Rev. D **60**, 023502. `PhysRevD.60.023502.pdf` | Sec. II, Eqs. (2.2)–(2.13), is the single-barotropic-fluid FLRW reference; Eqs. (2.14)–(2.20) and Figs. 1–2 delimit the later compact closed-model extension. Sec. II B warns about projections in multicomponent models. |
| T. Gebbie (5 December 2026), *Nonlinear almost-Ehlers–Geren–Sachs limits*, preprint v1.0.0, [10.5281/zenodo.24919391](https://doi.org/10.5281/zenodo.24919391). `Paper5-Almost-EGS-v1.0.0.pdf` | The scientific bridge to transverse geometry: exact brightness hierarchy (Sec. II), finite-amplitude shear coercivity and the regional almost-ETM-type theorem (Sec. III), angular-rank/tail limitations (Sec. IV), trace-free conserved-source equivalence (Sec. V), observational interface and counterexamples (Sec. VI), explicit envelopes and source-convention corrections (Apps. A–C). |

The preprint is included unchanged as a working research source, not treated as independently certified. Its conditional results are to be used with their hypotheses and checked at the relevant future stage. In particular, its App. C identifies a signed Weyl-divergence correction to MGE Eq. (16), and App. A identifies radiation shear-coefficient corrections; do not silently copy the older printed expressions into a new exact implementation or describe these as published errata. Audit the convention translation and derivations before using them. This is not a revision of the preprint itself.

Use the physical dust congruence in the conserved dust–photon branch, signature $`(-+++)`$, $`H=\Theta/3`$, $`c=1`$, and $`\kappa=8\pi G`$. The FLRW baseline sets $`\kappa=1`$; restore it explicitly in density-gradient diagnostics in Stage D. Distinguish MGE's expansion, shear, rotation, Weyl and projected-derivative conventions, GE's curvature sign and normalisation, and the preprint's physical brightness moments. The [D1 crosswalk](STAGE-D-CONTRACT.md#3-constraints-and-source-crosswalk) records the source signs, projection coefficients and verification limits.

The three supplied scientific source versions remain frozen.

**Additional reference.** T. Gebbie, *Frame covariance and angular selection of the local Hubble rate*, [10.5281/zenodo.25784272](https://doi.org/10.5281/zenodo.25784272). The [local redshift comparison](LOCAL-REDSHIFT.md) applies [Gebbie (2026b)](https://doi.org/10.5281/zenodo.25784272) to the interpretation of Stages E and F. The evolution and regional hypotheses above are unchanged.

## 3. Exact FLRW baseline

### 3.1 Matter model and autonomous system

Use a common FLRW velocity, separately conserved pressureless matter $`\rho_m`$ and exactly isotropic collisionless photon radiation $`\rho_r`$, with $`p_r=\rho_r/3`$, and a constant $`\Lambda>0`$ for the interior models. This is the exact two-fluid extension of the single constant-$`\gamma`$ perfect-fluid system in GE Sec. II, not a perturbation or an attribution of the two-fluid equations to that paper.

In units $`\kappa=c=1`$,

```math
H^2=\frac{\rho_m+\rho_r+\Lambda}{3}-\frac{k}{a^2},
\qquad
\dot\rho_m=-3H\rho_m,
\qquad
\dot\rho_r=-4H\rho_r.
```

Take $`H>0`$, $`N=\ln(a/a_0)`$, and $`X'=H^{-1}\dot X`$. Define

```math
\Omega_m=\frac{\rho_m}{3H^2},\quad
\Omega_r=\frac{\rho_r}{3H^2},\quad
\Omega_k=-\frac{k}{a^2H^2},\quad
\Omega_\Lambda=\frac{\Lambda}{3H^2}.
```

With $`q=-1-\dot H/H^2`$,

```math
1=\Omega_m+\Omega_r+\Omega_k+\Omega_\Lambda,
\qquad q=\tfrac12\Omega_m+\Omega_r-\Omega_\Lambda.
```

The full constrained density system is

```math
\begin{aligned}
\Omega_m'&=(2q-1)\Omega_m, \\
\Omega_r'&=2(q-1)\Omega_r, \\
\Omega_k'&=2q\Omega_k, \\
\Omega_\Lambda'&=2(1+q)\Omega_\Lambda,
\qquad H'=-(1+q)H.
\end{aligned}
```

Eliminate $`\Omega_k`$ to obtain a three-dimensional autonomous system for $`(\Omega_m,\Omega_r,\Omega_\Lambda)`$. GE's curvature variable is $`K=k/(a^2H^2)=-\Omega_k`$. On the dust-only and radiation-only matter faces, the equations must reproduce GE's constant-$`\gamma`$ results for $`\gamma=1`$ and $`4/3`$, respectively. The dimensional reconstruction and Friedmann constraint must also be checked using the unnormalised equations.

### 3.2 Exact solutions: primary reference for integration and rendering

Let $`i\in\{m,r,k,\Lambda\}`$, $`(n_m,n_r,n_k,n_\Lambda)=(3,4,2,0)`$, and $`\bar n=\sum_i n_i\Omega_i=2(1+q)`$. Then

```math
\Omega_i'=(\bar n-n_i)\Omega_i,\qquad
\boxed{\Omega_i(N)=
\frac{\Omega_i(N_0)e^{-n_i(N-N_0)}}
{\sum_j\Omega_j(N_0)e^{-n_j(N-N_0)}}.}
```

For $`H(N_0)=H_0>0`$,

```math
H(N)=H_0\sqrt{\sum_j\Omega_j(N_0)e^{-n_j(N-N_0)}}.
```

The exact formula follows from the separate dilution laws and the Friedmann equation. It provides analytic trajectories, directional flow, boundary limits and a reference against which the general-purpose numerical routines can be tested. Use stable scaled exponentials for long integrations. Interior ratios satisfy $`\Omega_i/\Omega_j=(\Omega_{i0}/\Omega_{j0})e^{-(n_i-n_j)(N-N_0)}`$ for nonzero denominators.

A useful diagnostic is

```math
q'=-\frac12\left(\sum_i n_i^2\Omega_i-\bar n^2\right)\leq0
```

on the nonnegative simplex. Establish it directly from the ODE and verify that the transition $`q=0`$ is generally not an invariant surface. The inequality is a property of the specified nonnegative two-fluid density system, not a general monotonicity theorem for almost-FLRW geometries.

### 3.3 Domain, equilibria and invariant sets

The compact simplex $`\Delta^3=\{\Omega_i\geq0,\ \sum_i\Omega_i=1\}`$ represents the closure of the Hubble-normalised expanding $`k\leq0`$ sector. The flat face is $`\Omega_k=0`$; open states have $`\Omega_k>0`$. All four coordinate faces and their intersections are invariant.

Strictly positive $`\Lambda`$ at finite $`H`$ implies $`\Omega_\Lambda>0`$. The $`\Omega_\Lambda=0`$ face belongs to the extended state-space closure (or the separate $`\Lambda=0`$ family); its vertices must not be presented as finite-$`H`$ states of a model with fixed positive $`\Lambda`$. Likewise a pure radiation or pure matter vertex is not a finite state with both species positive. For the positive-dust/positive-photon/positive-$`\Lambda`$ family, boundary points describe asymptotic limits or adjacent model families.

The audit obtained the following Jacobian eigenvalues in the reduced coordinates $`(\Omega_m,\Omega_r,\Omega_\Lambda)`$. Reproduce them as executable tests in Stage A.

| Equilibrium | Reduced coordinates | Spectrum (in increasing $`N`$) | Type |
|---|---|---|---|
| Radiation $`R`$ | (0,1,0) | 1, 2, 4 | source |
| Matter $`M`$ | (1,0,0) | −1, 1, 3 | saddle |
| Milne $`K`$ | (0,0,0) | −2, −1, 2 | saddle |
| de Sitter $`D`$ | (0,0,1) | −4, −3, −2 | sink |

Here $`K`$ is a vertex label; $`K_{\rm GE}`$ denotes the source's curvature variable when necessary to avoid ambiguity. The six directed edge heteroclinic connections on the closed simplex are $`R\to M`$, $`R\to K`$, $`R\to D`$, $`M\to K`$, $`M\to D`$, $`K\to D`$. They follow from the exact solution: along an edge the larger dilution exponent dominates in the past, the smaller in the future. All positive interior trajectories have past limit $`R`$ and future limit $`D`$, but need not approach both saddles. Do not turn a sequence of possible epochs into a generic orbit visiting intermediate equilibria.

Closed cosmologies ($`k>0`$) have $`\Omega_k<0`$ and lie outside this simplex; $`H=0`$ is singular for Hubble normalisation. The GE compactification $`\mathcal D=\sqrt{H^2+k/a^2}`$, $`Q=H/\mathcal D`$ motivates a future closed-sector extension containing turning points and the Einstein static family. It is not part of the first figures. The full two-fluid closed model requires its own derivation, not mere reuse of the single-fluid portrait.

## 4. The link to exact almost-FLRW dynamics

### 4.1 Invariant subset and transverse problem

Let $`\mathcal X`$ denote a suitably defined constraint-compatible state space for the exact Einstein–Liouville dust–photon system, with a specified physical congruence, spacetime/initial-data setting, regularity and boundary conditions. Let $`\mathcal F_{\rm iso}\subset\mathcal X`$ be the FLRW family with isotropic collisionless radiation; its density projection is the baseline in Sec. 3. Tangential stability and equilibrium spectra concern evolution **within** that family. They are not a calculation of transverse stability.

Distinguish $`\mathcal F_{\rm iso}`$ from the potentially broader set $`\mathcal F_{\rm geom}`$ of geometrically FLRW solutions with FLRW-compatible stress–energy. The preprint's Sec. VI gives an anisotropic higher-rank collisionless distribution compatible with isotropic stress–energy and FLRW geometry. Thus geometric near-FLRW does not necessarily mean proximity to a fully isotropic distribution in a phase-space norm. A nonlinear stability claim must specify its target (geometry, matter fields, distribution, or some combination) and its topology. Do not assume that every higher-rank brightness amplitude vanishes in the geometric target, or that the set of states satisfying the theorem's inequalities is invariant.

Possible transverse geometric diagnostics, in the physical dust frame, are

```math
\frac{|\sigma|}{H},\quad
\frac{|\omega|}{H},\quad
\frac{|E|}{H^2},\quad
\frac{|\mathcal H|}{H^2},\quad
\frac{|D\Theta|}{H^2},\quad
\frac{|D\ln\mu|}{H},\quad
\frac{\kappa |D\rho_m|+\kappa|Dp|}{H^3}.
```

Here $`\mu`$ is photon brightness-integrated energy density, $`E_{ab}`$ and $`\mathcal H_{ab}`$ denote electric and magnetic Weyl tensors (the preprint uses $`H_{ab}`$ for magnetic Weyl), $`p=\mu/3`$, and $`A_a=0`$ for the chosen separately conserved dust. These quantities are local measures, not a proven distance on $`\mathcal X`$; metric proximity, higher derivatives and distribution proximity need independent control. Outside the geodesic-dust class the acceleration and additional stresses must be addressed, not dropped.

<a id="42-paper-5-provides-a-conditional-geometric-control-mechanism"></a>

### 4.2 Conditional geometric bounds from the radiation hierarchy

The preprint's Sec. III supplies a finite-amplitude inverse of the exact covariant brightness hierarchy. Let $`v,P,R,U`$ denote its physical dipole through fourth-rank moments, $`Q=h/3+P`$, and $`C=Q-vv^{\mathsf T}`$. Its reported shear-operator coercivity, Eq. (7), is

```math
s_{\min}(\mathsf M)\ge m=\lambda_{\min}(Q)
\ge \tfrac13-\|P\|_{\rm op}.
```

For prospective implementation, retain the positivity-normalised brightness $`F=4\pi I/\mu`$, the exact bolometric monopole ([Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) Eq. (4), $`A_a=0`$)

```math
\dot{\ln\mu}+4H=-D\cdot v-v\cdot D\ln\mu-P:\sigma,
```

and the real PSTF shear operator of Eq. (5),

```math
(\mathsf M X)_{ab}=\frac{8}{15}X_{ab}+\frac{10}{7}P_{c\langle a}X_{b\rangle c}
-U_{abcd}X^{cd}-P_{ab}(P:X).
```

Its angular quadratic form is $`2\langle |L_eXe|^2\rangle_I+\mathrm{Var}_I(X:ee)`$, with $`L_e=h-ee`$. Positivity and the directional second moment supply the lower bound above, without setting $`U=0`$ or assuming $`U`$ small. The isotropic operator is $`8\mathsf I/15`$ on the five-dimensional PSTF space; when only $`P=0`$, the uniform lower bound is $`1/3`$. These are inverse-condition numbers, not dynamical eigenvalues.

The coupled dipole–quadrupole inverse requires $`c_0=\lambda_{\min}(C)>0`$, a positive Schur margin $`\delta=m-\lVert B\rVert\lVert N\rVert/c_0>0`$ (using the preprint's block symbols), and further redshift and derivative controls. A positive inverse margin bounds shear given the residual; it is not an eigenvalue of the evolution operator and does not itself establish dynamical stability.

The regional theorem (Eq. (12), Sec. III B) uses a **constant** reference scale $`H_*>0`$ on a connected regular expanding region with $`1\le H/H_*\le h_*`$. Its hypotheses include:

- Smooth Einstein–Liouville solutions with separately conserved positive dust and collisionless photons.
- Small $`v,P,R`$ and ordered projected derivatives through order three, uniformly $`O(\epsilon)`$; bounded $`U`$ and its ordered derivatives through order two, not necessarily small.
- Bounded $`M_\gamma=\sup\kappa\mu/H_*^2`$; independent redshift lower bound $`d/H_*\ge d_0>0`$, where $`d=-\dot{\ln\mu}`$, and a spatial redshift-derivative bound.
- Bounded second ordered spatial derivative of $`\omega/H_*`$; positive inverse and absorption margins (the comparison matrix in Eq. (14) has spectral radius below unity).

The result is a conditional $`O(\epsilon)`$ bound on the geometric diagnostics of Sec. 4.1 (see the explicit envelopes in App. B). The theorem does not assume smallness of all higher angular moments; it also does not infer uniform full-column rotational inversion near isotropy. Sec. IV separates identifiable angular directions, least singular values, angular-tail approximation and derivative budgets. If needed later, compute these margins as diagnostics rather than introducing a truncation with unproved closure.

**Core distinction:** moment restrictions and regularity controls are hypotheses on a spacetime region. They are not consequences of small anisotropy on a single observed sky, and they have not been shown to propagate from initial conditions. The contribution of this project would be to formulate and, where possible, investigate their propagation or failure under the exact constrained dynamics. The theorem's regional bounds are not a global metric-stability theorem.

### 4.3 Proposed stability question and success criteria

Ask whether a stated class of constraint-compatible initial data, with a specified smallness budget, gives a controlled evolution relative to the geometric FLRW subset over a specified interval. A prospective bound would have the form

```math
\mathcal E_{\perp}(t)\le C(t,t_0)\mathcal E_{\perp}(t_0)
```

for a precisely defined transverse norm or diagnostic functional $`\mathcal E_\perp`$. This notation is a research target only. It does not define a closed norm or prove such an inequality; a conditional estimate might instead involve additional propagated derivative, redshift and matter budgets.

The formulation must distinguish stability from attraction, finite-time control from future asymptotic claims, and evolution through radiation/matter epochs from late-time de Sitter behaviour. Tangential source/saddle/sink spectra do not settle those questions. Dust growth and potential caustics, loss of redshift or inverse margins, and uncontrolled gradients are possible obstructions. Set the time orientation and admissible interval before any stability claim.

Work initially with the conserved branch; a homogeneous exact FLRW background alone supplies no regional derivative information. Take snapshots of margin and derivative diagnostics only after specifying physical frame, scale, constraints and representation. An observed sky or power spectrum requires a separate map from temperature to brightness (preprint Sec. VI), frame corrections and calibrated regional data/derivative envelopes. No numerical observational bounds are a deliverable of Stages A–C.

### 4.4 Trace-free gravity and late-time acceleration

[Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) Sec. V states that the trace-free equations with $`J_b=\nabla^a T_{ab}=0`$ recover constant $`\Lambda`$ on connected domains, with the same local solution set as GR for matched sources and initial data. Therefore the first FLRW baseline and conserved dust–photon geometric estimates serve as a common GR/conserved trace-free reference. Do not assign a new observable or extra degree of freedom to a mere change of formulation.

With nonconserved effective sources the preprint gives $`\nabla_b\Lambda=\kappa J_b`$, subject to integrability and an independently specified physical source split and well-posed closure. The Weyl constraint controls the effective density gradient, not a separate $`\Lambda`$ gradient without extra information. A non-null trace-free model is a later scientific decision, not an extra parameter to fit in the present portrait.

**Local versus FL deceleration.** Along the exact geodesic dust congruence define $`H=\Theta/3>0`$, $`q=-1-\dot H/H^2`$, $`\sigma^2=\sigma_{ab}\sigma^{ab}/2`$ and $`\omega^2=\omega_a\omega^a`$. Raychaudhuri gives

```math
q=\frac{\kappa(\rho+3p)-2\Lambda+4\sigma^2-4\omega^2}{6H^2}.
```

Here $`\rho,p`$ refer to the total non-$`\Lambda`$ stress in the chosen frame. This is a local diagnostic on the exact spacetime, not an observation-based or averaged deceleration parameter. It reduces to $`q=\tfrac12\Omega_m+\Omega_r-\Omega_\Lambda`$ for the FL dust–photon reference. The transition at $`z_{\rm acc}\simeq0.635`$ and future flat de Sitter limit are already present, including their signed-curvature sensitivities. They are the null comparison. No early inflationary phase is modelled, and $`q<-1`$ in a closed control does not require phantom sources.

**A possible effective late-time branch (Stage F).** [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391), Sec. V, Eq. (25) gives, with $`\kappa=8\pi G`$ in units $`c=1`$,

```math
R_{ab}-\frac14 Rg_{ab}
=\kappa\left(T_{ab}-\frac14Tg_{ab}\right),\qquad
\Lambda_{\rm eff}=\frac{R+\kappa T}{4},\qquad
\nabla_b\Lambda_{\rm eff}=\kappa J_b.
```

Thus $`G_{ab}+\Lambda_{\rm eff}g_{ab}=\kappa T_{ab}`$ and $`T_{ab}^{\rm eff}=T_{ab}-\Lambda_{\rm eff}g_{ab}/\kappa`$ is conserved. Local integrability requires $`\nabla_{[a}J_{b]}=0`$ and global single-valuedness needs exactness. The projections must satisfy $`\dot\Lambda_{\rm eff}=\kappa u^aJ_a`$, $`D_a\Lambda_{\rm eff}=\kappa h_a{}^bJ_b`$. In an RW homogeneous source model,

```math
\dot\rho+3H(\rho+p)=-\frac{\dot\Lambda_{\rm eff}}{\kappa},\qquad
\dot H=-\frac{\kappa}{2}(\rho+p)+\frac{k}{a^2}.
```

One cannot prescribe a free $`\Lambda_{\rm eff}(t)`$ and also leave *all* non-vacuum sources separately conserved. The physical exchange or effective stress must be derived or independently motivated, including its spatial projections outside RW; the balance equation is a constraint, not a closure.

[Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) also exposes the degeneracy

```math
T_{ab}\mapsto T_{ab}+\chi g_{ab},\qquad
\Lambda_{\rm eff}\mapsto\Lambda_{\rm eff}+\kappa\chi,\qquad
J_b\mapsto J_b+\nabla_b\chi.
```

It leaves $`T_{ab}^{\rm eff}`$ and geometry unchanged. Consequently even a spatially homogeneous varying $`\Lambda_{\rm eff}`$ and exact radiation isotropy do not identify new late-time gravitational dynamics. The Weyl constraint bounds the combined effective density gradient. If an independently justified source $`X`$ preserves geodesic dust and collisionless photons, the inverse transport part of [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) remains applicable; its geometric inequalities involve total flux/stress/derivatives, and separating the dust gradient needs control of $`\kappa D_a\rho_X+D_a\Lambda_{\rm eff}`$. A conserved effective anisotropic source can also modify dynamics at constant $`\Lambda`$.

Stage E may provide a candidate coarse-grained geometric stress or exchange. Stage F then tests whether that candidate is physically identifiable, compatible with the exact constraints and smallness/regularity controls, and recovers GR/constant-$`\Lambda`$ TFG as the matched null. Observational discriminants would involve expansion and distance histories together with structure growth and geometrical/radiation effects; the present project has not yet derived a source, established a non-null distinction from GR with effective stress, or performed an inference.

Bibliographic pointers beyond the frozen intake: Ellis, van Elst, Murugan and Uzan (2011), [Class. Quantum Grav. 28, 225007](https://doi.org/10.1088/0264-9381/28/22/225007), for the conserved equations; Josset, Perez and Sudarsky (2017), [Phys. Rev. Lett. 118, 021102](https://doi.org/10.1103/PhysRevLett.118.021102), for a possible integrable nonconservation route in unimodular gravity. These motivate the proposed branch but do not supply its closure.

### 4.5 Future direction: covariant coarse-graining and infrared cosmological dynamics

The project distinguishes three levels of description:

| Regime | Candidate description |
|---|---|
| UV (resolved classical theory) | Exact, nonlinear 1+3 covariant Einstein–matter equations, retaining the resolved geometrical and matter degrees of freedom. |
| Intermediate scales | A scale-dependent almost-FLRW effective description, retaining resolved deviations and the effects of unresolved correlations. |
| IR (large-scale effective theory) | FLRW as a candidate limiting description, subject to a demonstrated closure and suitable scale-separation and stability conditions. |

The [E1 comparison](STAGE-E1-PROPER-WINDOWS.md) now supplies a restricted calculation of the spatial and temporal residuals for the longitudinal photon flux. The [prediction test](STAGE-E2-WINDOW-PREDICTION.md) identifies information lost even when both profiles are supplied. Full effective dynamics remain open.

Here UV refers to resolution within the classical theory, not to a claim about a fundamental quantum theory of gravity. The exact geometrical FLRW invariant subset is already a solution sector of the UV equations. This fact alone does not imply that generic coarse-grained inhomogeneous solutions approach that subset; it is necessary to distinguish the exact symmetry reduction from an emergent effective FLRW limit.

There are two distinct flows: the time evolution of states at fixed resolution, and the change in effective description as the resolution scale is varied. The baseline FLRW dynamical systems developed in Stages A–C address the former in the exact FLRW sector; Stage E is concerned with their relationship to the latter.

Let $`X`$ represent a suitably specified exact covariant state, with evolution $`D_t X=\mathcal F[X]`$. If a physically and geometrically specified coarse-graining operator $`\mathcal C_L`$ at length scale $`L`$ can be constructed, write $`X_L=\mathcal C_L[X]`$. Schematically, the effective evolution may then take the form

```math
D_t^{(L)}X_L=\mathcal F[X_L]+\mathcal R_L,
```

where the residual $`\mathcal R_L`$ includes unresolved nonlinear correlations and the possible noncommutation of evolution with coarse-graining. This is a research ansatz, not a derived closed dynamical system. The operators, state identifications, constraint relations and residuals must be derived for the selected formulation. For example, a small resolved shear need not imply small shear variance:

```math
\langle \sigma_{ab}\sigma^{ab}\rangle_L
\ne \langle\sigma_{ab}\rangle_L\langle\sigma^{ab}\rangle_L.
```

This expression is illustrative: tensor comparison across different points requires an explicit covariant identification or a physically selected frame and transport prescription. The averaging domain, temporal/congruence choice and treatment of vorticity must be specified; no general spatial foliation orthogonal to a rotating congruence is assumed.

[Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) furnishes candidate transverse geometric diagnostics and conditional regional bounds. Their scale dependence could help characterise almost-FLRW effective states, but the paper does not supply a coarse-graining operator, prove persistence of its hypotheses under changes of resolution, or show that the residual tends to zero in the IR. Averaging brightness and normalised moments, and controlling their derivatives, require particular care. The coarse-grained constraint and evolution system must be compatible.

**Overarching future research question:** Can an almost-FLRW effective theory be constructed by coarse-graining the exact nonlinear 1+3 covariant dynamics, rather than by perturbing the infrared FLRW equations, and under what conditions does its effective dynamics approach FLRW?

The connection to the cosmological fitting and averaging problems should be explored in Stage E. Starting references (bibliographic pointers, not additions to the frozen source intake): G. F. R. Ellis and W. R. Stoeger, *The fitting problem in cosmology*, Class. Quantum Grav. **4**, 1697 (1987), [DOI](https://doi.org/10.1088/0264-9381/4/6/025); T. Buchert, *On average properties of inhomogeneous fluids in general relativity I: dust cosmologies*, [arXiv:gr-qc/9906015](https://arxiv.org/abs/gr-qc/9906015). These motivate the closure problem, without establishing the proposed scale-dependent 1+3 construction.

### 4.6 Spatial near-flatness as an independent smallness condition

The exact EGS and regional almost-EGS statements concern (near) FLRW, not necessarily spatially flat FLRW. The $`\epsilon\to0`$ limit of [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) (Sec. III B) gives constant sectional spatial curvature; its value need not be zero. A curved, exact FLRW model can have zero shear, vorticity, Weyl, projected gradients and radiation anisotropy while $`|\Omega_k|`$ is not small. Near-flatness is an additional empirical condition. Planck 2018 VI (2020), Eq. (47b), combining CMB, lensing and BAO in a curved FLRW model, finds $`\Omega_K=0.0007\pm0.0019`$ (68%); see [DOI](https://doi.org/10.1051/0004-6361/201833910). This inference is not a pointwise curvature bound in a general inhomogeneous spacetime, nor a statement about perturbative order.

Define $`\epsilon_K=|\Omega_k|`$ in FLRW, with signed $`\Omega_k=-k/(a^2H^2)`$. This is a tangential near-flatness direction within the FLRW subset, distinct from departures transverse to FLRW. The flat face is invariant. The exact equation $`\Omega_k'=2q\Omega_k`$ implies

```math
\Omega_k(N)=\Omega_k(N_0)
\exp\left[2\int_{N_0}^{N}q(s)\,\mathrm ds\right].
```

The normal-to-flat eigenvalues within FLRW are $`+2`$ at radiation, $`+1`$ at matter and $`-2`$ at de Sitter. Normalised curvature grows in decelerating eras, decreases in accelerating eras, and reaches its maximum magnitude at a deceleration-to-acceleration crossing if one occurs. The condition must therefore specify epoch and interval.

For a geodesic irrotational dust congruence, write $`R^{(3)}`$ for the Ricci scalar of the orthogonal spatial slices and $`\sigma^2=\sigma_{ab}\sigma^{ab}/2`$. The exact scalar Gauss constraint reads

```math
R^{(3)}=2\kappa\rho+2\Lambda-6H^2+2\sigma^2,\qquad
\mathcal K=-\frac{R^{(3)}}{6H^2}
=1-\frac{\kappa\rho+\Lambda}{3H^2}-\frac{\sigma^2}{3H^2}.
```

Here $`\rho`$ is total material and radiation energy density in the chosen frame, excluding $`\Lambda`$. This reduces to $`\Omega_k`$ on FLRW. In a genuinely almost-FLRW region use a separate curvature budget $`\sup|\mathcal K|`$ with declared region and Hubble scale and consider its gradient and trace-free spatial-Ricci part separately. The almost-EGS estimates concerning Weyl, shear and gradients are not an estimate of the homogeneous scalar-curvature mode. In the irrotational region, [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391)'s regional proof additionally controls the ordered spatial shear derivative at order $`\epsilon`$ (see Eqs. (13)–(14) and the irrotational simplification). Together with its density-gradient and expansion-gradient bounds, and the bounded photon energy budget, differentiating the scalar Gauss relation gives

```math
D_a R^{(3)}
=2\kappa D_a\rho-12H D_aH+2\sigma^{bc}D_a\sigma_{bc}
=O(\epsilon H_*^3).
```

This is a conditional *derived* gradient estimate for the hypersurface scalar, not a new statement in [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) or an amplitude bound. The normalised gradient also involves $`R^{(3)}D_aH/H^3`$; if $`\mathcal K`$ is independently bounded, it is controlled. Neither conclusion fixes the integration constant corresponding to homogeneous RW curvature. For a rotating congruence a different covariant projected-curvature definition is required, with appropriate constraints; no orthogonal foliation is assumed. In the coarse-graining problem, distinguish the observationally fitted curvature of the effective model from local curvature and unresolved correlations.

The signed near-flat control is a family at the stamped Planck densities, holding $`\Omega_{m0},\Omega_{r0}`$ fixed and setting $`\Omega_{k0}=\delta`$, $`\Omega_{\Lambda0}=1-\Omega_{m0}-\Omega_{r0}-\delta`$. For $`B(N)=\Omega_{m0}e^{-3N}+\Omega_{r0}e^{-4N}+\Omega_{\Lambda0}^{\rm flat}`$,

```math
\Omega_k(N;\delta)=\frac{\delta e^{-2N}}{B(N)+\delta(e^{-2N}-1)}.
```

The signed expression is valid only where the Friedmann denominator is positive. The v0.5.0 signed reference and numerical validation certify this domain over the finite interval; see Sec. 6.5. Negative $`\Omega_k`$ denotes positively curved geometry. The nonnegative P1/P2 simplex remains unchanged. The signed companion figure isolates curvature sensitivity before Stage D attempts coupled geometric smallness.

### 4.7 Stage D1: exact transverse state and consistency contract

The [Stage D1 contract](STAGE-D-CONTRACT.md) specifies the geodesic dust-frame Einstein–Liouville variables, evolution and constraints with the source corrections in [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391); its exact curvature equation supplies the irrotational extension of Sec. 4.6,

```math
\mathcal K'=2q\mathcal K+\frac{\sigma^{ab} S_{ab}^{(3)}+\kappa\,D^a q_a}{3H^3}.
```

The additional terms couple the scalar-curvature budget to transverse geometry and flux gradients. With the almost-EGS hypotheses already controlled, the shear source is second order and the flux divergence can be first order; their propagation cannot be inferred from the FL curvature equation. The contract also states fractional gradient propagation, independent redshift and inverse/absorption budgets, and their limitations.

The first exact invariant test proposed is spatially flat homogeneous axisymmetric Bianchi I, with reflection-symmetric free photons represented by the conserved Killing momenta rather than a finite multipole truncation. Twelve manufactured angular jets, 21 rational zonal shear tests, symbolic curvature and Hamiltonian/electric-Weyl identities and fifteen homogeneous initial states pass. See [D1 report](../diagnostics/D1-checks.txt). D1 is accepted; D2 performs the restricted exact kinetic quadrature and constrained evolution below. D3 retains the general regional problem.

### 4.8 Stage D2: exact transverse trajectories

The [D2 supplement](STAGE-D2-BIANCHI-I.md) gives the exact collisionless characteristic integrals in both initial Killing-momentum and current angular coordinates, two independently evolved ODE forms and the full verification. F4 displays the present reference and a radiation-rich early collisionless **toy**, not real pre-decoupling dynamics. For the normalised shear eigenvalue $`S=s/H`$ and axial brightness moment $`P=P_{zz}`$, the exact local flow is $`S'=(q-2)S+3\Omega_rP`$, $`P'=-M_0 S`$ with the full fourth moment in $`M_0`$. The homogeneous tangent on FL has matrix with rows $`(q_{\rm FL}-2,3\Omega_r)`$ and $`(-8/15,0)`$, checked independently by centred sensitivities. This connects the radiation/shear dynamics to the FL vertices without taking the linearisation as a closure.

![F4 — signed transverse histories](../figures/Bianchi-I-transverse-panel.png)

[Fig. 4](../README.md#f4--exact-axisymmetric-bianchi-i-trajectories). The dashed trajectories develop shear from a photon quadrupole, whereas the solid trajectories develop a quadrupole from shear. In the [coupled shear and radiation equations](STAGE-D2-BIANCHI-I.md#1-exact-reduction-and-angular-closure), $`S'=3\Omega_rP`$ at $`S=0`$ and $`P'=-8S/15`$ for initially isotropic radiation. Either departure can drive the other away from the FL subset.

Fig. 4. Signed inputs and two separately anchored ensembles; the finite model is spatially flat and homogeneous. The present backward sample can leave the smallness region while the forward geometry decays and photon anisotropy persists. The toy clarifies stronger radiation coupling without implying pre-decoupling physics. [D2 report](../diagnostics/D2-checks.txt). No regional almost-EGS propagation theorem claimed.

## 5. P1 first-principles figure

![F1: exact FLRW invariant geometry and trajectories](../figures/FLRW-baseline-panel.png)

[Fig. 1](../README.md#f1--flrw-from-first-principles). The [density equations](README.md#31-matter-model-and-autonomous-system) make every face in (a) invariant because $`x_i'=(\bar n-n_i)x_i`$. For positive vacuum density the expanding orbits in (b) approach de Sitter as matter and radiation dilute. This establishes attraction within the displayed FL sector. It leaves the stability of transverse shear and radiation modes to be determined.

The two panels share the same camera, axes and equilibrium labels. Muted edges show the invariant geometry. The highlighted trajectories show selected solutions of the FL equations.

[Geometry (PNG)](../figures/P1-geometry.png) and [flow (PNG)](../figures/P1-flow.png) also have one-page PDF counterparts.

- Fig. 1(a): the fourth vertex K is the origin in density coordinates $`(\Omega_m,\Omega_r,\Omega_\Lambda)`$. The blue face is flat ($`\Omega_k=0`$); grey edges are exact invariant connections. Arrows point towards increasing $`N`$.
- Fig. 1(b): dashed blue Planck-normalised flat trajectory, teal open trajectory, ochre more curvature-dominated trajectory. Squares mark $`N=0`$; this is today for the Planck-normalised curve only. All three histories start close to R and approach D over the displayed interval. They do not pass through intermediate equilibria.

For these histories, sampled on $`-12\le N\le6`$, maximum matter fractions are approximately 0.997, 0.934 and 0.848, and maximum curvature fractions 0, 0.536 and 0.809. The saddle-to-saddle edge skeleton is not a generic interior orbit. The plots are orthographic projections; projected near-coincidences do not imply intersections. The camera and translucent faces are provisional; a barycentric embedding or interactive camera may help later.

### Planck-normalised control

The existing histories use the photon-only [CMBR v1.7.0 PLANCK_MODEL](https://github.com/timgebbie/frame-covariant-cmb-reproducibility/blob/9c87471e930c0da0f4bce37f7b2bcafad14109a4/functions/background/flrw.py) (blob b844e8d1668eb08112f51e6688e46aeb4621375f), with the [reference stamp](https://github.com/timgebbie/frame-covariant-cmb-reproducibility/blob/9c87471e930c0da0f4bce37f7b2bcafad14109a4/reference/REFERENCE-STAMP-v1.2.0.md). The Planck 2018 VI parameters are $`h=0.6736`$, $`\Omega_bh^2=0.02237`$, $`\Omega_ch^2=0.1200`$, $`T_0=2.7255`$ K. The photon density is derived from the Stefan–Boltzmann constant and critical density: $`\Omega_\gamma h^2=2.4729750\times10^{-5}`$. Thus $`x_0=(0.3137721027,0.00005450240,0,0.6861733949)`$ and the photon-only equality occurs at $`z=5756.03`$. The original comparison explicitly disables all neutrinos. This is a precise match to the related project, not an exact reconstruction of the full Planck neutrino-inclusive cosmology. The other two histories are schematic open models. See [the background record](../source/README.md#background-reference-record) for the later neutrino-inclusive model.

## 6. Verification results

The file [diagnostics/P1-checks.txt](../diagnostics/P1-checks.txt) records the actual checks, including constraint propagation, reduced ODE, four faces, GE single-fluid reductions, spectra, six edges, monotonicity, analytic support and finite-difference derivative comparison.

| Check | Maximum measured error |
|---|---:|
| Exact density constraint | 3.66e−15 |
| Analytic RHS/reduced RHS comparison | 7.33e−15 |
| Central finite-difference vs RHS | 3.25e−10 |
| Short numerical integration vs exact densities | 2.184e−11 |
| Short numerical constraint drift | 8.882e−16 |
| Short numerical relative H/H0 error | 1.739e−11 |

The smoke test independently evolves all four raw density components plus $`H/H_0`$ using DOP853, tolerances 1e−11 and 1e−13 over $`N=0\to\pm3`$ for each selected history. No projection onto the simplex. F1 uses analytic trajectories. P2 extends this evidence below.

### 6.1 P2: independent dimensional evolution

Set $`E=H/H_0`$ on the expanding branch, and introduce dimensionless **unnormalised** contributions $`u_i`$ with $`u_i(0)=x_i(0)`$, namely

```math
u_m=\frac{\rho_m}{\rho_{\rm crit,0}},\quad
u_r=\frac{\rho_r}{\rho_{\rm crit,0}},\quad
u_k=\frac{-Kc^2/a^2}{H_0^2},\quad
u_\Lambda=\frac{\Lambda c^2}{3H_0^2},
\quad
\rho_{\rm crit,0}=\frac{3H_0^2}{8\pi G}.
```

Here $`\rho_m,\rho_r`$ are mass-equivalent densities in SI, $`K/a^2`$ is the spatial-curvature scale, and $`u_k,u_\Lambda`$ are effective density contributions, not material fluids. The equations follow from separate conservation, the curvature law, constant $`\Lambda`$, and Raychaudhuri:

```math
u'_i=-n_i u_i,\qquad
(E^2)'=-2E^2-u_m-2u_r+2u_\Lambda.
```

The Friedmann relation is a separate constraint $`E^2=\sum_i u_i`$; it is not used to derive the numerically advanced $`E^2`$. Its defect $`D=E^2-\sum_i u_i`$ satisfies $`D'=-2D`$.

During the P2 pilot a single absolute tolerance for an unscaled $`E^2`$ caused an ill-resolved relative error, particularly as $`E^2=e^{-4N}`$ approaches zero in the radiation-only solution. For each initial support and each integration direction, select a constant $`b=\max(n_i:x_{i0}>0)`$ for $`N<0`$ and $`b=\min(n_i:x_{i0}>0)`$ for $`N>0`$. Evolve

```math
w_i=e^{bN}u_i,\qquad Y=e^{bN}E^2,\qquad
w_i'=(b-n_i)w_i,
```

```math
Y'=(b-2)Y-w_m-2w_r+2w_\Lambda.
```

The scale is selected from support and the integration direction, not from the exact trajectory or the Friedmann sum. All five variables evolve, and the scaled constraint defect obeys $`(Y-\sum_i w_i)'=(b-2)(Y-\sum_i w_i)`$. On the finite prescribed interval the inverse scaling reconstructs SI densities and $`H^2`$: $`H^2=H_0^2 e^{-bN}Y`$ and $`\rho_i^{\rm eff}=\rho_{\rm crit,0}e^{-bN}w_i`$. Compute the independent dimensionless constraint residual

```math
\mathcal R_F=\frac{H^2-(8\pi G/3)\sum_i\rho_i^{\rm eff}}
{H_{\rm exact}^2}.
```

The input unit scale is $`H_0=67.36\,{\rm km\,s^{-1}\,Mpc^{-1}}`$ (or $`2.18298892937\times10^{-18}\,{\rm s^{-1}}`$), giving $`\rho_{\rm crit,0}=8.52273015109\times10^{-27}\,{\rm kg\,m^{-3}}`$. For nonflat illustrations this is a common arbitrary unit scale only.

### 6.2 P2: unconstrained normalised evolution and error interpretation

Independently evolve all four raw fractions $`x'_i=(\bar n-n_i)x_i`$ and $`\ell'=-\bar n/2`$ with $`\ell=\ln(H/H_0)`$. This is identical to the accepted density dynamics on the constraint surface; no fraction is derived from the other three, clipped or renormalised at any step. The logarithmic Hubble variable avoids testing tiny absolute $`H`$ values directly. The component absolute tolerances are deliberately small on the finite interval to permit comparisons of occupied components even when their fractions are very small. Zero-support faces are checked for exact numerical preservation.

For the unconstrained extension $`C=\sum_i x_i-1`$ satisfies $`C'=\bar n C`$. Along an exact expanding trajectory the normal amplification factor between epochs is $`\exp(\int\bar n\,{\rm d}N)=H(N_0)^2/H(N)^2`$. For matter/radiation edges evolving towards small $`H`$ in positive $`N`$, roundoff defects may therefore be amplified. This is a real numerical conditioning issue for the chosen off-constraint extension, not a physical transverse instability or evidence of constraint violation by the exact solution. The P2 calculation deliberately keeps this diagnostic visible. Tighter solver tolerances reduce the physical reconstruction errors substantially, but raw normalisation errors are not monotonically ordered once roundoff dominates.

### 6.3 P2: results

Test five initial histories, all four vertices and six edge midpoints; each is integrated from $`N=0`$ to $`-12`$ and $`+6`$ in four solver settings. Each solver result is independently checked against the exact analytic orbit, including the small nonzero components, positive domain, constraint defect, deceleration monotonicity and bracketed acceleration transitions. All 120 directional runs pass the declared gates in [config/p2.json](../config/p2.json).

| Solver | Maximum raw density error | Maximum raw drift | Maximum relative physical $`H^2`$ error | Maximum $`\lvert\mathcal R_F\rvert`$ |
|---|---:|---:|---:|---:|
| DOP853 standard | $`9.3794\times10^{-8}`$ | $`9.4026\times10^{-8}`$ | $`1.2204\times10^{-10}`$ | $`6.8288\times10^{-14}`$ |
| DOP853 tight | $`5.7857\times10^{-8}`$ | $`5.8001\times10^{-8}`$ | $`1.4080\times10^{-12}`$ | $`1.3370\times10^{-13}`$ |
| RK45 tight | $`1.5882\times10^{-8}`$ | $`1.5922\times10^{-8}`$ | $`3.0065\times10^{-13}`$ | $`3.0736\times10^{-13}`$ |
| DOP853 roundoff stress | $`7.0783\times10^{-8}`$ | $`7.0958\times10^{-8}`$ | $`6.6058\times10^{-14}`$ | $`6.6235\times10^{-14}`$ |

The largest raw drift occurs on the matter/radiation edge towards positive $`N`$. The largest relative physical density error for occupied components is $`8.20\times10^{-8}`$; no originally zero component becomes nonzero and no active component loses positivity. The former pilot had a worst physical $`H^2`$ relative error $`3.9376\times10^{-4}`$, now reduced to $`1.2204\times10^{-10}`$ across the P2 sweep. The original pilot remains [recorded](../diagnostics/P2-pilot.csv). The [case table](../diagnostics/P2-cases.csv), [worst-case locations and sensitivity](../diagnostics/P2-summary.csv) and [raw/physical histories in SI](../outputs/P2-histories.csv) give the evidence and should be consulted instead of inferring convergence from plots. This is bounded finite-interval verification against the exact reference, not a uniform convergence theorem.

### 6.4 F2 — density and deceleration histories

![F2: density and deceleration histories](../figures/FLRW-history-panel.png)

[Fig. 2](../README.md#f2--density-and-acceleration-histories). In each column the sign change of $`q`$ occurs when the vacuum fraction overtakes $`\Omega_m/2+\Omega_r`$ in the [Raychaudhuri equation](README.md#31-matter-model-and-autonomous-system). The Planck-normalised example already accelerates with constant $`\Lambda`$, so this transition alone cannot distinguish an additional source of acceleration.

Fig. 2 displays exact density and $`q`$ curves with raw DOP853-tight numerical samples. Since $`q'=-\mathrm{Var}_x(n)/2`$ on the nonnegative simplex, $`q`$ decreases along a nontrivial trajectory. The open and curvature-dominated illustrative models show a finite curvature peak at the acceleration transition, as expected from $`\Omega_k'=2q\Omega_k`$. The exact transition epochs are $`N_{\rm acc}=-0.491681`$, $`-0.365613`$, and $`-0.229878`$ respectively for the three main cases. The first translates to $`z_{\rm acc}=0.635062`$ relative to the Planck-projected present epoch. The other reference epochs are arbitrary and their transitions are not observational determinations. P2 stays within the expanding flat/open sector; the independent signed control is given in Sec. 6.5.

### 6.5 Signed near-flatness validation

Define $`m=\Omega_{m0}`$, $`r=\Omega_{r0}`$, $`L=\Omega_{\Lambda0}^{\rm flat}`$ and $`a=e^N`$ in the Planck-projected reference. All runs have the same $`H_0`$, $`m`$ and $`r`$, with $`\Omega_{k0}=\delta`$ and $`\Omega_{\Lambda0}=L-\delta`$. The four dilution terms are $`(ma^{-3},ra^{-4},\delta a^{-2},L-\delta)`$, and

```math
E^2(N;\delta)=B(N)+\delta A(N),\quad B=ma^{-3}+ra^{-4}+L,\quad A=a^{-2}-1.
```

Normalisation by $`E^2>0`$ gives each signed density. This is an exact one-parameter FL family, not a posterior conditioned on curvature or a transverse perturbation of FLRW. The negative curvature *density* corresponds to positive spatial curvature.

**Expanding domain.** On the prescribed interval $`-12\le N\le6`$ the denominator condition is equivalent to

```math
P(a)=a^4E^2=r+ma+La^4+\delta a^2(1-a^2)>0.
```

For $`a<1`$, positivity requires $`\delta>-(r+ma+La^4)/[a^2(1-a^2)]`$ at every $`a`$; for $`a>1`$ it requires $`\delta<(r+ma+La^4)/[a^2(a^2-1)]`$. At $`a=1`$ the constraint is automatic. The derivative of the first positive ratio has the sign of

```math
2La^4+3ma^3+4ra^2-ma-2r.
```

Its coefficients have one sign change, the polynomial is negative at zero and positive at one, and thus it has a unique positive root below one. The minimum on the past interval is attained at the root (or the appropriate interval endpoint if the root lies outside). The derivative of the future ratio has the opposite sign, so its minimum occurs at the upper endpoint. This yields the strict denominator-positive interval

```math
-1.04888390606<\delta<0.686177615726
```

with boundary zeros at $`N=-0.8008341542`$ and $`N=6`$, respectively. The additional matter-model restriction $`L-\delta>0`$ reduces the upper bound to $`L=0.6861733949262446`$. These are mathematical bounds for this finite family, **not observational curvature bounds**. Numerical guards reject the boundary and unresolved near-boundary cases; no calculation crosses a zero of $`H`$. All nine chosen offsets $`0,\pm0.002,\pm0.001,\pm0.0005,\pm0.00025`$ have minimum $`E^2\ge0.68417`$ on the interval.

**Acceleration and sensitivity.** With $`C=\tfrac12ma^{-3}+ra^{-4}-L`$, the exact deceleration is

```math
q(N;\delta)=\frac{C(N)+\delta}{B(N)+\delta A(N)}.
```

The numerator is strictly decreasing, giving at most one $`q=0`$ crossing and exactly one for the nine models here. The signed curvature extrema then follow from $`\Omega_k'=2q\Omega_k`$; the nonnegative-sector variance sign argument for monotonic $`q`$ does not hold with signed $`x_i`$. In particular, at late times the largest closed offset has $`q+1\simeq-7.44\times10^{-9}`$ at $`N=6`$, a geometrical effect of the signed curvature term in the FL equations, not phantom matter. We do not assume monotonic $`H`$ or extend the numerical domain.

Writing $`q_0=C/B`$, the exact flat-reference derivatives are

```math
\left.\partial_\delta\Omega_k\right|_0=\frac{a^{-2}}{B},\qquad
\left.\partial_\delta q\right|_0=\frac{1-q_0 A}{B},\qquad
\left.\partial_\delta(E^2/B)\right|_0=\frac{A}{B}.
```

Implicit differentiation at the acceleration crossing yields

```math
N_{\rm acc}'(0)=
\frac{1}{\frac32 m e^{-3N_{\rm acc}(0)}+4r e^{-4N_{\rm acc}(0)}}=0.485693951326.
```

The maximum of the curvature derivative is 1.29887002059. The quadratic convergence of centred derivative errors is checked as the offset halves; $`E^2/B`$ is affine in $`\delta`$ to roundoff. Here $`h`$ in the sensitivity figure denotes the offset step, not the reduced Hubble parameter.

| Reference offset | $`\Omega_k`$ at extremum | $`z_{\rm acc}`$ |
|---:|---:|---:|
| −0.002 | −0.0026021534 | 0.63664905 |
| 0 | 0 | 0.63506231 |
| +0.002 | +0.0025937041 | 0.63347249 |

Thus the peak normalised magnitude is approximately 30% above its present value in this example, and the maximum relative $`E^2`$ response is 0.2915%. A present curvature budget is not by itself a uniform regional or historical bound.

**Verification.** Use the same two independent P2 systems (raw normalised and exponentially scaled physical variables), extended by a guarded signed reference. Preserve the sign and exact zero support without clipping or projection. Each of 72 cases (nine offsets, two directions, four DOP853/RK45 settings) comprises two integrations. Across all cases:

| Metric | Maximum absolute or relative error |
|---|---:|
| Raw density (absolute) | 9.3654e−11 |
| Raw normalised constraint drift | 1.7764e−15 |
| Active density relative error | 6.7502e−10 |
| Independently integrated physical $`H^2`$ relative error | 1.2204e−10 |
| Physical Friedmann residual (relative) | 2.6556e−15 |
| Deceleration (absolute) | 1.4035e−10 |
| Acceleration epoch (absolute in $`N`$) | 6.3516e−11 |
| Signed curvature extremum (absolute) | 1.2998e−13 |

The flat reference agrees with P1 at $`6.9944\times10^{-15}`$ maximum absolute error. All declared gates pass. The largest curvature derivative error decreases from $`4.4254\times10^{-6}`$ at $`h=0.002`$ to $`6.9147\times10^{-8}`$ at $`h=0.00025`$; the corresponding $`q`$ and acceleration-epoch derivative errors decrease from $`1.8395\times10^{-6}`$ and $`1.3755\times10^{-6}`$ to $`2.8743\times10^{-8}`$ and $`2.1493\times10^{-8}`$. This verifies the leading sensitivity for this family, not a general perturbative expansion of the exact field equations.

![F3 — signed near-flat FLRW response](../figures/FLRW-near-flat-panel.png)

[Fig. 3](../README.md#f3--signed-near-flatness-within-flrw). Both signs of the curvature offset in (a) reach their largest magnitude at the acceleration transition because the [curvature evolution law](README.md#31-matter-model-and-autonomous-system) gives $`\Omega_k'=2q\Omega_k`$. The [signed family](README.md#65-signed-near-flatness-validation) stays exactly FL throughout. Near-flatness thus constrains the reference orbit independently of the almost-EGS bounds.

Fig. 3 displays the signed reference and selected numerical samples, flat-reference differences, and centred sensitivity convergence. See [configuration](../config/near-flat.json), [checks](../diagnostics/near-flat-checks.txt), [per-case evidence](../diagnostics/near-flat-cases.csv), [summary](../diagnostics/near-flat-summary.csv), [model extrema](../diagnostics/near-flat-models.csv) and [derivatives](../diagnostics/near-flat-sensitivity.csv). The [history data](../outputs/near-flat-histories.csv) includes the independently evolved raw and physical states.

Near-flatness within the exact FL set and almost-RW geometry remain distinct. [D1](STAGE-D-CONTRACT.md) specifies the transverse state and constraints. Do not equate $`\delta`$ with [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391)'s almost-EGS smallness parameter. The scalar Gauss relation in Sec. 4.6 provides the future regional curvature budget; its evolution with the other geometric controls is not established here.

## 7. Reproduction

Follow the [reference build](../BUILD.md#reference-build) from a clean checkout with CPython 3.12.16 and the [locked dependencies](../requirements-lock.txt). Check the manifest before and after running `python scripts/reproduce.py`. The verifier regenerates all 156 files in temporary storage, including the [mixed dipole comparisons](../diagnostics/E6-comparison.csv) and [Fig. 24](../figures/Mixed-dipole-panel.pdf). The [individual commands](../BUILD.md#individual-steps) write in place. Use a disposable copy for those steps.

## 8. Spatial radiation and geometry

[D3](STAGE-D3-REGIONAL.md) preserves FL stress by azimuthal cancellation. [D4](STAGE-D4-PLANE.md) instead initialises a quadrupole with nonzero pressure gradient and traces its geometric response through the sourced curvature identity.

[D5](STAGE-D5-REGULARITY.md) compares selected ordered derivatives and the geodesic vorticity transport law. The [audit](../AUDIT.md) maps these checks to the almost-EGS hypotheses.

[D6](STAGE-D6-VECTOR.md) gives tilted data and the first variation with radiation feedback. The [ordered inventory](../diagnostics/D6-words.csv) records the remaining nonlinear gaps.

## 9. Continuity

The P1 crosswalk uses MGE Eqs. (6)–(7) for conservation and Raychaudhuri and GE Eq. (2.2) for the Gauss constraint; the GE single-fluid equations (2.7), (2.10)–(2.13) are checked under the stated sign translation. The analytic trajectories do not demonstrate stability of the full system. P2 finite-interval validation and dimensional reconstruction are accepted. The signed near-flatness control is accepted. D1 exact transverse formulation and initial consistency checks are accepted. D2 restricted transverse trajectories are accepted. General regional propagation, scale-flow and an independently motivated late-time trace-free source remain future work. See [NEXT.md](../NEXT.md).

[D7](STAGE-D7-STRETCH.md) separates exact propagation, regional bounds and the two-mode response along dust worldlines.

[D8](STAGE-D8-ABSORPTION.md) gives the exact dust-frame constraint transport, an ordered second derivative estimate and the scope of the almost-EGS comparison test.

[D9](STAGE-D9-OCTOPOLE.md) derives the exact octopole equation and a conditional estimate for ordered derivatives. The [free-streaming test](../figures/Octopole-panel.png) distinguishes boundedness from smallness.

[D10](STAGE-D10-CHARACTERISTICS.md) gives a sufficient estimate directly on the photon sky. [Fig. 12](../figures/Characteristics-panel.png) compares transport from a curved entry section with the exact octopole response while the fourth moment remains finite.

[D11](STAGE-D11-VARIATION.md) derives the projected first variation of a photon path and its redshift. [Fig. 13](../figures/Variation-panel.png) displays the motion of the entry event and the effect of a direction-dependent sky map.

[D12](STAGE-D12-SECOND.md) differentiates the position, projected direction and redshift a second time. [Fig. 14](../figures/Second-panel.png) compares the moving entry correction and the effect of derivative order with independent ray intersections.

[D13](STAGE-D13-THIRD.md) derives the ordered third variations and audits the radiation hypotheses. [Fig. 15](../figures/Third-panel.png) shows the redshift derivative and a family of small directional residuals with different derivative bounds.

[D14](STAGE-D14-RESIDUAL.md) gives the shear bound implicit in the regional residual hypothesis. [Fig. 16](../figures/Residual-panel.png) separates the effect of neglecting angular transport from the orientation dependence of the rotation term.

[D15](STAGE-D15-LOG-BRIGHTNESS.md) compares the centred log brightness and the ordinary normalised moments. [Fig. 17](../figures/Log-brightness-panel.png) shows loss of two log shear modes for a positive cubic sky and the generation of quadrupoles from a fourth harmonic.

[D16](STAGE-D16-LOG-RANKS.md) recovers the shear modes missed by the log quadrupole. [Fig. 18](../figures/Log-ranks-panel.png) shows the rank contributions and sharp uniform bounds for the cubic sky.

## D17 — Matched states

[D17](STAGE-D17-STATE-COMPARISON.md) compares existing solutions at the present reference. The [four sites](../outputs/D17-sites.csv) show where a projection loses spatial information. The replay retains the sampled radiation field and physical stretches for later scale comparisons.

## D18 — Conditional regional bounds

[D18](STAGE-D18-BOUNDS.md) counts the almost-EGS diagnostics and derives a finite-time estimate in the D4 sector using stronger initial data. The [replay](../outputs/D18-replay.csv) checks two formulations independently of the continuous estimate.

## D19 — Linked views of the same solution

[Fig. 19](../figures/AlmostFLRW-Linked-Views.pdf) compares the Planck-normalised reference, signed shear and radiation fraction. [D19](STAGE-D19-LINKED-VIEWS.md) derives the two initial responses and relates the extrema and nodes to the almost-EGS bounds. The [signed period](../outputs/D19-views.csv) retains the gradient and dipole omitted by the figure.

## E1 — Physical resolution of the radiation momentum balance

[Fig. 20](../figures/Proper-window-panel.pdf) compares two proper lengths at the same events. [E1](STAGE-E1-PROPER-WINDOWS.md) derives the stress covariance and the change in the flux rate when the window boundaries move through the dust. The [checks](../diagnostics/E1-checks.txt) retain the numerical limits on the constraint comparison.

## E2 — Prediction and the radiation bounds

[Fig. 21](../figures/Window-prediction-panel.pdf) follows the [E1 comparison](STAGE-E1-PROPER-WINDOWS.md). Two distinct phases give identical means across the whole circle and opposite initial flux rates. [The calculation](STAGE-E2-WINDOW-PREDICTION.md) explains why neighbouring widths help and how the area responds. The [inventory](../diagnostics/E2-inventory.csv) separates nine sampled radiation norms from the 36 unassessed higher derivatives and the additional assumptions of [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391). The regional estimate and evolution of an enlarged state are open.

## E3 — Evolution of the flux response

[Fig. 22](../figures/Width-evolution-panel.pdf) follows a marked worldline through two stress phases. The [width balance](STAGE-E3-WIDTH-EVOLUTION.md) explains why the two initial flux responses agree yet their rates differ. The second time derivative of the normalised dipole changes sign. Its magnitude on the pair is unchanged.

## E4 — The octopole contribution to the stress response

[Fig. 23](../figures/Stress-response-panel.pdf) follows the stress response at an initial octopole node and the third dipole derivative at a crest. The [derivation](STAGE-E4-STRESS-RESPONSE.md) relates the latter to a spatial derivative of the unaveraged octopole. The bound applies at the anchor in this class.

## E5 — The resolved dipole at fixed proper length

The [interval estimate](STAGE-E5-RESOLVED-DIPOLE.md) controls the third time derivative of the longitudinal dipole from stronger initial data. [The two windows](../README.md#does-the-bound-persist) give different signs on the same dust worldline. The [numerical checks](../diagnostics/E5-bounds.csv) follow their moving ends and compare two ways of integrating the radiation moments.

## E6 — Mixed derivatives at a dipole node

The [momentum constraint](STAGE-E6-MIXED-DIPOLE.md#3-equal-means-and-opposite-mixed-derivatives) relates the gradient of the resolved dipole rate to a second derivative of the dust expansion for the initial data of [Fig. 24](../README.md#f24--what-a-vanishing-dipole-can-conceal). A vanishing first derivative of the expansion at the node leaves this information free. The [interval estimate](STAGE-E6-MIXED-DIPOLE.md#5-finite-time-control) uses the stronger D18 initial norm. See the [numerical comparisons](FIGURE-EVIDENCE.md#fig-24).

## E7 — Which bounds survive, and which way does the state move?

The [two-length proof](STAGE-E7-PROJECTION.md#2-resolution-and-the-physical-connection) controls every ordered radiation norm under the strong D18 data. The [linked views](STAGE-E7-PROJECTION.md#4-which-velocity-changes-in-the-linked-views) distinguish a local quadrupole rate from a resolved shear rate. Both examples admit different tangents at a common projected point. The [algebraic check](../scripts/verify_projection.py) uses the initial angular transport equation and the archived E2 and E6 data.

## Edition history

| Supplement | Record |
|---|---|
| v0.31.0 and v0.30.0 | E7 at v1.11.0 and E6 at v1.10.0 remain under review. The [v1.10.1 maintenance patch](../AUDIT.md#maintenance-review) preserved the derivations. |
| v0.29.0 to v0.25.0 | E5, E4, E3, E2 and E1 accepted in editions v0.29.0, v0.28.0, v0.27.0, v0.26.0 and v0.25.0 respectively. |
| v0.24.0 to v0.20.0 | D19, D18, D17, D16 and D15 accepted in editions v0.24.0, v0.23.0, v0.22.0, v0.21.0 and v0.20.0 respectively. |
| v0.19.0 to v0.14.0 | D14, D13, D12, D11, D10 and D9 accepted in editions v0.19.0, v0.18.0, v0.17.0, v0.16.0, v0.15.0 and v0.14.0 respectively. The [version reconciliation](../AUDIT.md#version-reconciliation) concerns project labels. |
| v0.13.0 | Fixed with the v1.0.0 release. |

The P1 and P2 derivations and their evidence are retained. Sec. 6.5 gives the signed control. [D1](STAGE-D-CONTRACT.md) specifies the data and constraints, [D2](STAGE-D2-BIANCHI-I.md) gives the homogeneous trajectory and [D3](STAGE-D3-REGIONAL.md) tests regional control. General closure remains open.
