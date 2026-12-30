# E2 — What information survives averaging?

**v1.6.0 · 30 December 2026 · [accepted](../AUDIT.md#e1-and-e2-acceptance)**

[Fig. 21](../figures/Window-prediction-panel.pdf) · [Predictors](../functions/window_prediction.py) · [Reproduction](../tests/check_windows_prediction.py) · [Radiation inventory](../diagnostics/E2-inventory.csv) · [Precision](../diagnostics/E2-resolution.csv)

**Result.** In the D4 plane class there are constraint-compatible initial data for which the entire retained profiles at both E1 lengths coincide, yet the initial rates of the resolved photon flux differ. One can reconstruct a wider window by joining two adjacent windows and still lose the phase required to predict the evolution. Additional observations at nearby lengths recover the dominant contribution in two independent numerical tests.

## 1. Prediction at a marked dust worldline

Use the [D1](STAGE-D-CONTRACT.md) geodesic dust frame with separately conserved positive dust, collisionless photons and constant $`\Lambda`$. In the irrotational [D4](STAGE-D4-PLANE.md) subclass the expansion eigenvalues are $`X,Y,Y`$, $`D=e^{-A}\partial_x`$, $`b=DB`$ and the transverse area density is $`w=e^{2B}`$. Use $`H_{\rm ref}`$ units, longitudinal orientation and the projected parallel transport of [E1](STAGE-E1-PROPER-WINDOWS.md). This comparison uses the local integrability available in D4. It supplies no equal-time prescription for rotating dust.

Keep fixed the two **proper** widths $`L_1=\pi/8`$ and $`L_2=\pi/4`$ in units of $`c/H_{\rm ref}`$. They refer to the original E1 experiment. Changing the input profile leaves them fixed. Let $`Z_L`$ denote the proper volume per unit transverse coordinate area and $`B_L^{\rm area}=\ln(Z_L/L)/2`$. A subscript $`L`$ denotes the proper-volume mean, after transport, of a physical field. In particular $`j_L`$ and $`\Pi_L`$ denote longitudinal energy flux and anisotropic stress before division by photon energy $`r_L`$.

At one instant supply the central longitudinal distance measure and the resolved spatial profiles of volume, expansions, connection, dust and the physical photon moments through rank four. The reference predictor differentiates the **resolved** profiles in central proper distance and evaluates

```math
J_L^{\rm sub}=-D(r_L/3+\Pi_L)-3b_L\Pi_L-2(X_L+Y_L)j_L .
```

The target is $`\partial_\tau j_L`$ along the marked dust line at fixed width. The [comparison](../tests/check_windows_prediction.py) keeps the endpoint fields, exact width derivative, time histories and reference rates out of the [predictor](../functions/window_prediction.py). Time histories enter only when scoring the prediction and evaluating the radiation conditions. This is a test of instantaneous rates. A trajectory forecast would have to evolve every input.

## 2. Two indistinguishable states

At the anchor of a flat reference set $`A=B=b=0`$, $`k=16`$, $`s=\pm1`$. Choose $`0<a<1`$ small enough to keep the dust positive. In the following example $`a`$ is a brightness amplitude. With $`z`$ the photon direction cosine, take

```math
\begin{aligned}
F_s &=1+s\,a z\cos(kx),&
\alpha &=\frac{a r_0}{6k},\\
X_s &=Y_s=1+s\alpha\sin(kx),&
m_s &=3Y_s^2-r_0-\lambda .
\end{aligned}
```

Angular integration gives $`r=r_0`$, $`\Pi=0`$, $`j_s=s\,2k\alpha\cos(kx)`$. The octopole and rank-four moment vanish. The two [D18 constraints](STAGE-D18-BOUNDS.md#2-constrained-evolution) reduce to $`3Y_s^2-m_s-r_0-\lambda=0`$ and $`2DY_s-j_s=0`$. Both hold exactly. The two signs are related by translation through half a period. We compare them with the centre and orientation fixed. Equivalently, compare two marked worldlines within one periodic solution.

At the initial event the two windows span one and two complete periods. At **every** centre both signs give $`X_L=Y_L=1`$, $`Z_L=L`$, $`b_L=j_L=\Pi_L=0`$, $`r_L=r_0`$ and $`m_L=3+3\alpha^2/2-r_0-\lambda`$. Even the transported mean sky is the same. All spatial derivatives of these constant profiles coincide. The scalar constraint evaluated on the means has the common correction $`-3\alpha^2/2`$, the momentum constraint vanishes and $`\partial_\tau B_L^{\rm area}=1`$. These extra tests cannot identify the phase.

The exact local momentum equation gives $`\dot j=-4Y_s j_s`$ initially. Its window mean and $`{\rm Cov}_L(3Y_s,j_s)`$ vanish by periodicity. For the relative dust velocity $`U(\xi)=-\int_0^\xi X\,d\zeta`$, the boundary difference is $`U_+-U_-=-L`$. The endpoint fluxes coincide. The [fixed-width derivative](STAGE-E1-PROPER-WINDOWS.md#3-time-derivative-and-the-width-correction) therefore gives

```math
\left.\partial_\tau j_{s,L}\right|_0
=-s\,2k\alpha\cos(kx)\cos(kL/2),
\qquad L\in\{L_1,L_2\}.
```

The initial rates have opposite signs away from the nodes. At $`x=0`$ any deterministic predictor supplied only with these common inputs must incur absolute error at least $`2k\alpha`$ on one of the two phases. For $`a=0.012`$ the bound is $`6.540288\times10^{-7}`$ in model units. The [paired observations](../outputs/E2-pair.csv) record both rates. The [test](../tests/check_windows_prediction.py) checks them independently with time differences. At fixed $`k`$ we can take $`a`$ arbitrarily small. The ambiguity is first order in that amplitude. No special instability or breakdown of the field equations is required.

**Why the two lengths are insufficient.** The top-hat response at the uniform anchor is $`\sin(kL/2)/(kL/2)`$. Both selected widths give zeros for this mode. Its derivative in log width is nonzero at each zero. This is a counterexample for these retained variables and windows. It leaves open other filters, extra fields and histories. An absolute norm alone also loses the sign of the missing rate.

## 3. Joining windows and predicting a rate

For a fixed central event write $`f_L^\pm,Z_L^\pm`$ for the profiles evaluated at centres displaced by $`\pm L/2`$ in proper distance, with components transported back to the original centre. Splitting the integral into two disjoint halves gives

```math
f_{2L}=\frac{Z_L^- f_L^-+Z_L^+ f_L^+}{Z_L^-+Z_L^+}.
```

This requires the spatial profiles, volumes and the distance measure. Form the ratio of moments to energy only after combining the physical integrals. This operation differs from applying the same centred smoothing operator twice. Reconstructing $`j_{2L}`$ from the finer profiles succeeds to within $`8.5\times10^{-21}`$ on the independent samples below. The reconstruction gives no width derivative.

[E1](STAGE-E1-PROPER-WINDOWS.md#3-time-derivative-and-the-width-correction) gives $`\partial_\tau j_L=J_L^{\rm sub}-X_L\partial_{\ln L}j_L+Q_L`$. Test the extra information in four nearby resolved profiles at the same event. Set $`h=0.04`$ and use

```math
\delta_h f_L=\frac{f_{Le^h}-f_{Le^{-h}}}{2h},\qquad
\Delta_h f_L=\frac{4\delta_{h/2} f_L-\delta_h f_L}{3},\qquad
J_L^{\rm pred}=J_L^{\rm sub}-X_L\Delta_h j_L .
```

In these formulae $`h`$ denotes a log-width increment. The symmetric difference has second-order error for smooth profiles. The combination cancels that leading error and has fourth-order error when five derivatives are bounded. The total discrepancy also contains $`Q_L`$. The predictor makes no fit to the two test profiles. It needs data beyond the two reference widths and differentiating noisy profiles can amplify errors in proportion to $`1/h`$.

**Area consistency.** The E1 area rate is $`Y_L+(Ub)_L`$. Since $`Dw=2bw`$, integration by parts gives $`(\xi b)_L=\partial_{\ln L}B_L^{\rm area}`$. Hence

```math
\partial_\tau B_L^{\rm area}
=Y_L-X_L\partial_{\ln L}B_L^{\rm area}
+\big[(U+X_L\xi)b\big]_L .
```

Compare the prediction $`Y_L-X_L\Delta_h B_L^{\rm area}`$ to the exact rate. E1's slow spatial variation assumptions control the last term at fixed widths. To preserve precision, for any spatially constant offset $`B_c`$ evaluate the log area as $`B_c-\tfrac12\ln\langle e^{-2(B-B_c)}\rangle_L`$. The brackets use the normalised proper-volume measure. This equals the direct volume formula. Neither flux nor area prediction supplies a resolved constraint propagation law.

## 4. A partial almost-EGS diagnostic

[Gebbie (2026a) and D18](STAGE-D18-BOUNDS.md#1-what-is-being-counted) require smallness along a family on a common region with an independent fixed scale $`H_*`$. The [plan](../PROJECT-PLAN.md#radiation-smallness-at-each-length) defines the prospective regional diagnostic. For these two tests set $`H_*/H_{\rm ref}=1/2`$ at both lengths. Check the lower expansion margin at the sample points. Resolve physical moments first. Write $`f_\ell`$ for the all-longitudinal component after division by $`r_L`$. Ranks one to four correspond to $`v,P,R,U`$.

The grid statistic $`\widehat e_I(L)`$ takes the largest sampled norm over the **nine** entries $`I=\{v,P,R\}\times\{1,\mathcal D_L,\mathcal T_L\}`$. Use the instantaneous E1 connection and projected rate in the nonrotating central triad. Here $`\mathcal D_L`$ means the full scaled spatial derivative. E1 also uses a calligraphic D for the specific stress divergence. For the axial projected symmetric trace-free tensors the squared norms used here are

```math
\begin{aligned}
\|M_\ell\|^2 &= c_\ell f_\ell^2,\quad
c_\ell=(2\ell-1)!!/\ell!,\\
\|\mathcal D_L M_\ell\|^2
&=c_\ell (H_{\rm ref}/H_*)^2
\left[(D f_\ell)^2+\ell(\ell+1)b_L^2 f_\ell^2\right],\\
\|\mathcal T_L M_\ell\|^2
&=c_\ell (H_{\rm ref}/H_*)^2(\partial_\tau f_\ell)^2 .
\end{aligned}
```

To see the connection term, the inner product of the axial basis tensors normalised to unit longitudinal component is $`c_\ell P_\ell(n\cdot n')`$, with $`P_\ell`$ the Legendre polynomial. A unit turn of the axis has squared norm $`c_\ell P_\ell'(1)=c_\ell\ell(\ell+1)/2`$. Each transverse direction turns the longitudinal axis at rate $`b_L`$. Omitting both terms would retain only the longitudinal derivative. The time derivative uses the histories for diagnosis only.

The [62-entry inventory per profile and width](../diagnostics/E2-inventory.csv) records each sampled maximum, location, refined peak and change at common events. The remaining 36 second and third ordered norms are unassessed. Rank four contributes one separately sampled value and six unassessed derivatives. Rotation is zero by symmetry and absorption is inapplicable. The other margins lack a full regional test. Empty values represent missing evidence. No comparison geometry with all mixed derivatives and constraint propagation has been established.

## 5. Evidence and limitations

At the same present anchor as E1, start with the flat FL frame and dust data. Set $`F_0=1+g(x)(3z^2-1)/2`$. Positive brightness and both initial constraints follow as in [D19](STAGE-D19-LINKED-VIEWS.md). Use $`g_A=0.014\cos(3x)+0.006\sin(5x)`$ and $`g_B=0.011\cos(7x)-0.008\sin(9x)`$. These profiles differ from each other, the paired dipoles and the E1 mode. No coefficients were inferred from their evolution.

| Profile | Width | Peak error at one length | Peak error with neighbours | Largest sampled radiation norm | Entry |
|---|---|---:|---:|---:|---|
| A | $`L_1`$ | $`1.53\times10^{-8}`$ | $`1.09\times10^{-15}`$ | 0.02083 | Spatial quadrupole derivative |
| A | $`L_2`$ | $`5.13\times10^{-8}`$ | $`7.69\times10^{-15}`$ | 0.01507 | Spatial quadrupole derivative |
| B | $`L_1`$ | $`1.02\times10^{-7}`$ | $`1.29\times10^{-14}`$ | 0.03085 | Spatial quadrupole derivative |
| B | $`L_2`$ | $`2.01\times10^{-7}`$ | $`5.25\times10^{-14}`$ | 0.01315 | Time derivative of the dipole |

Use [the configuration](../config/e2.json) with the [existing D4 equations](../functions/plane.py). The reference evolution uses 128 spatial points, 32 angular nodes and 960 integration steps. Report [61 times](../outputs/E2-time.csv) from 0 to 0.6 at 64 centres on the whole circle. Repeat with 256 spatial points, 40 angular nodes, 1,920 steps, 121 times and 128 centres. The same largest entry is found on both grids. Changes on the common grid stay below $`3.8\times10^{-10}`$ for the sampled norms. Adding centres and times changes some sampled peaks by as much as $`8.06\times10^{-6}`$. Neither grid provides the supremum over a region.

**Precision.** The [resolution report](../diagnostics/E2-resolution.csv) separates the two log-width steps, the combined prediction, numerical refinement and independent checks. Halving the width step reduces the leading flux error by a factor close to four. A nine-point time difference checks the exact flux rate to $`5.13\times10^{-15}`$ and the area rate to $`4.28\times10^{-13}`$. A separate integral of the area rate checks every increment to $`6.34\times10^{-14}`$ per unit time. The estimated improvements use direct comparisons with the E1 identities. Independent time differences cannot resolve every small remainder. Direct scalar and momentum residuals and their refinement changes exceed the predicted covariance corrections. Those corrections remain unverified by the raw constraints.

**Consequence for the next test.** At fixed proper width the leading missing flux information is the signed response $`\partial_{\ln L}j_L`$. The widest-window maximum in profile B shifts to a time derivative. Dropping that derivative would obscure the change. Test time evolution of the extra scale information and its effect on this derivative, the area and the constraints. Convergence to a common IR geometry, FL dynamics, propagation of all regional hypotheses and the dimension of a closed state remain open.
