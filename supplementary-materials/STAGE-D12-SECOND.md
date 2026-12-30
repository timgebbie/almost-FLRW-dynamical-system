# D12 — Ordered second variations of photon transport

**v1.1.3 · 28 December 2026 · accepted checkpoint**

[D10](STAGE-D10-CHARACTERISTICS.md) needs up to three derivatives of the map from the receiving sky to the incoming radiation. We take the second derivative here. Even in flat spacetime the order of differentiation can affect the direction measured in the changing rest spaces. The logarithm of the energy ratio is a scalar and gives a separate symmetry check.

## 1. Two variations within one solution

Work in the physical geodesic dust congruence of [D11](STAGE-D11-VARIATION.md). Let $`x(s,a,b)`$ be a smooth family of photon paths. The labels $`a,b`$ denote commuting parameters, with $`a`$ the outer derivative. They are not spacetime indices. On each ray $`s`$ measures dust length towards reception at $`s=0`$. It supplies no simultaneity convention between flow lines. Write $`n=u+e`$ for the tangent, $`X_a=\partial_a x`$ for a connecting field and $`\nabla_a`$ for the pullback derivative. Use $`\mathcal D`$ on rest slots and $`C=\mathcal R^\perp`$ with the sign in D11. Set

```math
\begin{aligned}
B&=\nabla u=Hh+\sigma+K,\qquad K_{ij}=\varepsilon_{ijk}\omega^k,\\
L&=Be,\qquad Q=e\cdot L,\qquad f=\mathcal D_s e=-L+Qe,\\
W_a&=BX_a,\qquad c_a=e\cdot W_a,\qquad v_a=\mathcal D_a e,\\
N_a&=\nabla_s X_a=\nabla_a n=W_a+v_a+c_a u .
\end{aligned}
```

Here $`Bu=0`$ and $`\nabla_s n=Qn`$. Define the spacetime second variation $`J_{ab}=\nabla_a X_b`$ and the ordered direction variation $`\zeta_{ab}=\mathcal D_a v_b`$. Torsion freedom, the curvature identity and unit normalisation give three checks,

```math
J_{ab}=J_{ba},\qquad
\zeta_{ab}-\zeta_{ba}=C(X_a,X_b)e,\qquad
e\cdot\zeta_{ab}=-v_a\cdot v_b .
```

In particular the second direction derivative generally has a component along the photon direction. Projecting it again onto the screen would discard that component.

## 2. Propagation at fixed ray parameter

In expressions acting on spatial vectors use $`B_a=\mathcal D_a B`$ and $`B_{ab}=\mathcal D_a(\mathcal D_b B)`$. This last derivative includes the change of $`X_b`$. For the full spacetime vector $`W_b`$ use $`W_{ab}=\nabla_a W_b=(\nabla_{X_a}B)X_b+BJ_{ab}`$. The required product rules are

```math
\begin{aligned}
L_a&=B_a e+Bv_a,\\
L_{ab}&=B_{ab}e+B_bv_a+B_av_b+B\zeta_{ab},\\
Q_a&=v_a\cdot L+e\cdot L_a,\\
Q_{ab}&=\zeta_{ab}\cdot L+v_b\cdot L_a+v_a\cdot L_b+e\cdot L_{ab},\\
f_a&=-L_a+Q_a e+Qv_a,\\
f_{ab}&=-L_{ab}+Q_{ab}e+Q_bv_a+Q_av_b+Q\zeta_{ab}.
\end{aligned}
```

Although $`K`$ cancels identically from $`e\cdot Be`$, it affects the direction and connecting fields. Commuting the outer derivative past propagation in $`\nabla_s X_b=N_b`$ gives

```math
\begin{aligned}
\nabla_s J_{ab}
 &= W_{ab}+\zeta_{ab}+c_bW_a+R(n,X_a)X_b\\
 &\quad+u\left(v_b\cdot W_a+v_a\cdot W_b+e\cdot W_{ab}\right).
\end{aligned}
```

The two terms involving first direction variations in the last line come from lifting the spatial derivative of $`v_b`$ and differentiating $`c_b`$. Start the direction calculation from $`\mathcal D_s v_b=f_b+C(n,X_b)e`$. A second commutation yields

```math
\begin{aligned}
\mathcal D_s\zeta_{ab}
 &= f_{ab}+(\mathcal D_a C)(n,X_b)e+C(N_a,X_b)e\\
 &\quad+C(n,J_{ab})e+C(n,X_b)v_a+C(n,X_a)v_b .
\end{aligned}
```

The derivative of $`C`$ uses the spacetime connection on its two argument slots and the projected connection on its spatial input and output. The last term comes from the outer commutation. It would be lost by simply varying the components of the force in a single fixed frame.

## 3. Variation of the intersection

Let $`G(x)=0`$ define a transverse incoming section. Evaluate all quantities below at the reference crossing $`s_i<0`$ unless otherwise indicated. Write $`s_a=\partial_a s_i`$ and $`T_a`$ for the tangent to the locus of entry events. The chain rule and two derivatives of the section condition give

```math
\begin{aligned}
s_a&=-dG(X_a)/dG(n),\qquad T_a=X_a+s_a n,\\
U_{ab}&=J_{ab}+s_a N_b+s_b N_a+s_as_b Qn,\\
s_{ab}&=-\frac{dG(U_{ab})+(\nabla^2 G)(T_a,T_b)}{dG(n)},\\
\widehat J_{ab}&=U_{ab}+s_{ab}n .
\end{aligned}
```

The term in $`Qn`$ is due to the non-affine parameter. For a section on the direction bundle let $`\gamma(s,a,b)=G(x,e)`$ along the family. Then $`s_a=-\gamma_a/\gamma_s`$ and

```math
s_{ab}=-\frac{\gamma_{ab}+\gamma_{as}s_b+\gamma_{sb}s_a+
                   \gamma_{ss}s_as_b}{\gamma_s}.
```

At the intersection $`\widehat v_b=v_b+s_b f`$. Differentiate this vector along the moving event, keeping the two cross terms in their indicated order,

```math
\widehat\zeta_{ab}=\zeta_{ab}+s_a\mathcal D_s v_b+s_b f_a
                          +s_as_b\mathcal D_s f+s_{ab}f .
```

Since $`\mathcal D_s v_b-f_b=C(n,X_b)e`$, subtraction gives $`\widehat\zeta_{ab}-\widehat\zeta_{ba}=C(T_a,T_b)e`$. This tests both the curvature convention and the moving intersection. The energy ratio satisfies

```math
\begin{aligned}
A&=\ln(E_i/E_o)=\int_{s_i}^0 Q\,ds,\\
A_{ab}&=\int_{s_i}^0 Q_{ab}\,ds
   -Q_a s_b-Q_b s_a-(\partial_s Q)s_as_b-Qs_{ab}.
\end{aligned}
```

The four lower-limit terms are symmetric as a group. For the brightness residual in D10 replace $`Q`$ throughout this integral formula by $`P=-4Q-n(\ln J)`$, with $`J`$ the positive reference brightness, distinct from the connecting field derivative $`J_{ab}`$. This follows by integrating the derivative of $`\ln J`$ on each ray. The factor four belongs to brightness transport.

## 4. What the estimate requires

Use the dimensionless units of D11. Give spacetime vectors the positive norm $`|X|_u=|u\cdot X|+|hX|`$. Put $`Y_a=|X_a|_u+|v_a|`$ and $`Y_{ab}=|J_{ab}|_u+|\zeta_{ab}|`$. Assume uniform bounds along the finite tube on $`B`$ through two derivatives, $`R`$, and $`C`$ through one derivative, including timelike slots. For example $`B_{ab}`$ splits into a covariant Hessian acting on $`X_a,X_b`$ and a gradient along $`J_{ab}`$. Thus every term of Sec. 2 is linear in the second variations or bilinear in the first. The change in the positive norm along the ray costs a further bounded multiple of $`|B|\,|J_{ab}|_u`$.

Take $`M_1,M_2`$ to bound the sums of the respective linear and bilinear operator norms, including that norm correction. For $`l=-s`$, comparison gives

```math
\begin{aligned}
D_l^+Y_{ab}&\le M_1Y_{ab}+M_2Y_aY_b,\\
Y_{ab}(l)&\le e^{M_1 l}Y_{ab}(0)+
 M_2\int_0^l e^{M_1(l-t)}Y_a(t)Y_b(t)\,dt .
\end{aligned}
```

Bounded reception data and the [first variation estimate](STAGE-D11-VARIATION.md#4-first-derivative-estimate) now control the fixed-parameter second variation. At the section also bound the first and second section derivatives relative to the absolute transverse derivative. The denominator must stay away from grazing incidence in a fixed normalisation.

To conclude $`r_{ab}=O(\epsilon)`$ on a uniformly finite tube, it suffices to supply independent $`O(\epsilon)`$ bounds for $`P`$ and its horizontal and angular derivatives through order two. This can involve three derivatives of $`\ln J`$. Bounded geometry alone leaves the size of this residual open. Using the desired almost-EGS shear estimate as input would make the argument circular. A third variation, uniform control of the incoming radiation and the coupled constraints remain outstanding.

## 5. Independent numerical comparisons

![Curved entry redshift and the projected direction commutator](../figures/Second-panel.png)

[Fig. 14](../README.md#f14--does-the-order-of-variation-matter). Interchanging the two ray variations in (b) changes the projected direction by the [projected curvature term](STAGE-D12-SECOND.md#1-two-variations-within-one-solution) $`\mathcal R^\perp(T_a,T_b)e_i`$, whereas the scalar log-redshift variations commute. Even in flat spacetime the observer rest spaces can have a curved projected connection. A scalar redshift calculation alone therefore misses a term in the ordered angular derivatives.

Left, the entry time term dominates the angular second derivative in this FL example. Right, the bars give the curvature prediction for the difference between derivative orders. The circles in both panels use direct intersections. The repeated angular derivative gives the zero control. Ray numbers on the plot start at one.

### Curved FL section

Only for this test take the spatially flat [Planck-normalised FL history](../config/p1.json). Write $`t`$ for conformal time and $`z`$ for the received direction cosine. As in D11, $`t_i=g(Z_i)=-d(1+\sin Z_i)`$ with $`d=0.45`$ and $`Z_i-zt_i=Z-zt`$. For linear variations of the receiving data $`(Z,t,z)`$, denote derivatives of the entry coordinates by $`Z_{i,a},t_{i,a}`$. Implicit differentiation gives

```math
\begin{aligned}
(1-zg')Z_{i,ab}&=zg''Z_{i,a}Z_{i,b}
 +z_a(t_{i,b}-t_b)+z_b(t_{i,a}-t_a),\\
t_{i,ab}&=g'Z_{i,ab}+g''Z_{i,a}Z_{i,b}.
\end{aligned}
```

Put $`w=1/a_{\rm FL}`$ and $`\ell=\ln w`$. In present Hubble units the expanding branch has $`w(0)=1`$ and $`w'=-\sqrt{\Omega_{r0}w^4+\Omega_{m0}w^3+\Omega_{\Lambda0}}`$. Thus $`A=\ell(t_i)-\ell(t)`$ and

```math
A_{ab}=\ell'_i t_{i,ab}+\ell''_i t_{i,a}t_{i,b}-\ell''_o t_at_b .
```

The [entry table](../outputs/D12-entry.csv) records the angular pair. The test compares all nine pairs at 121 cosines with nested fourth-order centred differences of directly evaluated endpoints at two step sizes. It checks the implicit crossing and energy formula in this particular FL family.

### Rotating geodesic congruence

Use the [flat kinematic control of D11](STAGE-D11-VARIATION.md#rotating-geodesic-frame) with eight independently seeded null directions. For each, take a repeated angular variation, a spatial and angular pair, and a temporal and spatial pair. Normalise the varied inertial sky vector before transforming to the local dust frame. Include its mixed normalisation derivative in the reception data. Integrate the ordered equations using $`ds=E\,dt`$ with inertial time here. The second gradient of $`B`$ uses a complex step on the first gradient, including the variation of the inner connecting field. The rest projectors are differentiated separately.

For the direct comparison intersect straight null lines with the tilted plane and evaluate the energy ratio. Project the inner direction difference into its local rest space **before** taking the outer difference, then project at the reference event. In this control $`R=0`$, but

```math
C(Y,Z)v=BZ\,(v\cdot BY)-BY\,(v\cdot BZ).
```

The [ray table](../outputs/D12-rays.csv) reports component errors in the test frame and commutator norms in the local rest space. It also records the effects of omitting the curvature gradient or redshift boundary terms. The curved FL test uses the reduced FL expressions. The rotating test exercises the general transport system with zero spacetime curvature and a plane section. Neither tests every term in a self-gravitating rotating solution or establishes a vorticity growth rate.

[Equations in Python](../functions/second_variation.py) · [Test](../tests/check_second.py) · [Configuration](../config/d12.json) · [Checks](../diagnostics/D12-checks.txt) · [Figure PDF](../figures/Second-panel.pdf)
