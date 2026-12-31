# E5 — The resolved dipole along a dust worldline

**v1.9.0 · supplementary edition v0.29.0 · 30 December 2026 · [accepted](../AUDIT.md#e5-acceptance)**

**Question.** The [octopole example](STAGE-E4-STRESS-RESPONSE.md#4-which-almost-egs-derivative-is-affected) fixes the initial third derivative of a resolved dipole from spatial information absent in the means. Can its magnitude be controlled on an interval even when those means leave its sign undetermined?

**Result.** Yes, conditionally, for the longitudinal component in the smooth plane class of [D18, Secs. 2–4](STAGE-D18-BOUNDS.md#2-constrained-evolution). Both [proper windows](STAGE-E1-PROPER-WINDOWS.md) act on the same solution. The proof controls their moving ends and the radiation energy used to normalise the flux. It gives a finite-time estimate from the full initial data. It does not close an evolution law on averaged variables.

## 1. Frame and data

Use the exact geodesic, irrotational dust congruence with separately conserved dust and collisionless photons, constant $`\Lambda`$, plane symmetry and equal transverse expansion rates. Use a nonrotating orthonormal frame and compare components along the longitudinal direction by spatial parallel transport. The longitudinal frame vector is parallel in this direction. The projected derivative along the central dust line on its longitudinal component is $`\mathcal T=\nu^{-1}\partial_\tau`$ at fixed dust label $`x_c`$, where $`\tau=H_{\rm ref}(t-t_a)`$ and $`\nu=H_*/H_{\rm ref}>0`$ is fixed. This construction uses the integrability of this particular rest space. General rotating dust need not admit such a slicing.

Fix a common regular interval of smooth existence $`[0,T]`$ before caustics, a flat expanding FL reference with positive photon and dust densities, a fixed spatial period, regular angular poles and the D18 expansion margin. Let $`A,B`$ be the longitudinal and transverse log stretches, $`X=\dot A`$, $`Y=\dot B`$, $`D=e^{-A}\partial_x`$, $`b=DB`$ and $`M`$ the dust density in reference units. For brightness $`F`$ and direction cosine $`z`$ write $`(r,j)=r_0\langle(1,z)F\rangle`$ with the half-integral over $`[-1,1]`$. Assume

```math
\begin{aligned}
G&=(A,B,X,Y,b,M),\\
E(0)&=\|G-\bar G\|_{C^3_x}(0)+
       \|F-\bar F\|_{C^3_{x,z}}(0)\le C_0\epsilon .
\end{aligned}
```

The bar denotes the reference. Require the scalar and momentum constraints and $`b=DB`$ initially. Their homogeneous propagation system in D18, Sec. 2, preserves all three equalities. This permits the first-order transport and frame estimate without losing a spatial derivative. For sufficiently small data D18 gives, for $`a+d\le3`$,

```math
\|\partial_\tau^a\partial_x^d j\|_\infty\le C E(0),\qquad
\|\partial_\tau^a\partial_x^d(A,B,r)\|_\infty\le C,\qquad
r\ge r_{\min}>0 .
```

Indeed the FL flux vanishes, each time derivative of brightness costs at most one spatial or angular derivative and the reference energy has a positive minimum. These are estimates for the underlying frame. Inserting the means into the microscopic constraints would omit the correlation terms of [E1](STAGE-E1-PROPER-WINDOWS.md).

## 2. The moving window

Lengths are in units of $`H_{\rm ref}^{-1}`$ with light speed one. Fix either $`L=\pi/8`$ or $`L=\pi/4`$, shorter than the minimum proper period throughout the interval. For $`|\xi|\le L/2`$ let $`q(\tau,\xi)`$ be the unwrapped dust label at signed proper displacement $`\xi`$ from $`x_c`$. In this section $`q`$ denotes a label. Define

```math
S(\tau,q)=\int_{x_c}^{q}e^{A(\tau,y)}\,dy=\xi,\qquad
q'=-\frac{S_\tau}{S_q}
=-e^{-A(\tau,q)}\int_{x_c}^{q}Xe^A\,dy .
```

Primes hold the offset fixed. Hence $`|q'|\le e^{-A_{\min}}\|X\|_\infty L/2`$. This includes both endpoints. Further differentiation gives

```math
\begin{aligned}
S_q q''&=-S_{\tau\tau}-2S_{\tau q}q'-S_{qq}(q')^2,\\
S_q q'''&=-S_{\tau\tau\tau}-3S_{\tau\tau q}q'
 -3S_{\tau qq}(q')^2-S_{qqq}(q')^3\\
 &\quad -3(S_{\tau q}+S_{qq}q')q'' .
\end{aligned}
```

Here $`S_q\ge e^{A_{\min}}`$. A pure time derivative of $`S`$ integrates over a label interval of length at most $`e^{-A_{\min}}L/2`$. Every derivative involving $`q`$ differentiates the integrand at most twice. Thus the first three time derivatives of the dust label are bounded uniformly over centres and the two widths, with no fourth derivative of the radiation field required.

## 3. Photon energy and the interval estimate

At fixed offset the volume measure per transverse coordinate area is $`e^{2B(\tau,q)}d\xi`$. The common volume divisor cancels in the ratio of means. Its varying area weight remains inside **both** integrals. Put

```math
(N_L,R_L)=\frac1L\int_{-L/2}^{L/2}
 e^{2B(\tau,q)}(j,r)(\tau,q)\,d\xi,\qquad
 v_L=\frac{N_L}{R_L}.
```

Here $`R_L`$ is the area-weighted energy per length, distinct from the radiation octopole $`R_{abc}`$. This is the ratio of the resolved physical moments. Averaging the pointwise ratio would describe a different observable.

At fixed $`\xi`$ the chain rule differentiates each composed field by $`\partial_\tau+q'\partial_x`$ along its path. Through order three, each term in the numerator still contains a derivative of $`j`$ of order zero to three. The preceding bounds, differentiation over the fixed offset range and the factor $`1/L`$ give

```math
|N_L^{(n)}|\le C E(0),\qquad |R_L^{(n)}|\le C,\qquad
R_L\ge e^{2B_{\min}}r_{\min},\qquad 0\le n\le3.
```

Apply the product rule to $`R_Lv_L=N_L`$. Starting with the ratio itself and then taking $`n=1,2,3`$ gives

```math
v_L^{(n)}=\frac{1}{R_L}\left[
 N_L^{(n)}-\sum_{i=1}^n\binom ni R_L^{(i)}v_L^{(n-i)}
\right],\qquad
\sup_{x_c,\,0\le\tau\le T}|\mathcal T^3v_L|
\le C_T E(0)\le C_T C_0\epsilon .
```

The constant can depend on the reference, source units, fixed regularity neighbourhood, interval, upper width, lower stretch and energy bounds, and $`\nu^{-3}`$. It is independent of the chosen family member. Dependence on the initial wavelength is charged to the full initial norm. For a fixed octopole shape $`\eta\cos(kx)P_3(z)`$, that norm costs up to a fixed factor times $`|\eta|(1+|k|)^3`$. An arbitrarily small brightness amplitude alone supplies no uniform estimate as the wavelength shrinks.

The estimate is for a longitudinal component with three projected time derivatives. It gives no bound on the full resolved inventory from low moments alone, no rate of attraction and no autonomous dynamics in length. In particular, assigning a resolved spatial connection and commuting it with the time derivative require a further argument.

## 4. What the comparison tests

For the flat anchor take $`F_0=1+\eta\cos(16x)P_3(z)`$, where $`P_3(z)=(5z^3-3z)/2`$. Orthogonality leaves energy, flux and stress at FL values initially, so the initial constraints hold. At $`\nu=1/2`$ the [E4 onset formula](STAGE-E4-STRESS-RESPONSE.md#4-which-almost-egs-derivative-is-affected) gives

```math
\mathcal T^3v_L(0,x_c)=
\frac{6\eta k^2}{35\nu^3}\cos(kL/2)\cos(kx_c),\qquad k=16 .
```

The cosine changes sign between one and two wavelengths. The [README table](../README.md#does-the-bound-persist) follows $`x_c=0`$. At later times the endpoints no longer lie at the same dust labels. Even in this one family the signed response cannot be inferred from the initial cancellation.

The [calculation](../tests/check_resolved_dipole.py) uses the E4 interval and D4 reference spatial and angular grids. It compares Gaussian integration in dust labels with integration after inverting the proper distance at every node. The two paths share the frame solution and Fourier interpolation. It checks both endpoint speeds, the original constraints and the difference between the resolved constraints and their means, including their correlation terms. A direct third difference of the ratio is compared with the product recursion above and a doubled output stride.

| Initial amplitude | Peak at $`\pi/8`$ | Peak at $`\pi/4`$ |
|---|---:|---:|
| FL, zero | below 0.000002 | below 0.000002 |
| 0.015 | 5.65385 | 5.26629 |
| 0.0075 | 2.82693 | 2.63314 |
| 0.00375 | 1.41346 | 1.31657 |

These are sampled maxima of the absolute third derivative over 16 sites in a period and 97 times up to $`\tau=0.24`$. The exact FL result is zero. The finite difference amplifies round-off. In the [bounds table](../diagnostics/E5-bounds.csv) the sampled envelope replaces the factors in the recursion by sampled maxima and the denominator by its sampled minimum. It checks arithmetic consistency only. The continuum estimate follows from Secs. 1–3. No numerical threshold for the validity of the small-data argument follows from these runs.

[Time histories](../outputs/E5-histories.csv) · [Checks](../diagnostics/E5-checks.txt) · [D18 assumptions](STAGE-D18-BOUNDS.md#3-finite-time-estimate)
