# D8 — Propagation of rotation constraints and the almost-EGS comparison

**v0.13.0 · 28 December 2026 · accepted**

## 1. The dust frame

Use [D1](STAGE-D-CONTRACT.md) throughout. The unit timelike dust flow is geodesic. Project every free index. Write $`B^a{}_b=D_bu^a=Hh^a{}_b+\sigma^a{}_b+K^a{}_b`$ with $`K_{ab}=\varepsilon_{abc}\omega^c`$. Proper time is local to each integral curve. The calculation uses neither a metric ansatz nor a global equal-time surface. Assume smoothness on a regular flow tube and positive radiation energy density.

Let $`g=D\ln\mu`$, $`d=-\dot{\ln\mu}`$ and use $`\mathrm d`$ for the exterior derivative. The scalar commutators give two distinct relations

```math
\dot g_{\langle a\rangle}=-D_a d-B^b{}_a g_b,
\qquad C_a=(\mathrm{curl}\,g)_a-2d\omega_a=0.
```

In particular, $`D`$ cannot in general be replaced by a gradient on a dust rest slice. To test compatibility, evolve the first equation allowing $`g`$ as an independent spatial covector. Set $`\alpha=g+d u^\flat`$. For exact gradient data this is $`\mathrm d\ln\mu`$. In general $`i_u\mathrm d\alpha`$ equals the residual of the first equation, since $`\alpha(u)=-d`$ and the acceleration vanishes. When that residual vanishes, $`F=\mathrm d\alpha`$ is spatial and Cartan's identity gives $`\mathcal L_u F=0`$. Its spatial dual is $`C`$, since the dual of $`\mathrm d u^\flat`$ is $`-2\omega`$.

In a Fermi triad, the projected Lie equation for any transported spatial two-form reads $`\dot F+B^T F+FB=0`$. Dualising with $`F_{ij}=\varepsilon_{ijk}C^k`$ gives

```math
\dot C_{\langle a\rangle}=(-2Hh_{ab}+\sigma_{ab}+K_{ab})C^b.
```

This is homogeneous. The antisymmetric part drops out of the norm. Along a line with $`\dot\ell/\ell=H`$, an initial residual has the bound

```math
|C(\tau)|\le |C(\tau_0)|\left(\frac{\ell(\tau_0)}{\ell(\tau)}\right)^2
\exp\left(\int_{\tau_0}^{\tau}\|\sigma\|_{\mathrm{op}}\,ds\right).
```

For the second constraint, take a transported horizontal two-form dual to the dust rotation. The term $`K\omega`$ vanishes. This is precisely [D7](STAGE-D7-STRETCH.md) propagation. Its exterior derivative is horizontal by Cartan's identity and is itself Lie transported. Its spatial component is $`(D_a\omega^a)\varepsilon`$. Hence $`\dot{(D_a\omega^a)}=-3H D_a\omega^a`$, since the spatial volume form expands at rate $`3H`$. For geometric rotation the two-form equals $`-\mathrm d u^\flat/2`$ and is closed identically. The homogeneous law explains preservation when the rotation is carried as a separate variable subject to the transport law. Neither calculation covers the other Ricci and Bianchi constraints or controls numerical forcing errors.

## 2. Ordered derivatives and the missing estimates

Denote the projected connection on the rest bundle by $`\mathcal D`$, with curvature defined by the commutator minus differentiation along the Lie bracket. For a Fermi basis vector $`e_i`$, $`[u,e_i]=-B^j{}_i e_j`$. The exact rule on any spatial tensor $`X`$ is

```math
( D_i X )^{\cdot}
=D_i\dot X-B^j{}_iD_j X+\mathcal R^{\perp}(u,e_i)X.
```

The last term acts on every tensor index, including earlier derivative indices. It vanishes for a scalar. For $`A=\sigma-2Hh`$, the rotation gradient obeys

```math
( D_i\omega )^{\cdot}
=A D_i\omega+(D_i A)\omega-B^j{}_i D_j\omega
+\mathcal R^{\perp}(u,e_i)\omega.
```

With fixed $`H_*`$ use dimensionless proper time and scale each derivative and rate by $`H_*`$. Put $`w=\omega/H_*`$, and in the following estimate use scaled $`A,B`$ and curvature. For $`Z_j=|D^jw|`$, two applications of the rule and the triangle inequality give

```math
\begin{aligned}
\dot Z_2 &\le (|A|+2|B|)Z_2\\
 &\quad +(2|DA|+|DB|+r_1+r_2)Z_1
       +(|D^2A|+r'_1)Z_0 .
\end{aligned}
```

Use upper right derivatives at zeros. Here $`r_1,r_2`$ bound the curvature action with derivative index retained on vectors and rank-two tensors. The prime on $`r'_1`$ denotes a bound for the spatial derivative of the vector curvature action. For example the last line includes the terms from differentiating $`\mathcal R^\perp w`$ and commuting the derivative on $`Dw`$. Tensor norms must bound these contractions. For coefficient $`p`$ of $`Z_2`$ and remaining source $`s`$, the integrating factor gives $`Z_2(t)\le e^{P(t)}[Z_2(0)+\int_0^t e^{-P(v)}s(v)\,dv]`$ with $`P'=p`$, $`P(0)=0`$. Uniform bounds on these integrals along all lines would supply the external $`W_{DD}`$. The second derivatives of expansion and shear and the curvature derivative are additional inputs. Estimating them from a conclusion already requiring $`W_{DD}`$ would be circular.

## 3. A computable conditional test

Use [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391), Eqs. (13)–(14). The normalised gradient–shear pair is $`Y=f+Vw`$ after inversion of the low-moment equations. The subscripts on $`f,V`$ indicate suprema of ordered scaled derivatives over the region. These quantities describe the differentiated inverse. The symbol $`V`$ here has no connection to the D7 tilt. Require the inversion margins first. Let $`d/H_*\ge d_0>0`$ and $`|D(d/H_*)|/H_*\le d_s`$ in physical derivative notation. Write $`a=1/(\sqrt2 d_0)`$ and $`b_s=d_s/d_0`$.

```math
A_s=\begin{pmatrix}aV_D & aV_0\\ b_s+aV_{DD} & 2aV_D\end{pmatrix},
\qquad z_s=a\binom{f_D}{f_{DD}+V_0W_{DD}} .
```

The curl identity and its derivative imply $`W\le A_sW+z_s`$ componentwise for $`W=(W_0,W_D)^T`$. Set $`x=aV_D`$ and $`y=aV_0(b_s+aV_{DD})`$. The positive root and strict absorption test are

```math
\rho(A_s)=\frac{3x+\sqrt{x^2+4y}}{2},
\qquad \rho(A_s)<1\iff x<\tfrac12,\quad y<(1-x)(1-2x).
```

For nonnegative entries the equivalence follows by squaring with $`2-3x>0`$. Both strict inequalities are required. Only in this regime does the comparison yield $`W\le (I-A_s)^{-1}z_s`$. The right-hand side can still be large. Even a fixed gap below one requires control of the off-diagonals for a uniform inverse. Failure of the test is inconclusive about dynamical instability. The [calculator](../functions/absorption.py) evaluates supplied envelopes in floating point. Near a threshold use rigorous enclosures before making a proof claim.

## 4. Why the comparison is insufficient on its own

![F10](../figures/Absorption-panel.png)

[Fig. 10](../README.md#f10--what-does-the-rotation-bound-control). The [comparison matrix](STAGE-D8-ABSORPTION.md#3-a-computable-conditional-test) permits absorption of the coupled rotation and gradient terms when $`\rho(A_s)<1`$, in the coupled inequalities of [Gebbie (2026a), Eq. (14)](https://doi.org/10.5281/zenodo.24919391). Panel (b) exhibits a separate obstruction. Even at zero rotation coupling, the third octopole derivative grows as its amplitude falls. The rotation margin alone cannot establish regional smallness.

Left, contours of the conditional comparison on synthetic inputs. Right, the exact [D3 family](STAGE-D3-REGIONAL.md) sampled at streaming phase one. The third derivative is comoving. Its physical scaled value includes the factor $`(a_{\rm FL} H_*)^{-3}`$, uniformly bounded above and away from zero on the regular interval.

The D3 azimuthal harmonic has order three. It annihilates dipole and quadrupole projections identically. The octopole carries only transverse indices and depends on the longitudinal coordinate, so its divergence vanishes. The rotation source in the first two anisotropic equations is proportional to $`Kv`$ and $`K_{\langle a}{}^cP_{b\rangle c}`$. Thus $`V=0`$ wherever the inverse exists. Here $`C_{\rm dipole}=h/3`$ and the lower-right shear block is invertible by the directional support bound, with vanishing lower-left coupling. The free source also vanishes. The homogeneous redshift has $`d_s=0`$, so $`A_s=0`$ throughout. Yet the peak third derivative scales as $`k^2 K(1)`$ with $`K(1)>0`$. This is a loss of uniform control over a family. Every finite member is smooth. The example remains exactly FL and satisfies the geometric conclusion. It rules out promoting the absorption test to a proof of radiation regularity.

[Checks](../diagnostics/D8-checks.txt) · [Comparison grid](../outputs/D8-margin.csv) · [Vector figure](../figures/Absorption-panel.pdf). The numerical transport test uses a prescribed matrix history to check tensor algebra. It supplies no cosmological solution. No rotating comparison radius has been inferred from D6 or D7.
