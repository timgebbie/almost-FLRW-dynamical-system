# Stage D1 — Exact transverse state and constraints

**v0.6.0 · 17 December 2026 · accepted checkpoint.** Companion to the [supplement](README.md). The accepted v0.5.1 FL benchmark is unchanged. This is a mathematical and computational consistency contract, not a numerical solution of the general inhomogeneous problem.

## 1. Physical state, target and domain

Take a regular connected Einstein–Liouville region with separately conserved positive comoving dust and collisionless photons, constant $`\Lambda`$, and $`H=\Theta/3>0`$. The physical dust velocity $`u^a`$ is geodesic ($`A_a=0`$), not the radiation energy frame. Use $`c=1`$, $`\kappa=8\pi G`$, signature $`(-+++)`$, $`h_{ab}=g_{ab}+u_a u_b`$, and Riemann sign of [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) Eq. (1): $`R^a{}_{bcd}=\partial_c\Gamma^a_{bd}-\partial_d\Gamma^a_{bc}+\cdots`$. Preserve its orientation $`\varepsilon_{abc}=\eta_{abcd}u^d`$ and

```math
\nabla_b u_a=Hh_{ab}+\sigma_{ab}+K_{ab},\qquad K_{ab}=\varepsilon_{abc}\omega^c,\qquad
\omega_a=-\tfrac12(\mathrm{curl}\,u)_a .
```

Projected dots, spatial derivatives and PSTF brackets include every free index. $`[X,Y]_a=\varepsilon_{abc}X^bY^c`$, and for symmetric tensors $`[S,T]_a=\varepsilon_{abc}S^b{}_dT^{cd}`$. Curl conventions are those of [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391). Denote magnetic Weyl by $`\mathcal H_{ab}`$, distinct from $`H`$; $`E_{ab}=C_{acbd}u^cu^d`$ and $`\mathcal H_{ab}=\varepsilon_{acd}C^{cd}{}_{be}u^e/2`$. Use Frobenius tensor norms, $`\sigma^2=\sigma_{ab}\sigma^{ab}/2`$, $`\omega^2=\omega_a\omega^a`$.

Covariant variables are $`(\rho_m,\mu,H,\sigma_{ab},\omega_a,E_{ab},\mathcal H_{ab},F(e))`$, plus metric/frame and projected connection defining derivatives and curvature; use the full nonnegative distribution $`f(x,p)`$ when spectral information is needed. Define $`I=\int E_\gamma^3 f\,dE_\gamma`$, $`\mu=\int I\,d\Omega`$, $`F=4\pi I/\mu`$, and sphere expectations $`\langle Z\rangle_I=\int FZ\,d\Omega/(4\pi)`$. Physical dipole through rank four are $`v_a,P_{ab},R_{abc},U_{abcd}=\langle e_a,e_{\langle ab\rangle},e_{\langle abc\rangle},e_{\langle abcd\rangle}\rangle_I`$. Total non-vacuum sources:

```math
\rho=\rho_m+\mu,\quad p=\mu/3,\quad q_a=\mu v_a,\quad \pi_{ab}=\mu P_{ab}.
```

Here $`q_a`$ is a **flux**, not scalar deceleration $`q`$. Distinguish physical brightness moments from multipole amplitudes and temperature multipoles. No imposed closure of $`F`$; require positivity, unit mean, regularity and spectral endpoint decay. A rotating region has no orthogonal dust slicing; $`D`$ is a projected derivative, not an intrinsic derivative on such slices. Gradients/curls are dependent differential quantities, not free ODE coordinates. Specify a positive constant $`H_*`$ and regular region $`1\le H/H_*\le h_*`$ for the almost-EGS bounds; ordered derivatives use the fixed scale.

The invariant target $`\mathcal F_{\rm iso}`$ has fully isotropic radiation, homogeneous densities and expansion, vanishing shear, rotation and Weyl. $`\mathcal F_{\rm geom}`$ also admits higher angular structure compatible with RW geometry and FL stress-energy throughout the evolution ([Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) Sec. VI). Vanishing $`v,P,R`$ on one sky is not the regional hypothesis. Near-flatness remains independent of transverse geometry. Conserved trace-free gravity with matched constant $`\Lambda`$ gives the same local equations; no new source is added in D1.

## 2. Exact evolution contract

MGE denotes the frozen 1999 paper, Eqs. (6)–(17). Restore $`\kappa`$ on matter terms; incorporate constant $`\Lambda`$ as vacuum stress or explicitly as below. These equations are a sourced contract for subsequent verification; only the specified subsets are executable at D1.

### Scalars and kinematics

```math
\begin{aligned}
\dot\rho_m&=-3H\rho_m,\\
\dot\mu&=-4H\mu-D^a q_a-\sigma^{ab}\pi_{ab},\\
\dot H&=-H^2-\tfrac23(\sigma^2-\omega^2)-\tfrac\kappa6(\rho+3p)+\tfrac\Lambda3,\\
\dot q_{\langle a\rangle}&=-4Hq_a-D_a p-(\mathrm{div}\,\pi)_a-\sigma_{ab}q^b+[\omega,q]_a,\\
\dot\omega_{\langle a\rangle}&=-2H\omega_a+\sigma_{ab}\omega^b,\\
\dot\sigma_{\langle ab\rangle}&=-2H\sigma_{ab}-\sigma_{c\langle a}\sigma_{b\rangle}{}^c
-\omega_{\langle a}\omega_{b\rangle}-E_{ab}+\tfrac\kappa2\pi_{ab}.
\end{aligned}
```

Local scalar deceleration is $`q=-1-\dot H/H^2`$,

```math
q=\frac{\kappa(\rho+3p)-2\Lambda+4\sigma^2-4\omega^2}{6H^2}.
```

It reduces to the reference FL value but need not be the deceleration from a light-cone fit or averaging.

### Weyl propagation

Put $`\mathscr W(X)_{ab}=\omega^c\varepsilon_{cd(a}X_{b)}{}^d`$, PSTF for symmetric $`X`$. From MGE Eqs. (11)–(12), $`A=0`$:

```math
\begin{aligned}
\dot E_{\langle ab\rangle}+3HE_{ab}-(\mathrm{curl}\,\mathcal H)_{ab}
+\tfrac\kappa2(\rho+p)\sigma_{ab}+\tfrac\kappa2\dot\pi_{\langle ab\rangle}
+\tfrac\kappa2 D_{\langle a}q_{b\rangle}+\tfrac\kappa2 H\pi_{ab}
&=3\sigma_{c\langle a}E_{b\rangle}{}^c-\mathscr W(E)_{ab}
-\tfrac\kappa2\sigma_{c\langle a}\pi_{b\rangle}{}^c-\tfrac\kappa2\mathscr W(\pi)_{ab},\\
\dot{\mathcal H}_{\langle ab\rangle}+3H\mathcal H_{ab}
+(\mathrm{curl}\,E)_{ab}-\tfrac\kappa2(\mathrm{curl}\,\pi)_{ab}
&=3\sigma_{c\langle a}\mathcal H_{b\rangle}{}^c-\mathscr W(\mathcal H)_{ab}
-\tfrac{3\kappa}2\omega_{\langle a}q_{b\rangle}
+\tfrac\kappa2\sigma^c{}_{(a}\varepsilon_{b)cd}q^d .
\end{aligned}
```

Transcribed from source in the stated conventions, not independently rederived in every rotating term. The homogeneous electric-Weyl consistency check is given below.

### Exact angular equation

At fixed direction under horizontal projected derivatives, with $`L_e=h-ee`$,

```math
0=\dot I+e\cdot DI+4(H+\sigma:ee)I-L_e(\sigma e+Ke)\cdot\nabla_S I .
```

This is [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) Eq. (2); no collision, blackbody or temperature approximation. Its monopole and mean-zero equation are, with $`g_\mu=D\ln\mu`$,

```math
\dot{\ln\mu}=-4H-S,\qquad S=\mathrm{div}\,v+v\cdot g_\mu+P:\sigma ,
```

```math
0=\dot F+e\cdot DF-(\mathrm{div}\,v)F+F(e-v)\cdot g_\mu
+F(4\sigma:ee-\sigma:P)-(L_e\sigma e+Ke)\cdot\nabla_S F .
```

The last equation is exactly mean-zero when the monopole is evolved consistently. Positivity follows along kinetic characteristics for regular initial data; not necessarily under finite multipole truncation.
Define

```math
Q=h/3+P,\quad C=Q-vv^T,\quad N(X)=Xv-v(P:X),\quad
(Bg)_{ab}=R_{abc}g^c+\tfrac25g_{\langle a}v_{b\rangle}-P_{ab}(v\cdot g),
```

```math
(MX)_{ab}=\tfrac8{15}X_{ab}+\tfrac{10}7P_{c\langle a}X_{b\rangle}{}^c-U_{abcd}X^{cd}-P_{ab}(P:X).
```

[Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) Eqs. (8)–(9) then give

```math
\begin{aligned}
\dot v&=-\mathrm{div}\,P+v\,\mathrm{div}\,v-Cg_\mu-N\sigma-Kv,\\
\dot P_{ab}&=-(\mathrm{div}\,R)_{ab}-\tfrac25D_{\langle a}v_{b\rangle}
+P_{ab}\mathrm{div}\,v-(Bg_\mu)_{ab}-(M\sigma)_{ab}-2K_{\langle a}{}^cP_{b\rangle c}.
\end{aligned}
```

The angular equation and moments are alternative representations; redundant evolution requires residual checks. Higher ranks are coupled by streaming and shear; the quadrupole is not a closure.

## 3. Constraints and source crosswalk

Using the orientation above, the projected Ricci/Bianchi constraints are

```math
\begin{aligned}
0&=\mathrm{div}\,\omega,\\
0&=(\mathrm{div}\,\sigma)_a-(\mathrm{curl}\,\omega)_a-2D_aH+\kappa q_a,\\
0&=(\mathrm{curl}\,\sigma)_{ab}+D_{\langle a}\omega_{b\rangle}-\mathcal H_{ab},\\
0&=(\mathrm{div}\,E)_a+\tfrac\kappa2(\mathrm{div}\,\pi)_a-\tfrac\kappa3 D_a\rho
+\kappa H q_a-[\sigma,\mathcal H]_a+3\mathcal H_{ab}\omega^b
-\tfrac\kappa2\sigma_{ab}q^b-\tfrac{3\kappa}2[\omega,q]_a,\\
0&=(\mathrm{div}\,\mathcal H)_a+\tfrac\kappa2(\mathrm{curl}\,q)_a-\kappa(\rho+p)\omega_a
+[\sigma,E]_a+\tfrac\kappa2[\sigma,\pi]_a-3E_{ab}\omega^b+\tfrac\kappa2\pi_{ab}\omega^b .
\end{aligned}
```

Electric divergence uses [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) Eq. (19): when solved for $`\mathrm{div}\,E`$, its rotation-flux term is **positive** $`3\kappa[\omega,q]/2`$. Do not commute projected derivatives or set div curl to zero for arbitrary tensors.

These projected relations alone are not free Cauchy data (MGE notes an additional Einstein constraint). Include metric/frame, connection and embedding geometry. In the irrotational geodesic class, preserved by vorticity propagation, a dust-orthogonal slice has intrinsic metric $`\gamma=h`$, extrinsic curvature $`\mathcal B_{ab}=-H h_{ab}-\sigma_{ab}`$, and matter data $`\rho_m,f`$. The Einstein initial constraints include

```math
{}^{(3)}R=2\kappa\rho+2\Lambda-6H^2+2\sigma^2,
\qquad D^b(\mathcal B_{ab}-h_{ab}\mathcal B)=\kappa q_a.
```

Gauss gives the trace-free companion

```math
{}^{(3)}S_{ab}\equiv{}^{(3)}R_{\langle ab\rangle}
=E_{ab}+\tfrac\kappa2\pi_{ab}-H\sigma_{ab}+\sigma_{c\langle a}\sigma_{b\rangle}{}^c .
```

The spacetime-curvature contraction gives $`E+\kappa\pi/2`$ and the extrinsic contribution gives the last two terms. Weyl data are reconstructed from geometry and matter, not independently assigned. A rotating region requires a general Cauchy surface, tilt and connection contract; the hypersurface constraints are not to be imposed with nonzero rotation.

| Contract | Source and decision |
|---|---|
| Projectors, gradients, vorticity | MGE Sec. II Eqs. (1)–(5), [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) Eq. (1); ordered projected derivatives and the source orientation. |
| Conservation, Raychaudhuri, shear and rotation | MGE Eqs. (6)–(10), (86)–(87) with collisions off, geodesic physical dust; restore $`\kappa`$, constant $`\Lambda`$. [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) Eqs. (15)–(16). |
| Weyl | MGE Eqs. (11)–(17); [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) Eqs. (17)–(19), App. C. App. C's component uses $`K_{ba}q^b=[\omega,q]_a`$ and momentum propagation's positive rotation term: $`\kappa[\omega,q]+\kappa[\omega,q]/2`$. Test this component, not a rederivation of all contracted Bianchi identities. |
| Brightness | [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) Eqs. (2)–(9), (21), App. A; if $`I=\sum\Pi_{A_\ell}e^{A_\ell}`$, then $`b_{A_\ell}=4\pi\Pi_{A_\ell}/\mu`$ for $`\ell>0`$, physical moments $`w_\ell b_{A_\ell}`$, $`w_\ell=\ell!/[(2\ell+1)(2\ell-1)!!]`$. No approximate temperature equations. |
| Shear coefficients | MGE printed Eq. (89) has $`2/7`$ for $`\sigma_{c\langle a}\pi_{b\rangle}{}^c`$, versus $`10/7`$ from projection before monopole normalisation. MGE Eq. (90) has $`-(\ell+2)`$ for input $`\ell-2`$ on its LHS. [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) App. A gives the unrescaled PSTF coefficients for input ranks $`\ell-2,\ell,\ell+2`$: $`\ell+2`$, $`5\ell/(2\ell+3)`$, $`-(\ell-1)(\ell+1)(\ell+2)/[(2\ell+3)(2\ell+5)]`$. Normalisation adds $`-P(P:\sigma)`$. The actual printed equations were inspected; D1 tests the independent projections, not a published erratum. |
| Geometry | GE Eq. (2.2), supplement Secs. 3, 4.6; Gauss trace and trace-free identities; $`\Omega_k=-k/(a^2H^2)`$. |
| Trace-free gravity | [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) Eq. (25), $`J_b=0`$, constant $`\Lambda`$, matched GR solution set. Stage F awaits identifiable physical closure. |

## 4. What must propagate?

For a scalar, MGE Eqs. (4)–(5) give $`\mathrm{curl}\,D\phi=-2\dot\phi\omega`$ and $`D_a\dot\phi-\dot{D_a\phi}_{\langle a\rangle}=H D_a\phi+\sigma_{ab}D^b\phi+[\omega,D\phi]_a`$. Dust fractional gradient $`g_m=D\ln\rho_m`$ and brightness gradient therefore satisfy

```math
\begin{aligned}
\dot g_{m\langle a\rangle}&=-3D_aH-Hg_{ma}-\sigma_{ab}g_m^b-[\omega,g_m]_a,\\
\dot g_{\mu\langle a\rangle}&=-4D_aH-D_aS-Hg_{\mu a}-\sigma_{ab}g_\mu^b-[\omega,g_\mu]_a .
\end{aligned}
```

The independent redshift control $`d=-\dot{\ln\mu}=4H+S`$ requires $`d/H_*\ge d_0>0`$ and spatial derivative control. $`\mathrm{curl}\,g_\mu=2d\omega`$, and $`\dot d=4\dot H+\dot S`$ involves ordered angular derivatives. Expansion alone does not give redshift positivity. Vorticity propagation implies $`\omega\cdot\dot\omega\le(-2H+\|\sigma\|_{op})|\omega|^2`$, conditional attenuation not a bound on spatial derivatives.

### An exact sourced curvature evolution law

In the irrotational geodesic class, define $`\mathcal K=-{}^{(3)}R/(6H^2)`$. Differentiate scalar Gauss, substitute conservation, Raychaudhuri and shear propagation, and use trace-free Gauss:

```math
{}^{(3)}\dot R=-2H{}^{(3)}R-2\sigma^{ab}{}^{(3)}S_{ab}-2\kappa\mathrm{div}\,q .
```

Hence with $`dN=Hdt`$ along each dust worldline,

```math
\boxed{\mathcal K'=2q\mathcal K+
\frac{\sigma^{ab}{}^{(3)}S_{ab}+\kappa\mathrm{div}\,q}{3H^3}.}
```

The source terms need not vanish off FL; zero scalar curvature is not separately invariant in general. The first term reduces exactly to the signed FL control. Integrating along a line yields

```math
\mathcal K(N)=e^{2\int_{N_0}^N q}\mathcal K(N_0)+
\int_{N_0}^N e^{2\int_s^N q}
\frac{\sigma:{}^{(3)}S+\kappa\mathrm{div}\,q}{3H^3}(s)\,ds .
```

With the regional almost-EGS controls retained, trace-free Gauss gives $`\|{}^{(3)}S\|/H^2=O(\epsilon)`$, so the shear source is $`O(\epsilon^2)`$. The flux divergence can be $`O(\epsilon)`$ under the stated photon and derivative budgets. This gives a conditional finite-interval curvature estimate with bounded $`q`$, not propagation of the budgets themselves, nor an estimate near $`H=0`$. This identity does not extend the hypersurface scalar to rotating regions. Both identities are checked by symbolic substitution in D1.

| Almost-EGS hypothesis | Diagnostic and evolution dependency | D1 status |
|---|---|---|
| Smooth regular expanding solution, $`H_*>0`$, $`1\le H/H_*\le h_*`$ | $`H`$, constraint residuals, positivity of dust, radiation and $`F`$ | Raychaudhuri and conservation; no caustic/regularity proof. |
| Small $`v,P,R`$, ordered derivatives through 3 | Fixed-$`H_*`$ norms; first two moment derivatives and full angular transport | Pointwise moment checks; higher derivatives need higher moments, connection and commutators. |
| Bounded $`U`$, ordered derivatives through 2 | Fourth moment and its derivatives | Positivity bounds amplitude, not derivative norms. |
| Photon budget $`M_\gamma=\sup\kappa\mu/H_*^2`$ | Monopole balance | Needs redshift, flux and shear control. |
| $`d/H_*\ge d_0`$ and spatial derivative bound $`d_s`$ | $`d=4H+S`$, $`Dd=4DH+DS`$ | Not guaranteed by expansion; monitor along exact evolution. |
| Bounded second ordered spatial derivative of $`\omega/H_*`$ | Curl commutator and vorticity evolution | Requires ordered derivative estimates; identically zero in the first irrotational sector. |
| $`m=\lambda_{\min}(Q)>0`$, $`c_0=\lambda_{\min}(C)>0`$, $`\delta=m-\lVert B\rVert\lVert N\rVert/c_0>0`$ | Matrix norms in orthonormal PSTF basis, Schur complement $`M-BC^{-1}N`$ | Pointwise verified for manufactured jets; no uniform future margins. |
| $`\rho(A_s)<1`$ in [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) Eq. (14) | Derivatives of inverse $`\mathsf L^{-1}`$, $`f,V`$, redshift and $`W_{DD}`$ | Not evaluated without regional derivative data; irrotational case removes absorption step, not other hypotheses. |

Differentiating $`\mathsf L Y=-r-\mathsf W\omega`$ with the unscaled pair $`Y=(g_\mu,\sigma)`$ gives $`D Y=-\mathsf L^{-1}[Dr+(D\mathsf L)Y+(D\mathsf W)\omega+\mathsf W D\omega]`$ (similarly projected time derivative). This is why positivity of inverse margins is not a stability theorem. Higher derivatives of residuals and the angular distribution are needed. A homogeneous test cannot establish the inhomogeneous absorption estimates.

## 5. First exact invariant transverse sector (proposed D2)

Choose spatially flat homogeneous axisymmetric Bianchi I with reflection- and axisymmetry-invariant collisionless photons:

```math
ds^2=-dt^2+e^{2\alpha-\beta}(dx^2+dy^2)+e^{2\alpha+2\beta}dz^2,
\quad H=\dot\alpha,\quad s=\dot\beta,\quad
\sigma=\mathrm{diag}(-s/2,-s/2,s),\quad\sigma^2=3s^2/4.
```

This is a metric representative of an exact solution sector, not a metric perturbation replacing covariant evolution. Spatial derivatives, rotation, magnetic Weyl and flux vanish, and the spatial tensors are simultaneously diagonal. Thus their epsilon commutators vanish. The constraints give

```math
C_B=3H^2-\kappa(\rho_m+\mu)-\Lambda-3s^2/4=0,
\qquad E=H\sigma-\mathrm{PSTF}(\sigma\cdot\sigma)-\tfrac\kappa2\pi .
```

For $`p_\parallel=\pi_{zz}`$ the *anisotropic stress eigenvalue* (not total pressure),

```math
\dot s=-3Hs+\kappa p_\parallel,\quad
\dot H=-H^2-s^2/2-\kappa(\rho_m+2\mu)/6+\Lambda/3,
\quad \dot\mu=-4H\mu-3sp_\parallel/2 .
```

Dust obeys $`\dot\rho_m=-3H\rho_m`$. The Hamiltonian derivative is $`\dot C_B=-2H C_B`$; hence no projection is necessary. From $`E_{zz}=Hs-s^2/2-\kappa p_\parallel/2`$, its derivative inserted in the electric-Weyl equation has residual $`-s C_B/3`$, for arbitrary differentiable $`p_\parallel`$ consistent with the energy balance. The remaining projected constraints and magnetic-Weyl propagator vanish by symmetry. These restricted identities are checked; no time integration yet.

The exact kinetic closure uses conserved spatial Killing momenta $`p_i=a_i E_\gamma e_i`$. Take $`\alpha_0=\beta_0=0`$, $`I_0(e_0)=\mu_0[1+\eta P_2(e_{0z})]/(4\pi)`$, $`P_2(z)=(3z^2-1)/2`$, $`|\eta|<1`$ and any compatible positive spectrum with adequate decay. With $`a_\perp=e^{\alpha-\beta/2},a_\parallel=e^{\alpha+\beta}`$, for current direction $`e`$

```math
W^2=\sum_i a_i^2 e_i^2,\quad e_{0i}=a_i e_i/W,\quad
I(t,e)=W^{-4}I_0(e_0).
```

This follows from invariance of $`f`$ and change of integration variable $`E_{\gamma0}=WE_\gamma`$; $`\mu,\pi`$ follow by angular quadrature, not multipole truncation. At $`\eta=0`$ with shear, $`\dot P=-8\sigma/15`$; instantaneous isotropy is not an invariant radiation restriction. For $`s=0`$, $`\eta\ne0`$, $`\dot s=2\kappa\mu\eta/15`$, so zero shear at one instant is not an invariant isotropic solution either. At $`s=\eta=0`$ the stamped flat FL history is recovered.

D2 will integrate $`\alpha,\beta,H,s`$ with exact angular quadrature; compare independent radiation energy and pressure checks, monitor raw constraint residual and compare the exact FL control. Use the reference $`H_{\rm ref}`$, not fix actual $`H`$ at nonzero shear. Test signs, finite forward/backward intervals and angular/solver convergence, monitoring $`q,\sigma/H,E/H^2,P,U,d/H`$ and inverse margins. The homogeneous test cannot establish general constraint/hypothesis propagation.

## 6. Executed evidence

[Configuration](../config/d1.json) · [code](../functions/transverse.py) · [test](../tests/check_transverse.py) · [report](../diagnostics/D1-checks.txt) · [angular cases](../diagnostics/D1-angular.csv) · [initial states](../diagnostics/D1-initial-states.csv).

- Twelve positive nonaxisymmetric manufactured angular jets, with independent brightness and density gradients, shear and rotation. Direct primitive Liouville differentiation and sphere integration agrees with moment/flux equations: max monopole $`4.45\times10^{-16}`$, dipole $`2.16\times10^{-16}`$, quadrupole $`2.78\times10^{-16}`$. These are pointwise algebra checks, not evolved Einstein–Liouville solutions.
- Weak shear bilinear and matrix checks: minimum $`m=0.329533`$, $`c_0=0.329473`$, conservative Schur margin $`\delta=0.329448`$, measured $`s_{\min}(M)=0.530323`$. Inverse margins are not time-evolution eigenvalues.
- For unnormalised rank-$`j`$ zonal basis $`n_{\langle A_j\rangle}e^{A_j}=\beta_j P_j(z)`$, $`\beta_j=j!/(2j-1)!!`$, shear $`nn-h/3`$, independently integrate polynomial shear LHS $`4(z^2-1/3)I-z(1-z^2)\partial_z I`$ against $`P_\ell(z)`$. All 21 rational input-rank tests ($`\ell=2,\ldots,8`$, $`j=\ell-2,\ell,\ell+2`$) agree with App. A; finite zonal cases do not prove the full arbitrary-rank tensor formula.
- Symbolic rotation/flux component of App. C, FL density restriction, irrotational curvature and axisymmetric Hamiltonian/electric-Weyl consistency identities pass.
- Fifteen Bianchi I initial states: $`s/H_{\rm ref}=0,\pm0.001,\pm0.01`$, $`\eta=0,\pm0.02`$, physical dust/photon/Lambda values held at stamped FL reference. Max Hamiltonian residual $`1.75\times10^{-16}`$, trace-free Gauss residual $`3.05\times10^{-19}`$, direct angular pressure error $`3.41\times10^{-15}`$. Flat null $`H,q`$ agree exactly to working precision. At $`s/H_{\rm ref}=0.01`$, $`\eta=0`$, $`\Omega_\sigma\simeq2.50\times10^{-5}`$ and $`\dot P_{zz}/H_{\rm ref}=-0.0053333`$. At $`s=0,\eta=0.02`$, $`\dot s/H_{\rm ref}^2=4.36\times10^{-7}`$.

**Limits:** a sourced equation contract and selected independently verified identities, not a verified general constrained PDE or a full independent sign derivation. No Bianchi time integration, observational inference, nonlinear transverse stability, almost-EGS propagation, new trace-free source or coarse-grained closure has been established.
