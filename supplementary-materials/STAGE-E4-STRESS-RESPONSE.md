# E4 — The octopole contribution to the stress response

**v1.8.0 · supplementary edition v0.28.0 · 30 December 2026 · [accepted](../AUDIT.md#e4-acceptance)**

[Fig. 23](../README.md#f23--how-a-hidden-octopole-reaches-the-dipole) · [E3](STAGE-E3-WIDTH-EVOLUTION.md) · [Initial derivatives](../diagnostics/E4-onset.csv) · [Audit](../AUDIT.md#e4-review)

E3 recovered an initial stress mode when the stress response to proper width was supplied. Its reconstruction assumed initial angular ranks through two. Here we keep the same measured quantities and admit an independent octopole in the full collisionless distribution. Does the enlarged observation determine its own evolution? Can a bound survive when a signed prediction fails?

## 1. The longitudinal stress equation

Use the physical dust frame and [D4 plane system](STAGE-D4-PLANE.md) with geodesic dust, separately conserved collisionless radiation and constant $`\Lambda`$. The symmetry permits the [E1 comparison](STAGE-E1-PROPER-WINDOWS.md) along the longitudinal direction. The calculation makes no assumption about a global time slicing of general rotating dust. Dots denote differentiation along the dust in reference units. Write $`D=e^{-A}\partial_x`$, $`b=DB`$ and $`X,Y,Y`$ for the derivative, transverse log stretch gradient and expansion eigenvalues.

Let $`z`$ be the longitudinal direction cosine. For brightness $`F`$ relative to the anchor define the raw moments and their trace-free combinations by

```math
m_n=\frac{r_0}{2}\int_{-1}^1 z^n F\,dz,\qquad
(r,j,p)=(m_0,m_1,m_2),\quad
\Pi=p-r/3,\quad o=m_3-3j/5 .
```

Here $`m_0`$ is a radiation moment. We denote the dust density separately by $`\rho_d`$. The longitudinal normalised octopole is $`R_{111}=o/r`$. The fourth raw moment below includes traces. In the adapted frame the exact bolometric transport equation reads

```math
\dot F=-zDF-(1-z^2)[b+z(Y-X)]\partial_z F
-4[Y+(X-Y)z^2]F.
```

Integrate with weights one and $`z^2`$. The polar boundary terms vanish for regular brightness. This gives

```math
\begin{aligned}
\dot r&=-Dj-2bj-(X+3Y)r-(X-Y)p,\\
\dot p&=-Dm_3+b(2j-4m_3)-(3X+Y)p+(X-Y)m_4 .
\end{aligned}
```

Subtract one third of the energy equation. Define the following local combinations for this calculation,

```math
U=o+\tfrac4{15}j,\qquad V=\tfrac4{15}j-4o,\qquad
M=m_4-\tfrac83p+\tfrac13r .
```

Here $`U`$ denotes the flux in the stress equation, distinct from the rank-four tensor in the D18 inventory. The local result is

```math
\dot\Pi=-DU+bV-4Y\Pi+(X-Y)M .
```

For an isotropic distribution $`M=-16r/45`$. For FL data the spatial and anisotropic terms vanish. The [numerical projection](../functions/stress_response.py) checks this moment equation directly against the angular evolution without truncating the hierarchy at the octopole.

## 2. What the window contributes

Write $`f_L=\mathcal C_L f`$ for the proper-volume mean with transverse weight $`e^{2B}`$, $`\mathcal S=L\partial_L`$ at a fixed central event and $`K_L=\mathcal S\Pi_L`$. Average physical components before dividing by the averaged photon energy. The E1 identity $`(DU)_L=DU_L-2\,\mathrm{Cov}_L(b,U)`$ retains the changing transverse area. Let $`R_{t,L}`$ be the expansion covariance and residual boundary term defined in E1 Sec. 3. With $`b_L=(b)_L`$, define

```math
\begin{aligned}
C_L={}&2\,\mathrm{Cov}_L(b,U)+\mathrm{Cov}_L(b,V)\\
&-4\,\mathrm{Cov}_L(Y,\Pi)+\mathrm{Cov}_L(X-Y,M),\\
B_L={}&b_L V_L-4Y_L\Pi_L+(X_L-Y_L)M_L .
\end{aligned}
```

In this section $`B_L`$ denotes the local product terms evaluated on means. The log area is tracked separately. Holding proper width fixed in dust time gives

```math
\begin{aligned}
\partial_\tau\Pi_L
&=-DU_L+B_L-X_L K_L+R_{t,L}(\Pi)+C_L,\\
\partial_\tau K_L
&=-D\mathcal S U_L+\mathcal S B_L
-(\mathcal S X_L)K_L-X_L\mathcal S^2\Pi_L\\
&\quad+\mathcal S R_{t,L}(\Pi)+\mathcal S C_L .
\end{aligned}
```

The [E3 identity](STAGE-E3-WIDTH-EVOLUTION.md#1-differentiate-at-fixed-central-event) expresses the second width derivative in terms of spatial derivatives, $`K_L`$ and the volume slope for this top hat. The first term still contains $`-D\mathcal S o_L`$, independent of the measured flux response. The remaining terms must be retained away from the anchor.

## 3. Equal inputs, unequal rates

Use the flat anchor $`A=B=0`$, $`X=Y=1`$, $`\rho_d=3-r_0-\lambda`$, with $`r_0=3\Omega_{\gamma0}`$ in the reference run. Choose the positive initial distribution

```math
F_s=1+s c\cos(kx)P_3(z),\qquad
P_3(z)=\tfrac12(5z^3-3z),\quad k=16,\quad c=0.015 .
```

Take $`s=1,-1,1/2,0`$. Orthogonality gives uniform energy, zero flux and zero anisotropic stress pointwise. Both dust constraints hold exactly. The only free angular component beyond the monopole is

```math
o=s o_0\cos(kx),\qquad o_0=\frac{2r_0 c}{35}.
```

The two signs are related by translation through half a period. Keep the centre, orientation and dust labels fixed. The half-amplitude test changes the magnitude independently of translation. At $`L=\pi/8,\pi/4`$ the mean octopole also vanishes at every centre. The initial flux and stress responses vanish even if measured at any other width. The mean stress rate and flux rate vanish at both selected widths.

Only $`\dot\Pi=-Do`$ contributes initially. Put $`y=kL/2`$. The top hat multiplies the local rate by $`\sin y/y`$, whose log-width derivative is $`\cos y-\sin y/y`$. At either selected width,

```math
\partial_\tau K_L(0,x)=s k o_0\cos y\,\sin(kx).
```

The node $`kx=\pi/2`$ in Fig. 23 gives magnitude $`2.242384457\times10^{-6}`$ at full amplitude. Thus even the augmented E3 observations admit opposite rates. This is a failure of prediction once the initial rank restriction is lifted. It leaves the accepted E3 reconstruction within its stated domain intact.

## 4. Which almost-EGS derivative is affected?

At the anchor the local momentum equation gives $`\dot j=0`$ and $`\ddot j=D^2o`$. For clarity, the shear and its first time derivative vanish there, the first expansion derivatives are homogeneous and $`\dot b=\ddot b=0`$. The radiation energy derivatives through order two are homogeneous. Odd parity gives $`\dot o=-4o`$ since the initial even moments are uniform. Using $`[\partial_\tau,D]=-XD`$ gives $`\ddot\Pi=9Do`$ and $`\partial_\tau^3 j=-15D^2o`$. Both local flux derivatives of order two and three have zero mean over either window.

The averaging operator depends on dust time. On any profile held fixed in the dust labels, its first time derivative at this uniformly expanding anchor is $`-\mathcal S\mathcal C_L`$. In the third derivative of $`\mathcal C_L j`$ only the term with one derivative on the operator and two on the local flux survives the average. Its binomial coefficient is three. Hence

```math
\partial_\tau^3 j_L(0,x)=-3\mathcal S(D^2 o)_L
=3s k^2 o_0\cos y\,\cos(kx).
```

Write $`v_L=j_L/r_L`$, $`\nu=H_*/H_{\rm ref}=1/2`$, $`\mathcal T=\nu^{-1}\partial_\tau`$ and $`\mathcal D_1=\nu^{-1}D`$ in the parallel frame at this anchor. The resolved flux and its first two derivatives vanish, so the quotient contributes only $`1/r_0`$. The two endpoints sample the same phase. This yields the component relation and bound

```math
\begin{aligned}
\mathcal T^3 v_L(0,x)
&=-\frac{3}{\nu}\mathcal D_1^2 R_{111}(0,x+L/2),\\
\sup_x|\mathcal T^3 v_L(0,x)|
&\leq\frac{3}{\nu}\sup_x|\mathcal D_1^2 R_{111}(0,x)|.
\end{aligned}
```

The bound is attained. At the crest $`kx=0`$ of the positive initial phase, the absolute third derivative is 5.26629 at full amplitude, 2.63314 at half amplitude and zero in FL. Interchanging the two widths reverses the sign. The node and crest test different derivatives on different worldlines.

**Scope of the estimate.** The right side needs the spatial derivative of the **underlying** normalised octopole. The corresponding averaged profile is identically zero initially. The resolved observations alone therefore cannot distinguish even the magnitudes in this family. At fixed wavenumber an independent bound of order $`\epsilon`$ on the underlying derivative implies the same order for the resolved component at the anchor. This says nothing about a threshold for the displayed amplitude. The number 5.26629 is neither the family parameter nor evidence of a growing instability. The [regional inventory](../PROJECT-PLAN.md#radiation-smallness-at-each-length) still requires all ordered derivatives, their domain and the separate regularity and inversion conditions. No new regional norm is certified.

## 5. Reproduction and precision

The [test](../tests/check_stress_response.py) uses [these inputs](../config/e4.json) with the D4 solver and E1 windows. It follows 64 centres at 97 times through $`\tau=0.24`$, with 128 spatial points, 32 angular directions and eight integration steps per sample interval. The mixed control combines a sine octopole of wavenumber three and a cosine quadrupole of wavenumber five. It exercises product and boundary terms suppressed by the paired data at the anchor.

- [Balance](../diagnostics/E4-balance.csv) compares the local equation, resolved rate and width derivative. At seven times compare a fourth-order width difference with a nine-point time derivative of the endpoint response. Spatial, product, boundary and covariance columns give absolute peaks. The constraint columns check the E1 residual identities. Area compares the time derivative of the log area with its evolution law.
- [Initial derivatives](../diagnostics/E4-onset.csv) compares direct third differences of the normalised dipole with second differences of the independently projected flux rate divided by $`r_0\nu^3`$. The latter shortcut applies only at the anchor. The finer positive-phase check uses 256 spatial points and 40 directions over the first 0.02 in time, with spacing 0.00125. Relative errors are normalised by the analytic peak at both widths. The direct third difference changes from 7.45e−7 to 1.46e−6. Both pass the stated tolerance. These data do not establish monotone convergence. The second route stays below 1.2e−8.
- [Histories](../outputs/E4-histories.csv) records the marked worldlines, area difference from FL and peak scalar and momentum residuals. [Fig. 23](../figures/Stress-response-panel.pdf) uses the shorter width. The blue line is the exact FL control. Late-time curves are sampled solutions.

The [next proposed test](../PROJECT-PLAN.md#next-gate) concerns persistence under the stronger [D18 assumptions](STAGE-D18-BOUNDS.md). An estimate can be useful even if the resolved state does not determine a signed velocity. No autonomous flow in length or infrared fixed point follows.
