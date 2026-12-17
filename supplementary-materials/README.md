# Supplementary materials — Almost-FLRW dynamical systems

**Edition:** v0.3.3 · 17 December 2026 · P1 baseline. This consolidates the attached P1 notes and scientific plan; the subsequent parts are research directions, not completed results.

## 1. Scope

The exact 1+3 covariant Einstein–matter equations define the physical starting point. The initial computation is an exact FLRW restriction, not a perturbative truncation. The figures describe its invariant density sector and give a reference against which transverse departures may later be investigated.

### Geometry versus dynamics

Adopt the RW/FL distinction of the [CMBR supplementary conventions](https://github.com/timgebbie/frame-covariant-cmb-reproducibility/blob/main/supplementary-materials/part-II-physics/scope/conventions.tex): RW is the homogeneous and isotropic spatial geometry without the field equations; FL is its Einstein–matter dynamics. The exact EGS geometric conclusion is RW; in the stipulated Einstein–Liouville class the field equations also impose FL dynamics. Almost-RW control, almost-FL evolution and near-flatness are three distinct questions. The exact reductions below use the field equations; the future effective theory must justify not only a RW-like geometry but also its effective Friedmann and Raychaudhuri equations.

## 2. Source hierarchy and conventions

Three frozen source PDFs are supplied in the private archive’s `source/`; their hashes are recorded in `source/SHA256SUMS`.

| Source | Role and required use |
|---|---|
| R. Maartens, T. Gebbie and G. F. R. Ellis (1999), *Cosmic microwave background anisotropies: Nonlinear dynamics*, Phys. Rev. D **59**, 083506. `PhysRevD.59.083506.pdf` | Foundational exact 1+3 evolution and constraint equations, multifluids and radiation hierarchy. Sec. II, Eqs. (6)–(17), supplies the covariant starting point; relevant multifluid/kinetic equations must be checked before any transverse implementation. |
| M. Goliath and G. F. R. Ellis (1999), *Homogeneous cosmologies with a cosmological constant*, Phys. Rev. D **60**, 023502. `PhysRevD.60.023502.pdf` | Sec. II, Eqs. (2.2)–(2.13), is the single-barotropic-fluid FLRW reference; Eqs. (2.14)–(2.20) and Figs. 1–2 delimit the later compact closed-model extension. Sec. II B warns about projections in multicomponent models. |
| T. Gebbie (5 December 2026), *Nonlinear almost-Ehlers–Geren–Sachs limits*, preprint v1.0.0. `Paper5-Almost-EGS-v1.0.0.pdf` | The scientific bridge to transverse geometry: exact brightness hierarchy (Sec. II), finite-amplitude shear coercivity and the regional almost-ETM-type theorem (Sec. III), angular-rank/tail limitations (Sec. IV), trace-free conserved-source equivalence (Sec. V), observational interface and counterexamples (Sec. VI), explicit envelopes and source-convention corrections (Apps. A–C). |

The preprint is included unchanged as a working research source, not treated as independently certified. Its conditional results are to be used with their hypotheses and checked at the relevant future stage. In particular, its App. C identifies a signed Weyl-divergence correction to MGE Eq. (16), and App. A identifies radiation shear-coefficient corrections; do not silently copy the older printed expressions into a new exact implementation or describe these as published errata. Audit the convention translation and derivations before using them. This is not a revision of the preprint itself.

Use the physical dust congruence in the conserved dust–photon branch, signature $(-+++)$, $H=\Theta/3$, $c=1$, and $\kappa=8\pi G$. The FLRW baseline sets $\kappa=1$; restore it explicitly in density-gradient diagnostics in Stage D. Distinguish MGE's expansion, shear, rotation, Weyl and projected-derivative conventions, GE's curvature sign and normalisation, and the preprint's physical brightness moments. Record a short equation/convention crosswalk during Stage A, not a separate governance exercise.

The three supplied scientific source versions remain frozen. Dunsby et al. is a visual reference only.

## 3. Exact FLRW baseline

### 3.1 Matter model and autonomous system

Use a common FLRW velocity, separately conserved pressureless matter $\rho_m$ and exactly isotropic collisionless photon radiation $\rho_r$, with $p_r=\rho_r/3$, and a constant $\Lambda>0$ for the interior models. This is the exact two-fluid extension of the single constant-$\gamma$ perfect-fluid system in GE Sec. II, not a perturbation or an attribution of the two-fluid equations to that paper.

In units $\kappa=c=1$,

$$
H^2=\frac{\rho_m+\rho_r+\Lambda}{3}-\frac{k}{a^2},
\qquad
\dot\rho_m=-3H\rho_m,
\qquad
\dot\rho_r=-4H\rho_r.
$$

Take $H>0$, $N=\ln(a/a_0)$, and $X'=H^{-1}\dot X$. Define

$$
\Omega_m=\frac{\rho_m}{3H^2},\quad
\Omega_r=\frac{\rho_r}{3H^2},\quad
\Omega_k=-\frac{k}{a^2H^2},\quad
\Omega_\Lambda=\frac{\Lambda}{3H^2}.
$$

With $q=-1-\dot H/H^2$,

$$
1=\Omega_m+\Omega_r+\Omega_k+\Omega_\Lambda,
\qquad q=\tfrac12\Omega_m+\Omega_r-\Omega_\Lambda.
$$

The full constrained density system is

$$
\begin{aligned}
\Omega_m'&=(2q-1)\Omega_m, \\
\Omega_r'&=2(q-1)\Omega_r, \\
\Omega_k'&=2q\Omega_k, \\
\Omega_\Lambda'&=2(1+q)\Omega_\Lambda,
\qquad H'=-(1+q)H.
\end{aligned}
$$

Eliminate $\Omega_k$ to obtain a three-dimensional autonomous system for $(\Omega_m,\Omega_r,\Omega_\Lambda)$. GE's curvature variable is $K=k/(a^2H^2)=-\Omega_k$. On the dust-only and radiation-only matter faces, the equations must reproduce GE's constant-$\gamma$ results for $\gamma=1$ and $4/3$, respectively. The dimensional reconstruction and Friedmann constraint must also be checked using the unnormalised equations.

### 3.2 Exact solutions: primary reference for integration and rendering

Let $i\in\{m,r,k,\Lambda\}$, $(n_m,n_r,n_k,n_\Lambda)=(3,4,2,0)$, and $\bar n=\sum_i n_i\Omega_i=2(1+q)$. Then

$$
\Omega_i'=(\bar n-n_i)\Omega_i,\qquad
\boxed{\Omega_i(N)=
\frac{\Omega_i(N_0)e^{-n_i(N-N_0)}}
{\sum_j\Omega_j(N_0)e^{-n_j(N-N_0)}}.}
$$

For $H(N_0)=H_0>0$,

$$
H(N)=H_0\sqrt{\sum_j\Omega_j(N_0)e^{-n_j(N-N_0)}}.
$$

The exact formula follows from the separate dilution laws and the Friedmann equation. It provides analytic trajectories, directional flow, boundary limits and a reference against which the general-purpose numerical routines can be tested. Use stable scaled exponentials for long integrations. Interior ratios satisfy $\Omega_i/\Omega_j=(\Omega_{i0}/\Omega_{j0})e^{-(n_i-n_j)(N-N_0)}$ for nonzero denominators.

A useful diagnostic is

$$
q'=-\frac12\left(\sum_i n_i^2\Omega_i-\bar n^2\right)\leq0
$$

on the nonnegative simplex. Establish it directly from the ODE and verify that the transition $q=0$ is generally not an invariant surface. The inequality is a property of the specified nonnegative two-fluid density system, not a general monotonicity theorem for almost-FLRW geometries.

### 3.3 Domain, equilibria and invariant sets

The compact simplex $\Delta^3=\{\Omega_i\geq0,\ \sum_i\Omega_i=1\}$ represents the closure of the Hubble-normalised expanding $k\leq0$ sector. The flat face is $\Omega_k=0$; open states have $\Omega_k>0$. All four coordinate faces and their intersections are invariant.

Strictly positive $\Lambda$ at finite $H$ implies $\Omega_\Lambda>0$. The $\Omega_\Lambda=0$ face belongs to the extended state-space closure (or the separate $\Lambda=0$ family); its vertices must not be presented as finite-$H$ states of a model with fixed positive $\Lambda$. Likewise a pure radiation or pure matter vertex is not a finite state with both species positive. For the positive-dust/positive-photon/positive-$\Lambda$ family, boundary points describe asymptotic limits or adjacent model families.

The audit obtained the following Jacobian eigenvalues in the reduced coordinates $(\Omega_m,\Omega_r,\Omega_\Lambda)$. Reproduce them as executable tests in Stage A.

| Equilibrium | Reduced coordinates | Spectrum (in increasing $N$) | Type |
|---|---|---|---|
| Radiation $R$ | (0,1,0) | 1, 2, 4 | source |
| Matter $M$ | (1,0,0) | −1, 1, 3 | saddle |
| Milne $K$ | (0,0,0) | −2, −1, 2 | saddle |
| de Sitter $D$ | (0,0,1) | −4, −3, −2 | sink |

Here $K$ is a vertex label; $K_{\rm GE}$ denotes the source's curvature variable when necessary to avoid ambiguity. The six directed edge heteroclinic connections on the closed simplex are $R\to M$, $R\to K$, $R\to D$, $M\to K$, $M\to D$, $K\to D$. They follow from the exact solution: along an edge the larger dilution exponent dominates in the past, the smaller in the future. All positive interior trajectories have past limit $R$ and future limit $D$, but need not approach both saddles. Do not turn a sequence of possible epochs into a generic orbit visiting intermediate equilibria.

Closed cosmologies ($k>0$) have $\Omega_k<0$ and lie outside this simplex; $H=0$ is singular for Hubble normalisation. The GE compactification $\mathcal D=\sqrt{H^2+k/a^2}$, $Q=H/\mathcal D$ motivates a future closed-sector extension containing turning points and the Einstein static family. It is not part of the first figures. The full two-fluid closed model requires its own derivation, not mere reuse of the single-fluid portrait.

## 4. The link to exact almost-FLRW dynamics

### 4.1 Invariant subset and transverse problem

Let $\mathcal X$ denote a suitably defined constraint-compatible state space for the exact Einstein–Liouville dust–photon system, with a specified physical congruence, spacetime/initial-data setting, regularity and boundary conditions. Let $\mathcal F_{\rm iso}\subset\mathcal X$ be the FLRW family with isotropic collisionless radiation; its density projection is the baseline in Sec. 3. Tangential stability and equilibrium spectra concern evolution **within** that family. They are not a calculation of transverse stability.

Distinguish $\mathcal F_{\rm iso}$ from the potentially broader set $\mathcal F_{\rm geom}$ of geometrically FLRW solutions with FLRW-compatible stress–energy. The preprint's Sec. VI gives an anisotropic higher-rank collisionless distribution compatible with isotropic stress–energy and FLRW geometry. Thus geometric near-FLRW does not necessarily mean proximity to a fully isotropic distribution in a phase-space norm. A nonlinear stability claim must specify its target (geometry, matter fields, distribution, or some combination) and its topology. Do not assume that every higher-rank brightness amplitude vanishes in the geometric target, or that the set of states satisfying the theorem's inequalities is invariant.

Possible transverse geometric diagnostics, in the physical dust frame, are

$$
\frac{|\sigma|}{H},\quad
\frac{|\omega|}{H},\quad
\frac{|E|}{H^2},\quad
\frac{|\mathcal H|}{H^2},\quad
\frac{|D\Theta|}{H^2},\quad
\frac{|D\ln\mu|}{H},\quad
\frac{\kappa |D\rho_m|+\kappa|Dp|}{H^3}.
$$

Here $\mu$ is photon brightness-integrated energy density, $E_{ab}$ and $\mathcal H_{ab}$ denote electric and magnetic Weyl tensors (the preprint uses $H_{ab}$ for magnetic Weyl), $p=\mu/3$, and $A_a=0$ for the chosen separately conserved dust. These quantities are local measures, not a proven distance on $\mathcal X$; metric proximity, higher derivatives and distribution proximity need independent control. Outside the geodesic-dust class the acceleration and additional stresses must be addressed, not dropped.

### 4.2 Paper 5 provides a conditional geometric control mechanism

The preprint's Sec. III supplies a finite-amplitude inverse of the exact covariant brightness hierarchy. Let $v,P,R,U$ denote its physical dipole through fourth-rank moments, $Q=h/3+P$, and $C=Q-vv^{\mathsf T}$. Its reported shear-operator coercivity, Eq. (7), is

$$
s_{\min}(\mathsf M)\ge m=\lambda_{\min}(Q)
\ge \tfrac13-\|P\|_{\rm op}.
$$

For prospective implementation, retain the positivity-normalised brightness $F=4\pi I/\mu$, the exact bolometric monopole (Paper 5 Eq. (4), $A_a=0$)
$$
\dot{\ln\mu}+4H=-D\cdot v-v\cdot D\ln\mu-P:\sigma,
$$
and the real PSTF shear operator of Eq. (5),
$$
(\mathsf M X)_{ab}=\frac{8}{15}X_{ab}+\frac{10}{7}P_{c\langle a}X_{b\rangle c}
-U_{abcd}X^{cd}-P_{ab}(P:X).
$$
Its angular quadratic form is $2\langle |L_eXe|^2\rangle_I+
\mathrm{Var}_I(X:ee)$, with $L_e=h-ee$. Positivity and the directional second moment supply the lower bound above, without setting $U=0$ or assuming $U$ small. The isotropic operator is $8\mathsf I/15$ on the five-dimensional PSTF space; when only $P=0$, the uniform lower bound is $1/3$. These are inverse-condition numbers, not dynamical eigenvalues.

The coupled dipole–quadrupole inverse requires $c_0=\lambda_{\min}(C)>0$, a positive Schur margin $\delta=m-\|B\|\|N\|/c_0>0$ (using the preprint's block symbols), and further redshift and derivative controls. A positive inverse margin bounds shear given the residual; it is not an eigenvalue of the evolution operator and does not itself establish dynamical stability.

The regional theorem (Eq. (12), Sec. III B) uses a **constant** reference scale $H_*>0$ on a connected regular expanding region with $1\le H/H_*\le h_*$. Its hypotheses include:

- Smooth Einstein–Liouville solutions with separately conserved positive dust and collisionless photons.
- Small $v,P,R$ and ordered projected derivatives through order three, uniformly $O(\epsilon)$; bounded $U$ and its ordered derivatives through order two, not necessarily small.
- Bounded $M_\gamma=\sup\kappa\mu/H_*^2$; independent redshift lower bound $d/H_*\ge d_0>0$, where $d=-\dot{\ln\mu}$, and a spatial redshift-derivative bound.
- Bounded second ordered spatial derivative of $\omega/H_*$; positive inverse and absorption margins (the comparison matrix in Eq. (14) has spectral radius below unity).

The result is a conditional $O(\epsilon)$ bound on the geometric diagnostics of Sec. 4.1 (see the explicit envelopes in App. B). The theorem does not assume smallness of all higher angular moments; it also does not infer uniform full-column rotational inversion near isotropy. Sec. IV separates identifiable angular directions, least singular values, angular-tail approximation and derivative budgets. If needed later, compute these margins as diagnostics rather than introducing a truncation with unproved closure.

**Core distinction:** moment restrictions and regularity controls are hypotheses on a spacetime region. They are not consequences of small anisotropy on a single observed sky, and they have not been shown to propagate from initial conditions. The contribution of this project would be to formulate and, where possible, investigate their propagation or failure under the exact constrained dynamics. The theorem's regional bounds are not a global metric-stability theorem.

### 4.3 Proposed stability question and success criteria

Ask whether a stated class of constraint-compatible initial data, with a specified smallness budget, gives a controlled evolution relative to the geometric FLRW subset over a specified interval. A prospective bound would have the form

$$
\mathcal E_{\perp}(t)\le C(t,t_0)\mathcal E_{\perp}(t_0)
$$

for a precisely defined transverse norm or diagnostic functional $\mathcal E_\perp$. This notation is a research target only. It does not define a closed norm or prove such an inequality; a conditional estimate might instead involve additional propagated derivative, redshift and matter budgets.

The formulation must distinguish stability from attraction, finite-time control from future asymptotic claims, and evolution through radiation/matter epochs from late-time de Sitter behaviour. Tangential source/saddle/sink spectra do not settle those questions. Dust growth and potential caustics, loss of redshift or inverse margins, and uncontrolled gradients are possible obstructions. Set the time orientation and admissible interval before any stability claim.

Work initially with the conserved branch; a homogeneous exact FLRW background alone supplies no regional derivative information. Take snapshots of margin and derivative diagnostics only after specifying physical frame, scale, constraints and representation. An observed sky or power spectrum requires a separate map from temperature to brightness (preprint Sec. VI), frame corrections and calibrated regional data/derivative envelopes. No numerical observational bounds are a deliverable of Stages A–C.

### 4.4 Trace-free gravity: conserved-source null branch

Paper 5 Sec. V states that the trace-free equations with $J_b=\nabla^a T_{ab}=0$ recover constant $\Lambda$ on connected domains, with the same local solution set as GR for matched sources and initial data. Therefore the first FLRW baseline and conserved dust–photon geometric estimates serve as a common GR/conserved trace-free reference. Do not assign a new observable or extra degree of freedom to a mere change of formulation.

With nonconserved effective sources the preprint gives $\nabla_b\Lambda=\kappa J_b$, subject to integrability and an independently specified physical source split and well-posed closure. The Weyl constraint controls the effective density gradient, not a separate $\Lambda$ gradient without extra information. A non-null trace-free model is a later scientific decision, not an extra parameter to fit in the present portrait.

### 4.5 Future direction: covariant coarse-graining and infrared cosmological dynamics

The project distinguishes three levels of description:

| Regime | Candidate description |
|---|---|
| UV (resolved classical theory) | Exact, nonlinear 1+3 covariant Einstein–matter equations, retaining the resolved geometrical and matter degrees of freedom. |
| Intermediate scales | A scale-dependent almost-FLRW effective description, retaining resolved deviations and the effects of unresolved correlations. |
| IR (large-scale effective theory) | FLRW as a candidate limiting description, subject to a demonstrated closure and suitable scale-separation and stability conditions. |

Here UV refers to resolution within the classical theory, not to a claim about a fundamental quantum theory of gravity. The exact geometrical FLRW invariant subset is already a solution sector of the UV equations. This fact alone does not imply that generic coarse-grained inhomogeneous solutions approach that subset; it is necessary to distinguish the exact symmetry reduction from an emergent effective FLRW limit.

There are two distinct flows: the time evolution of states at fixed resolution, and the change in effective description as the resolution scale is varied. The baseline FLRW dynamical systems developed in Stages A–C address the former in the exact FLRW sector; Stage E is concerned with their relationship to the latter.

Let $X$ represent a suitably specified exact covariant state, with evolution $D_t X=\mathcal F[X]$. If a physically and geometrically specified coarse-graining operator $\mathcal C_L$ at length scale $L$ can be constructed, write $X_L=\mathcal C_L[X]$. Schematically, the effective evolution may then take the form

$$
D_t^{(L)}X_L=\mathcal F[X_L]+\mathcal R_L,
$$

where the residual $\mathcal R_L$ includes unresolved nonlinear correlations and the possible noncommutation of evolution with coarse-graining. This is a research ansatz, not a derived closed dynamical system. The operators, state identifications, constraint relations and residuals must be derived for the selected formulation. For example, a small resolved shear need not imply small shear variance:

$$
\langle \sigma_{ab}\sigma^{ab}\rangle_L
\ne \langle\sigma_{ab}\rangle_L\langle\sigma^{ab}\rangle_L.
$$

This expression is illustrative: tensor comparison across different points requires an explicit covariant identification or a physically selected frame and transport prescription. The averaging domain, temporal/congruence choice and treatment of vorticity must be specified; no general spatial foliation orthogonal to a rotating congruence is assumed.

Paper 5 furnishes candidate transverse geometric diagnostics and conditional regional bounds. Their scale dependence could help characterise almost-FLRW effective states, but the paper does not supply a coarse-graining operator, prove persistence of its hypotheses under changes of resolution, or show that the residual tends to zero in the IR. Averaging brightness and normalised moments, and controlling their derivatives, require particular care. The coarse-grained constraint and evolution system must be compatible.

**Overarching future research question:** Can an almost-FLRW effective theory be constructed by coarse-graining the exact nonlinear 1+3 covariant dynamics, rather than by perturbing the infrared FLRW equations, and under what conditions does its effective dynamics approach FLRW?

The connection to the cosmological fitting and averaging problems should be explored in Stage E. Starting references (bibliographic pointers, not additions to the frozen source intake): G. F. R. Ellis and W. R. Stoeger, *The fitting problem in cosmology*, Class. Quantum Grav. **4**, 1697 (1987), [DOI](https://doi.org/10.1088/0264-9381/4/6/025); T. Buchert, *On average properties of inhomogeneous fluids in general relativity I: dust cosmologies*, [arXiv:gr-qc/9906015](https://arxiv.org/abs/gr-qc/9906015). These motivate the closure problem, without establishing the proposed scale-dependent 1+3 construction.


### 4.6 Spatial near-flatness as an independent smallness condition

The exact EGS and regional almost-EGS statements concern (near) FLRW, not necessarily spatially flat FLRW. The $\epsilon\to0$ limit of Paper 5 (Sec. III B) gives constant sectional spatial curvature; its value need not be zero. A curved, exact FLRW model can have zero shear, vorticity, Weyl, projected gradients and radiation anisotropy while $|\Omega_k|$ is not small. Near-flatness is an additional empirical condition. Planck 2018 VI (2020), Eq. (47b), combining CMB, lensing and BAO in a curved FLRW model, finds $\Omega_K=0.0007\pm0.0019$ (68%); see [DOI](https://doi.org/10.1051/0004-6361/201833910). This inference is not a pointwise curvature bound in a general inhomogeneous spacetime, nor a statement about perturbative order.

Define $\epsilon_K=|\Omega_k|$ in FLRW, with signed $\Omega_k=-k/(a^2H^2)$. This is a tangential near-flatness direction within the FLRW subset, distinct from departures transverse to FLRW. The flat face is invariant. The exact equation $\Omega_k'=2q\Omega_k$ implies
$$
\Omega_k(N)=\Omega_k(N_0)
\exp\left[2\int_{N_0}^{N}q(s)\,\mathrm ds\right].
$$
The normal-to-flat eigenvalues within FLRW are $+2$ at radiation, $+1$ at matter and $-2$ at de Sitter. Normalised curvature grows in decelerating eras, decreases in accelerating eras, and reaches its maximum magnitude at a deceleration-to-acceleration crossing if one occurs. The condition must therefore specify epoch and interval.

For a geodesic irrotational dust congruence, write $R^{(3)}$ for the Ricci scalar of the orthogonal spatial slices and $\sigma^2=\sigma_{ab}\sigma^{ab}/2$. The exact scalar Gauss constraint reads
$$
R^{(3)}=2\kappa\rho+2\Lambda-6H^2+2\sigma^2,\qquad
\mathcal K=-\frac{R^{(3)}}{6H^2}
=1-\frac{\kappa\rho+\Lambda}{3H^2}-\frac{\sigma^2}{3H^2}.
$$
Here $\rho$ is total material and radiation energy density in the chosen frame, excluding $\Lambda$. This reduces to $\Omega_k$ on FLRW. In a genuinely almost-FLRW region use a separate curvature budget $\sup|\mathcal K|$ with declared region and Hubble scale and consider its gradient and trace-free spatial-Ricci part separately. The almost-EGS estimates concerning Weyl, shear and gradients are not an estimate of the homogeneous scalar-curvature mode. In the irrotational region, Paper 5's regional proof additionally controls the ordered spatial shear derivative at order $\epsilon$ (see Eqs. (13)–(14) and the irrotational simplification). Together with its density-gradient and expansion-gradient bounds, and the bounded photon energy budget, differentiating the scalar Gauss relation gives
$$
D_a R^{(3)}
=2\kappa D_a\rho-12H D_aH+2\sigma^{bc}D_a\sigma_{bc}
=O(\epsilon H_*^3).
$$
This is a conditional *derived* gradient estimate for the hypersurface scalar, not a new statement in Paper 5 or an amplitude bound. The normalised gradient also involves $R^{(3)}D_aH/H^3$; if $\mathcal K$ is independently bounded, it is controlled. Neither conclusion fixes the integration constant corresponding to homogeneous RW curvature. For a rotating congruence a different covariant projected-curvature definition is required, with appropriate constraints; no orthogonal foliation is assumed. In the coarse-graining problem, distinguish the observationally fitted curvature of the effective model from local curvature and unresolved correlations.

A useful next control is a signed near-flat family at the stamped Planck densities, holding $\Omega_{m0},\Omega_{r0}$ fixed and setting $\Omega_{k0}=\delta$, $\Omega_{\Lambda0}=1-\Omega_{m0}-\Omega_{r0}-\delta$. For $B(N)=\Omega_{m0}e^{-3N}+\Omega_{r0}e^{-4N}+\Omega_{\Lambda0}^{\rm flat}$,
$$
\Omega_k(N;\delta)=\frac{\delta e^{-2N}}{B(N)+\delta(e^{-2N}-1)}.
$$
The signed expression is valid only where the Friedmann denominator is positive. Test e.g. $\delta=0,\pm0.002$ as illustrative sensitivities, not posterior draws. The present kernel admits only $\Omega_k\ge0$; negative $\Omega_k$ denotes positively curved geometry and requires a separately verified extension, including the $H=0$ boundary. Use a small near-flat signed strip or a companion time-history plot rather than misrepresenting the tetrahedron as the full state space. This experiment isolates curvature sensitivity before Stage D attempts coupled geometric smallness.

## 5. P1 first-principles figure

![F1: exact FLRW invariant geometry and trajectories](../figures/FLRW-baseline-panel.png)

The two panels share the same camera, axes and equilibrium labels. The visual grammar separates invariant geometry from selected flows, with muted edges and highlighted trajectories, as in recent dynamical-systems work by Nauthoo, Dunsby and de la Cruz-Dombriz (2026), [Phys. Rev. D 114, 084011](https://doi.org/10.1103/r2sq-44mh), [arXiv:2509.12300v2](https://arxiv.org/abs/2509.12300v2). No modified-gravity equations, claims or graphical assets are imported.

[Geometry (PNG)](../figures/P1-geometry.png) and [flow (PNG)](../figures/P1-flow.png) also have one-page PDF counterparts.

- Fig. 1: the fourth vertex K is the origin in density coordinates $(\Omega_m,\Omega_r,\Omega_\Lambda)$. The blue face is flat ($\Omega_k=0$); grey edges are exact invariant connections. Arrows point towards increasing $N$.
- Fig. 2: dashed blue Planck-normalised flat trajectory, teal open trajectory, ochre more curvature-dominated trajectory. Squares mark $N=0$; this is today for the Planck-normalised curve only. All three histories start close to R and approach D over the displayed interval. They do not pass through intermediate equilibria.

For these histories, sampled on $-12\le N\le6$, maximum matter fractions are approximately 0.997, 0.934 and 0.848, and maximum curvature fractions 0, 0.536 and 0.809. The saddle-to-saddle edge skeleton is not a generic interior orbit. The plots are orthographic projections; projected near-coincidences do not imply intersections. The camera and translucent faces are provisional; a barycentric embedding or interactive camera may help later.

### Planck-normalised control

Reuse the upstream [CMBR PLANCK_MODEL](https://github.com/timgebbie/frame-covariant-cmb-reproducibility/blob/main/functions/background/flrw.py) (blob b844e8d1668eb08112f51e6688e46aeb4621375f), with the [reference stamp](https://github.com/timgebbie/frame-covariant-cmb-reproducibility/blob/main/reference/REFERENCE-STAMP-v1.2.0.md). The Planck 2018 VI parameters are $h=0.6736$, $\Omega_bh^2=0.02237$, $\Omega_ch^2=0.1200$, $T_0=2.7255$ K. The photon density is derived from the Stefan–Boltzmann constant and critical density: $\Omega_\gamma h^2=2.4729750\times10^{-5}$. Thus $x_0=(0.3137721027,0.00005450240,0,0.6861733949)$ and the photon-only equality occurs at $z=5756.03$. The original comparison explicitly disables all neutrinos. This is a precise match to the related project, not an exact reconstruction of the full Planck neutrino-inclusive cosmology. The other two histories are schematic open models.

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

The smoke test independently evolves all four raw density components plus $H/H_0$ using DOP853, tolerances 1e−11 and 1e−13 over $N=0\to\pm3$ for each selected history. No projection onto the simplex. Full P2 integration/convergence, independent dimensional Friedmann reconstruction and solver sensitivity remain to be completed. The plots use analytic, not numerical, trajectories.

## 7. Reproduction

Run from the extracted project root with Python 3.12 (tested 3.12.16):

    python -m pip install -r requirements.txt
    python tests/check_flrw.py
    python scripts/explore_flrw.py
    python scripts/make_panel.py

Tested NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0, Matplotlib 3.10.8. The scripts flrw.py, check_flrw.py and explore_flrw.py respectively provide the kernel, verification and renderer/CSV exporter. The renderer regenerates the individual figures and CSV; the final command produces the combined panel.


## 8. Continuity

The P1 crosswalk uses MGE Eqs. (6)–(7) for conservation and Raychaudhuri and GE Eq. (2.2) for the Gauss constraint; the GE single-fluid equations (2.7), (2.10)–(2.13) are checked under the stated sign translation. The analytic trajectories do not demonstrate stability of the full system. P2 convergence and dimensional reconstruction remain outstanding. See [NEXT.md](../NEXT.md).
