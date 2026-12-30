# D10 — Radiation regularity along photon characteristics

**v1.1.1 · 28 December 2026 · accepted checkpoint**

[D9](STAGE-D9-OCTOPOLE.md) exposed the fourth spatial derivative of the rank-four flux in the differentiated moment equation. Can one instead control three derivatives directly on the sky? This calculation gives sufficient conditions on a regular family of photon paths. It leaves the geometry of those paths as an independent input.

## 1. Exact transport in the physical frame

Use the [D1 sign conventions](STAGE-D-CONTRACT.md) and [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391), Eqs. (2)–(3). Take the physical geodesic dust velocity $`u`$, collisionless radiation, positive energy density and regular fields. The projected connection defines horizontal derivatives on the direction sphere bundle. Use path length $`s`$ measured by the local dust so that $`dx^a/ds=u^a+e^a`$. With $`L_e=h-ee`$ and $`K_{ab}=\varepsilon_{abc}\omega^c`$, the direction and brightness satisfy

```math
\frac{\mathcal D^\perp e}{ds}=-L_e\sigma e-Ke,\qquad
\frac{dI}{ds}=-4(H+\sigma:ee)I .
```

These are the characteristics of the energy-integrated Liouville equation. Rotation changes the direction but $`e\cdot Ke=0`$. It can therefore change the shear sampled along a path even though it is absent from the instantaneous energy loss.

For every receiving event and direction, require a unique regular backward intersection $`\Phi(x,e)`$ with the prescribed incoming data in phase space. The map returns entry position **and** direction. Local transverse sections suffice if the data agree on overlaps. Require full sky coverage, bounded flight lengths and a uniform lower bound on transversality. These requirements neither identify dust rest spaces with slices nor impose global simultaneity. Compatible Einstein data and the constraints remain separate requirements.

Let $`J(x)>0`$ be a direction-independent reference brightness. On entry write $`I_{\rm in}/J_{\rm in}=h_0+b`$, allowing a finite nonnegative angular part $`h_0`$ and a signed difference $`b`$, with nonnegative sum. Here $`h_0`$ is a scalar sky function. At reception put $`\mathcal B=h_0\circ\Phi`$ and $`B=b\circ\Phi`$. Then

```math
\begin{aligned}
r&=\log\frac{J_{\rm in}}{J(x)}
 -4\int_{\rm in}^{x}(H+\sigma:ee)\,ds,\\
W&=I/J=e^r(\mathcal B+B),\qquad F=W/\langle W\rangle .
\end{aligned}
```

Here brackets denote the uniform average over **received** directions. No angular Jacobian is needed because the integral is never changed to entry directions. Any common endpoint factor cancels from $`F`$. For a smooth reference on the tube the integrand for $`r`$ is $`-4H-\dot{\ln J}-e\cdot D\ln J-4\sigma:ee`$. This identity includes the change of entry event. Differentiating at fixed travel length in place of differentiating the actual integral would miss endpoint terms.

## 2. Sufficient conditions for three ordered derivatives

Scale rates and derivatives by a common fixed $`H_*`$. Take uniform bounds in compatible frames on a regular tube. Order $`j`$ denotes the maximum over all length-$`j`$ words in the projected dot and spatial derivative with all derivative slots retained. On the entry section include both position and direction derivatives, including mixed derivatives, in fixed regular charts or with a fixed bundle connection. Use consistent tensor norms that bound each contraction. Define $`p_i`$ to bound order $`i`$ of the entire entry map, including the horizontal lift and the connection on derivative slots. For a scalar input with bounds $`f_0,\ldots,f_3`$ its composition has bounds

```math
\begin{aligned}
C_0(f)&=f_0,\quad C_1(f)=f_1p_1,\\
C_2(f)&=f_2p_1^2+f_1p_2,\\
C_3(f)&=f_3p_1^3+3f_2p_1p_2+f_1p_3 .
\end{aligned}
```

The last coefficient three counts the three placements of the second derivative. Taking norms combines them without permuting any ordered derivatives. Horizontal differentiation holds the received direction parallel. Lower-order frame terms must be included when converting a coordinate estimate to these projected bounds.

Suppose the following hold uniformly as $`\epsilon\to0`$.

1. The entry map has bounded $`p_1,p_2,p_3`$. The input $`h_0`$ is bounded through order three. Its **transported** low PSTF moments of ranks one to three vanish identically throughout the tube. The simplest choice is $`h_0=1`$. A nonconstant choice needs independent justification.
2. The four entry bounds for $`b`$ and the four received bounds $`d_j`$ for $`r`$ are $`O(\epsilon)`$. It suffices for the composed difference to have this order when sharper directional estimates are available.
3. The received mean $`m=\langle W\rangle`$ has an independent lower bound $`m_*>0`$. For example, a lower bound on $`\langle \mathcal B\rangle`$ minus the zeroth difference bound below suffices if the result is positive.

Write $`(a*b)_n=\sum_{i=0}^n\binom ni a_i b_{n-i}`$ for the ordered Leibniz estimate. The exponential and brightness differences admit the bounds

```math
\begin{aligned}
E&=e^{d_0}(1,d_1,d_2+d_1^2,d_3+3d_1d_2+d_1^3),\\
\Delta&=(e^{d_0}-1,E_1,E_2,E_3),\\
Q&=\Delta*C(h_0)+E*C(b),\qquad M=C(h_0)+Q .
\end{aligned}
```

Indeed $`W-\mathcal B=(e^r-1)\mathcal B+e^rB`$, so $`Q`$ bounds the difference and $`M`$ bounds the total and its mean. Parallel transport on the sky preserves the area element and the PSTF projector. For ranks one through three, the numerator $`\langle e_{\langle A_\ell\rangle}W\rangle`$ and every ordered derivative through degree three are bounded by $`Q`$ because the transported reference contribution vanishes and the PSTF polynomial has norm at most one. Differentiate the identity between that numerator and the product of $`m`$ with the normalised moment. Uniform bounds for each such moment are

```math
L_n=\frac{Q_n+\sum_{i=1}^n\binom ni M_i L_{n-i}}{m_*},
\qquad 0\le n\le3 .
```

Thus $`v,P,R`$ and all 15 ordered words including the identity are $`O(\epsilon)`$. For $`U`$ use $`M_n`$ in place of $`Q_n`$ in the numerator. This gives $`O(1)`$ through order two as required, and here also at order three. No angular hierarchy has been truncated. The [calculator](../functions/characteristics.py) implements the positive bounds for the first three ranks.

This route controls the moments directly. It does not bound the pointwise fourth derivative in the D9 source by three derivatives, or imply that the stronger separate D9 source assumptions hold. It provides the radiation derivative hypothesis of [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) under additional conditions. The energy, redshift, rotation, inversion and absorption conditions still require their own checks.

## 3. What the geometry must supply

For clarity, take local regular coordinates on the direction bundle and denote the characteristic vector field by $`V`$. At fixed parameter the first, second and third variations of the flow satisfy the ordinary chain rule

```math
\begin{aligned}
Y_1'&=V'Y_1,\\
Y_2'&=V'Y_2+V''[Y_1,Y_1],\\
Y_3'&=V'Y_3+\sum_{\rm three}V''[Y_2,Y_1]+V'''[Y_1,Y_1,Y_1].
\end{aligned}
```

Primes on $`Y`$ are path derivatives. Primes on $`V`$ are phase-space differentials. Reverse the vector field for backward integration. Bounded coefficients through order three on a finite tube bound these variations successively by the integrating factor for the first equation. For entry defined by $`G=0`$, implicit differentiation of the hitting equation divides by $`V(G)`$ at each order. At first order the travel-time derivative is $`-dG(Y_1)/V(G)`$ for the chosen flow orientation. The next two orders contain only derivatives of $`G`$ and the flow through the corresponding order and previously bounded travel-time derivatives. This explains the transversality requirement. Include the regular chart changes, horizontal lifts and projections when computing $`p_i`$.

The coefficients of $`V`$ contain the frame, projected connection, shear and rotation. Bounded derivatives through order three of these coefficients in the chosen representation are sufficient with the chart and entry bounds. For redshift one may integrate $`r`$ as an extra variable. Small integrand derivatives through degree three and uniform travel-time bounds suffice by rescaling the integration interval to unit length and differentiating the whole integral. This stronger condition can cost a fourth derivative of $`\ln J`$. A separate estimate on the integrated residual may be sharper.

**Circularity check.** Small shear or small directional redshift cannot be taken from the desired almost-EGS conclusion and then used to establish its hypotheses. The choice of a reference $`J`$ cancelling the common expansion along a dust line does not guarantee small spatial gradients. Nor does low-rank cancellation at entry imply cancellation after deflection. D10 supplies a conditional implication. An independent dynamical estimate on these quantities in rotating Einstein–Liouville regions remains open.

## 4. An exact family with a finite fourth moment

Specialise only now to the flat [D3 solution](STAGE-D3-REGIONAL.md). Put $`z=e_z`$, $`T_m=\mathrm{Re}(e_x+i e_y)^m`$, $`g(z)=(143z^4-66z^2+3)/80`$ and take the D9 phase origin at $`\eta=0`$. Use

```math
F=1+\alpha T_4+A_k T_3 g(z)\cos[k(Z-z\eta)],
\qquad \alpha=\tfrac14,\qquad 0\le A_k\le\epsilon=1/k,\quad k\ge2 .
```

It is positive by the triangle inequality. The two azimuthal orders three and four annihilate the stress contributions at every event, so the dust, photon monopole and FL dynamics are unchanged. Multiplying the D3 spectral profile by this factor solves collisionless transport. Take $`J\propto a^{-4}`$. Then $`r=0`$, the direction is constant under projected transport and $`h_0=1+\alpha T_4`$ keeps zero low moments throughout. Yet $`\langle T_4 F\rangle=64\alpha/315`$ independently of $`k`$. This is one component of the fourth moment, which need not be small.

For the transport check, prescribe the restriction of this solution to the curved entry section $`\eta_i=-d(1+\sin Z_i)`$ with $`d=0.45`$. The entry position solves

```math
Z_i+zd(1+\sin Z_i)=Z-z\eta,\qquad
1+zd\cos Z_i\ge1-d>0 .
```

Thus the lifted intersection is unique, smooth and uniformly transverse. The sampled entry times differ. The entry restriction includes the phase $`k(Z_i-z\eta_i)`$. Omitting its second term changes the data. Through degree three the derivatives of the incoming perturbation, including angular derivatives, cost at most a fixed multiple of $`A_k k^j`$ at degree $`j`$. The entry map bounds are independent of the mode. Hence the D9 threshold $`A_k k^3=O(\epsilon)`$ suffices.

![Rays from the curved section and the received response](../figures/Characteristics-panel.png)

[Fig. 12](../README.md#f12--what-does-the-received-sky-retain). Rays reaching the same observer in (a) sample different entry events. In (b) a finite fourth moment leaves the lower moments unchanged because [azimuthal symmetry cancels its projection](STAGE-D10-CHARACTERISTICS.md#4-an-exact-family-with-a-finite-fourth-moment) along the transported sky. The observed octopole therefore cannot determine the independent fourth-moment bound.

Left, seven longitudinal projections ending at one event. Right, a sequence of receiving events at $`Z=0`$ with $`k=32`$. The sky integral follows the actual intersection at each received direction. The analytic line follows from the D3 kernel. With $`u=k\eta`$,

```math
K(u)=\frac14\int_{-1}^1(1-z^2)^3g(z)\cos(uz)\,dz
=\frac{24 j_7(u)}{u^3},\qquad K(0)=0 .
```

For example, differentiate $`(1-z^2)^7`$ four times to obtain $`13440(1-z^2)^3g(z)`$ and integrate by parts four times. The transform of $`(1-z^2)^7`$ is $`2^8 7!\,j_7(u)/u^7`$, obtained by repeated differentiation of $`2\sin u/u`$. The finite fourth moment drops out by azimuthal orthogonality. At phase one the peak comoving third derivative is $`A_k k^3K(1)`$, so the same condition is necessary **in this family**. The original, intermediate and threshold choices respectively give growth as $`k^2`$, a fixed nonzero peak and decay as $`1/k`$. The geometric solution remains FL in each case.

The [ordered test](../outputs/D10-ordered.csv) uses the [Planck-projected dust and photon reference](../config/p1.json) with $`a(0)=1`$ and conformal lengths in units of the present Hubble length. Put $`Q=1/a`$. Then $`Q'=-\sqrt{\Omega_{\gamma0}Q^4+\Omega_{m0}Q^3+\Omega_{\Lambda0}}`$. In the parallel FL triad the operators are $`T=Q\partial_\eta`$ and $`D=Q\partial_Z`$. Their order matters. Rates in the table use today's Hubble constant. A common lower reference scale on this expanding branch is today's Hubble constant times $`\sqrt{\Omega_{\Lambda0}}`$. Changing to it multiplies all order-$`j`$ rows by the same fixed conversion factor at that order.

## 5. A test that breaks the cancellation

The nonconstant reference is special. For a manufactured angular map and a separate manufactured redshift weight, put $`x=e_x`$ and

```math
\Psi_t(e)=\frac{(x+t,\sqrt{1-t^2}\,e_y,\sqrt{1-t^2}\,e_z)}{1+tx},
\qquad W_1=h_0\circ\Psi_t,\qquad W_2=e^{tx}h_0 .
```

At zero the derivative of $`T_4\circ\Psi_t`$ is $`4T_3-4xT_4`$. The two averages $`\langle T_3^2\rangle=8/35`$ and $`\langle x T_3T_4\rangle=32/315`$ give slopes $`160\alpha/315`$ and $`32\alpha/315`$ for the respective normalised octopole contractions. The denominator contributes zero at first order because the initial numerator is zero. Thus even a smooth change of sky or redshift can expose a previously invisible moment. These are algebraic controls, not solutions of the rotating field equations or an identification of the deflection with pure vorticity.

[Checks](../diagnostics/D10-checks.txt) · [Test](../tests/check_characteristics.py) · [Rays](../outputs/D10-rays.csv) · [Sky integral](../outputs/D10-sky.csv) · [PDF](../figures/Characteristics-panel.pdf)
