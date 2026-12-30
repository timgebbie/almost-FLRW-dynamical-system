# D14 — Shear from the integrated directional residual

**v1.1.5 · 29 December 2026 · accepted checkpoint**

Does the regional smallness condition used in [D10](STAGE-D10-CHARACTERISTICS.md) already imply a shear bound? **Yes, provided angular transport by rotation is controlled.** Only one horizontal derivative is needed here. A bound on the rotation rate suffices when the residual is small. A sharper test uses the action of rotation on its quadrupole.

## 1. Which integral is differentiated?

Use the physical geodesic dust congruence and the signs of [D11](STAGE-D11-VARIATION.md). Write $`n=u+e`$, $`K_{ab}=\varepsilon_{abc}\omega^c`$ and $`s_X=X_{ab}e^ae^b`$ for spatial symmetric trace-free $`X`$. Use the local dust length along each photon. The Liouville derivative on the direction bundle is

```math
\begin{aligned}
\mathcal L&=\partial_u^{\rm h}+e^aD_a^{\rm h}+f\cdot\nabla_{\!S},\\
f&=-\sigma e+s_\sigma e-Ke .
\end{aligned}
```

The horizontal lift transports the direction with the rest connection. The last derivative is intrinsic to the unit sky. Throughout, assume smooth fields and full sky coverage on a regular region, with interchange of horizontal derivatives and angular integration justified. No rest-space foliation is required.

Choose one transverse incoming section in phase space, or compatible local sections. For positive direction-independent reference brightness $`J`$ put

```math
\begin{aligned}
P&=-4(H+s_\sigma)-n(\ln J),\\
r(x,e)&=\int_{s_i}^{0}P\,ds,\qquad
\rho=r-\overline r,\qquad \overline r=\langle r\rangle .
\end{aligned}
```

Brackets denote the uniform received angular average. Following one photon forward leaves its entry event fixed. The integral increments by the contribution of the added segment. Thus

```math
\mathcal L r=P,\qquad
\mathcal L\rho=P-\dot{\overline r}-e^a D_a\overline r .
```

This argument uses a consistent primitive along each characteristic. Changing the incoming section changes the integral by a function constant along the characteristic wherever both choices apply. To patch different sections the integration constants must agree after transport. Resetting the lower limit to a fixed lookback length at every receiver introduces a second endpoint term. For example, differentiating a moving window of length $`L`$ gives $`P(0)-P(-L)`$. The following identity would then require the missing endpoint quadrupole.

## 2. Exact quadrupole identity

Put $`S_{ab}=e_{\langle a}e_{b\rangle}`$ and denote the unnormalised PSTF moments of the **centred log residual** by $`R_\ell=\langle e_{\langle A_\ell\rangle}\rho\rangle`$. These moments differ from the normalised brightness moments of [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391). Let

```math
\begin{aligned}
T_{ab}
 &=\left\langle S_{ab}\big(\partial_u^{\rm h}\rho+e^cD_c^{\rm h}\rho\big)\right\rangle\\
 &=\dot R_{\langle ab\rangle}+D^c R_{abc}
     +\frac25 D_{\langle a}R_{b\rangle}.
\end{aligned}
```

On the second line subscripts denote tensor indices of the corresponding rank. The coefficient follows by removing the traces of $`e_a e_b e_c`$ before projecting the free pair. The lift preserves the angular measure and the rest metric. The two derivatives of the received mean have only monopole and dipole content. Using the [D13 local projection](STAGE-D13-THIRD.md#4-independent-smallness-audit),

```math
T+\langle S\,f\cdot\nabla_{\!S}\rho\rangle=-\frac{8}{15}\sigma .
```

To evaluate the angular term, the shear part of $`f`$ equals $`-\nabla_{\!S}s_\sigma/2`$. Its divergence is $`3s_\sigma`$ by the degree-two spherical eigenvalue. The rotation is a Killing field on the sky and has zero divergence. Integrate by parts on the full sphere and use $`f\cdot\nabla_{\!S} S=2e_{\langle a}f_{b\rangle}`$. This gives

```math
\begin{aligned}
\langle S\,f\cdot\nabla_{\!S}\rho\rangle
 &=-\langle \rho(2e_{\langle a}f_{b\rangle}+3s_\sigma S_{ab})\rangle\\
 &=2\,{\rm PSTF}(\sigma R_2)-5\langle S s_\sigma\rho\rangle
     +[K,R_2],\\
[K,R_2]&=K R_2-R_2 K .
\end{aligned}
```

The commutator here is a symmetric trace-free matrix. The exact shear equation is

```math
\begin{aligned}
\mathcal M_\rho(\sigma)&=-T-[K,R_2],\\
\mathcal M_\rho(X)&=\frac{8}{15}X+2\,{\rm PSTF}(X R_2)
                          -5\langle S s_X\rho\rangle\\
 &=\frac{8}{15}X-\frac67\,{\rm PSTF}(X R_2)-5R_4:X .
\end{aligned}
```

Here $`(R_4:X)_{ab}=R_{abcd}X^{cd}`$. The fourth-moment trace terms give $`\langle S s_X\rho\rangle=R_4:X+(4/7)\,{\rm PSTF}(XR_2)`$ since the residual mean vanishes. The expression retains all nonlinear products. Only these angular ranks appear in this projection by polynomial degree. Higher moments may still enter their propagation.

## 3. A sufficient margin and a weaker input test

Use the Frobenius inner product on the five-dimensional rest PSTF space. For any $`X,Y`$ the difference from the isotropic operator has symmetric bilinear form

```math
Y:\left(\mathcal M_\rho-\frac{8}{15}\mathcal I\right)X
 =\left\langle\rho\big(2Ye\cdot Xe-5s_Ys_X\big)\right\rangle .
```

For $`Y=X`$ the expression multiplying $`\rho`$ is $`2|Xe-s_X\,e|^2-3s_X^2`$. The averages of $`|Xe|^2`$ and $`s_X^2`$ are $`|X|^2/3`$ and $`2|X|^2/15`$. Hence, with $`\delta=\|\rho\|_\infty`$,

```math
\lambda_{\min}(\mathcal M_\rho)\ \ge\
\frac{8}{15}-\frac45\delta .
```

A uniform $`\delta<2/3`$ bounded away from the endpoint suffices for positivity. This is a conservative sufficient condition. A directly established uniform lower eigenvalue bound $`m>0`$ can cover larger residuals. More generally a uniform lower singular value suffices for inversion. The numerical implementation uses only the positive branch.

For any such margin the exact identity gives

```math
|\sigma|\le\frac{|T+[K,R_2]|}{m}
 \le\frac{|T|+|[K,R_2]|}{m},\qquad
|[K,R_2]|\le 2\|K\|_{\rm op}|R_2| .
```

One can check only the combined forcing if cancellations are justified. By duality with unit PSTF matrices, $`|\langle Sg\rangle|\le\sqrt{2/15}\,\langle |g|^2\rangle^{1/2}`$. Applied to the horizontal derivative and to $`\rho`$ this yields, for a fixed positive reference rate $`H_*`$,

```math
\frac{|\sigma|}{H_*}\le
\frac{\sqrt{2/15}}{m}
\left[
\frac{\|\partial_u^{\rm h}\rho+e^aD_a^{\rm h}\rho\|_2}{H_*}
+2\frac{\|K\|_{\rm op}}{H_*}\|\rho\|_2
\right].
```

The sky norms use the normalised measure. In particular the regional D10 residual assumptions through **first order** together with bounded $`\|K\|_{\rm op}/H_*`$ imply $`|\sigma|/H_*=O(\epsilon)`$. The full D11–D13 geometric regularity assumptions already bound the rotation rate. The weak projection needs no small angular derivative. For a nonzero quadrupole, rapid rotation about its symmetry axis can leave the commutator zero. In a general orientation the rate alone cannot determine the effect.

**Implication for almost-EGS.** D10 is a sufficient route to radiation regularity. Under the stated conditions its residual input already implies the zeroth-order shear bound. A derivation of that input from independent data would be useful. Assuming it and then citing small shear as independent evidence would double count the same information. A single observed sky or one line integral cannot supply the required regional derivatives. This result supplies neither the other almost-EGS conclusions nor dynamical stability.

## 4. Tests

![Loss of accuracy when angular terms are removed and the effect of axial symmetry](../figures/Residual-panel.png)

[Fig. 16](../README.md#f16--when-does-rotation-affect-the-shear-estimate). Omitting angular transport biases the inferred shear in (a). The [projected quadrupole equation](STAGE-D14-RESIDUAL.md#2-exact-quadrupole-identity) contains $`KR_2-R_2K`$, which vanishes for rotation about the symmetry axis in (b). For a misaligned quadrupole of order $`\epsilon`$, rotation of order $`1/\epsilon`$ leaves a finite term. Small quadrupole amplitude by itself cannot bound this contribution.

Left, the error in the inferred shear as the incoming plane is moved in the rotating test frame. Each derivative uses a fixed plane. Right, two orientations of a prescribed quadrupole in the algebraic equation. Rates and offsets use the respective test units. Neither panel measures a cosmological growth rate.

### Angular projection

The [test](../tests/check_residual.py) compares direct angular differentiation, integration by parts and the independent rank-four formula on 32 polynomial skies through degree eight. It checks self-adjointness, the norm bound and rejection of nonpositive margins. Both quadratures use Gauss nodes in the polar cosine and twice as many equally spaced azimuths.

### Rotating geodesic frame

Specialise to the [flat kinematic frame of D11](STAGE-D11-VARIATION.md#rotating-geodesic-frame) only for this check. With the configured velocity gradient $`A`$, the shear and rotation at the origin are $`{\rm PSTF}(A)`$ and $`(A-A^T)/2`$. Take constant $`J`$. Shoot rays of unit received energy to either plane $`t+d\pm\mathbf m\cdot x=0`$. Evaluate $`r=-4\ln E_i`$ from the measured entry energy. Change all four receiver coordinates with the incoming plane fixed. A pure boost of the receiver triad has zero projected first derivative at the origin, so these differences implement horizontal derivatives there.

The direct angular check differentiates the ray intersection and entry velocity along $`f`$. Compare the full pointwise transport equation before centring, then infer the shear from the projected equation without angular derivatives. The [table](../outputs/D14-rays.csv) covers forty offsets, two tilts, two sky resolutions and two difference steps. Fig. 16 uses positive tilt and the finer resolution. Removing rotation means omitting the commutator while keeping the data fixed. Removing shear drift means replacing the operator by its isotropic part. These are tests of the formula in a prescribed congruence, without self-gravity.

### Homogeneous Einstein–Liouville control

Use the independently integrated [D2 model](../functions/bianchi.py) with the Planck-projected present density anchor, three signed shear choices and isotropic incoming radiation. For $`z=e_z`$, integrated deformation $`\beta`$ and $`J`$ following isotropic dilution, the exact current-direction residual is

```math
r=-2\ln\!\left[e^{-\beta}(1-z^2)+e^{2\beta}z^2\right].
```

The horizontal derivative is its time derivative at fixed local direction. The [comparison](../outputs/D14-bianchi.csv) uses the deformation and its rate from integration A and checks the recovered shear against integration B. At the initial section the residual vanishes for all three choices while its derivative distinguishes their shears. This supplies an exact example of why amplitude at one event is insufficient.

### Rotation and alignment

For the [algebraic test](../outputs/D14-spin.csv) set $`T=0`$, $`K_{12}=-K_{21}=\kappa`$ with all other entries zero, and $`\rho=b(e_1^2-e_2^2)`$ where $`b=0.2\epsilon`$. Then $`R_2=(2b/15)\,{\rm diag}(1,-1,0)`$. The commutator lies in the off-diagonal 12 mode. The residual correction to the operator vanishes on that mode by reflection and interchange symmetry. Consequently $`|\sigma|=|b\kappa|/\sqrt2`$. Unit rotation gives order $`\epsilon`$. Rotation at rate $`1/\epsilon`$ gives a constant response. For $`\rho=b(3e_3^2-1)/2`$ the commutator vanishes exactly. This tests only the projected algebra. Realisability under the remaining transport and gravitational equations is an additional question.

[Implementation](../functions/residual.py) · [Configuration](../config/d14.json) · [Diagnostics](../diagnostics/D14-checks.txt) · [Figure PDF](../figures/Residual-panel.pdf)
