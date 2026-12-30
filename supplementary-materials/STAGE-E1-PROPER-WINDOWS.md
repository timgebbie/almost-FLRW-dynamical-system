# E1 — Does resolving the radiation stress commute with its divergence?

**v1.5.0 · 30 December 2026 · [accepted](../AUDIT.md#e1-and-e2-acceptance)**

[Fig. 20](../figures/Proper-window-panel.pdf) · [Operator](../functions/proper_window.py) · [Checks](../diagnostics/E1-checks.txt) · [Resolution comparisons](../diagnostics/E1-resolution.csv)

For the plane solution of [Fig. 19](../README.md#f19--from-the-fl-orbit-to-local-departures) we can calculate the difference exactly in terms of a covariance. A second effect enters the photon momentum equation. As the dust expands, the ends of a window of fixed proper length move relative to the dust. The leading contribution to the flux rate from this motion can be expressed as a derivative with respect to the window width. Its evaluation uses information beyond the mean flux at one length.

## 1. Frame, observable and length

Start with the [D1](STAGE-D-CONTRACT.md) exact projected radiation momentum equation in the geodesic dust frame. The matter consists of separately conserved dust and collisionless photons with constant $`\Lambda`$. Restrict to the irrotational, locally plane-symmetric class of [D4](STAGE-D4-PLANE.md). The direction 1 is longitudinal and oriented towards increasing dust label $`x`$. The expansion eigenvalues are $`X,Y,Y`$ in units of $`H_{\rm ref}`$, with $`\theta=X+2Y=3h`$. Dots denote dust derivatives with respect to $`\tau=H_{\rm ref}(t-t_a)`$.

Use the physical photon energy, flux and longitudinal anisotropic stress in anchor units,

```math
(r,j,\Pi)=\frac{\kappa}{H_{\rm ref}^2}(\mu,q_1,\pi_{11}),\qquad
P=\frac{\Pi}{r},\qquad p=\frac r3+\Pi .
```

Write $`A,B`$ for the longitudinal and transverse log stretches, $`D=e^{-A}\partial_x`$ and $`b=DB`$. The transverse eigenvalues of the anisotropic stress are $`-\Pi/2`$. Each transverse direction contributes $`b(\Pi+\Pi/2)`$ to its longitudinal divergence. The dimensionless momentum balance is therefore

```math
\dot j=-\frac13 Dr-\underbrace{(D\Pi+3b\Pi)}_{\mathcal D\Pi}-2(X+Y)j .
```

This retains both the isotropic pressure gradient and the connection terms. Smoothing the dimensionless ratio $`P`$ alone discards the radiation energy needed in this equation.

**Choice of comparison.** At a given event on the central dust worldline follow the projected longitudinal unit direction for signed proper displacement $`\xi`$ in units of $`c/H_{\rm ref}`$. In the regular D4 cell, $`d\xi=e^A dx`$. Use projected spatial parallel transport along this direction. The adapted triad is parallel along it. Identify points within each symmetry plane by its translation isometries. Integrate per unit transverse coordinate area, so that $`w=e^{2B}`$ is the transverse proper area factor. This construction uses the additional integrability available in this example. It assumes no global simultaneous initial data for general dust, and supplies no prescription for rotating dust.

For a full proper width $`L`$ centred on the event, set

```math
Z=\int_{-L/2}^{L/2} w\,d\xi,\qquad
f_L=\mathcal C_L[f]=\frac{1}{Z}\int_{-L/2}^{L/2}wf\,d\xi,\qquad
\mathrm{Cov}_L(f,g)=(fg)_L-f_Lg_L .
```

The mode label is $`k=4`$ in the present D4 cell, where $`A(0)=0`$. Choose $`L_1=\lambda_0/4=\pi/8`$ and $`L_2=\lambda_0/2=\pi/4`$ with $`\lambda_0=2\pi/k`$. These fractions refer to the **initial** wavelength only. Both proper lengths stay fixed. Use the same solution, central events, orientation and time interval at both lengths. The numbers specify a model comparison, with no observational calibration. The [Buchert comparison](../PROJECT-PLAN.md#buchert-comparison) concerns a comoving scalar domain. Here the boundaries can exchange dust and the observables include signed tensor components.

## 2. Spatial commutator

Let $`[g]_-^+=g(L/2)-g(-L/2)`$. Moving the centre by unit proper distance at fixed width shifts both limits by one. Since $`Dw=2bw`$, the endpoint formula and integration by parts give

```math
D f_L=\frac{[w(f-f_L)]_-^+}{Z}
      =(Df)_L+2\,\mathrm{Cov}_L(b,f),\qquad
b_L=(b)_L=\frac12 D\ln(Z/L).
```

Choose the resolved spatial derivative to use the central proper distance and the transverse area $`Z/L`$. Thus $`\mathcal D_L\Pi_L=D\Pi_L+3b_L\Pi_L`$. This specifies an instantaneous connection for the comparison. Its time compatibility must still be tested. Substitution yields the signed difference

```math
\mathcal R_{\pi,L}=(\mathcal D\Pi)_L-\mathcal D_L\Pi_L
=\mathrm{Cov}_L(b,\Pi).
```

The coefficient is $`3-2=1`$. Both the tensor divergence and the derivative of the volume weight matter. The isotropic pressure contribution is $`\mathcal R_{r,L}=((Dr)_L-Dr_L)/3=-2\,\mathrm{Cov}_L(b,r)/3`$. Other choices of transport, window or resolved connection need their own calculation.

**Analytic test.** With $`A_0=r_0P_0`$, [D19](STAGE-D19-LINKED-VIEWS.md) gives $`\Pi(0,x)=A_0\cos(kx)`$, initial $`b=j=0`$ and $`\dot j_0=-D\Pi_0`$. The constrained propagation law $`\dot b=j/2-bY`$ gives $`\ddot b_0=-D\Pi_0/2`$. Write $`y=kL/2`$ and $`F(y)=\sin(y)/y`$ with $`F(0)=1`$. Initially $`\Pi_L=F(y)\Pi_0`$ and $`\mathcal R_{\pi,L}=0`$. For smooth evolution, evaluating the first nonzero covariance in the uniform anchor window gives

```math
\mathcal R_{\pi,L}
=\frac{k A_0^2}{8}\,[F(2y)-F(y)^2]\,\sin(2kx)\,\tau^2+O(\tau^3).
```

The bracket is nonzero for both widths. The extremal worldlines in Fig. 19 suppress the signal by reflection. At $`x=\pi/16`$ the sine is one. This provides a local obstruction to exact commutation even if the subsequent numerical signal is small. This is a time expansion of the exact balance. No terms are removed from the evolved equations.

## 3. Time derivative and the width correction

In the dust frame $`[\partial_\tau,D]=-XD`$. The velocity relative to the local dust of a point at fixed proper displacement from the centre satisfies $`DU=-X`$, $`U(0)=0`$. Thus

```math
U(\xi)=-\int_0^\xi X(\zeta)\,d\zeta .
```

The derivative of $`f`$ at fixed displacement is $`\dot f+U Df`$ and that of $`\ln w`$ is $`2(Y+Ub)`$. Differentiating the normalised integral along the central dust worldline and then integrating by parts gives two equivalent forms,

```math
\begin{aligned}
T_L(f)&=\partial_\tau f_L-(\dot f)_L\\
&=(U Df)_L+2\,\mathrm{Cov}_L(Y+Ub,f)\\
&=\mathrm{Cov}_L(\theta,f)+\frac{[wU(f-f_L)]_-^+}{Z}.
\end{aligned}
```

Here $`\partial_\tau`$ holds $`L`$ fixed. Width differentiation instead holds the central event fixed. For $`\partial_{\ln L}=L\partial_L`$,

```math
\partial_{\ln L} f_L
=\frac{L}{2Z}\big[w_+(f_+-f_L)+w_-(f_--f_L)\big].
```

Separate the uniform expansion term $`-X_L\xi`$ from the relative velocity. This gives the exact identity

```math
\begin{aligned}
T_L(f)&=-X_L\partial_{\ln L} f_L+R_{t,L}(f),\\
R_{t,L}(f)&=\mathrm{Cov}_L(\theta,f)
+\frac{[w(U+X_L\xi)(f-f_L)]_-^+}{Z}.
\end{aligned}
```

For a homogeneous expansion and a passive Fourier profile, the leading term describes the change in attenuation as a fixed proper window occupies a smaller comoving interval. In D4 the initial flux is zero. Its initial rate is $`k A_0\sin(kx)`$. With $`X_0=1`$ this implies $`\partial_\tau T_L(j)|_0=k A_0[F(y)-\cos y]\sin(kx)`$. The largest initial slope is at the nodes. This effect already occurs at first order in the brightness amplitude.

Define the direct substitution prediction and its error by

```math
\begin{aligned}
J_L^{\rm sub}&=-\tfrac13 Dr_L-\mathcal D_L\Pi_L-2(X_L+Y_L)j_L,\\
M_L&=\partial_\tau j_L-J_L^{\rm sub}.
\end{aligned}
```

Combining the commutators with the exact radiation momentum equation gives

```math
\begin{aligned}
(\partial_\tau+X_L\partial_{\ln L})j_L &= J_L^{\rm sub}+Q_L,\\
Q_L &=M_L+X_L\partial_{\ln L}j_L\\
&=R_{t,L}(j)-2\,\mathrm{Cov}_L(X+Y,j)
-\mathcal R_{\pi,L}-\mathcal R_{r,L}.
\end{aligned}
```

Here $`Q_L`$ is the residual in the photon flux rate. It is distinct from Buchert's kinematical backreaction. The width derivative uses endpoint information. The two reported means alone do not supply that derivative. The identity neither closes a dynamics at one length nor establishes an autonomous scale flow.

## 4. Constraints and the almost-EGS test

Use the unnormalised D18 Hamiltonian and momentum residuals $`\mathcal C,\mathcal J`$. With $`m=\kappa\rho_m/H_{\rm ref}^2`$ and $`\lambda=\Lambda/H_{\rm ref}^2`$,

```math
\mathcal C=-2Db-3b^2+2XY+Y^2-m-r-\lambda,\qquad
\mathcal J=2[DY+b(Y-X)]-j .
```

Let the superscript “sub” mean evaluation on the means with the comparison connection of Sec. 2. Directly,

```math
\begin{aligned}
\mathcal C^{\rm sub}_L-(\mathcal C)_L
 &=-\mathrm{Var}_L(b)-2\,\mathrm{Cov}_L(X,Y)-\mathrm{Var}_L(Y),\\
\mathcal J^{\rm sub}_L-(\mathcal J)_L
 &=2\,\mathrm{Cov}_L(b,X+Y).
\end{aligned}
```

A second consistency test follows from the area itself. At fixed width $`B_L^{\rm area}=\tfrac12\ln(Z/L)`$ has $`\partial_\tau B_L^{\rm area}-Y_L=(Ub)_L`$. Thus the spatial connection, resolved expansion rates and time evolution of the resolved area need not define a single effective geometry. The centre retains its own longitudinal stretch rate. The averaged components are trial state variables.

**RW geometry and FL dynamics.** Nonzero $`S_L=2(X_L-Y_L)/(3h_L)`$ in the chosen dust frame rules out isotropic expansion of that resolved congruence. Check the FL scalar equations separately by recording the residuals

```math
3h_L^2-2Db_L-3b_L^2-m_L-r_L-\lambda,\qquad
\partial_\tau h_L+h_L^2+\frac{m_L+2r_L-2\lambda}{6}.
```

The first retains the scalar curvature of the comparison connection. Equations for scalar means alone cannot establish RW symmetry. Homogeneous D2 shear survives the filter. The D3 higher moments remain invisible to its FL stress.

**Order of the terms.** Under the stronger [D18 assumptions](STAGE-D18-BOUNDS.md#3-finite-time-estimate), on a common regular interval with fixed positive lengths and bounded area ratios, variations of $`X,Y,r`$ across a window are $`O(\epsilon)`$, as are $`b,j,\Pi`$. A covariance is bounded by one quarter of the product of the two oscillations, by Cauchy–Schwarz and the variance bound on a finite interval. In particular,

```math
|\mathcal R_{\pi,L}|\le\frac{L^2}{4}
\sup |Db|\ \sup |D\Pi| .
```

Also $`|U+X_L\xi|\le L\,\sup|X-X_L|/2`$. Thus $`R_{t,L}(j)`$, $`Q_L`$ and the two constraint corrections are $`O(\epsilon^2)`$ for this class. The width term can be $`O(\epsilon)`$. This order statement uses the full smooth solution and its bounds. It supplies neither a numerical value of $`\epsilon`$ nor an estimate uniform as $`L`$ tends to infinity.

At each length the tables give $`P_L=\Pi_L/r_L`$, $`v_L=j_L/r_L`$, $`D P_L`$, $`S_L`$ and the difference $`P_L-(P)_L`$. In the last expression $`(P)_L`$ means the average of the already normalised component. Positive weights and a lower radiation margin preserve smallness of these ratios. The spatial derivative identity controls their first longitudinal derivatives given the D18 assumptions. The other ordered derivatives, redshift and inverse margins and the effective radiation equations must be reconsidered before applying [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) to a resolved model. The [D3 and D9 obstruction](STAGE-D9-OCTOPOLE.md#3-sharp-test-in-the-d3-family) remains relevant. Rotation is excluded here by symmetry.

## 5. Numerical evidence

Use [the D4 reference](../config/d4.json) and [E1 settings](../config/e1.json) with no changes to the solver. The [check](../tests/check_windows.py) reconstructs the 31 D19 times on all 32 centres of one initial period. It locates endpoints by integrating the longitudinal stretch and inverting by Newton iteration. Between them it applies 24-point Gauss–Legendre quadrature to the trigonometric interpolants with the volume Jacobian. The signed fields are stored for [the quarter](../outputs/E1-quarter.csv) and [half](../outputs/E1-half.csv) wavelength windows.

| Largest sampled absolute value | $`L_1`$ | $`L_2`$ |
|---|---:|---:|
| Resolved quadrupole | 0.002407 | 0.001783 |
| Longitudinal quadrupole gradient | 0.009603 | 0.006791 |
| Normalised shear | $`4.97\times10^{-8}`$ | $`4.21\times10^{-8}`$ |
| Stress divergence difference | $`9.79\times10^{-17}`$ | $`2.75\times10^{-16}`$ |
| Flux rate difference before correction | $`1.80\times10^{-8}`$ | $`6.23\times10^{-8}`$ |
| Flux rate difference after correction | $`1.09\times10^{-15}`$ | $`3.12\times10^{-15}`$ |

The wider window reduces the largest resolved shear and quadrupole in this example whilst increasing the discrepancy in the uncorrected flux rate. The maximum for each quantity is taken separately over all centres and times. Fig. 20 shows a single matched time. Neither table nor figure establishes monotonicity in length.

**Checks on the small differences.** The divergence is evaluated both from differentiated fields and from the endpoints. The covariance uses centred products. The direct subtraction agrees with it within $`1.72\times10^{-21}`$. Replaying [D18](../functions/plane_bounds.py) with separately reconstructed stretches and connection changes the covariance by less than $`4.34\times10^{-23}`$. Both schemes use spectral spatial derivatives. A manufactured change of spatial labels tests the proper measure and endpoint locations independently.

The width derivative agrees with a four-offset log-width difference to $`9.29\times10^{-20}`$. A nine-point interior difference in proper time checks the flux rate to $`7.11\times10^{-16}`$. The very small corrected rate is best evaluated by the correlation identity, which agrees with the direct balance to $`7.53\times10^{-20}`$. The time difference alone cannot resolve every correction. Halving the initial amplitude gives peak ratios near four for the stress covariance and two for the time commutator. This is a consistency check on the analytic orders.

**Limits.** The two uncorrected constraints have numerical residuals larger than their predicted covariance corrections. The algebra can be tested on manufactured fields. The direct D4 residuals cannot independently verify corrections of that size. No propagating resolved constraint system has yet been constructed. See the [complete comparison](../diagnostics/E1-resolution.csv) for changes of spatial, angular and time resolution, quadrature and evolution formulation.

## 6. What must the next state predict?

The observable is the dust-frame photon flux rate. Test whether a proposed state predicts the width derivative without access to the exact endpoints, and whether it preserves the area evolution and the constraints on a held-out solution. Record the first missing correlation or boundary datum. An enlarged field state, a dependence on neighbouring lengths or a memory term remains possible. A failure of this particular projection cannot settle the existence of a covariant coarse-graining theory.

For context, [Celora, Andersson, Hawke and Comer (2021)](https://arxiv.org/abs/2107.01083) formulate a covariant filtering and closure problem for relativistic fluids. The projected plane transport, fixed-width identities and numerical comparisons above use the D4 Einstein–Liouville system.
