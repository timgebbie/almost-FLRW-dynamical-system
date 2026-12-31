# E6 — Mixed derivatives at a dipole node

**v1.10.0 · supplementary edition v0.30.0 · 31 December 2026 · under review**

[Fig. 24](../README.md#f24--what-a-vanishing-dipole-can-conceal) · [Proper windows](STAGE-E1-PROPER-WINDOWS.md) · [Interval estimate](STAGE-E5-RESOLVED-DIPOLE.md) · [Numerical evidence](FIGURE-EVIDENCE.md#fig-24)

**Question.** Suppose the resolved dipole, its first derivatives and the commutator of its two mixed derivatives all vanish at a dust event. Must the mixed derivatives be small there?

**Result.** The vanishing quantities alone impose no such estimate. Two constrained radiation fields have identical initial means at two proper lengths, yet their mixed derivatives at a node have opposite signs. On a common regular interval the stronger [initial regularity condition](STAGE-D18-BOUNDS.md#3-finite-time-estimate) bounds both longitudinal components by a constant times $`\epsilon`$. The estimate uses information lost in the means.

## 1. Which derivatives are compared?

Use the geodesic dust frame, separately conserved dust and collisionless photons, and constant $`\Lambda`$. Restrict to [irrotational plane symmetry](STAGE-D4-PLANE.md#2-exact-reduction). Let $`n^a`$ be the longitudinal unit vector of the nonrotating orthonormal triad. The expansion rates in this frame are $`X,Y,Y`$ in units of $`H_{\rm ref}`$. The longitudinal and transverse log stretches satisfy $`\dot A=X`$, $`\dot B=Y`$, with a dot denoting $`\partial_\tau`$ at a fixed dust label, $`\tau=H_{\rm ref}(t-t_a)`$. Define $`D=e^{-A}\partial_x`$ and $`b=DB`$. The spatial triad is parallel along $`n^a`$. Comoving labels and longitudinal proper distance are available in this class. No global simultaneity assumption is needed for general dust.

Write $`\mathcal C_L[f]=f_L`$ for the [proper-volume mean](STAGE-E1-PROPER-WINDOWS.md#1-frame-observable-and-length) of a parallel-transported component over signed proper offsets $`-L/2\le\xi\le L/2`$ from a central dust worldline $`x_c`$. The transverse weight is $`w=e^{2B}`$. For bolometric brightness $`F`$ use $`(r,j)=r_0\langle(1,z)F\rangle`$, with $`z`$ the direction cosine and brackets the half-integral from −1 to 1. Form the local and resolved dipoles separately,

```math
v=j/r,\qquad v_L=j_L/r_L,\qquad
\mathcal T=\nu^{-1}\partial_\tau,\qquad
\mathcal D_1=\nu^{-1}D,\qquad \nu=H_*/H_{\rm ref}.
```

The operators here act at the centre of a window of **fixed proper length**. The derivative on the right acts first. In particular $`\mathcal D_1\mathcal T v_L`$ is the longitudinal gradient of the dipole rate. For a general vector field these are projected derivatives including the connection on all indices. In the longitudinal projection the parallel triad reduces them to the component operations above. Retaining both orders follows the [regional hypotheses](STAGE-D18-BOUNDS.md#1-what-is-being-counted) used in [Gebbie (2026a), Sec. III](https://doi.org/10.5281/zenodo.24919391).

## 2. The central commutator

The proper separation of adjacent dust centres changes at rate $`X_c=X(\tau,x_c)`$. Differentiating $`e^{-A_c}\partial_{x_c}`$ gives

```math
\mathcal T\mathcal D_1v_L-\mathcal D_1\mathcal T v_L
=-\frac{X_c}{\nu}\mathcal D_1v_L .
\tag{1}
```

No window-average expansion replaces $`X_c`$ in this identity. Substitution of $`X_L`$ changes the prediction by $`(X_c-X_L)\mathcal D_1v_L/\nu`$. This is second order in the [smooth near-FL family](#5-finite-time-control). It need not vanish exactly.

To compute the two terms independently, set $`Z=\int w\,d\xi`$, $`Q=Zr_L`$ and $`g=j-v_Lr`$. The [endpoint rule](STAGE-E1-PROPER-WINDOWS.md#2-spatial-commutator) yields

```math
D v_L=\frac{[wg]_-^+}{Q},\qquad
\dot v_L=\frac{\dot j_L-v_L\dot r_L}{r_L}.
\tag{2}
```

Use $`U(\xi)=-\int_0^\xi X\,d\zeta`$ for endpoint speed relative to the local dust. A fixed offset sees $`\dot f+U Df`$ and $`\partial_\tau\ln w|_\xi=2(Y+Ub)`$. For each of $`f=j,r`$ the [time transport formula](STAGE-E1-PROPER-WINDOWS.md#3-time-derivative-and-the-width-correction) gives

```math
\dot f_L=(\dot f)_L+\mathrm{Cov}_L(X+2Y,f)
+\frac{[wU(f-f_L)]_-^+}{Z}.
```

Differentiate the first expression of Eq. (2) along the central worldline, keeping the offsets fixed. With $`W=2(Y+Ub)`$ the result is

```math
\begin{aligned}
\partial_\tau(D v_L)&=
 \frac{[w\{Wg+\dot j+U Dj-\dot v_L r-v_L(\dot r+U Dr)\}]_-^+}{Q}\\
 &\quad -(D v_L)\left(W_L+\frac{\dot r_L}{r_L}\right).
\end{aligned}
\tag{3}
```

Independently, spatially differentiate the second expression of Eq. (2) across centres. Divide each result by $`\nu^2`$. Neither evaluation needs Eq. (1). The difference is the test in Fig. 24D.

## 3. Equal means and opposite mixed derivatives

Take the flat reference at $`A=B=b=0`$, fix the initial longitudinal expansion to $`X_s=1`$ for both signs $`s=\pm1`$, and set

```math
\begin{aligned}
F_s&=1+s\eta z\cos(kx),&
\alpha&=\frac{r_0\eta}{6k},\\
Y_s&=1+s\alpha\sin(kx),&
M_s&=2X_sY_s+Y_s^2-r_0-\lambda .
\end{aligned}
\tag{4}
```

Here $`M_s`$ is the scaled dust density and $`\lambda=\Lambda/H_{\rm ref}^2`$. Choose $`0<\eta<1`$ sufficiently small for positive dust. The reference is the dust–photon [Planck projection](../README.md#f1--flrw-from-first-principles). The new pair fixes even $`X_c`$, which varied between phases in the [earlier pair](STAGE-E2-WINDOW-PREDICTION.md#2-two-indistinguishable-states). Both pairs satisfy the [initial scalar and momentum constraints](STAGE-D18-BOUNDS.md#2-constrained-evolution). Indeed $`r=r_0`$, $`\Pi=0`$, $`j_s=s r_0\eta\cos(kx)/3`$, and

```math
2X_sY_s+Y_s^2-M_s-r_0-\lambda=0,\qquad 2DY_s=j_s .
```

The initial data for the two signs differ by a half-period translation. The comparison fixes the dust labels, orientation and marked centre. For $`k=16`$, the two windows $`L=\pi/8,\pi/4`$ span one and two full periods. Every centre sees the same mean brightness, $`X_L=Y_L=1`$, $`b_L=0`$ and $`M_L=3+\alpha^2/2-r_0-\lambda`$ for both signs. The scalar constraint evaluated on these means has the same residual $`-\alpha^2/2`$ in each case. The momentum residual is zero. The local transverse expansion differs and the local geometry is not assumed FL.

At the initial event $`\dot j=-2(X+Y)j`$. Its mean and the covariance with volume expansion in the flux transport law vanish by periodicity. The endpoint values coincide, with $`U_+-U_-=-L`$. Consequently

```math
v_L(0,x)=0,\qquad
\mathcal T v_L(0,x)=-\frac{s\eta}{3\nu}\cos(kx)\cos(kL/2).
\tag{5}
```

At $`kx_c=\pi/2`$ both the dipole and its time rate vanish. Reflection about the node with $`z\mapsto-z`$ preserves the initial data and the evolution equations. While the solution is smooth and unique this keeps the signed dipole zero on the marked line. Its neighbours need not have zero time rate. At the anchor $`\mathcal D_1v_L=0`$ everywhere, so Eqs. (1) and (5) give

```math
\left.\mathcal T\mathcal D_1v_L\right|_0
=\left.\mathcal D_1\mathcal T v_L\right|_0
=\frac{s\eta k}{3\nu^2}\sin(kx_c)\cos(kL/2).
\tag{6}
```

**Geometric origin.** The momentum constraint makes the hidden datum explicit. For Eq. (4), $`X=1`$ throughout the anchor and $`\theta=\Theta/H_{\rm ref}=X+2Y`$. Hence $`D\theta=2DY=j`$ there, with $`D`$ in reference units. At the node $`D\theta=0`$ while $`D^2\theta=Dj=-s r_0\eta k/3`$. Equation (6) can equally be written at that event as

```math
\mathcal D_1\mathcal T v_L
=-\frac{\cos(kL/2)}{r_0\nu^2}D^2\theta .
```

The means erase a spatial derivative of the expansion fixed by the unaveraged constraint. This identity uses the selected data and lengths. It is not a general reconstruction of expansion from a dipole.

For $`\eta=0.012`$ and $`\nu=1/2`$ this gives the following **signed component values** at the node.

| Initial phase | $`L=\pi/8`$ | $`L=\pi/4`$ | Commutator at either length |
|---|---:|---:|---:|
| Positive | −0.256 | +0.256 | 0 |
| Negative | +0.256 | −0.256 | 0 |
| Positive, half amplitude | −0.128 | +0.128 | 0 |
| FL | 0 | 0 | 0 |

A predictor given only the common mean profiles, $`X_c`$ and the vanishing first derivatives at the node must incur error at least $`\eta k/(3\nu^2)`$ on one sign. The full **spatial profile** of the resolved time rate would distinguish them. The sign flips with width because the endpoints sample opposite phases. The family parameter $`\epsilon`$ is separate from $`\eta`$.

**No uniform inference from the lower resolved data.** Keep $`x_c=\pi/32`$ and choose $`k=16(4m+1)`$ for integers $`m\ge0`$, with $`\eta=1/k`$. Both widths still span whole periods with the same two endpoint signs. The resolved time-rate profile tends to zero uniformly and the resolved dipole profile and gradient vanish initially. Yet Eq. (6) has magnitude $`1/(3\nu^2)`$ at the marked event for every member. These are compatible initial data, with no assertion of a common evolution interval for this sequence. They violate the stronger initial regularity condition of Sec. 5.

## 4. Why resolving the local derivative gives a different answer

The [local energy and momentum equations](STAGE-D18-BOUNDS.md#2-constrained-evolution) at the initial event give $`\dot r=-Dj-4(X+2Y)r/3`$ and $`\dot j=-2(X+Y)j`$. Hence

```math
\dot v=v Dv+\frac23(Y-X)v .
```

For either pair the mean of $`D\dot v`$ is zero over whole periods. For the fixed-$`X`$ data of Eq. (4), the mean of $`X Dv`$ also vanishes. Thus

```math
\mathcal C_L[\mathcal D_1\mathcal T v]
=\mathcal C_L[\mathcal T\mathcal D_1 v]=0
\quad\text{initially},
\tag{7}
```

although both corresponding derivatives of $`v_L`$ are nonzero at the node. In the earlier pair $`X=Y`$ the second mean in Eq. (7) instead equals $`r_0\eta^2/(36\nu^2)`$ from the correlation of $`X`$ and $`Dv`$. These comparisons resolve components of the local normalised dipole derivatives. The primary observable $`v_L`$ is always the ratio of the two resolved physical moments.

## 5. Finite-time control

Adopt the common interval, smoothness before caustics, fixed expanding reference, energy floor and constraint-compatible initial condition $`E(0)\le C_0\epsilon`$ of [D18, Secs. 2–4](STAGE-D18-BOUNDS.md#3-finite-time-estimate). Keep both proper widths shorter than the minimum period. As in [E5](STAGE-E5-RESOLVED-DIPOLE.md#2-the-moving-window), the dust label $`q`$ at offset $`\xi`$ solves $`\int_{x_c}^{q}e^A dx=\xi`$. Besides the bounded time derivatives of $`q`$, spatial differentiation gives

```math
\partial_{x_c}q=e^{A_c-A(q)},\qquad
\partial_\tau\partial_{x_c}q=
e^{A_c-A(q)}[X_c-X(q)-\partial_xA(q)\partial_\tau q] .
```

These coefficients are bounded on the common interval. Differentiating the integral of $`e^{2B}j`$ over fixed offsets once in each variable leaves a factor of $`j`$ or a derivative of $`j`$ in every term. D18 bounds each by $`C E(0)`$ since FL has zero flux. The corresponding energy integral per length has bounded derivatives and a positive lower bound. The quotient rule, the bounded central stretch and Eq. (1) now give

```math
\sup_{0\le\tau\le T,\,x_c}
\left(|\mathcal T\mathcal D_1v_L|+
      |\mathcal D_1\mathcal T v_L|\right)
\le C_T E(0)\le C_T C_0\epsilon .
\tag{8}
```

The constant is uniform in the stated family and the two fixed lengths. It can depend on the reference, interval, regularity neighbourhood, upper width, lower energy and stretch bounds and the fixed derivative scale. Short wavelengths cost initial derivatives in $`E(0)`$. For fixed $`k`$ the signed difference in Eq. (6) is compatible with Eq. (8). The numerical amplitude alone cannot certify the hypotheses.

## 6. Which geometry enters?

The longitudinal commutator uses the central expansion. Completing the tensor requires the transverse connection as well. In the physical central frame, with $`h_{ab}`$ the dust projector,

```math
D_a(v_L n_b)=n_a n_b Dv_L
             +b_c v_L(h_{ab}-n_a n_b)
```

in reference units. The transverse mixed derivative difference therefore contains $`\dot b_c v_L/\nu^2`$, with $`\dot b_c=j_c/2-b_cY_c`$ from the underlying momentum constraint. The mean profiles alone do not supply this coefficient. Choosing instead the connection from the transported area would give $`b_L=D\ln(Z/L)/2`$ and

```math
\dot b_L=D\big[Y_L+(Ub)_L\big]-X_c b_L
```

by [E1, Sec. 4](STAGE-E1-PROPER-WINDOWS.md#4-constraints-and-the-almost-egs-test). This is a different prescription. Its consistency with resolved constraints and transport needs a separate argument. Equation (8) covers two longitudinal components. It establishes neither the 45 resolved radiation norms nor a closed effective geometry or attraction to FL.

[Initial and finite-time checks](../diagnostics/E6-comparison.csv) · [Node histories](../outputs/E6-node.csv) · [Source code](../tests/check_mixed_dipole.py)
