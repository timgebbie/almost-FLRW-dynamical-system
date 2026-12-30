# D19 — What do the linked views tell us about stability?

**v1.4.0 · 29 December 2026 · [accepted](../AUDIT.md#d19-acceptance)**

[Fig. 19](../README.md#f19--from-the-fl-orbit-to-local-departures) · [Vector figure](../figures/AlmostFLRW-Linked-Views.pdf) · [Signed fields](../outputs/D19-views.csv) · [Checks](../diagnostics/D19-checks.txt)

The two highlighted dust worldlines have the same initial energy density, expansion, shear and quadrupole norm. They acquire opposite shear. At two other sites the radiation sky is initially isotropic and a dipole develops. The distinction between a signed source, a regional bound and a geometric response is essential to reading the figure.

## 1. The initial data and their signs

Use the geodesic dust congruence of [D1](STAGE-D-CONTRACT.md) and the constrained [D4 plane class](STAGE-D4-PLANE.md). The sources are conserved dust, collisionless photons and constant $`\Lambda`$. In the dust triad choose the longitudinal direction towards increasing $`x`$. Use $`\tau=H_{\rm ref}(t-t_a)`$ along each worldline. Matching elapsed proper times requires no global simultaneity assumption. Comoving spatial labels are available in this irrotational example.

For photon direction cosine $`z`$, take the initial bolometric brightness relative to the uniform anchor monopole to be

```math
F(0,x,z)=1+\eta\cos(kx)\frac{3z^2-1}{2},
\qquad \eta=0.02,\quad k=4 .
```

The angular average of the added term vanishes. Its first moment vanishes by parity. Its longitudinal second moment involves $`\langle z^2(3z^2-1)/2\rangle=2/15`$. In physical units the longitudinal pressure is $`p_\parallel=\mu/3+\pi_{11}`$. Hence

```math
P=\frac{\pi_{11}}{\mu}=\frac{p_\parallel}{\mu}-\frac13,
\qquad P(0,x)=P_0\cos(kx),\qquad P_0=\frac{2\eta}{15}.
```

Here $`\eta`$ is the brightness amplitude called $`\alpha`$ in [D17](STAGE-D17-STATE-COMPARISON.md). The crest has more longitudinal pressure than an isotropic sky of the same energy density. The trough has less. Both pressures are positive. These names identify the same sites throughout the evolution, even when the radiation fraction has the opposite ordering.

Let $`h=H/H_{\rm ref}`$, $`s=\sigma_{11}/H_{\rm ref}`$, $`S=s/h`$, $`r=\kappa\mu/H_{\rm ref}^2`$ and $`v=q_1/\mu`$ for radiation energy flux $`q_1`$. Write $`D_1`$ for the projected longitudinal derivative in anchor units. The initial frame has $`h=1`$, $`s=v=0`$ and $`D_1=\partial_x`$ on scalars. The trace-free Gauss constraint gives $`E_{11}/H_{\rm ref}^2=-r_0P/2`$. Together with shear propagation and photon momentum conservation it gives

```math
\left.\frac{dS}{d\tau}\right|_0=r_0 P(0,x),
\qquad
\left.\frac{dv}{d\tau}\right|_0=-D_1P(0,x).
```

| Dust worldline at the anchor | Initial $`P`$ | Initial $`D_1P`$ | Initial shear rate | Initial dipole rate |
|---|---:|---:|---:|---:|
| Crest, $`x=0`$ | $`+P_0`$ | 0 | $`+r_0P_0`$ | 0 |
| First node, $`x=\pi/8`$ | 0 | $`-kP_0`$ | 0 | $`+kP_0`$ |
| Trough, $`x=\pi/4`$ | $`-P_0`$ | 0 | $`-r_0P_0`$ | 0 |
| Second node, $`x=3\pi/8`$ | 0 | $`+kP_0`$ | 0 | $`-kP_0`$ |

In the present [Planck-normalised reference](../config/p1.json), $`r_0P_0\simeq4.36\times10^{-7}`$ and $`kP_0\simeq0.01067`$. The signs of oriented dipole components reverse with the triad. The pressure along the axis and the shear along it are unchanged by reversing that axis.

## 2. Why the radiation fraction has the opposite ordering

Panel C compares $`\Omega_r=r/(3h^2)`$ with the exact FL value at the same elapsed time. Write $`\Delta`$ for local minus FL and a prime for $`d/d\tau`$ in this section. The initial radiation fractions and their first derivatives agree. The initial densities and expansion agree, and the shear contribution to Raychaudhuri is quadratic. Thus $`\Delta h=\Delta h'=\Delta h''=0`$ at the anchor. It follows that $`(\Delta\Omega_r)''_0=\Delta r''_0/3`$.

In the [plane balances](STAGE-D18-BOUNDS.md#2-constrained-evolution), let $`j=rv`$ and $`b=D_1B`$ with $`B`$ the transverse log stretch. The photon energy equation is

```math
r'=-4hr-D_1j-2bj-\frac32 srP .
```

The last term is the contraction of shear with anisotropic stress. Initially $`b=j=s=0`$ everywhere, $`j'_0=-r_0D_1P`$ and $`s'_0=r_0P`$. The commutator contribution to $`(D_1j)'`$ vanishes there because $`D_1j=0`$. Differentiating once and subtracting FL gives

```math
\left.(\Delta\Omega_r)''\right|_0
=\frac{r_0}{3}\left(D_1^2P-\frac32 r_0P^2\right)_0
=\frac{r_0}{3}\left(-k^2P-\frac32 r_0P^2\right)_0 .
```

At the crest the initial pressure gradient vanishes but its divergence drives flux out of the neighbourhood. At the trough it drives flux in. For these data the transport term dominates. The shear work contributes with the same sign at both extrema. Exact antisymmetry of the two histories at equal elapsed time is unnecessary.

The two initial second derivatives are approximately $`-2.32544\times10^{-6}`$ and $`+2.32544\times10^{-6}`$. At $`\tau=0.6`$ the sampled offsets are $`-2.85311\times10^{-8}`$ and $`+2.85311\times10^{-8}`$. The initial identity explains the onset. The later signs come from evolving the full equations.

## 3. Which almost-EGS quantities are visible?

In the plane triad the normalised quadrupole and shear have longitudinal components $`P,S`$ and two equal transverse components $`-P/2,-S/2`$. In the Frobenius convention of D1,

```math
\lVert P_{ab}\rVert=\sqrt{3/2}\,|P|,
\qquad
\frac{\lVert \sigma_{ab}\rVert}{H}=\sqrt{3/2}\,|S|.
```

At both extrema the first norm is initially about 0.003266. The value alone cannot give the sign of the shear rate. At the nodes the norm vanishes but the initial absolute longitudinal derivative is maximal. This is why an almost-EGS hypothesis covers a region.

| Evidence | Role in the argument | Limitation |
|---|---|---|
| A. FL reference | The blue orbit has RW symmetry and the specified FL dynamics. The highlighted interval fixes the comparator. | One orbit represents only one choice of FL parameters. Near-flatness is independent. |
| B. $`P`$ and $`S`$ | One signed radiation input and one geometric response. | Neither the gradients nor the higher radiation moments follow from those coordinates. The initial D2 matches separate from D4 under evolution. |
| C. $`\Delta\Omega_r`$ | A change in the local fraction at matched time. | It depends on both $`\mu`$ and $`H`$. It is neither a quadrupole norm nor the smallness parameter. |
| [D18 regional inventory](../diagnostics/D18-inventory.csv) | The dipole, quadrupole and octopole and their ordered derivatives through order three give 45 small norms. Seven fourth-moment norms stay bounded. Ten further entries record budgets, regularity and margins. | These are tests of a constrained state. Their count gives no phase-space dimension. The rotating absorption test does not apply in D4. |

**What controls the family?** In [D18](STAGE-D18-BOUNDS.md#3-finite-time-estimate), $`\epsilon`$ controls a family of regional bounds with constants independent of the member. The chosen fixed scale $`H_*`$ in those bounds can differ from the plotting unit $`H_{\rm ref}`$. For this initial sky each extra longitudinal derivative contributes a factor of $`k`$. A sufficient scaling for D18 is

```math
|\eta|(1+|k|)^3\le c\epsilon .
```

Together with compatible initial frame data, common smooth existence and the stated margins, the stronger initial bound on the full brightness yields finite-time control. The single plotted amplitude supplies no calibrated $`\epsilon`$ or stability radius. The mesh contains trajectories from one solution. Its edge is set by the sampling domain.

**What the projection misses.** The [D3 solution](STAGE-D3-REGIONAL.md) has identical plotted coordinates to FL while the [D9 family](../outputs/D9-scaling.csv) loses a uniform radiation derivative bound. Even perfect agreement with the blue curve cannot certify the almost-EGS hypotheses. Conversely, failure of a sufficient bound need not entail geometric instability. Vorticity vanishes by symmetry here. A future rotating comparison must retain its direction and constraints as well as its magnitude.

## 4. Reproduction and next test

The [check](../tests/check_views.py) replays 128 sites and 32 angular nodes over 480 steps and 31 proper times. It checks reflection, translation, the four D17 histories, both constraints, the D2 and D3 controls and a [second evolution](../functions/plane_bounds.py) with the D18 tolerance. A separate symbolic calculation differentiates the fraction twice using the D18 principal expansion rates, leaving the pressure rate arbitrary. It cancels at the anchor. A six-sample forward difference checks the initial second derivative to absolute tolerance $`10^{-10}`$. This difference resolves the dominant term only. The small quadratic term follows from the analytic balance. Both formulations use the same spatial discretisation.

The [table](../outputs/D19-views.csv) retains a complete period in unscaled display variables, including both nodes, signed dipole, gradient and curvature. The [plot](../scripts/make_linked_views.py) uses 17 sites across a half-period. Reflection preserves both displayed heights but reverses the oriented gradient and flux. The 31 samples are matched by dust proper time. The azimuth and elevation are 34 and 25 degrees, with surface opacity 0.44 and perspective parameter 0.49. Dashed coloured curves in B and C project onto the common expansion–quadrupole plane. The dashed Milne edges in A are density-simplex edges.

The [next proposed comparison](../PROJECT-PLAN.md#connection-to-the-covariant-rg-project) asks whether resolving a physical region preserves the stress divergence that drives the flux. It needs the underlying spatial fields, a transport prescription and a proper length. The figure varies time at fixed resolution and locates no ultraviolet or infrared fixed point.
