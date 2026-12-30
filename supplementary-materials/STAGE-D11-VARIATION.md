# D11 — First variation of photon transport

**v1.1.2 · 28 December 2026 · accepted checkpoint**

[D10](STAGE-D10-CHARACTERISTICS.md) requires derivatives of the position and direction at which a received photon entered the region. Here we derive the first variation, including the change in the point of entry. The variation compares rays within one exact solution. No perturbation of a background metric is introduced.

## 1. Separation in the dust frame

Use [D1](STAGE-D-CONTRACT.md) and [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391), Eqs. (1)–(2). In the physical geodesic dust congruence set $`B^a{}_b=D_bu^a=Hh^a{}_b+\sigma^a{}_b+K^a{}_b`$, with $`K_{ab}=\varepsilon_{abc}\omega^c`$. Put $`n=u+e`$, where $`e`$ is the received unit spatial direction continued along the photon. Use the local dust length parameter $`s`$ increasing towards reception, with $`s=0`$ at the receiving event. Write $`\mathcal D_Y`$ for the projected connection along any spacetime vector $`Y`$, including its action on every tensor slot. Then

```math
Q=e\cdot Be=H+\sigma:ee,\qquad
f=\mathcal D_n e=-Be+Qe,\qquad
\nabla_n n=Qn,\qquad E'=-QE .
```

Here $`E`$ is photon energy and the prime differentiates along $`n`$. The tangent $`En`$ is affine. Vary the receiving event or the direction in a smooth ray family, at fixed parameter readout on each ray. The connecting field $`X`$ commutes with $`n`$ on the two-parameter family. Decompose it as

```math
X=\tau u+\xi,\qquad \tau=-u\cdot X,\qquad
\eta=\mathcal D_X e,\qquad e\cdot\eta=0 .
```

The scalar $`\tau`$ measures the timelike part of the separation. It is distinct from the later correction to the flight length. A horizontal receiving variation has $`\eta_o=0`$. A purely angular one has $`X_o=0`$ and a tangent vector on the sky. For a spatial vector $`v`$ we have $`\nabla_Y v=\mathcal D_Y v+u(v\cdot\nabla_Y u)`$. Apply this rule to $`\nabla_nX=\nabla_X n`$. Its time and space projections give

```math
\begin{aligned}
\tau' &= e\cdot B\xi-\xi\cdot Be=2e\cdot K\xi,\\
\mathcal D_n\xi&=B\xi+\eta-\tau Be .
\end{aligned}
```

Even if the connecting field starts spatial, the first equation generally produces a time component when the dust rotates. Equal ray parameter increments do not define a global rest surface. A separate check follows from the null character of $`n`$. Since $`n\cdot\nabla_X n=0`$, the product $`E(n\cdot X)`$ is conserved.

## 2. Direction and projected curvature

Use the curvature convention of [D8](STAGE-D8-ABSORPTION.md#2-ordered-derivatives-and-the-missing-estimates). Define $`\mathcal R^\perp(n,X)=[\mathcal D_n,\mathcal D_X]-\mathcal D_{[n,X]}`$. Commuting the derivatives on the rest bundle and varying $`Q`$ give

```math
\begin{aligned}
\delta Q &=(\mathcal D_X H)+(\mathcal D_X\sigma):ee+2\eta\cdot\sigma e,\\
\mathcal D_n\eta&=\mathcal R^\perp(n,X)e-(\mathcal D_X B)e
                 -B\eta+\delta Q\,e+Q\eta .
\end{aligned}
```

Here $`\mathcal D_X H=X(H)`$. The derivative of the skew part drops from the energy contraction. It remains in the direction equation. Taking the scalar product with $`e`$ gives $`e\cdot\mathcal D_n\eta=-f\cdot\eta`$, preserving tangency.

For any spatial vector $`v`$ the projection rule in Sec. 1 gives

```math
\mathcal R^\perp(n,X)v=hR(n,X)v
 -(v\cdot B\xi)Be+(v\cdot Be)B\xi .
```

Here $`R`$ denotes spacetime curvature. This formula follows by expanding both spacetime derivatives before projecting. The two quadratic terms account for the changing rest spaces. They can survive in flat spacetime. Replacing the projected curvature by the projected spacetime Riemann tensor alone generally gives a different first variation.

## 3. Crossing the entry surface

First consider a transverse spacetime section $`G(x)=0`$. Evaluate the fixed-parameter variation at the reference entry $`s_i<0`$. Differentiating the intersection condition gives the flight parameter correction and the two components of the entry map derivative,

```math
\delta s_i=-\frac{dG(X_i)}{dG(n_i)},\qquad
\widehat X_i=X_i+n_i\delta s_i,\qquad
\widehat\eta_i=\eta_i+f_i\delta s_i .
```

Thus $`dG(\widehat X_i)=0`$. For a direction-dependent section replace the numerator by $`dG(X_i,\eta_i)`$ and the denominator by $`dG(n_i,f_i)`$ in the horizontal and vertical splitting. A uniform transverse margin requires a bound on the ratio of the norm of the section differential to the absolute denominator. A mere choice of scale for $`G`$ has no physical effect.

The logarithmic redshift $`A=\log(E_i/E_o)`$ and the direction-dependent brightness residual $`r`$ of D10 obey

```math
\begin{aligned}
A&=\int_{s_i}^0 Q\,ds,\qquad
\delta A=\int_{s_i}^0 \delta Q\,ds-Q_i\delta s_i,\\
\delta r&=d\ln J_i(\widehat X_i)-d\ln J_o(X_o)-4\delta A .
\end{aligned}
```

The reception parameter is fixed. The reference brightness $`J`$ is direction independent on spacetime. The entry term matters even when $`\delta Q`$ vanishes. For the FL control with $`J\propto a^{-4}`$, $`A=\ln(a_o/a_i)`$ and the full residual vanishes including its derivative.

## 4. First derivative estimate

Express lengths in units of $`H_*^{-1}`$, rates in units of $`H_*`$ and curvature in units of $`H_*^2`$. Use the positive rest norm and bound the size of a connecting field by $`|\tau|+|\xi|`$. Write $`h_b,s_b,k_b`$ for upper bounds on $`|H|,\|\sigma\|_{\rm op},\|K\|_{\rm op}`$. Let $`g_\sigma,g_K`$ bound the full projected derivatives per unit connecting field, including the time slot. Let $`c`$ bound $`|\mathcal R^\perp(n,X)e|`$ per unit connecting field and put $`g=g_\sigma+g_K+c`$.

For $`Y=(|\tau|,|\xi|,|\eta|)^T`$ and backward distance $`l=-s`$ a componentwise upper right derivative satisfies

```math
D_l^+Y\le
\begin{pmatrix}
0 & 2k_b & 0\\
h_b+s_b+k_b & h_b+s_b & 1\\
g & g & 2s_b
\end{pmatrix}Y .
```

For the second row $`\xi\cdot K\xi=0`$. For the third row the isotropic expansion cancels between $`-B\eta`$ and $`Q\eta`$. The terms parallel to $`e`$ drop from the norm, including the expansion gradient. The remaining shear terms cost at most $`2s_b|\eta|`$ and the skew action on $`\eta`$ has zero contraction. At a zero vector use the norm of the projected forcing. No sign of dynamical growth follows from this upper bound.

If the matrix is bounded componentwise by a constant matrix $`M`$ along all rays of length at most $`L`$, positivity gives $`Y(l)\le\exp(lM)Y(0)`$. Bounded rates, a uniform section margin and the crossing formula then control the first derivative of the D10 entry map. For example, with $`g_H`$ bounding the full gradient of the expansion,

```math
|\delta A|\le
\int_{s_i}^0\!\big[(g_H+g_\sigma)(|\tau|+|\xi|)
                 +2s_b|\eta|\big]\,ds+(h_b+s_b)|\delta s_i| .
```

This bounds a derivative, with no smallness conclusion by itself. To estimate $`\delta r`$ more sharply, define $`P=-4Q-n(\ln J)`$ on the direction bundle. Then $`\delta r=\int_{s_i}^0 dP(X,\eta)\,ds-P_i\delta s_i`$. Independent $`O(\epsilon)`$ bounds on $`P`$ and its first horizontal and angular derivatives suffice on the stated finite tube. Angular differentiation includes the spatial gradient of $`\ln J`$. Importing a small shear estimate from the conclusion of almost-EGS would be circular.

A second variation differentiates the curvature action and the gradient of $`B`$. A third variation can require two curvature derivatives and three derivatives of $`B`$, as well as section derivatives and control of the redshift residual at the corresponding orders. This calculation establishes the first step only. The coupled Ricci and Bianchi constraints and higher uniform estimates remain open.

## 5. Independent controls

![Sensitivity of the entry point and angular transfer](../figures/Variation-panel.png)

[Fig. 13](../README.md#f13--how-do-neighbouring-rays-separate). The displacement of the entry event in (a) has both spatial and temporal parts. The [ray separation equation](STAGE-D11-VARIATION.md#1-separation-in-the-dust-frame) shows how vorticity can also generate a time component along a ray. In the separate angular example (b), only the direction-dependent remapping generates an octopole from rank four. A rigid rotation of the sky preserves angular rank.

Left, changing the received longitudinal direction cosine shifts both the position and time of entry in the D10 family. The circles use independently intersected rays. Right, two prescribed maps of the same sky. A common rotation preserves the angular rank. A direction-dependent angle can mix ranks. The right panel is a test of the projection, separate from the rotating congruence below.

### Curved FL entry

Only here take the [D10 flat FL control](STAGE-D10-CHARACTERISTICS.md#4-an-exact-family-with-a-finite-fourth-moment). Use conformal time $`\eta_c`$ and direction cosine $`z`$. For $`\eta_i=-d(1+\sin Z_i)`$ and $`Z_i-z\eta_i=Z-z\eta_c`$, direct differentiation yields

```math
\delta Z_i=\frac{\delta Z-z\delta\eta_c-(\eta_c-\eta_i)\delta z}
                  {1+zd\cos Z_i},\qquad
\delta\eta_i=-d\cos Z_i\,\delta Z_i .
```

The denominator is at least $`1-d`$. The [entry table](../outputs/D11-entry.csv) compares all three input derivatives against a fourth-order centred difference of the D10 intersection. The position and time below the integral must be varied together.

### Rotating geodesic frame

Use a flat spacetime solely as an independent kinematic test after deriving the covariant equations. In an inertial frame, a flow line with label $`b`$ has position $`x=(I+tA)b`$ and constant velocity $`Ab`$ for the matrix in [the configuration](../config/d11.json). Here $`A`$ denotes the test matrix. The field $`v=A(I+tA)^{-1}x`$ is geodesic and has nonzero rotation and shear near the origin. The test checks a uniform speed margin on the reference paths. There is no self-gravitating dust source in this test.

Shoot straight null lines with tangent $`k=(1,\hat d)`$ from the origin back to $`t+0.65+\mathbf m\cdot x=0`$, using the configured tilt $`\mathbf m`$. The direct calculation intersects each varied line, projects its direction into the local rest space and evaluates the logarithm of the energy ratio from $`E=-u\cdot k`$. The differential calculation integrates Secs. 1–3 along the reference line with $`ds=E\,dt`$. It evaluates the projected gradient of $`B`$ by complex-step differentiation. Rest vectors are embedded in the inertial frame for this test only. Fixed inertial direction at a varied receiver entails a local direction change, included in the initial data.

The [ray table](../outputs/D11-rays.csv) covers eight lines and three variations per line. Two independent step sizes check the position, projected direction and logarithmic redshift against the direct calculation. The negative controls suppress the projected curvature in the direction equation or measure the omitted endpoint correction. Their magnitudes are specific to this test and its units.

### Rigid and differential rotations

Take $`p=e_x+i e_y`$, $`S_3=\mathrm{Im}(p^3)`$ and $`T_4=\mathrm{Re}(p^4)`$. Remap the D10 sky $`1+\alpha T_4`$ by $`p\mapsto e^{i\theta}p`$, holding $`e_z`$ fixed. Compare $`\theta=\beta`$ with $`\theta=\beta e_x`$. For $`|\beta|<1`$ the latter is smooth and its azimuthal Jacobian is positive. Normalise each received sky by its own mean. A common rotation preserves degree four. In the second case the normalised octopole has derivative

```math
\left.\frac{d}{d\beta}\langle S_3 F\rangle\right|_0
=-4\alpha\langle S_3 e_x\,\mathrm{Im}(p^4)\rangle
=-\frac{128\alpha}{315}.
```

The denominator contributes zero because the initial numerator vanishes. The angular average is $`\int_{-1}^1(1-z^2)^4 dz/8=32/315`$. This map differs from the tangential displacement used in D10. The slope is not a vorticity growth rate. Whether a coupled physical model induces such a differential map requires its own propagation argument.

[Implementation](../functions/ray_variation.py) · [Checks](../diagnostics/D11-checks.txt) · [Test](../tests/check_variation.py) · [Sky table](../outputs/D11-sky.csv) · [Figure PDF](../figures/Variation-panel.pdf)
