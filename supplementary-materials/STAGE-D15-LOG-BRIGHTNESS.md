# D15 — Two projections of the same received sky

**v1.1.6 · 29 December 2026 · accepted checkpoint**

The logarithm of positive received brightness removes the choice of incoming section from the [D14 shear equation](STAGE-D14-RESIDUAL.md). What does this gain cost? A finite fourth harmonic can make the logarithmic quadrupole insensitive to two shear components. The normalised brightness operator of [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) retains a positive lower bound on the same sky.

## 1. Received brightness in the geodesic dust frame

Use [D1](STAGE-D-CONTRACT.md#exact-angular-equation) and [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391), Eqs. (2)–(5) and (8)–(9). Work in a regular region with full angular coverage and strictly positive collisionless brightness $`I`$. Use the physical geodesic dust velocity. Take projected derivatives on all free slots. The horizontal lift holds the received direction parallel in the rest connection. Write

```math
\begin{aligned}
\mathcal H_e&=\partial_u^{\rm h}+e^aD_a^{\rm h},\qquad
\mathcal L=\mathcal H_e+f\cdot\nabla_S,\\
f&=-\sigma e+s_\sigma e-Ke,\qquad
s_X=e^a X_{ab} e^b,\qquad K_{ab}=\varepsilon_{abc}\omega^c,\\
\mathcal L I&=-4(H+s_\sigma)I .
\end{aligned}
```

Here $`\mathcal H_e`$ denotes the horizontal derivative only. Uniform angular averages are denoted by brackets. Set

```math
F=\frac{I}{\langle I\rangle},\qquad
L=\ln F-\langle\ln F\rangle,\qquad
F=\frac{e^L}{\langle e^L\rangle}.
```

Subtracting a common angular mean removes the same term from every direction. For any fixed brightness unit $`I_*`$ put $`c=\langle\ln(I/I_*)\rangle`$. Then $`L=\ln(I/I_*)-c`$ and

```math
\mathcal L L=-4(H+s_\sigma)-\dot c-e^a D_a c .
```

This identity uses the local kinetic equation only. The reference brightness, flight length and section of D10 drop out. For comparison, in D10 variables $`L`$ is the sum of the centred integrated residual and the centred logarithm of the transported incoming factor. Omitting the latter would generally change the sky. No simultaneous rest surface is assumed.

## 2. The two shear equations

Let $`S_{ab}=e_{\langle a}e_{b\rangle}`$. Denote the unweighted log moments by $`L_\ell=\langle e_{\langle A_\ell\rangle}L\rangle`$. The D14 angular integration by parts applies because the derivatives of $`c`$ have no quadrupole. It gives

```math
\begin{aligned}
\mathcal M_L(\sigma)&=-T_L-[K,L_2],\\
T_L&=\langle S\,\mathcal H_e L\rangle
    =\left\langle S\,\frac{\mathcal H_e F}{F}\right\rangle ,\\
\mathcal M_L(X)&=\frac8{15}X-\frac67\,{\rm PSTF}(X L_2)-5L_4:X .
\end{aligned}
```

The matrix commutator is $`[K,L_2]=K L_2-L_2 K`$. This equation eliminates the scalar density and its gradient. It requires horizontal derivatives over a region. In particular $`T_L`$ contains the projected time derivative of the log quadrupole and spatial derivatives of the log dipole and octopole.

Write $`(v,P,R,U)`$ for the first four moments weighted by $`F`$, and $`g_\mu=D\ln\mu`$ with $`\mu=4\pi\langle I\rangle`$. Using the operators $`C,N,B,M`$ of D1, [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) gives

```math
\begin{aligned}
C g_\mu+N\sigma&=-r_1-Kv,\\
B g_\mu+M\sigma&=-r_2-[K,P],\\
r_1&=\langle e\,\mathcal H_e F\rangle-v\,{\rm div}\,v,\\
r_2&=\langle S\,\mathcal H_e F\rangle-P\,{\rm div}\,v,\\
M(X)&=\frac8{15}X+\frac{10}{7}\,{\rm PSTF}(X P)-U:X-P(P:X).
\end{aligned}
```

The normalised calculation uses the coupled system. In general the shear after eliminating the density gradient is governed by $`M-BC^{-1}N`$. Coercivity of $`M`$ alone need not supply the coupled margin. The two rotation terms in the coupled equations and the one in the log equation are retained.

For a uniform smallest singular value $`m_L>0`$ the log equation implies

```math
|\sigma|\le \frac{|T_L|+|[K,L_2]|}{m_L}.
```

The [D14 bound](STAGE-D14-RESIDUAL.md#3-a-sufficient-margin-and-a-weaker-input-test) gives the sufficient positive margin $`8/15-4\|L\|_\infty/5`$ when this is positive. Invertibility can also hold on an indefinite branch. A negative eigenvalue alone does not give a dynamical growth rate. At a zero eigenvalue the quadrupole equation loses the corresponding shear component.

## 3. A singular log projection at finite brightness

Extend the cubic angular pattern of [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391), Sec. VI. In a local orthonormal triad put

```math
C_4(e)=e_1^4+e_2^4+e_3^4-\frac35,\qquad
F_a=\frac{\exp(aC_4)}{\langle\exp(aC_4)\rangle},\qquad L=aC_4 .
```

The dimensionless $`a`$ here is an angular amplitude. The centred quartic is a pure degree-four harmonic. Reflections kill odd moments and permutation symmetry forces each trace-free quadrupole to vanish. Thus both descriptions have vanishing ranks one to three, with a finite fourth moment for nonzero amplitude. This sky is compatible with the exact flat FL sector. Take a positive integrable spectral profile of the conserved product of FL scale factor and photon energy, multiply by $`F_a`$ and use the parallel homogeneous triad. The direction is then constant along the characteristics and the stress is isotropic. The angular mean preserves the original photon energy density.

**Logarithmic operator.** For unit PSTF $`X`$ its Rayleigh quotient is

```math
X:\mathcal M_L(X)=\frac8{15}-5a\langle C_4\,s_X^2\rangle .
```

By cubic symmetry the two trace-free diagonal modes share one eigenvalue and the three off-diagonal modes another. Sign changes remove cross terms between these spaces. To compute the diagonal value take $`X={\rm diag}(-1,-1,2)/\sqrt6`$ and $`z=e_3`$. Its contraction is $`s_X=\sqrt{2/3}\,P_2(z)`$. The azimuthal mean of $`C_4`$ is $`2P_4(z)/5`$, where $`P_j`$ are Legendre polynomials. Since $`\langle P_2^2P_4\rangle=2/35`$, the diagonal angular integral is $`8/525`$. The correction has zero operator trace because $`\sum_i s_{X_i}^2=2/3`$ for an orthonormal PSTF basis. Hence

```math
\lambda_{\rm diag}=\frac8{15}\left(1-\frac a7\right),\qquad
\lambda_{\rm off}=\frac8{15}+\frac{16a}{315}.
```

At $`a=7`$ exactly two eigenvalues vanish and the other three equal $`8/9`$. The sky stays strictly positive. The range $`-4/15\le C_4\le 2/5`$ yields $`F_7\ge e^{-14/3}`$ everywhere. The [quadrature](../outputs/D15-cubic.csv) gives a minimum of about 0.06879 by evaluating the exact angular minimum and numerically integrating the normalisation.

**Normalised operator.** Here $`C=h/3`$, $`B=N=0`$ and the coupled shear operator reduces to $`M`$. For unit $`X`$,

```math
X:M(X)=\frac23-\langle F_a s_X^2\rangle
  \ \ge\ \frac23-\langle F_a |Xe|^2\rangle=\frac13 .
```

This recovers the lower bound of [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) independently of the size of the fourth moment. At the same amplitude the numerical minimum eigenvalue is about 0.42198.

**What is invisible?** The exact FL history above has zero shear. In a separate local angular test set the spatial derivatives and rotation to zero and supply each unit diagonal shear to the Liouville equation. The log quadrupole derivative vanishes for both, while the ordinary quadrupole derivative has norm about 0.42198. This tests the instantaneous response. It neither changes the FL solution nor constructs a second global spacetime. Other angular components of the log derivative can still carry the missing information.

## 4. Which smallness assumptions transfer?

**Full angular bounds.** If $`\|F-1\|_\infty\le\delta<1`$, then $`\|L\|_\infty\le 2\delta/(1-\delta)`$. Conversely $`\|L\|_\infty\le\eta`$ implies $`e^{-2\eta}\le F\le e^{2\eta}`$. For a horizontal derivative $`D`$ the exact conversion is

```math
DL=\frac{DF}{F}-\left\langle\frac{DF}{F}\right\rangle,\qquad
DF=F\big(DL-\langle F DL\rangle\big).
```

Repeated ordered product rules give the same smallness transfer through degree three when the *whole* angular departure and its derivatives through that degree are uniformly small in fixed units. Use the corresponding connections on all free indices. No derivative interchange is needed. A uniform positive floor controls division by $`F`$. A floor alone supplies neither derivative smallness nor a log inverse margin.

**Low moments alone.** A finite fourth harmonic mixes into degree two under either nonlinear conversion. For $`|b|<1`$ compare two distinct input skies,

```math
\begin{aligned}
F=1+bP_4&:\quad
\langle P_2 L\rangle=-\frac{10}{693}b^2+O(b^3),\\
L=bP_4&:\quad
\langle P_2 F\rangle=+\frac{10}{693}b^2+O(b^3).
\end{aligned}
```

The coefficient is half of $`\langle P_2P_4^2\rangle=20/693`$. In each case the low moments of the chosen input vanish identically. Fixing a sufficiently small nonzero $`b`$ while taking the almost-EGS parameter to zero leaves a finite induced quadrupole. Thus neither set of low angular moments alone controls the other. The first family can be maintained in the homogeneous flat FL sector. The second is an angular counterexample to a moment implication, with anisotropic stress in general. The examples make no converse claim about all the coupled differential hypotheses of [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391).

**Sensitivity to dim directions.** For $`d>0`$ let $`F_d=(z^2+d)/(1/3+d)`$. Differentiating with respect to the shape parameter gives

```math
\begin{aligned}
\partial_d\langle P_2 F_d\rangle&=-\frac{2}{15(1/3+d)^2},\\
\partial_d\langle P_2 L_d\rangle&=
\frac12\left(3-\frac{1+3d}{\sqrt d}\arctan\frac1{\sqrt d}\right).
\end{aligned}
```

The first tends to $`-6/5`$. The second diverges as $`-\pi/(4\sqrt d)`$. This is a conditioning test as the equatorial brightness tends to zero. The parameter derivative is separate from physical time evolution.

## 5. Numerical checks and scope

![Cubic eigenvalues and an induced quadrupole from a fourth harmonic](../figures/Log-brightness-panel.png)

[Fig. 17](../README.md#f17--what-can-the-logarithmic-quadrupole-miss). The sky remains positive at $`a=7`$, where two eigenvalues of the logarithmic quadrupole response vanish in (a). The [two shear equations](STAGE-D15-LOG-BRIGHTNESS.md#3-a-singular-log-projection-at-finite-brightness) explain why normalised brightness still detects those modes. A small logarithmic quadrupole residual alone can therefore hide shear even when the brightness inversion in [Gebbie (2026a), Sec. III](https://doi.org/10.5281/zenodo.24919391) remains regular.

Left, the smallest signed eigenvalues on the same cubic sky. The log operator has a two-dimensional kernel at seven. Right, conversion in either direction generates a quadrupole for the two axial examples. Dashed curves are the quadratic terms.

The [local test](../outputs/D15-local.csv) generates 24 prescribed skies from exponential polynomials through degree six, with mixed spatial gradients, shear and rotation. Compute the time derivative from the unprojected kinetic equation and normalise it by the monopole. Both inversions use the same received data and supplied rotation. The density gradient and shear are withheld from the inverse calculation. These local tests impose no global slicing or Einstein evolution. The [cubic](../outputs/D15-cubic.csv) tests compare the full D1 matrices with the reduced formula and reject inversion at the null point. The [axial tests](../outputs/D15-mixing.csv) cover 81 amplitudes. The [floor test](../outputs/D15-floor.csv) independently integrates the derivative near the equator.

The reference angular grids have 48 and 96 polar nodes and twice as many azimuths. The smaller trial grid failed the resolution criterion for the axial logarithm. The [audit](../AUDIT.md#d15-review) records the comparison. No reference to an incoming section is needed for these projections. Independent regional derivative bounds, the other field equations and nonlinear stability remain open.

[Implementation](../functions/log_brightness.py) · [Configuration](../config/d15.json) · [Tests](../tests/check_log_brightness.py) · [Diagnostics](../diagnostics/D15-checks.txt) · [Figure PDF](../figures/Log-brightness-panel.pdf)
