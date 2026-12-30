# D5 — Vorticity, wavelength and nonlinear almost-EGS bounds

**v0.10.0 · 28 December 2026 · accepted**

## 1. What can grow?

Use the physical geodesic dust congruence, $`H=\Theta/3>0`$, $`dN=Hdt`$, $`q=-1-\dot H/H^2`$ and [D1](STAGE-D-CONTRACT.md) conventions. Maartens, Gebbie & Ellis (1999), [Eqs. (4), (6), (9)–(10)](https://arxiv.org/pdf/astro-ph/9808163#page=5) give

```math
\dot\omega_{\langle a\rangle}+2H\omega_a
=\sigma_{ab}\omega^b-\tfrac12(\mathrm{curl}\,A)_a .
```

Here $`A_a`$ is four-acceleration, distinct from D4's log scale factor $`A`$. The dust has $`A_a=0`$. Zero vorticity is invariant on every regular worldline. A curl of acceleration can source it in an accelerated congruence. For a nonzero seed let $`n=\omega/|\omega|`$ and $`\Sigma_n=\sigma_{ab}n^an^b/H`$. Contract with $`n`$ and use $`H'/H=-(1+q)`$ to obtain

```math
(\ln|\omega|)'=\Sigma_n-2,\qquad
(\ln(|\omega|/H))'=\Sigma_n+q-1 .
```

The first rate is minus the transverse area expansion divided by $`H`$. A positive volume expansion can coexist with contraction of the area normal to $`n`$. Shear can then amplify existing rotation. Growth of the ratio alone may reflect a falling Hubble rate. In a shear-free FL background the infinitesimal physical seed dilutes as $`a^{-2}`$. Its expansion-normalised value is constant at the radiation vertex, and decays as $`a^{-1/2}`$ and $`a^{-2}`$ at the matter and de Sitter vertices respectively. These are kinematic limits.

A sufficient finite-interval estimate for every seed is

```math
\frac{(|\omega|/H)(N)}{|\omega_0|/H_0}
\le \exp\int_{N_0}^{N}\left(q-1+\lambda_{\max}(\sigma)/H\right)dN ,
```

where the numerator means $`(|\omega|/H)(N)`$. A positive upper bound on the exponent alone cannot prove growth. In the exact equations rotation reduces local $`q`$ by $`2\omega^2/(3H^2)`$ at fixed other terms, sources shear through $`-\omega_{\langle a}\omega_{b\rangle}`$ and enters magnetic Weyl through $`D_{\langle a}\omega_{b\rangle}`$. The latter can matter at first order. None of these observations establishes late-time acceleration.

## 2. The nonlinear almost-EGS issue

[Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391), Sec. III, controls geometric amplitudes conditionally on a spacetime region. The instantaneous inverse of the dipole–quadrupole block controls $`g_\mu=D\ln\mu`$ and shear conditional on the rotation contribution. At isotropy rotations of the sky are invisible. Higher ranks may improve identifiability for particular anisotropic skies. The equal-rank rotation generator is skew in the invariant angular norm, so its isolated action preserves that norm even when coefficients grow with rank.

The exact scalar commutator supplies $`\mathrm{curl}\,g_\mu=2d\omega`$, with $`d=-\dot{\ln\mu}`$. Consequently $`|\omega|\le\sqrt2 |Dg_\mu|/(2d)`$ for positive $`d`$. For $`H_*`$ fixed, use [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) Eq. (14) with its separate derivative envelopes,

```math
\binom{W_0}{W_D}\le A_s\binom{W_0}{W_D}+z_s,\quad
A_s=\begin{pmatrix}aV_D&aV_0\\ b_s+aV_{DD}&2aV_D\end{pmatrix},
\quad a=\sqrt2/(2d_0),\quad b_s=d_s/d_0 .
```

Here $`W_0,W_D`$ bound normalised rotation and its spatial derivative. The $`V`$ bounds control the rotation coefficient after inversion and its ordered derivatives. The forcing includes a second spatial derivative bound on rotation. A uniform gap below one in $`\rho(A_s)`$, with bounded matrix entries and small forcing, allows absorption. Failure of this sufficient estimate leaves the question open. Its spectral radius is **not** a time-evolution eigenvalue. D3 already exhibits a loss of derivative control with $`\omega=0`$. Vorticity is therefore neither necessary for derivative loss nor automatically unstable.

## 3. Scope of the calculation

The [D4](STAGE-D4-PLANE.md) plane metric restricts dust to hypersurface normals. The background vorticity vanishes exactly. In its Fermi triad the homogeneous first variation of the geodesic vorticity law decouples because $`\omega^{(0)}=0`$. With longitudinal and transverse rates $`X=\dot A`$, $`Y=\dot B`$, the passive component gains are

```math
G_\parallel=e^{-2B},\qquad G_\perp=e^{-A-B}.
```

Initial $`A=B=0`$. Divide each gain by $`H/H_{\rm ref}`$ for the normalised gain. Check these factors against Simpson integration of $`-2Y`$ and $`-X-Y`$. Arbitrary seeds may violate the linearised momentum, divergence and magnetic constraints. This transport calculation supplies no rotating initial data or rotating Einstein solution. A genuine rotating test requires a Cauchy normal distinct from the physical dust velocity, a tilt field and consistent connection and matter constraints.

Use $`k=1,2,4,8`$ at each of the two D4 anchors. Cross each with $`\eta=0.01,0.02`$ and add $`\eta=0.02/k^3`$. The $`k=1`$ overlap is intentional. There are 24 rows, 22 distinct inputs and 48 integrations. At each epoch compare the same dimensionless proper-time interval $`[0,0.6]`$ at 61 samples, on grids $`(96,20,240)`$ and $`(192,32,480)`$ in position, angle and time steps. The shortest wavelength has 12 and 24 spatial points. The early anchor is a collisionless toy. Physical time and wavelength units differ between anchors. The reference Hubble scale is fixed at initialisation, distinct from a lower expansion bound used in a theorem.

Initially $`\|D^3P\|_\infty=2|\eta|k^3/15`$. The scaled family controls the third spatial derivative of the entire initial brightness since $`|P_2(z)|\le1`$. Its third derivative is uniformly bounded, without tending to zero with $`1/k`$. Uniform smallness with an independent small parameter would require varying the prefactor too. The fixed family already has large initial derivatives at large $`k`$. This experiment separates initial regularity from evolution. The sharper example where the monitored initial derivatives vanish is D3.

The observer records longitudinal $`D^3v,D^3P,D^3R,D^2U`$, $`D\dot R`$ and $`\dot{D R}=D\dot R-XDR`$ in the D4 frame. The latter uses the commutator, so it is not an independent time-difference check. Dots use the transport right-hand side. These components do not exhaust all ordered derivatives. For $`A_2=\langle z^2\rangle_I`$, $`t_3=\langle z^3\rangle_I`$ and axial flux ratio $`v`$, the scalar and transverse sectors of the D1 blocks give

```math
\begin{aligned}
m&=\min(A_2,(1-A_2)/2),\quad c_0=\min(A_2-v^2,(1-A_2)/2),\\
\|B_{\rm op}\|&=\max(\sqrt{3/2}|t_3-A_2v|,|v-t_3|/\sqrt2),\\
\|N_{\rm op}\|&=|v|\max(\sqrt{3/2}(1-A_2),1/\sqrt2),\\
\delta&=m-\|B_{\rm op}\|\|N_{\rm op}\|/c_0 .
\end{aligned}
```

These follow by evaluating the axial unit vector and either transverse unit vector in the third-moment covariance and the adjoint of $`N_{\rm op}`$. They use Frobenius tensor norms. The redshift ratio $`d/H`$, volume factor and Einstein residuals are sampled separately.

## 4. Evidence

![Fig. 7](../figures/Regularity-panel.png)

[Fig. 7](../README.md#f7--vorticity-and-nonlinear-almost-egs-stability). The shear inversion remains regular in (c) even as the photon gradient in (b) grows with wavenumber. The [normalised vorticity equation](STAGE-D5-REGULARITY.md#1-what-can-grow) explains the decay in (d) when $`q-1+\sigma_{ab}n^an^b/H<0`$. This is passive transport on an irrotational solution. It leaves the feedback of rotation on the radiation gradients undetermined.

Fig. 7. (a) Time-directed projections of pressure-crest worldlines, $`\eta=0.02`$. The cross denotes the FL projection. Hidden angular and spatial variables preclude a closed two-dimensional flow. (b) Maximum over space and time for each family. (c) Inversion margin over the slice. (d) Axial gains at the crest. Open circles indicate Hubble normalisation. Panels (c) and (d) use $`k=8,\eta=0.02`$.

| Sampled quantity | Early toy | Present anchor |
|---|---:|---:|
| Minimum inversion margin | 0.330667 | 0.330667 |
| Minimum redshift ratio | 3.97397 | 3.97998 |
| Largest normalised instantaneous log rate per e-fold | −0.32943 | −1.52923 |
| Largest final physical gain | 0.43463 | 0.33388 |
| Largest final normalised gain | 0.86414 | 0.38638 |

Table values are extrema over fine-grid runs, positions and applicable components. In the early toy at $`k=8`$, the maximum octupole third derivative changes from 0.230803 at fixed 0.02 to 0.00044696 for the scaled family. Small sampled inversion errors or positive margins cannot certify the derivative hypotheses. No growth was seen in either passive component. The largest common-node difference across sampled fields was below $`1.32\times10^{-9}`$. The largest fine-grid Einstein residual was below $`7.73\times10^{-12}`$. This is finite-resolution evidence with a shared solver.

[Cases](../diagnostics/D5-cases.csv) · [Histories](../outputs/D5-history.csv) · [Checks](../diagnostics/D5-checks.txt) · [Configuration](../config/d5.json)
