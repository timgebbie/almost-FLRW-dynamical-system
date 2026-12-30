# D13 — Third variations and the radiation smallness assumption

**v1.1.4 · 29 December 2026 · accepted checkpoint**

The [D10 estimate](STAGE-D10-CHARACTERISTICS.md#2-sufficient-conditions-for-three-ordered-derivatives) needs three derivatives of the entry map and independent smallness of the transported brightness difference. We derive a conditional bound for the last map derivative. We then examine what the redshift assumption already says about shear.

## 1. Ordered propagation

Use the geodesic dust congruence, curvature convention and local length parameter of [D11](STAGE-D11-VARIATION.md) and [D12](STAGE-D12-SECOND.md). All variations compare rays within one solution. The three commuting family labels $`a,b,c`$ are written from outermost to innermost. The labels are independent of $`s`$ on each ray. No equal-time surface is assumed. Recall

```math
\begin{aligned}
n&=u+e,\quad B=\nabla u,\quad Bu=0,\quad Q=e\cdot Be,\\
\nabla_s n&=Qn,\qquad \mathcal D_s e=f=-Be+Qe,\\
X_a&=\partial_a x,\quad J_{ab}=\nabla_a X_b,\quad
v_a=\mathcal D_a e,\quad \zeta_{ab}=\mathcal D_a v_b .
\end{aligned}
```

Write $`R`$ for spacetime curvature and $`C`$ for the curvature of the rest connection. Set $`U_{abc}=\nabla_a J_{bc}`$ and $`w_{abc}=\mathcal D_a\zeta_{bc}`$. For either connection $`D`$, write $`\mathscr K_a`$ for its curvature on $`(n,X_a)`$. Starting with $`D_sD_a=D_aD_s+\mathscr K_a`$ on the pullback gives the ordered rule

```math
\begin{aligned}
D_sD_aD_bD_c y
={}&D_aD_bD_c D_s y+\mathscr K_a D_bD_c y\\
 &+D_a(\mathscr K_b D_c y)+D_aD_b(\mathscr K_c y).
\end{aligned}
```

In particular, $`\nabla_s X_c=\nabla_c n`$ follows from torsion freedom. Commuting twice on this connecting vector and three times on the spatial direction gives

```math
\begin{aligned}
\nabla_s U_{abc}
 &=\nabla_a\nabla_b\nabla_c n+R(n,X_a)J_{bc}
   +\nabla_a[R(n,X_b)X_c],\\
\mathcal D_s w_{abc}
 &=\mathcal D_a\mathcal D_b\mathcal D_c f+C(n,X_a)\zeta_{bc}\\
 &\quad+\mathcal D_a[C(n,X_b)v_c]
       +\mathcal D_a\mathcal D_b[C(n,X_c)e].
\end{aligned}
```

Every derivative acts on the full bracket. For example with $`N_b=\nabla_b n`$,

```math
\begin{aligned}
\mathcal D_b[C(n,X_c)e]
  ={}&(\mathcal D_b C)(n,X_c)e+C(N_b,X_c)e\\
     &+C(n,J_{bc})e+C(n,X_c)v_b .
\end{aligned}
```

The next derivative includes $`C(n,U_{abc})e`$ as well as the second derivative of $`C`$. On the first two argument slots of $`C`$ use the spacetime connection. To evaluate the first line of propagation differentiate $`\nabla_c n=BX_c+v_c+u(e\cdot BX_c)`$ twice, lifting each spatial derivative by $`\nabla_a v=\mathcal D_a v+u(v\cdot BX_a)`$. For products in $`f`$ and $`Q`$ use all eight allocations of the three labels to two factors, retaining their order in each factor. For instance

```math
\begin{aligned}
(Be)_{abc}={}&B_{abc}e+B_{ab}v_c+B_{ac}v_b+B_{bc}v_a\\
 &+B_a\zeta_{bc}+B_b\zeta_{ac}+B_c\zeta_{ab}+Bw_{abc}.
\end{aligned}
```

Here the derivatives of the spatial endomorphism include the changing connecting fields. These rules determine all six orders without symmetrising the projected derivatives. Some checks are

```math
\begin{aligned}
U_{abc}-U_{bac}&=R(X_a,X_b)X_c,\qquad U_{abc}=U_{acb},\\
w_{abc}-w_{bac}&=C(X_a,X_b)v_c,\\
w_{abc}-w_{acb}&=\mathcal D_a[C(X_b,X_c)e],\\
e\cdot w_{abc}&=-v_a\cdot\zeta_{bc}-\zeta_{ab}\cdot v_c-v_b\cdot\zeta_{ac}.
\end{aligned}
```

The last line is the derivative of the unit direction identity in D12. The two adjacent interchanges generate every permutation. They involve different curvature actions.

## 2. The actual entry event

Let $`s_i(a,b,c)`$ be the transverse crossing and abbreviate its derivatives by $`s_a,s_{ab},s_{abc}`$. For either connection write $`\widehat D_a=D_a+s_a D_s`$ at the crossing. When differentiating a previous crossing coefficient use $`\widehat\partial_a s_b=s_{ab}`$. Off the section these coefficients can be extended constantly in the parameter $`s`$.

Apply the following ordered formula to $`y=e`$ and, with the spacetime connection, to the map $`y=x`$ where $`D_b x=X_b`$ and $`D_s x=n`$.

```math
\begin{aligned}
\widehat D_a\widehat D_b\widehat D_c y
=\widehat D_a\big[&
 D_bD_c y+s_b D_sD_c y+s_c D_bD_s y\\
 &+s_bs_c D_sD_s y+s_{bc}D_s y\big].
\end{aligned}
```

In particular $`D_sD_c e`$ contains curvature. The swap tests in Sec. 1 apply at entry after replacing the fields and derivatives by their hatted values, with $`T_a=X_a+s_a n`$ for the position derivative.

For a phase section put $`\gamma(s,a,b,c)=G(x,e)`$. For a scalar $`g`$ evaluated at entry define the sum over the three cyclic placements of the labels by

```math
\begin{aligned}
\mathcal L(g)={}&g_{ss}s_as_bs_c+g\,s_{abc}\\
 &+\sum_{\rm cyc}\big(
 g_{ab}s_c+g_a s_{bc}+g_{as}s_bs_c+g_s s_{ab}s_c
 \big).
\end{aligned}
```

On the right the subscripts of $`g`$ are partial derivatives at fixed values of the other parameters. This formula uses scalar derivatives only. Differentiate $`\gamma(s_i,a,b,c)=0`$ three times. The terms with at least one derivative of $`s_i`$ are exactly $`\mathcal L(\gamma_s)`$. Hence

```math
s_{abc}=-\frac{\gamma_{abc}+
 \left.\mathcal L(\gamma_s)\right|_{s_{abc}=0}}{\gamma_s}.
```

The first two shifts come from [D12, Sec. 3](STAGE-D12-SECOND.md#3-variation-of-the-intersection). Applying the same rule to the primitive of the logarithmic redshift yields

```math
A_{abc}=\int_{s_i}^0 Q_{abc}\,ds-\mathcal L(Q),\qquad
A=\ln(E_i/E_o).
```

There are fourteen lower-limit terms. All contribute with the lower-limit sign. The identical rule applies to the D10 residual $`r`$ with $`P=-4Q-n(\ln J)`$ in place of $`Q`$, for positive reference brightness $`J`$. If using another increasing ray parameter, transform **both** the density and the lower limit.

## 3. Conditional bound on the map

Use the positive dust norm and dimensionless units of [D12, Sec. 4](STAGE-D12-SECOND.md#4-what-the-estimate-requires). Let $`Y_j`$ bound the sum of position and direction derivative norms at order $`j`$, taking the maximum over unit receiving variations and orders of the labels. Assume bounded initial derivatives through order three and uniformly bounded flight length $`L`$. Sufficient geometric bounds on the tube are

| Field | Highest derivative needed here | Origin |
|---|---:|---|
| Kinematics $`B`$ | 3 | Derivatives of the direction force |
| Spacetime curvature $`R`$ | 1 explicitly | Position commutator |
| Rest curvature $`C`$ | 2 | Direction commutator |
| Section and transition maps | 3 | Implicit crossing and chart changes |

Deriving the rest curvature bound from the spacetime curvature generally costs **two** derivatives of the projected spacetime curvature. Include time slots, the lift of receiving directions, and derivatives of the connections on free slots. Require a uniform transverse margin in a fixed section normalisation, coverage of the received sky, uniqueness of the chosen intersection and compatibility on overlaps.

Every third-order term in Sec. 1 is linear in a third derivative, a product of first and second derivatives or a product of three first derivatives. With $`l=-s`$ choose nonnegative constants bounding the corresponding coefficient sums, including the changing norm. Then

```math
\begin{aligned}
D_l^+Y_3&\le M_1Y_3+M_2Y_1Y_2+M_3Y_1^3,\\
Y_3(l)&\le e^{M_1 l}Y_3(0)+\int_0^l e^{M_1(l-t)}
 (M_2Y_1Y_2+M_3Y_1^3)(t)\,dt .
\end{aligned}
```

The lower estimates of D11 and D12 bound the integrand uniformly on $`[0,L]`$. Sec. 2 then bounds the third entry variation. In uniformly regular frames these estimates supply the map bounds $`p_1,p_2,p_3`$ of D10 after conversion to its ordered horizontal derivatives. Control of a finite sample of rays alone cannot establish those uniform hypotheses.

## 4. Independent smallness audit

**Remove the common factor first.** Put $`\rho=r-\langle r\rangle`$ on the received sky. For the transported entry data $`H_{\rm in}=(h_0+b)\circ\Phi`$ one has exactly

```math
F=\frac{e^r H_{\rm in}}{\langle e^r H_{\rm in}\rangle}
 =\frac{e^\rho H_{\rm in}}{\langle e^\rho H_{\rm in}\rangle}.
```

The cancellation is pointwise in the receiving event and survives differentiation. The D10 proof therefore works with the four bounds on $`\rho`$ and the mean floor for the rescaled brightness. The original mean and absolute radiation energy still need separate control when used in the field equations.

| Input to the radiation estimate | Status after D13 |
|---|---|
| Bounded derivatives of the entire entry map | Conditional on Sec. 3, including all section and frame bounds |
| Bounded reference sky through third order | Independent data. Its transported ranks one to three must vanish throughout the region. A constant suffices. |
| Small incoming difference | Supply mixed position and direction bounds through third order or a direct bound on the composed difference. |
| Small directional log residual | Supply $`O(\epsilon)`$ bounds on $`\rho`$ and the ordered horizontal words through degree three. Bounded geometric derivatives do not imply this. |
| Positive received mean | Require a uniform floor after rescaling. Positivity at each event alone need not be uniform. |
| Absorption, energy and constraint estimates | Remain separate from photon transport. |

**Circularity.** Pointwise smallness of $`P`$ with its derivatives is a strong sufficient condition on a finite regular tube. It can require four derivatives of $`\ln J`$. More importantly, in the geodesic frame

```math
P=-4H-\dot{\ln J}-e^a D_a\ln J-4\sigma_{ab}e^ae^b,\qquad
\langle e_{\langle a}e_{b\rangle}P\rangle=-\frac{8}{15}\sigma_{ab}.
```

The last coefficient follows from the isotropic fourth angular moment and trace freedom. Two sky quadratures check all five independent shear components in the presence of unrelated monopoles and dipoles. Thus imposing small $`P`$ uniformly on the sky already bounds shear. This is a consistency test for a proposed solution. To use the integrated residual as an independent hypothesis one must still examine what its regional derivatives imply through the Liouville equation. Cancellation along one path cannot settle that question.

## 5. Controls and counterexample to an amplitude-only estimate

![Third redshift derivative and the regularity threshold for a prescribed residual](../figures/Third-panel.png)

[Fig. 15](../README.md#f15--what-must-remain-small). The residual in (b) tends to zero in all three families. Only the $`k^{-4}`$ example keeps the [third dipole derivative](STAGE-D13-THIRD.md#5-controls-and-counterexample-to-an-amplitude-only-estimate) of order $`\epsilon=1/k`$. The distinction matters for almost-EGS because the local redshift integrand already contains the shear. Assuming that integrand small would assume part of the geometric conclusion.

Left, the third angular derivative of log redshift in the Planck-normalised FL control. Right, the normalised third derivative of a dipole for prescribed sky weights. The right panel tests the smallness assumption independently of the FL solution.

### FL crossing and redshift

Use the [curved FL section of D12](STAGE-D12-SECOND.md#curved-fl-section). Implicitly differentiate the intersection with three copies of the received cosine variation. For $`\ell=\ln(1/a_{\rm FL})`$ at the entry time $`t_i`$ and fixed reception time,

```math
A_{zzz}=\ell'_i t_{i,zzz}
 +3\ell''_i t_{i,z}t_{i,zz}+\ell'''_i t_{i,z}^3.
```

The dashed line is the first term. The [entry table](../outputs/D13-entry.csv) includes direct centred differences on 121 cosines. The angular range is reduced to keep all stencil points on the sky. This control concerns $`A`$. The FL residual vanishes for $`J\propto a_{\rm FL}^{-4}`$.

### Rotating geodesic congruence

Use the [D11 kinematic control](STAGE-D11-VARIATION.md#rotating-geodesic-frame) with a curved section $`t+0.65+\mathbf m\cdot x+0.06|x|^2=0`$. Select the nearer past root. For each of eight rays vary receiving time, one spatial coordinate along a chosen unit vector, and an angle along the normalised sky curve. The [ray table](../outputs/D13-rays.csv) labels these T, X and S in outer-to-inner order.

The [calculation](../functions/third_variation.py) retains the eight mixed coefficients of three commuting labels, setting each label squared to zero. Distinct labels can represent the same input direction. Solve the crossing coefficient by coefficient. Apply the local rest projection after each derivative of the measured direction. Test both adjacent swaps with the flat-spacetime curvature action of D12. Independently intersect varied straight null lines, using nested fourth-order centred differences with a new projection at each level.

For the integral check use the affine parameter $`\lambda`$ with inertial time component of the photon tangent equal to one. Then $`ds=E\,d\lambda`$ and the density is $`EQ=-\partial_\lambda\ln E`$. Integrate its fixed-limit third variation by two Gauss rules, subtract all fourteen endpoint terms and compare with the differentiated log energy ratio. These are endpoint and integral tests in a flat kinematic model. They do not integrate the full curved-spacetime system in Sec. 1.

### Small amplitude with rapid spatial variation

Take $`H_{\rm in}=1`$, $`\mu=e_z`$ and a prescribed scalar weight

```math
r=c(Z)+\alpha\mu\sin(kZ),\qquad
\alpha=k^{-p},\qquad \epsilon=k^{-1}.
```

For $`m=\langle\mu F\rangle`$ and $`x=\alpha\sin(kZ)`$ direct integration yields $`m=\coth x-1/x`$ with the regular value zero at the origin. Its expansion $`x/3-x^3/45+O(x^5)`$ gives

```math
m^{(3)}(0)=-k^3\left(\frac{\alpha}{3}+\frac{2\alpha^3}{15}\right).
```

The ratio $`|m^{(3)}(0)|/\epsilon`$ is bounded in this family precisely for $`p\ge4`$ among positive powers. Even $`p=3`$ gives a third derivative of order unity. The [sky table](../outputs/D13-sky.csv) checks the formula by two angular quadratures, with and without a varying common factor, and compares with the D10 upper estimate. This example concerns a single spatial word of the normalisation map. It is a manufactured residual, with no claim that an Einstein–Liouville solution generates it.

[Configuration](../config/d13.json) · [Tests](../tests/check_third.py) · [Diagnostics](../diagnostics/D13-checks.txt) · [Figure PDF](../figures/Third-panel.pdf)
