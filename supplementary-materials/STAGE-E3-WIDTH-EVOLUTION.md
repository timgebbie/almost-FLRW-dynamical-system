# E3 — Evolution of the photon flux response to proper width

**v1.7.0 · supplementary edition v0.27.0 · 30 December 2026 · [accepted](../AUDIT.md#e3-acceptance)**

[Fig. 22](../README.md#f22--the-pressure-gradient-hidden-by-a-window) · [E1 balance](STAGE-E1-PROPER-WINDOWS.md) · [E2 predictors](STAGE-E2-WINDOW-PREDICTION.md) · [Audit](../AUDIT.md#e3-review)

Can the extra measurement that distinguishes the E2 dipoles be supplied just once? For the earlier pair it can, given a restricted reconstruction of the initial radiation field. An independent quadrupole can defeat the same prescription. The missing quantity already appears in the exact momentum balance.

## 1. Differentiate at fixed central event

Use [D4](STAGE-D4-PLANE.md), with separately conserved geodesic dust, collisionless photons and constant $`\Lambda`$. The irrotational plane symmetry permits the E1 spatial comparison. No such construction is assumed for rotating observers or on global equal-time surfaces. In reference units $`\tau`$ is elapsed dust proper time, $`X,Y,Y`$ are the expansion eigenvalues and $`D=e^{-A}\partial_x`$ is the longitudinal frame derivative. Write $`b=DB`$ for the transverse log stretch gradient. Transport the frame components along the projected longitudinal direction. For proper displacement $`\xi`$ and full proper length $`L`$ set

```math
I_f=Z f_L=\int_{-L/2}^{L/2}e^{2B} f\,d\xi,\qquad Z=I_1,\qquad
b_L=\tfrac12 D\ln Z .
```

Let $`\mathcal S=L\partial_L`$, $`G_L=\mathcal S j_L`$ and $`W_L=\mathcal S\ln Z=1+2\mathcal S B_L^{\rm area}`$, where $`B_L^{\rm area}=\tfrac12\ln(Z/L)`$. The physical moments $`r,j,\Pi`$ are the photon density, longitudinal flux and longitudinal anisotropic stress in E1 units. For smooth fields, $`\mathcal S`$ commutes with both central derivatives at fixed width, although $`[\partial_\tau,D]=-XD`$. From E1 Sec. 3,

```math
\begin{aligned}
\partial_\tau j_L&=J_L^{\rm sub}-X_L G_L+Q_L,\\
\partial_\tau G_L&=\mathcal S J_L^{\rm sub}-(\mathcal S X_L)G_L
-X_L\mathcal S^2j_L+\mathcal S Q_L,\\
\mathcal S J_L^{\rm sub}
&=-D(\mathcal S r_L/3+\mathcal S\Pi_L)
-3 b_L\mathcal S\Pi_L-\tfrac32\Pi_L D W_L\\
&\quad-2(X_L+Y_L)G_L-2 j_L\mathcal S(X_L+Y_L).
\end{aligned}
```

Here $`Q_L`$ retains the two moving ends, the expansion and flux covariance and the stress and energy commutators of E1. Dropping its response would require an estimate.

**A simplification specific to this window.** At fixed dust time translate the centre in signed proper distance. The first centre derivative of the integral is the difference of the endpoint integrands. The first length derivative is half their sum. A second differentiation gives $`4\partial_L^2 I_f=D^2 I_f`$, also for $`Z`$. Expand the product $`Z f_L`$ and subtract the identity for $`Z`$ multiplied by $`f_L`$. Hence

```math
\mathcal S^2 f_L=(1-2W_L)\mathcal S f_L+
\frac{L^2}{4}\left(D^2 f_L+4b_L D f_L\right).
```

Given the area response and spatial derivatives this removes one apparent unknown. It leaves the stress, energy, expansion and correlation responses. The argument depends on the transported component and top hat in this symmetry class.

## 2. A pair invisible to both means and the initial flux response

At the flat anchor take $`A=B=0`$, $`X=Y=1`$, $`r=r_0`$ and dust density $`3-r_0-\lambda`$ in reference units. With direction cosine $`z`$, choose the positive relative brightness

```math
F_s=1+s c\cos(kx)\frac{3z^2-1}{2},\qquad
s=\pm1,\quad k=16,\quad c=0.015.
```

Angular integration gives $`j=0`$, $`\Pi=s\Pi_0\cos(kx)`$, $`\Pi_0=2r_0 c/15`$. The density and momentum constraints coincide with the FL anchor. The stress changes the subsequent evolution. Compare the same marked dust labels and orientation in the two phases, which are related by translation through half a period.

At $`L=\pi/8,\pi/4`$ the uniform window spans one or two periods. Both sets of mean fields coincide across the whole cell, including the mean stress and area. The flux and its width derivatives vanish for every initial width. The local rate $`\dot j=-D\Pi`$ averages to zero at the two lengths. For general width the initial rate is multiplied by $`F(y)=\sin y/y`$, $`y=kL/2`$. Using $`\mathcal S F=\cos y-F`$ at the two zeros gives

```math
g_L=k\Pi_0\cos(kL/2)\sin(kx),\qquad
\partial_\tau G_L(0)=-D(\mathcal S\Pi_L)(0)=s g_L .
```

**Why the factor of two?** At the anchor $`\dot r=-4r`$ and $`\dot\Pi=-4\Pi`$ by the even angular data and isotropic expansion. Also $`\dot b=0`$. The local equation with the frame commutator gives $`\ddot j=-9\dot j`$, whose mean vanishes here. Write the mean as the time-dependent operator $`\mathcal C_L`$. Its derivative on a frozen profile at the anchor is $`-\mathcal S\mathcal C_L`$ by E1. In the second derivative of $`\mathcal C_L j`$ the term multiplying the initial $`j`$ vanishes, and the cross term acts twice on $`\dot j`$. Thus, with $`v_L=j_L/r_L`$ and $`\mathcal T=h_*^{-1}\partial_\tau`$, $`h_*=H_*/H_{\rm ref}=1/2`$,

```math
\partial_\tau^2 j_L(0)=-2s g_L,\qquad
\mathcal T^2 v_L(0)=-\frac{2s g_L}{r_0h_*^2}.
```

At $`kx=\pi/2`$ the absolute response rate is $`5.2322304\times10^{-6}`$, the absolute flux acceleration is twice this and the ordered dipole derivative has magnitude **0.256**. The sign reverses on exchanging widths or phases. A deterministic prediction from the common data must err by at least half the separation for one phase. At fixed wavenumber this ambiguity is linear in $`c`$, even as $`c`$ tends to zero.

## 3. What the forecasts know

The [test](../tests/check_width_evolution.py) samples 64 centres and 61 times over $`0\le\tau\le0.6`$. The D4 reference uses 128 longitudinal points, 32 directions and 960 steps. The [two E2 predictions](../functions/window_prediction.py) use fresh profiles at each time. The second also uses four nearby widths. E3 receives initial means of flux and stress and the initial flux response. Estimate the latter by fourth-order differences at log offsets $`\pm0.04,\pm0.02`$. A separate control adds the stress response at the same initial event.

The [reconstruction](../functions/width_evolution.py) assumes a known uniform photon density, a flat anchor, initial angular ranks through two and spatial modes through 24. At each visible mode fit the two sinc transfers by least squares. For their common zero at mode 16 use the corresponding response transfers. Set missing coefficients to zero. This convention can lose a real stress mode. Recover $`Y`$ from $`DY=j/2`$ with mean one, impose $`X=Y`$ and the density constraint, and recover the positive initial brightness from the two signed moments. Evolve the full nonlinear [D18 system](../functions/plane_bounds.py) and evaluate the resulting histories at both widths. No later measurement, case label or true endpoint enters the forecast. This tests recovery of initial data. It supplies no autonomous reduced equation or guarantee for noisy, unbounded spectra.

Peak absolute errors at the shorter length, rounded from the [scores](../diagnostics/E3-scores.csv), are shown below. The first three numerical columns refer to the flux rate. The last refers to the forecast of the normalised dipole derivative.

| Initial profile | E2 one width | E2 nearby | E3 initial only | E3 dipole derivative |
|---|---:|---:|---:|---:|
| Dipole + | 6.54e−7 | 1.72e−13 | 2.46e−12 | 6.47e−8 |
| A | 1.53e−8 | 1.09e−15 | 4.76e−18 | 3.54e−11 |
| B | 1.02e−7 | 1.29e−14 | 9.04e−17 | 7.55e−10 |
| Stress + | 2.41e−7 | 2.24e−14 | 4.29e−7 | 1.83e−2 |
| Stress + with initial stress response | 2.41e−7 | 2.24e−14 | 1.61e−12 | 6.95e−8 |

The [histories](../outputs/E3-histories.csv) include both signs, the FL control and both widths. Signed columns follow the marked node. Error columns take maxima over centres. The scores distinguish agreement of the resolved constraints from the residuals of direct substitution and their corrections. A small constraint residual alone misses the failed forecast. On the shorter width the stress pair also gives a peak area-rate error of about 1.88e−9 before the additional measurement.

The [balance checks](../diagnostics/E3-balance.csv) use seven events and an independent log-width step of 0.004. Nine-point time differences score the histories. For the initial derivatives alone, the spacing 0.01 failed the accuracy test. Repeating the first nine samples at spacing 0.0025 with 128 integration steps met both original tolerances. [Refinement](../diagnostics/E3-refinement.csv) compares 13 matched events at 256 points and 40 directions with 1920 D4 steps. Halving the initial log-width step reduces the rate errors by a factor close to 16 for the recovered hidden modes.

## 4. Consequence for almost-EGS

The two signs yield the same absolute second derivative. No inference about growth of its regional supremum follows from their separation. The number 0.256 is a pointwise magnitude in a chosen normalisation. It neither defines the family parameter $`\epsilon`$ nor supplies a new regional bound. Keep the [nine sampled entries](../diagnostics/E2-inventory.csv) out of 45, the separate regularity controls and the [other hypotheses](../PROJECT-PLAN.md#radiation-smallness-at-each-length). A bound for the missing stress gradient could suffice for an estimate even where the signed rate is unpredictable. The [proposed test](../PROJECT-PLAN.md#next-gate) asks what determines that response. Closure after enlargement, a scale flow, rotating stability and infrared attraction remain open.
