# D6 — Rotating dust on a tilted Cauchy slice

**v0.11.0 · 28 December 2026 · accepted**

The [D5](STAGE-D5-REGULARITY.md) normal dust congruence had zero vorticity. Here the dust crosses a Cauchy surface whose normal is a different observer. Sec. 1 gives finite-amplitude initial data. Secs. 2–4 evolve their first variation around flat FL. We retain the [D1](STAGE-D-CONTRACT.md) sign convention for vorticity. The metric supplies a representation of the constraint data. Physical shear, rotation, radiation and Weyl quantities below are referred to dust unless explicitly labelled normal.

## 1. Exact initial constraints

Use a flat periodic slice with orthonormal coordinates $`(x,y,z)`$ of period $`2\pi`$, lapse one and shift zero. Set $`c=H_{\rm ref}=1`$ and absorb $`\kappa/H_{\rm ref}^2`$ into matter variables. The D2 anchor gives $`m_0+r_0+L=3`$ for the FL matter, photon and vacuum terms. The photon distribution is isotropic in the slice normal frame $`n`$. Let

```math
K_{ij}=-\delta_{ij}+b(\delta_{ix}\delta_{jy}+\delta_{iy}\delta_{jx}),
\qquad b=\frac{m_0 V}{k}\sin kx .
```

Then $`K^2-K_{ij}K^{ij}=6-2b^2`$ where $`K`$ denotes the trace. The divergence of $`K_{ij}-K\delta_{ij}`$ is purely transverse with $`j_y=b_{,x}`$. Define the normal dust energy $`e=m_0-b^2`$, tilt $`v=j_y/e`$, rest density $`\rho_d=e(1-v^2)`$ and $`u=\gamma(n+v e_y)`$. The Hamiltonian and momentum constraints hold exactly. The sufficient inequality $`m_0-(m_0 V/k)^2>m_0|V|`$ ensures positive density and timelike dust everywhere. The compensation in $`e`$ is second order and essential at finite amplitude.

For geodesic dust $`i_u\,d u^\flat=0`$. On the slice the transverse component of the pulled-back one-form is $`\gamma v`$. The boosted transverse basis vector is $`\gamma(e_y+vn)`$. Thus the signed initial physical rotation is

```math
\omega_z=-\frac{1}{2\gamma}\partial_x(\gamma v)=-\frac{\gamma^2}{2}\partial_xv .
```

The initial test compares Fourier differentiation of the pulled-back field with the analytic derivative. This is genuine dust rotation even though $`n`$ is hypersurface orthogonal. The finite-amplitude data do not prescribe the subsequent metric. The tilted matter stress generates additional sectors beyond first order.

## 2. Linear vector system

Let $`a=1`$ at the chosen anchor, $`N=\ln a`$, $`m=m_0a^{-3}`$, $`r=r_0a^{-4}`$, $`H^2=(m+r+L)/3`$. Use proper-time dots, real parts of complex amplitudes times $`e^{ikx}`$ and $`D=ik/a`$. Then $`\dot D=-HD`$. Let $`h`$ be normal-frame shear $`xy`$ (initially $`-b`$ in real space), so $`h(0)=i m_0V/k`$. Geodesic dust has $`v=V/a`$. The spatial vector metric perturbation has zero linear intrinsic Ricci curvature since it is a spatial symmetrised gradient on each slice. Trace-free spatial Einstein evolution therefore gives $`\dot h=-3Hh+\pi`$.

For direction cosines $`\mu=e_x`$ and $`e_y`$ (here components of a photon direction), write the normal-frame fractional bolometric perturbation as $`e_y f(\mu)e^{ikx}`$. The initial $`f`$ vanishes. The redshift source $`-4\sigma_{ij}e^ie^j`$ contributes $`-8h\mu e_y`$. Angular drift acting on the unperturbed isotropic distribution vanishes. With $`W=(1-\mu^2)/4`$ from the azimuthal integral,

```math
\dot f=-D\mu f-8\mu h,\quad J=r\int_{-1}^1W f\,d\mu,\quad
\pi=r\int_{-1}^1 W\mu f\,d\mu .
```

Consequently $`\dot J=-4HJ-D\pi`$ and $`C=Dh+mv+J`$ satisfies $`\dot C=-4HC`$. Formulation A evolves $`h`$ without constraint resetting. Formulation B computes $`h=-(mv+J)/D`$ as the source at each step. This requires $`k\ne0`$. Both share the angular operator and background.

## 3. Dust-frame reconstruction and checks

Relative to the normal frame the directional radiation perturbation in dust is $`e_y(f-4v)`$. In particular $`Q=J-4rv/3`$ is the dust photon flux and the vector stress is unchanged to first order. The [D1](STAGE-D-CONTRACT.md) equations give

```math
\omega_z=-Dv/2,\quad \sigma_{xy}=h+Dv/2,\quad
\mathcal H_{xz}=\tfrac12D(\sigma_{xy}+\omega_z)=Dh/2,\quad E_{xy}=Hh-\pi/2 .
```

The vorticity divergence vanishes by transversality. The magnetic evolution identity is $`\dot{\mathcal H}_{xz}+3H\mathcal H_{xz}+D(E_{xy}-\pi)/2=0`$. The spatial derivative of a background scalar in dust includes $`D_y X=v\dot X`$. Dropping this term in the dust momentum and electric constraints gives an erroneous residual. With $`w=m+4r/3`$, the checked residuals are

```math
\begin{aligned}
D(\sigma_{xy}+\omega_z)+wv+Q&=0,\\
D\mathcal H_{xz}+DQ/2-w\omega_z&=0,\\
DE_{xy}+D\pi/2+Hwv+HQ&=0.
\end{aligned}
```

They reduce to $`C`$, $`DC/2`$ and $`HC`$. They check conventions and reconstruction and have a common constraint origin. The scalar gradient curl identity provides a further analytic check. At this order $`g_{\mu,y}=-4Hv`$ and its curl is $`-4HDv=2d\omega_z`$ with $`d=4H`$.

## 4. Ordered derivative inventory

The [inventory](../diagnostics/D6-words.csv) lists all 15 ordered strings through degree three for each of $`v_a,P_{ab},R_{abc}`$ and seven through degree two for $`U_{abcd}`$. The column for D5 marks selected stored or reconstructed components. A free spatial index has three possible values. Products such as DT and TD retain the order shown with the outer derivative on the left. The linear vector calculation uses the $`y,xy,xxy,xxxy`$ components with weights $`1,\mu,\mu^2-1/5,\mu^3-3\mu/7`$ under $`W(f-4v)`$. Here $`v_a`$ is the brightness dipole, distinct from the dust tilt $`v`$.

For these zero-background tensors in a Fermi frame spatial differentiation is Fourier multiplication at first order. Form proper-time derivatives to order three by repeated product differentiation of the evolution equations. Applying each ordered string to these derivative arrays retains $`TD-DT=-HD`$. Test the commutator, angular resolution and initial third derivative of the dipole. The 416 [records](../diagnostics/D6-ordered.csv) report maxima for eight anchor and frequency pairs at $`V=0.01`$. The test covers representative coefficients in one linear sector. The inventory leaves general nonlinear connection, cross-direction and higher-angular derivative controls open.

At the initial time $`|D^3v_y|=4|V|k^3/3`$ in these units. At fixed tilt the derivative therefore grows by 512 from $`k=1`$ to 8 even as the subsequent rotation decays. The large initial derivative is present by construction. D3 supplies the separate example with initially vanishing low-order derivatives.

## 5. Interpretation

![Fig. 8](../figures/Tilted-vector-panel.png)

[Fig. 8](../README.md#f8--dust-tilt-vorticity-and-magnetic-weyl-curvature). Expansion damps the linear dust vorticity as $`a^{-2}`$ in (b). At fixed initial tilt, increasing $`k`$ from 1 to 8 multiplies the [third spatial derivative of the photon dipole](STAGE-D6-VECTOR.md#4-ordered-derivative-inventory) in (d) by 512. Decay of rotation on each worldline therefore gives no uniform almost-EGS derivative bound across wavelengths.

Fig. 8. The filled circles are initial values. Arrows show increasing expansion time. Panels (a), (c) and (d) use the early toy at positive tilt 0.01. Panel (b) uses $`k=4`$ and the gain is independent of $`k`$. The physical gain is $`a^{-2}`$ and its expansion-normalised counterpart is $`1/(a^2H)`$ in anchor units. The projected curves do not define an autonomous two-dimensional system.

The [protocol](../config/d6.json) uses two independent FL anchors, four wavenumbers, four signed tilts and 101 sampled times through one e-fold. The early anchor is a collisionless mathematical example. It omits pre-decoupling microphysics. The 32 cases use 16, 32 and 64 angular nodes in A and 64 in B, plus 16 repeat integrations for the derivative comparison. The [report](../diagnostics/D6-checks.txt) separates finite initial residuals from first-order residuals per unit tilt. The positive-tilt [histories](../outputs/D6-history.csv) contain Fourier coefficients, not spatial averages.

Shear stretching of rotation is second order about FL. At first order $`|\omega|`$ decays by construction, so D6 cannot decide whether finite-amplitude stretching causes instability. [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391)'s comparison matrix requires nonlinear differentiated inverse envelopes and an independent rotation regularity bound. Its spectral radius remains unmeasured. The next calculation should retain the generated scalar and tensor sectors and compare their constraint propagation against the exact initial data and this first variation.
