# D3 — Regional propagation and an exact free-streaming obstruction

**v0.8.0 · 20 December 2026 · accepted checkpoint**

## 1. Initial versus regional hypotheses

Use the [D1 conventions](STAGE-D-CONTRACT.md) and the frozen almost-EGS hypothesis list preceding Eq. (14). Take geodesic irrotational dust, massless collisionless photons, constant $`\Lambda`$ and conserved stress. Work on a regular dust slab with compact periodic slices before caustics. Assume smooth fields with integrable momentum derivatives, positive densities, and $`1\le H/H_*\le h_*`$ for a **fixed** positive scale common to the family. Spatial norms use the physical orthonormal frame. Use projected time and spatial derivatives divided by $`H_*`$, in the specified order, retaining all free indices.

The question is whether small initial $`v,P,R`$ and all their ordered derivatives through order three, bounded $`U`$ through order two, and the remaining initial margins of [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) suffice to retain those orders uniformly on a fixed future slab. Here initial time derivatives are evaluated from a solution. Sec. 2 gives a negative answer even with an exactly FL geometry. [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) imposes regional hypotheses. Its geometric conclusion survives this example.

## 2. A distribution with spatial structure and exactly FL stress

Use a spatially flat expanding FL solution with dust and photons on a three-torus. In fixed comoving units let $`Z`$ have period $`2\pi`$, $`\eta`$ denote conformal time, $`z=e_z`$ the directional cosine, and $`\phi`$ the azimuth. Set

```math
T=e_x^3-3e_xe_y^2=(1-z^2)^{3/2}\cos(3\phi),\qquad
g(z)=\frac{143z^4-66z^2+3}{80}=\frac{C_4^{7/2}(z)}{210}.
```

For integer $`k\ge 2`$, $`\epsilon=1/k`$, take a smooth positive spectral profile $`f_0(aE)`$ of finite energy with regular momentum support away from zero (a smooth nonnegative bump suffices). Multiply it by

```math
F=1+\epsilon\,Tg(z)\cos[kZ-kz(\eta-\eta_0)].
```

The factor is strictly positive since $`|T|,|g|\le1`$ (check the quartic at its endpoints and stationary points). The product solves Liouville exactly because $`aE,e_i`$ and $`Z-z(\eta-\eta_0)`$ are constant on characteristics. The normalised brightness is $`F`$ since the azimuthal average of the perturbation vanishes. Every angular polynomial of degree at most two has azimuthal order at most two. Orthogonality therefore removes the perturbation from every component of the energy–momentum tensor for all time. The same FL metric, dust, photon monopole and cosmological constant solve the coupled equations for every $`k`$. Flux, anisotropic stress, shear, both Weyl tensors and intrinsic curvature vanish. In particular $`q=q_{\rm FL}`$, $`d=4H`$, $`Dd=0`$, $`m=c_0=\delta=1/3`$, and the irrotational reduction needs no vorticity absorption. The photon budget is bounded on the common slab.

At $`\eta_0`$ the perturbation has pure angular degree seven and order three, by the associated Legendre formula. Each conformal time derivative inserts at most one factor of $`z`$. A rank-$`\ell`$ moment differentiated $`j`$ times in time tests a polynomial of degree at most $`\ell+j`$. For $`\ell\le3,j\le3`$ or $`\ell=4,j\le2`$ this is at most six. All these initial perturbation moments vanish identically as functions of position. Spatial derivatives merely differentiate their phase. The flat-slice orthonormal triad is parallel along dust worldlines, and converting to ordered physical derivatives adds scale factors and lower derivatives. Hence every required initial ordered derivative also vanishes. This cancellation puts no uniform bound on the derivatives of the degree-seven distribution itself.

### Octupole at a later time

Contract the normalised PSTF octupole with the trace-free tensor whose polynomial is $`T`$. In this convention $`R_T=R_{xxx}-3R_{xyy}=\langle TF\rangle`$ with the uniform sky average. Azimuthal integration and parity give

```math
R_T=\epsilon\cos(kZ)K(u),\qquad
K(u)=\tfrac14\int_{-1}^1(1-z^2)^3g(z)\cos(uz)\,dz,\qquad u=k(\eta-\eta_0).
```

The first four moments of the signed weight, powers zero through three, vanish. The fourth equals $`64/225225`$. Thus $`K(u)=(64/225225)u^4/24+O(u^6)`$. At $`u=1`$ the degree-19 Taylor polynomial for cosine integrated exactly gives $`K(1)\simeq1.1496322076975\times10^{-5}`$ with remainder bounded by $`1/(2\cdot20!)`$ since the absolute weight integral is at most $`1/2`$. In particular $`K(1)>0`$.

At $`\eta_k=\eta_0+1/k`$,

```math
\sup_Z |R_T|=K(1)/k,\qquad
\sup_Z |H_*^{-3} D_{\hat Z}D_{\hat Z}D_{\hat Z}R_T|
=\frac{k^2 K(1)}{[a(\eta_k)H_*]^3}.
```

The frame used for the contraction is spatially parallel. The sign of the third derivative is immaterial for its norm. Any fixed slab of positive duration contains these times for all sufficiently large $`k`$. Its scale factor stays bounded above and away from zero. The third derivative diverges while the perturbation remains uniformly small. The rank-four projection against $`zT`$ is $`-\epsilon\sin(kZ)K'(u)`$, so even its second spatial derivative grows like $`k`$ at any fixed small positive phase with $`K'(u)\ne0`$. This follows from the same fourth moment. The example establishes loss of a **uniform family estimate**, with smooth solutions for each finite $`k`$.

![Fig. 5. Streaming kernel and comoving amplitude comparison](../figures/FL-streaming-panel.png)

[Fig. 5](../README.md#f5--can-initial-almost-egs-bounds-propagate). At fixed streaming phase the octopole decreases as $`1/k`$, while its third spatial derivative grows as $`k^2`$ up to the common expansion factor. The [exact collisionless distribution](STAGE-D3-REGIONAL.md#2-a-distribution-with-spatial-structure-and-exactly-fl-stress) preserves an FL stress tensor throughout. This is a counterexample to propagating the regional radiation bounds from the initial low moments alone, even with exactly FL geometry.

Fig. 5. The orange point selects phase one. Right panel maxima are over comoving position at a different time for each $`k`$. Multiplication by $`(aH_*)^{-3}`$ converts the derivative to the physical budget. No amplitude has been fitted to CMB data.

## 3. Conditional controls on a general irrotational slab

Take suprema on dust slices. For a projected tensor $`X`$ define $`I_X(t)=\int_0^t\|\dot X\|_\infty ds`$ in proper time with Fermi transported components. The triangle inequality gives $`\|X(t)\|_\infty\le\|X(0)\|_\infty+I_X(t)`$. Apply it to each ordered normalised derivative separately. To retain the small orders it suffices to bound the corresponding integrals by $`O(\epsilon)`$ for the first three ranks and $`O(1)`$ for rank four. This is an additional sufficient condition. At the highest orders the moment equations involve a further spatial derivative of the next rank, derivatives of the shear coupling to rank $`\ell+2`$, and connection terms. For example the time derivative of $`D^3R`$ includes $`-D^3\mathrm{div}\,U`$. Commutators with the spatial connection involve derivatives of $`Hh+\sigma`$. The scalar rule is $`(D_a X)^{\cdot}=D_a\dot X-(Hh_a{}^b+\sigma_a{}^b)D_b X`$. Tensor commutators add curvature terms. No interchange of ordered derivatives is assumed.

* **Redshift and densities.** Write $`S=\mathrm{div}\,v+v\cdot g_\mu+P:\sigma`$. A lower bound $`d/H_*\ge4-\|S/H_*\|_\infty>0`$ suffices. Also $`\|Dd\|\le4\|DH\|+\|DS\|`$. The latter needs second derivatives of $`v`$ and first derivatives of $`g_\mu,P,\sigma`$. Under $`d\ge d_0H_*`$ the photon budget obeys $`M_\gamma(t)\le M_\gamma(0)e^{-d_0H_*t}`$. The D1 gradient equations imply a bound on $`|g_\mu|`$ by variation of constants with source $`4|DH|+|DS|`$ and exponent $`\int(\|\sigma\|_{\rm op}-H)dt`$. For dust the source is $`3|DH|`$.
* **Inverse margins.** In the D1 operator norms set $`m_L=\inf m(0)-I_P`$, $`c_L=\inf c_0(0)-I_P-2\sup_{[0,t]}|v|\,I_v`$, $`b_U=\|B(0)\|_\infty+I_B`$, $`n_U=\|N(0)\|_\infty+I_N`$. Eigenvalue perturbation and the product rule give $`m\ge m_L`$, $`c_0\ge c_L`$, $`\delta\ge m_L-b_Un_U/c_L`$ when $`c_L>0`$. Require strict positive lower bounds. Differentiating the inverse still costs derivatives of its coefficients and residuals as in D1 Sec. 4. Rotation would require separate control of $`W_{DD}`$ and the spectral radius in [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) Eq. (14).
* **Geometry.** Along a dust line let $`N=\int Hdt`$, $`Q(N)=2\int_0^N q\,dN`$, $`f=(\sigma:{}^{(3)}S+\kappa D^a q_a)/(3H^3)`$. D1 implies $`\mathcal K=e^Q[\mathcal K_0+\int_0^N e^{-Q} f\,dN]`$. Thus for $`|q|\le q_b`$ the absolute value is bounded by $`e^{2q_bN}(|\mathcal K_0|+\int_0^N |f|\,dN)`$ forward. The shear norm obeys $`\partial_t|\sigma|\le-2H|\sigma|+|\sigma|^2+|E|+\kappa|\pi|/2`$ in the upper derivative sense. The Weyl equations require curl control, anisotropic stress derivatives and flux gradients. A closed estimate needs additional spatial regularity. D2 has $`f=0`$ and $`\mathcal K_0=0`$ despite nonzero shear.

## 4. Einstein constraint propagation for a specified evolution

Use signature $`(-+++)`$ and let $`L_{ab}=G_{ab}+\Lambda g_{ab}-\kappa T_{ab}`$. With exact matter conservation $`\nabla^aL_{ab}=0`$. Evolve the **spatial trace-reversed** equations $`h_a{}^ch_b{}^d(L_{cd}-g_{cd}L^e{}_e/2)=0`$. This choice implies spatial stress $`e h_{ab}`$ for $`e=L_{ab}u^au^b`$. Write $`j_a=-h_a{}^b L_{bc}u^c`$. These residuals represent the Hamiltonian (half the usual scalar residual) and momentum constraints. The energy and momentum projections give

```math
\dot e=-6He-D^a j_a,\qquad
\dot j_{\langle a\rangle}=-4Hj_a-\sigma_{ab}j^b-D_a e.
```

Multiply by $`e,j^a`$, add, and use $`\dot{dV}=3H\,dV`$. On periodic slices the flux integrates to zero, giving

```math
\frac{d}{dt}\int \tfrac12(e^2+|j|^2)dV
=\int[-\tfrac92 H e^2-\tfrac52 H |j|^2-\sigma_{ab}j^aj^b]dV .
```

Bounded shear suffices by Grönwall to preserve zero initial constraints. This argument assumes the stated evolution and smooth conserved sources. Boundary flux must be handled on other domains. The D2 off-constraint Raychaudhuri extension uses a different evolution choice, so its residual exponent differs. Weyl and connection constraints follow as identities when reconstructed from a smooth Einstein metric. Independently evolved Weyl or frame variables need their own subsidiary equations.

## 5. Next experiment

In the same free-streaming family a sufficient extra assumption is a uniform $`O(\epsilon)`$ bound on initial comoving spatial derivatives of the full normalised brightness perturbation through order three, in angular $`L^1`$ with the spatial supremum inside the angular integral. Characteristics translate at fixed direction. Time differentiation inserts bounded direction cosines and spatial derivatives. Smooth bounded scale factors convert the estimate to the required ordered norms. This restricted sufficient condition excludes the sequence above. A general spacetime requires angular regularity and control of the characteristic derivatives.

For the next benchmark retain the periodic domain and add a scalar azimuthal-order-zero mode. First solve the Einstein constraints for compatible data and specify gauge, spectral regularity and an interval before dust crossing. Compare with the order-three null mode, require convergence in spatial and angular resolution and monitor the constraint energy, redshift, inverse margins and ordered norms. Stress feedback makes a fixed FL metric inadequate for that extension. Stages E and F remain separate.

[Checks](../diagnostics/D3-checks.txt) · [Data](../diagnostics/D3-streaming.csv) · [Test](../tests/check_regional.py) · [Configuration](../config/d3.json)
