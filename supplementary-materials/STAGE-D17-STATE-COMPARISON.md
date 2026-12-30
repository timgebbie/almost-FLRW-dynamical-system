# D17 — Which states have the same local data?

**v1.2.0 · 29 December 2026 · accepted checkpoint**

The [D1 state](STAGE-D-CONTRACT.md) includes a radiation field and the spatial information needed by the constraints. A short list of local observables can label trajectories from different solutions. Can that list also determine their velocities? Two tests below distinguish instantaneous non-uniqueness from later separation.

## 1. Matched events and variables

Use the geodesic dust frame with separately conserved dust, collisionless photons, constant cosmological term and positive expansion. All comparisons here have vanishing vorticity and magnetic Weyl curvature by symmetry. In D3 this follows from the FL geometry. No inference about rotating solutions follows. Initial data in a physical frame must satisfy the differential constraints. No global dust simultaneity is assumed in the general problem.

Take the present flat [P1 reference](../config/p1.json) projected onto dust, photons and a cosmological constant. Match the **physical source densities** at the anchor. The [D2](STAGE-D2-BIANCHI-I.md) and [D4](STAGE-D4-PLANE.md) early examples have different reference events and are excluded. Use dimensionless proper time, expansion rate and matter variables

```math
\tau=H_{\rm ref}(t-t_a),\qquad h=H/H_{\rm ref},\qquad
(m,r,\lambda)=(\kappa\rho_m,\kappa\mu,\Lambda)/H_{\rm ref}^2 .
```

Use local expansion $`dN/d\tau=h`$, with $`N=0`$ at the anchor. The FL reference uses the Friedmann quadrature. For D2 integrate a cubic interpolant of $`1/h`$ along the positive expansion branch, invert the integral at the D4 proper times and evaluate both D2 systems there. Compare 401 and 801 samples over $`0\le N\le0.7`$. The 31 matched events run from $`\tau=0`$ to $`0.6`$ on each worldline. A common proper duration need not mean equal volume growth.

The shear eigenvalues in units of $`H_{\rm ref}`$ are $`(s,-s/2,-s/2)`$. In D2 the Hamiltonian constraint gives $`h_0^2=1+s_0^2/4`$. Imposing the FL value on the nonzero initial shear control would violate the constraint. In D4 choose the oriented longitudinal triad vector towards increasing $`x`$. The scalar components below use that choice. At a point of exact isotropy the direction is a comparison convention.

| [History columns](../outputs/D17-comparison.csv) | Construction |
|---|---|
| `case, tau, N, h, m, r` | FL quadrature, homogeneous D2 kinetics or the D4 coupled evolution. Dust follows volume dilution. Radiation follows the evolving brightness. |
| `S, E, K, q` | Longitudinal shear divided by H, longitudinal electric Weyl divided by H squared, signed intrinsic scalar curvature in the D4 convention and local deceleration. Use the exact shear propagation equation as a check on the Gauss reconstruction. |
| `P, v` | Longitudinal radiation quadrupole and dipole, each normalised by the local radiation energy. The dimensional anisotropic stress and flux require the energy factor. |
| `grad_H, grad_m, grad_log_r, grad_P` | Longitudinal projected derivatives of h, m, log r and P in anchor units. These derivatives vanish in the homogeneous controls. |
| `C, J` | Dimensionless Hamiltonian and momentum residuals in the D4 convention. The D2 momentum constraint vanishes by symmetry. FL and D3 zeros are analytic. |
| `A, B, volume` | Longitudinal and transverse log stretches and relative volume. D2 uses $`A=N+\beta`$, $`B=N-\beta/2`$. D4 evolves the stretches. The volume is $`\exp(A+2B)`$. |

In the plane class let $`D_1=e^{-A}\partial_x`$ in anchor units and $`b=D_1B`$. The trace-free spatial Ricci contribution follows from the projected connection. The two evaluations of the electric component are

```math
\frac{E_{11}}{H_{\rm ref}^2}
=hs-\frac{s^2}{2}-\frac{2}{3}D_1b-\frac{rP}{2}
=-\frac{ds}{d\tau}-2hs-\frac{s^2}{2}+\frac{rP}{2}.
```

Both use the same evolved solution. D2 also has a separately evolved electric component. The [checks](../diagnostics/D17-checks.txt) compare the signed histories in the homogeneous limit, the stored D4 fields and the common D5 origin samples. D5 supplies a positive sampled inverse margin. Its passive rotation gains are excluded from the state.

## 2. What the projection discards

For D4 with $`k=4`$ and initial brightness amplitude $`\alpha=0.02`$, the initial data satisfy

```math
P=P_0\cos(kx),\qquad P_0=\frac{2\alpha}{15},\qquad
s=v=b=0,\qquad h=1 .
```

The electric constraint gives $`E_{11}/H_{\rm ref}^2=-r_0P/2`$. In the D4 momentum balance the initial photon density is homogeneous, the flux vanishes and the spatial connection term vanishes. The pressure gradient is therefore $`r_0 D_1P`$. Together with the shear equation this gives the initial velocities

```math
\left.\frac{ds}{d\tau}\right|_0=r_0 P,\qquad
\left.\frac{dv}{d\tau}\right|_0=-D_1P=kP_0\sin(kx).
```

| [Site](../outputs/D17-sites.csv) | Matched control | Initial shear rate | Initial dipole rate |
|---|---|---:|---:|
| $`0`$ | D2 positive quadrupole | $`+r_0P_0`$ | 0 |
| $`\pi/4`$ | D2 negative quadrupole | $`-r_0P_0`$ | 0 |
| $`\pi/8`$ | FL | 0 | $`+kP_0`$ |
| $`3\pi/8`$ | FL | 0 | $`-kP_0`$ |

**At the extrema**, equal densities, expansion, scalar curvature, deceleration and zero shear allow opposite shear velocities. Retaining the stress distinguishes the two extrema. Each also matches a homogeneous D2 sky of the corresponding sign at the anchor, including zero first stress gradient. By $`\tau=0.6`$ the positive D2 quadrupole is 0.002667 and the D4 crest is 0.000808. The spatial profiles differ from the outset. The initial second derivative is $`-k^2P`$ in D4 and zero in D2.

**At the nodes**, even the bolometric sky is initially isotropic. The projected values agree with FL if the quadrupole gradient is omitted. Nevertheless the absolute dipole rate is 0.010667 in D4 and zero in FL. Reversing the triad reverses the component sign. The distinction between zero and nonzero magnitude is independent of that choice. Thus the displayed pointwise variables without the spatial information cannot define a single-valued autonomous velocity for the dipole. This is a failure of that projection. It neither excludes other reductions nor establishes a geometrical instability.

## 3. Radiation control and limits

[D3](STAGE-D3-REGIONAL.md) supplies the converse check. Its degree-seven initial sky has azimuthal order three, so the stress perturbation vanishes at all times. D3 uses the same FL history for the displayed variables by this identity. The [separate streaming table](../outputs/D17-streaming.csv) evaluates the contracted octopole at the origin and the spatial supremum of its third longitudinal derivative in reference units. It includes phase one at $`k\int_0^\tau e^{-N}d\tau'=1`$. Direct angular quadrature tests the cancellation. The D3 family loses a uniform radiation derivative bound despite its exact FL geometry. One sampled mode illustrates the analytic result.

The output omits the full angular field, the full set of ordered derivatives and the rotating constraints. They cannot be set to zero on the strength of this comparison. A future bound must track the independent radiation inputs, normalisations and redshift margins on a regular region. A local FL match is insufficient.

## 4. What a scale comparison must retain

[The replay routine](../functions/state_comparison.py) returns signed D4 fields at every site. An optional callback receives the full sampled brightness, quadrature weights, local expansion rates and log stretches at each event time. The archive retains the inputs and solver to regenerate these arrays. The four exported worldlines alone cannot reconstruct their spatial correlations. The D2 angular distribution follows from its characteristics and D3 has its own analytic sky.

A future physical window needs the frame, transport between sites, volume element and proper length. For this plane model the longitudinal proper increment in reference units is $`e^A dx`$. Preserve the radiation energy and stress separately. In general smoothing $`rP`$ and dividing by smoothed $`r`$ differs from smoothing $`P`$. Compare the smoothed stress divergence with the divergence computed from the resolved state and test the constraint residuals. An isotropic effective source must also pass the separate FL dynamics test.

No smoothing kernel, effective stress, global slicing or new source has been assumed. Grid refinement holds the physical solution fixed and checks numerical error. The physical scale comparison remains a [later milestone](../PROJECT-PLAN.md#version-roadmap).

## 5. Reconstruction and closure

**Scope of the obstruction.** Let $`X`$ denote admissible covariant data and $`p(X)`$ the instantaneous local variables tested at the nodes, omitting the stress gradient. For an exact deterministic evolution law on those variables, a necessary condition at the same epoch and for the same equations is

```math
p(X_1)=p(X_2)
\quad\Longrightarrow\quad
\frac{d}{d\tau}p(X_1)=\frac{d}{d\tau}p(X_2).
```

Derivatives are taken along the corresponding dust worldlines. D17 violates this condition for the dipole. A spatially resolved field theory can already distinguish the two neighbourhoods by differentiation. The example places no such restriction on a different choice of state.

**Effective dynamics.** At a specified physical length $`L`$ let $`Y_L=\mathcal C_L[X]`$ denote the retained fields after a covariant comparison of tensors. A candidate closed description could take the form

```math
Z_L=(Y_L,G_L)\in\mathcal P_L,\qquad
D_t^{(L)} Z_L=F_L[Z_L],\qquad \mathcal K_L[Z_L]=0 .
```

Here $`G_L`$ represents additional information such as stress correlations, $`\mathcal P_L`$ is a proposed effective phase space and $`\mathcal K_L`$ denotes the effective constraints. The equations must propagate those constraints. The state may be a field, and a finite set of instantaneous variables may fail. Eliminating unresolved variables can leave memory and dependence on unresolved initial conditions, as in [the Mori–Zwanzig analysis of Gouasmi, Parish and Duraisamy (2016)](https://arxiv.org/abs/1611.06277). A history space or a conditional probability law may then be appropriate. A statistical closure must specify the ensemble and test its predictions as distributions.

At two resolutions, compare predictions for a common physical observable, such as the resolved flux, after specifying the matching map. For D4, test the residual between averaging the physical stress divergence and taking the resolved divergence of the effective stress. State the transport prescription and retain any unresolved correlation and commutator terms. The two effective spaces need not have identical coordinates or dimension. A successful fit at one scale alone gives no RG flow.

**What can observations reconstruct?** For a measured quantity $`y_L`$ along a specified worldline, one candidate is a vector of delays

```math
\big(y_L(t),y_L(t-\Delta t),\ldots,y_L(t-(m-1)\Delta t)\big).
```

[Takens’ embedding theorem (1981)](https://doi.org/10.1007/BFb0091924) gives a delay embedding for generic pairs of smooth dynamics and observations on a compact finite-dimensional manifold under its stated hypotheses. Such an embedding represents an existing state up to a change of coordinates. Physical closure asks which degrees of freedom are sufficient at a chosen scale. The full Einstein–Liouville hierarchy has no assumed finite-dimensional embedding here.

D3 provides a direct observability check. Its geometry and stress agree with FL throughout the evolution. Every delay vector formed solely from those identical histories remains identical. That is sufficient for their shared geometric history but cannot reconstruct the hidden radiation multipoles. Adding measurements sensitive to the radiation is a different experiment.

Separate [measurement noise as discussed by Eftekhari et al. (2016)](https://arxiv.org/abs/1609.06347) from [stochastic forcing of the dynamics in Stark et al. (2003)](https://doi.org/10.1007/s00332-003-0534-4). For a proposed reconstruction, compare instantaneous observables, physically augmented variables and delays on independent initial data. Vary the cadence, lag, history length and observational errors. Report prediction error, uncertainty calibration and constraint defects over a specified horizon. Use only information available before the forecast. The current samples have no pre-anchor history. A past-light-cone catalogue would require its own observation map before being interpreted as a worldline time series.

## 6. Which boundary?

The edge of the region where the almost-EGS hypotheses can be verified marks the reach of a sufficient estimate. D3 shows why that edge may be crossed without leaving FL geometry. A dynamical boundary requires evidence about trajectories on either side and the evolution of the boundary itself.

For a possible [classical KAM interpretation following Pöschel (2009)](https://arxiv.org/abs/0908.2234), first exhibit a sufficiently regular near-integrable Hamiltonian sector, its nondegeneracy and nonresonant frequencies. Determine whether any persistent invariant tori actually separate the accessible region. Higher codimension can allow transport around a torus. A change in a projected plot alone cannot locate a last invariant torus.

There is a direct check on the choice of sector. In the [conserved expanding dust model](STAGE-D-CONTRACT.md#2-exact-evolution-contract), $`\dot\rho_m=-3H\rho_m<0`$ for positive density. A trajectory retaining that density cannot recur to its initial state while it remains on this branch. A proposed recurrent sector would therefore need a justified reduction or a separate dynamics. Neither a KAM boundary nor a new effective theory has been established in D17.
