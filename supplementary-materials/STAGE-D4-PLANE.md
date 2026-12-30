# D4 — Spatial photon stress and the local geometry

**v0.9.0 · 21 December 2026 · accepted checkpoint**

## 1. Physical question and constraints

Can angular structure preserve the FL initial scalar and momentum constraints and then source intrinsic curvature? In [D3](STAGE-D3-REGIONAL.md) azimuthal order three cancels out of the stress tensor. Here an axisymmetric quadrupole gives anisotropic stress. Its pressure gradient generates a flux.

Use the [D1](STAGE-D-CONTRACT.md) geodesic irrotational dust frame with massless collisionless photons and constant $`\Lambda`$. The orthonormal longitudinal and transverse expansion rates are $`X,Y,Y`$. Hence $`\theta=3H=X+2Y`$, $`s=X-H`$ and the shear eigenvalues are $`(s,-s/2,-s/2)`$. Write $`m,r,j,p`$ for dust density, photon density, longitudinal photon energy flux and longitudinal photon pressure, each multiplied by $`\kappa/H_{\rm ref}^2`$. Transverse pressures are $`(r-p)/2`$. Set $`L=\Lambda/H_{\rm ref}^2`$. Rates and spatial derivatives are in initial FL Hubble units. Dot denotes differentiation in $`\tau=H_{\rm ref}(t-t_a)`$.

Choose synchronous comoving coordinates with unit lapse and zero shift in these units. The spatial metric is $`e^{2A}dx^2+e^{2B}(dy^2+dw^2)`$ with periodic coordinates, $`x\in[0,2\pi)`$. Fix initial labels by $`A=B=0`$. Set $`D=e^{-A}\partial_x`$, $`b=DB`$, $`\dot A=X`$, $`\dot B=Y`$. Assume smooth periodic fields, regular angular poles, positive scale factors and absence of dust caustics.

For physical longitudinal direction cosine $`z`$, initialise brightness relative to the anchor monopole by

```math
F(0,x,z)=1+\eta\cos(kx)(3z^2-1)/2,\qquad X=Y=1.
```

Choose $`k=4`$, $`\eta=0.02`$. The flat [P1](../config/p1.json) projection supplies $`(m_0,r_0,L)=3(\Omega_m,\Omega_r,\Omega_\Lambda)`$ at each anchor. With brackets denoting half the integral over $`[-1,1]`$, $`(r,j,p)=r_0\langle(1,z,z^2)F\rangle`$. Initially $`r=r_0`$, $`j=0`$ and $`P=p/r-1/3=2\eta\cos(kx)/15`$. The two residuals

```math
C=\frac{{}^{(3)}R/2+2XY+Y^2-m-r-L}{3H^2},\qquad
J=\frac{2[DY+b(Y-X)]-j}{H^2}
```

vanish since $`m_0+r_0+L=3`$. The initial electric Weyl eigenvalue is $`-r_0P/2`$ by trace-free Gauss. Consequently $`\dot s(0)=r_0 P`$ and $`\dot j(0)=-Dp`$. Independently setting the electric Weyl tensor to zero would violate Gauss.

## 2. Exact reduction

The warped spatial metric gives longitudinal and transverse Ricci eigenvalues $`-2(Db+b^2)`$ and $`-Db-2b^2`$. Thus the intrinsic scalar is $`R^{(3)}=-4Db-6b^2`$. Each spatial spacetime Ricci eigenvalue adds $`\dot H_i+\theta H_i`$ to its intrinsic counterpart. The trace-reversed equations in D3 yield

```math
\begin{aligned}
\dot X&=-\theta X+2(Db+b^2)+m/2+p+L,\\
\dot Y&=-\theta Y+Db+2b^2+m/2+(r-p)/2+L,\qquad m=m_0e^{-A-2B}.
\end{aligned}
```

Along rays $`d\ln E/d\tau=-Y-(X-Y)z^2`$. Transverse Killing momenta conserve $`e^B E\sqrt{1-z^2}`$. Differentiating along $`dx/d\tau=e^{-A}z`$ gives the angular drift, extended by continuity at zero. Bolometric transport is

```math
\dot F+zDF+(1-z^2)[b+z(Y-X)]\partial_z F
=-4[Y+(X-Y)z^2]F .
```

The full nonlinear geometry evolves after initialisation. Its homogeneous limit recovers [D2](STAGE-D2-BIANCHI-I.md). The azimuthal dependence of D3 lies outside this solver and remains a separate analytic control.

## 3. Checked balances

Report $`S=s/H`$, $`\mathcal K=-R^{(3)}/(6H^2)`$ and $`q=(m+2r-2L+3s^2)/(6H^2)`$ from Raychaudhuri. Compare local $`q`$ at equal elapsed proper time with an independent flat Friedmann integration. Photon energy and momentum checks use the integrated numerical right-hand side and the identities

```math
\dot r+Dj+2bj+\theta r+Xp+Y(r-p)=0,\qquad
\dot j+Dp+b(3p-r)+(\theta+X)j=0 .
```

Using $`\dot b=DY-Xb`$ and $`[\partial_\tau,D]=-XD`$, the D1 scalar-curvature balance is

```math
\dot R^{(3)}+2H R^{(3)}-2sDb+2(Dj+2bj)=0.
```

On the initial slice $`\ddot R^{(3)}=2D^2p`$, so $`\ddot{\mathcal K}=k^2r_0P/3`$. The pressure gradient generates a flux divergence which sources curvature even from flat data.

The diagnostic $`d/H=4+(Dj+2bj+3s(p-r/3)/2)/(Hr)`$ monitors photon redshift. The stored third derivative is $`D^3[r_0\langle(z^3-3z/5)F\rangle/r]`$ along the spatially parallel longitudinal direction. This checks one component. Full regional derivative, inverse and rotating absorption bounds remain open.

## 4. Numerical experiment

Use Fourier differentiation with the even-grid Nyquist derivative set to zero, Legendre interpolation at Gauss points and classical RK4. Products are pointwise without filtering or projection. Sample 31 times through $`\tau=0.6`$. The [configuration](../config/d4.json) defines two independent anchors, nine resolutions per anchor and three additional controls each. The comoving box is rescaled at each anchor, so the physical wavelengths differ. The $`N_a=-8`$ example neglects collisions, baryon coupling, neutrinos and thermal history. It is a mathematical test only.

The base grid uses 64 spatial points, 24 angular nodes and 240 steps. The comparison grid uses 128, 32 and 480. At fixed other settings compare 16 and 32 spatial points, 6 and 10 angular nodes, and 60 and 120 steps against the base. The maximum absolute difference over $`H,S,P,j/r,\mathcal K,q,D^3R_{xxx}`$ falls for each pair. [Resolution data](../diagnostics/D4-resolution.csv) list component errors against the comparison grid at common nodes. No independent spatial solver is available. Aliasing, short duration and synchronous frame restrict extrapolation.

| Sampled maximum | Early toy | Present anchor |
|---|---:|---:|
| Absolute shear ratio | 6.92392e-4 | 5.24876e-8 |
| Absolute curvature | 1.28789e-3 | 4.67391e-8 |
| Absolute local deceleration change | 1.16082e-3 | 2.42499e-8 |
| Absolute Hamiltonian residual | 1.32e-12 | 9.95e-13 |
| Absolute momentum residual | 2.69e-12 | 6.04e-13 |

The 16-point early run reaches $`3.07\times10^{-8}`$ in $`C`$, exceeding the $`10^{-8}`$ working tolerance. Base and comparison grids pass. Coarse runs informed refinement. Positive brightness, expansion and redshift were checked at stored samples. The FL control, homogeneous quadrupole D2 comparison and half-wavelength sign translation pass. See [checks](../diagnostics/D4-checks.txt) and [histories](../outputs/D4-plane.csv).

![Fig. 6 — Local geometry generated by photon stress](../figures/Plane-response-panel.png)

[Fig. 6](../README.md#f6--spatial-photon-stress-and-the-local-geometry). Starting with flat spatial geometry, the [plane propagation equations](STAGE-D4-PLANE.md#3-checked-balances) give $`\dot s(0)=r_0P`$ and $`\ddot{\mathcal K}(0)=k^2r_0P/3`$. The first response depends on the local quadrupole, the second on its spatial variation through the flux divergence. Equal initial stress amplitudes can consequently generate different curvature responses at different wavelengths.

Fig. 6. Left panels follow a dust worldline at the initial pressure crest. Right panels show one wavelength at the final time. Each row uses its own scale. Both rows show a local geometric response. This does not establish averaged acceleration or an effective trace-free source.

## 5. Next question

D5 should vary wavelength and amplitude separately, impose explicit full-brightness regularity controls and compare ordered derivatives on a common slab. Check margins and dust regularity throughout. One fixed mode cannot decide uniform propagation as $`k`$ increases.
