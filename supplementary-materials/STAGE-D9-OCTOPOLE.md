# D9 — Transport of the radiation octopole

**v1.1.0 · 28 December 2026 · accepted checkpoint**

The [D8 comparison](STAGE-D8-ABSORPTION.md) constrains rotation if the radiation estimates already hold. Here we isolate a separate question. What feeds the third ordered derivative of the octopole? We derive a sufficient transport estimate and test its sharpness in one exact family.

## 1. Projection in the dust frame

Use the [D1 conventions](STAGE-D-CONTRACT.md) and [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391), Eq. (21). The congruence is geodesic dust with arbitrary vorticity. Assume smooth collisionless brightness and positive radiation density on a regular flow tube. Spatial derivatives are horizontal, with every free index projected. No orthogonal foliation is assumed. Write $`g=D\ln\mu`$, $`S=\mathrm{div}\,v+v\cdot g+P:\sigma`$ and $`K_{ab}=\varepsilon_{abc}\omega^c`$. Denote the normalised rank-five PSTF moment by $`M`$. For the flux $`L_{dabc}=\langle e_d e_{\langle abc\rangle}\rangle_I`$ one has

```math
L_{dabc}=U_{dabc}+\frac37 h_{d\langle a}P_{bc\rangle}.
```

The trace-free projection here acts on $`abc`$ only. In the normalised brightness equation the angular drift is $`b=(h-ee)\sigma e+Ke`$. Integrating its derivative by parts on the unit sky uses $`\mathrm{div}_S b=-3\sigma:ee`$. Together with redshift, its contribution to the octopole rate is

```math
-3\left\langle [(\sigma+K)e]_{\langle a}e_b e_{c\rangle}\right\rangle_I
+2\left\langle(\sigma:ee)e_{\langle abc\rangle}\right\rangle_I .
```

The raw triple moment is $`R`$ plus the three distinct $`hv`$ terms divided by five. The raw fifth moment is $`M`$ plus the ten distinct $`hR`$ terms divided by nine and the fifteen $`hhv`$ terms divided by 35. These factors follow by tracing a pair and using $`e^ae_a=1`$. Six of each set survive contraction with shear and projection on $`abc`$. Thus the shear coefficients reduce to $`-3+12/9=-5/3`$ and $`-6/5+12/35=-6/7`$. The antisymmetric part kills the trace coupling to $`v`$. With $`(\mathcal A R)_{abc}`$ and $`J_{abc}`$ defined below, the exact equation is

```math
\begin{aligned}
\dot R_{\langle abc\rangle}&=(\mathcal A R)_{abc}+J_{abc},\\
(\mathcal A R)_{abc}
&= S R_{abc}-3K_{\langle a}{}^d R_{bc\rangle d}
-\tfrac53\sigma_{\langle a}{}^d R_{bc\rangle d},\\
J_{abc}
&=-D^d L_{dabc}-g^d L_{dabc}
-\tfrac67\sigma_{\langle ab}v_{c\rangle}
+2\sigma^{de}M_{abcde}.
\end{aligned}
```

All moments are physical brightness averages. No last angular rank has been set to zero. In particular, controlling $`U`$ through order two does not supply $`D^3\mathrm{div}\,U`$. Derivatives of the contraction $`\sigma:M`$ are also needed. Positivity bounds the undifferentiated moment but supplies no bound on its spatial derivatives.

## 2. Three ordered spatial derivatives

From here divide rates and derivatives by a fixed positive $`H_*`$ and curvature by $`H_*^2`$. Integrate in $`t=H_*(\tau-\tau_0)`$ along each dust worldline. Use metric-compatible tensor norms, retaining all derivative indices. Write $`X_j=D^jR`$, $`Z_j=|X_j|`$ and $`B=Hh+\sigma+K`$. With $`C_r`$ the action of $`\mathcal R^\perp(u,e_i)`$ on rank $`r`$ including the output index $`i`$, the [projected commutator](STAGE-D8-ABSORPTION.md#2-ordered-derivatives-and-the-missing-estimates) gives the recursion

```math
\dot X_{j+1}=D\dot X_j-B^T\cdot_1 X_{j+1}+C_{3+j}X_j .
```

Here $`B^T`$ acts on the newly introduced derivative slot. Each recurrence retains the order of all earlier slots. Three iterations put $`\mathcal A`$ on the radiation slots and $`-B^T`$ on each of the three derivative slots. All six skew actions drop out of the norm derivative. The shear action on the radiation slots costs at most $`5\|\sigma\|_{\rm op}/3`$ in total, and that on the derivative slots at most $`3\|\sigma\|_{\rm op}`$.

Define $`a_j,b_j,c_{r,j}`$ as nonnegative upper bounds for the contraction norms of $`D^j\mathcal A,D^j B,D^j C_r`$ respectively. They must include all free derivative slots. Frobenius bounds for the corresponding multilinear maps suffice. For the upper right derivative, including at zeros, we obtain

```math
\begin{aligned}
D^+ Z_3 &\le p Z_3+s,\qquad
p=S-3H+\tfrac{14}{3}\|\sigma\|_{\rm op},\\
s&=|D^3J|+(3a_1+3b_1+c_{3,0}+c_{4,0}+c_{5,0})Z_2\\
 &\quad +(3a_2+b_2+2c_{3,1}+c_{4,1})Z_1
 +(a_3+c_{3,2})Z_0 .
\end{aligned}
```

For example, the three curvature contributions before expanding products are $`D^2(C_3R)`$, $`D(C_4DR)`$ and $`C_5D^2R`$. The two derivatives acting on the first term produce two distinct first-derivative terms. They share a norm bound. No derivative interchange is used. The three $`DB`$ terms come from differentiating the first slot action twice and the second once. Although uniform rotation does no direct work on $`Z_3`$, derivatives of $`K`$ enter these coefficients. Curvature, the source and the evolution of the shear can also depend on rotation.

With $`P_3(t)=\int_0^t p(r)\,dr`$, the linewise estimate is

```math
Z_3(t)\le e^{P_3(t)}Z_3(0)
+\int_0^t e^{P_3(t)-P_3(r)}s(r)\,dr .
```

Initial $`O(\epsilon)`$ data, uniformly bounded forward exponential factors and uniformly $`O(\epsilon)`$ weighted integrals suffice. Take suprema over starting events and endpoints of the line segments in the region. The source term retains possible cancellations inside $`D^3J`$. Bounding its constituents separately costs fourth derivatives of $`U,P`$, third derivatives of $`g,\sigma,v,M`$, and the corresponding lower products. Derivatives of $`S`$ in $`\mathcal A`$ can additionally require fourth derivatives of $`v`$. Lower $`Z_j`$ must be supplied independently or bounded by the shorter recursions.

### Mixed derivatives

The spatial estimate alone does not cover every ordered word. A stronger sufficient set on a common finite interval is as follows.

- Supply spatial initial $`X_j=O(\epsilon)`$ for $`0\le j\le3`$. Require all spatial coefficient bounds used above, including the undifferentiated rates, to be uniform and $`D^jJ=O(\epsilon)`$ for $`0\le j\le3`$ throughout the tube.
- For mixed words require all ordered derivatives through degree two of $`\mathcal A,B`$ to be bounded, those through degree one of $`C_3,C_4`$ bounded, and all ordered derivatives of $`J`$ through degree two to be $`O(\epsilon)`$.

The spatial recursions close successively under these extra assumptions. In a remaining word pick the rightmost dot, which acts on $`D^jR`$ with $`j\le2`$. Replace it by the recursion and apply the remaining outer derivatives in order. Each resulting occurrence of $`R`$ has fewer time derivatives, so induction gives all 15 words through degree three, including the undifferentiated moment. These are conditional hypotheses on a solution. In particular they cannot be inferred from the initial low moments or from the D8 inverse. They do not close the Einstein–Liouville evolution.

## 3. Sharp test in the D3 family

Only for this test specialise to [D3](STAGE-D3-REGIONAL.md), where FL stress is exact. Keep the comparison parameter $`\epsilon=1/k`$ and replace the amplitude in that distribution by $`0\le A_k\le\epsilon`$. Use $`u=k\Delta\eta`$ for the phase and $`K(u)`$ for the scalar kernel of D3, distinct from the rotation tensor. The projection on the transverse harmonic $`T`$ gives

```math
R_T=A_k\cos(kZ)K(u),\qquad
U_{ZT}=-A_k\sin(kZ)K'(u),\qquad
\partial_\eta R_T=-\partial_Z U_{ZT}.
```

Here $`zT`$ is harmonic of degree four. The other source terms vanish. Three physical spatial derivatives give the dilution rate $`-3H`$, precisely the homogeneous coefficient in Sec. 2. Multiplication by $`(aH_*)^3`$ removes it. In conformal time the projected comoving source then has peak $`A_k k^4 |K'(u)|`$. The factor $`1/k`$ from the integration interval is essential.

Put $`b=(1-z^2)^3/4`$ and use the D3 polynomial $`g(z)`$ in this paragraph. The second signed moment vanishes. The cubic sine expansion with the fifth-order remainder and $`|g|\le1`$ yield, for $`0<u\le1`$,

```math
\frac{K'(u)}{u^3}\ge
\frac16\int_{-1}^{1} b g z^4\,dz
-\frac1{120}\int_{-1}^{1}b z^6\,dz
=\frac{17}{675675}>0 .
```

At a comoving point with $`|\sin(kZ)|=1`$ the differentiated source has fixed sign up to phase one. For this projected scalar the integrated bound is attained. The statement does not assert equality for the full tensor norm. In particular

```math
\max_Z|\partial_Z^3 R_T|= A_k k^3 K(1)
\quad\text{at}\quad \Delta\eta=1/k .
```

Thus $`A_k k^3=O(\epsilon)`$ is necessary for the required order on a common nonzero regular interval. It also suffices for this family. Each conformal or comoving derivative of the brightness perturbation costs at most $`k`$, while conversion to ordered physical derivatives brings bounded background factors and their derivatives on the fixed interval. The dipole and quadrupole vanish. The rank-four derivatives through order two are then bounded as well. This criterion is specific to this angular profile and family.

![Integrated flux and amplitude scaling](../figures/Octopole-panel.png)

[Fig. 11](../README.md#f11--when-is-a-bounded-derivative-small). The rank-four flux in (a) sources an octopole whose [third spatial derivative](STAGE-D9-OCTOPOLE.md#3-sharp-test-in-the-d3-family) scales as $`A_k k^3`$ at fixed streaming phase. On the blue curve in (b) that derivative stays bounded while its ratio to $`\epsilon=1/k`$ diverges. A uniform bound of order unity falls short of the almost-EGS hypothesis.

Left, the source and response rescaled by $`K(1)`$. Circles give independent phase integration. Right, the comoving third derivative divided by $`\epsilon K(1)`$ at phase one. The reference parameter is the same for all three curves.

| Amplitude | Third derivative at phase one | Interpretation |
|---|---|---|
| $`\epsilon`$ | $`k^2 K(1)`$ | Original D3 divergence |
| $`\epsilon/k^2`$ | $`K(1)`$ | Bounded, yet the required smallness fails |
| $`\epsilon/k^3`$ | $`\epsilon K(1)`$ | Required order attained |

The middle family is especially useful. Even its rank-four derivatives through degree two are uniformly $`O(\epsilon)`$ by the same direct differentiation. The lower octopole derivatives through degree two have that order too. Its third derivative has a fixed nonzero peak, while the geometry stays FL. This separates the loss of the required order from blow-up and from geometrical instability.

## 4. Verification and next calculation

The [test](../tests/check_octopole.py) compares the [moment equation](../functions/octopole.py) with direct differentiation of unnormalised brightness followed by monopole removal. The manufactured skies have degree at most six. The checks include isotropic, pure rotation and pure shear cases. They test local algebra. The exact family tests transport, independently of those local data.

[Checks](../diagnostics/D9-checks.txt) · [Phase history](../outputs/D9-transport.csv) · [Mode table](../outputs/D9-scaling.csv) · [Vector figure](../figures/Octopole-panel.pdf)

The next question is whether regularity of the full brightness along characteristics controls these derivatives without imposing a finite multipole closure. Distinguish regularity of the initial distribution, angular deflection and the derivative bounds required of the evolving geometry. The remaining Ricci and Bianchi constraints and general nonlinear almost-EGS stability are open.
