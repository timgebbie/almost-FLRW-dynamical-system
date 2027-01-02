# E7 — Which bounds survive, and which way does the state move?

**v1.11.0 · supplementary edition v0.31.0 · 2 January 2027 · under review**

[Proposition T-B#2](../stream/T-B.md) · [D18 hypotheses](STAGE-D18-BOUNDS.md#3-finite-time-estimate) · [Window measure](STAGE-E1-PROPER-WINDOWS.md#1-frame-observable-and-length) · [Exact checks](../scripts/verify_projection.py)

The two proper windows inherit every radiation bound in the D18 inventory under its strong initial hypothesis. Yet at a dipole node the same mean profiles allow opposite rates of resolved shear. A separate octopole example gives different tangents in the **local** coordinates of [Fig. 19](../README.md#f19--from-the-fl-orbit-to-local-departures). These statements concern projections of smooth solutions on the original spacetime.

## 1. What supplies the derivatives?

Take the dust velocity $`u^a`$ as the physical frame for the exact projected Einstein–Liouville equations with separately conserved dust, collisionless photons and constant $`\Lambda`$. Specialise to geodesic irrotational dust with plane symmetry and regular axisymmetric brightness. Dust proper time and comoving spatial labels are available in this class. No synchronisation outside it is assumed.

Use [D18 units and equations](STAGE-D18-BOUNDS.md#2-constrained-evolution). The log stretches $`A,B`$ have rates $`X,Y`$ in $`\tau=H_{\rm ref}(t-t_a)`$. Write $`D=e^{-A}\partial_x`$, $`b=DB`$, $`\theta=X+2Y`$ and $`(r,j,p)=r_0\langle(1,z,z^2)F\rangle`$ with the half-integral over direction cosine $`z`$. For scaled dust density $`M`$ and $`\lambda=\Lambda/H_{\rm ref}^2`$, impose

```math
\begin{aligned}
C&=-2Db-3b^2+2XY+Y^2-M-r-\lambda=0,\\
J&=2[DY+b(Y-X)]-j=0,\qquad Z_b=b-DB=0 .
\end{aligned}
```

Eliminate $`Db`$ in the expansion equations and $`DY`$ in $`\dot b`$. The differences between the original and reduced expansion rates are $`-C,-C/2`$. Differentiating the residuals with $`[\partial_\tau,D]=-XD`$ and using photon energy and momentum conservation gives

```math
\dot C=-(X+Y)C+bJ,\quad
\dot J=-bC-(X+3Y)J,\quad
\dot Z_b=-XZ_b-J/2 .
\tag{1}
```

The homogeneous system preserves the zero data along each dust line. The [D18 check](../tests/check_window.py) differentiates before imposing the constraints. This substitution matters because the reduced rates for $`G=(A,B,X,Y,b,M)`$ contain no spatial derivative of $`G`$.

Fix a flat expanding FL reference with positive dust and photon densities on a compact interval $`[0,T]`$. Assume common smooth existence before caustics, periodic labels, regular poles and

```math
E_0=\left.\left(\|G-\bar G\|_{C_x^3}
+\|F-\bar F\|_{C_{x,z}^3}\right)\right|_{\tau=0}
\le C_0\epsilon,\qquad \bar F=a^{-4}.
```

The norms include derivatives of total order at most three. The [D18 estimate](STAGE-D18-BOUNDS.md#3-finite-time-estimate) applies for sufficiently small $`\epsilon`$ on this fixed interval. In the commuted transport equation each nonzero derivative of the characteristic speed leaves at most three derivatives on the brightness. The speed uses only frame fields and $`z`$. Periodicity and zero angular speed at both poles retain the characteristics. Integrating the transport and frame differences and applying Gronwall bounds the spatial and angular norms by $`C_T E_0`$ within the fixed regular neighbourhood. Choosing $`C_0\epsilon e^{CT}`$ below the neighbourhood radius excludes first exit.

For a mixed derivative of degree at most three with at least one time derivative, replace the innermost time evolution by its right-hand side. Each brightness term costs at most one further spatial or angular derivative. The remaining factors have fewer time derivatives and total degree at most three. Induction, subtracting the reference products, therefore bounds the mixed differences by $`C_T E_0`$. Angular projection in this fixed triad is a bounded integral. Every physical anisotropic moment $`N_\ell`$ of rank one to four, including its mixed derivatives, is small since its reference value vanishes. Here $`N_4`$ is trace-free. The raw fourth angular moment has an isotropic part.

## 2. Resolution and the physical connection

Keep $`L=\pi/8,\pi/4`$ in units of $`c/H_{\rm ref}`$, each shorter than the proper circumference of the **full periodic cell** for all times. A Fourier mode may have a shorter period. Fix positive lower bounds for $`e^A,e^{2B},r`$ and a constant $`0<H_*<\min\bar H`$ with slack. The small neighbourhood preserves the expansion margin. For a marked dust centre $`x_c`$ and $`|\xi|\le L/2`$, solve on the lifted cell

```math
\int_{x_c}^{q(\tau,x_c,\xi)} e^{A(\tau,x)}\,dx=\xi,\qquad
q_{x_c}=e^{A_c-A(q)},\quad
e^{A(q)}q_\tau=-\int_0^\xi X(\zeta)\,d\zeta .
\tag{2}
```

At derivative order $`d=1,2,3`$ in $`(\tau,x_c)`$, the highest derivative of $`q`$ appears once, multiplied by $`e^{A(q)}`$. The other endpoint terms contain lower derivatives of $`q`$ and derivatives of the stretch through $`d-1`$. The bulk term for pure time derivatives uses at most $`d`$ derivatives of the stretch over a bounded label distance. The stretch floor gives uniform bounds by induction, including at both ends. Holding the endpoints comoving would lose the last term of Eq. (2).

The adapted spatial triad is parallel along the longitudinal direction. Transport the physical components in that triad and write $`w=e^{2B}`$. For $`m=v,P,R,U`$ in order of rank, form

```math
I_L(f)=\frac1L\int_{-L/2}^{L/2}(wf)(\tau,q)\,d\xi,\qquad
m_L=\frac{I_L(N_\ell)}{I_L(r)} .
\tag{3}
```

The proper volume cancels between the two means. Every differentiated numerator contains a component of $`N_\ell`$ or one of its derivatives. All other factors from Eq. (2) and the weight are bounded. The denominator has three bounded derivatives and is at least $`\inf w\,\inf r>0`$. Differentiating the reciprocal preserves boundedness. Thus the coordinate derivatives of $`m_L`$ through degree three are bounded by $`C_T E_0`$.

Let $`\nu=H_*/H_{\rm ref}`$. In the nonrotating triad $`\mathcal T=\nu^{-1}\partial_\tau`$ on projected components. For a covariant spatial tensor $`Q`$ with index list $`I`$,

```math
(\mathcal D Q)_{iI}
=\nu^{-1}\left(e_i Q_I-\sum_{a=1}^{|I|}
\Gamma^{j}{}_{i I_a}\,Q_{I_a\to j}\right).
\tag{4}
```

Here $`I_a\to j`$ replaces slot $`a`$, including any earlier spatial derivative slot. In reference units $`e_1=D`$ and transverse scalar derivatives vanish. With transverse indices $`A',B'`$ the projected connection obeys $`D_{A'}e_1=b_c e_{A'}`$, $`D_{A'}e_{B'}=-b_c\delta_{A'B'}e_1`$ and $`D_1e_i=0`$. For example $`D_2D_2 f=b_c Df`$ even for a plane scalar. For the dipole the transverse part of $`(\mathcal T\mathcal D-\mathcal D\mathcal T)(v_L e_1)`$ has diagonal entries $`\dot b_c v_L/\nu^2`$, with $`\dot b_c=j_c/2-b_cY_c`$. Longitudinally the difference is $`-X_c\mathcal D_1 v_L/\nu`$. The [area connection](STAGE-E6-MIXED-DIPOLE.md#6-which-geometry-enters) has a different evolution.

Each additional derivative in Eq. (4) either differentiates an existing factor or adds a bounded coefficient. Degree three needs at most two derivatives of the central frame coefficients. Every term retains a small moment factor. Define $`\|m_L\|_{d,L}`$ as the maximum over all ordered words of length zero through $`d`$ of the supremum of the full tensor norm over all centres and times. Hence

```math
\max_{L\in\{\pi/8,\pi/4\}}
\left(\max_{m\in\{v,P,R\}}\|m_L\|_{3,L}+\|U_L\|_{2,L}\right)
\le C_T E_0\le C_T C_0\epsilon .
\tag{5}
```

| Moment | Ordered norms at each length | Conclusion |
|---|---:|---|
| Dipole, quadrupole and octopole | 3 × (1 + 2 + 4 + 8) = 45 | Each is small through degree three. |
| Trace-free fourth moment | 1 + 2 + 4 = 7 | Each is small through degree two. Uniform boundedness would suffice. |

The constant depends on the fixed reference, interval, frame labels, norms, units, derivative scale, lengths and regularity margins. It is independent of the family member. The initial norm pays for short wavelengths. The ten [additional conditions](STAGE-D18-BOUNDS.md#1-what-is-being-counted) are separate. Equation (5) neither constructs effective field equations nor transfers the geometric theorem to a new connection.

## 3. What the paired data test

For a projection $`\Phi_L`$ of the full state, a unique instantaneous velocity requires equal derivatives of $`\Phi_L`$ whenever its values agree at the same time. Include the explicit motion of the window. Keep the centre and orientation fixed. Use the [E2 profiles](STAGE-E2-WINDOW-PREDICTION.md#1-prediction-at-a-marked-dust-worldline) at both lengths, including volume, expansion rates, connection, dust and transported physical moments through rank four, together with the longitudinal distance measure.

At the flat anchor put $`A=B=b=0`$, $`k=16`$, $`s=\pm1`$, $`F_s=1+s\eta z\cos(kx)`$, $`\alpha=r_0\eta/(6k)`$ and $`Y=1+s\alpha\sin(kx)`$. Take $`X=Y`$ in E2 or $`X=1`$ in E6. In either case $`M=2XY+Y^2-r_0-\lambda`$ enforces the scalar constraint, and $`2DY=j=s\,2k\alpha\cos(kx)`$ enforces momentum. Dust and brightness stay positive initially for small amplitude. At fixed $`k`$, $`\eta=O(\epsilon)`$ gives the required initial order.

Each window spans whole mode periods. Within either pair all initial profiles agree for the two signs at all centres. In particular $`X_L=Y_L=1`$, $`j_L=\Pi_L=b_L=0`$ and $`r_L=r_0`$. The common mean dust density exceeds the FL value by $`3\alpha^2/2`$ in E2 and $`\alpha^2/2`$ in E6. The substituted scalar constraint has the negative of that residual. The two pairs are distinct experiments.

The local flux rate and its volume covariance contribution have zero means by periodicity. The coincident endpoint flux values and relative speed difference $`-L`$ leave

```math
\dot j_L=-s\,2k\alpha\cos(kx_c)\cos(kL/2).
\tag{6}
```

At the E2 crest the rates are $`s\,2k\alpha(1,-1)`$. At the E6 node $`kx_c=\pi/2`$, both vanish. The gradient of the rate survives. Since $`D\theta=j`$ initially for fixed $`X`$, the two orders give

```math
\mathcal D_1\mathcal T v_L=\mathcal T\mathcal D_1 v_L
=-\frac{\cos(kL/2)}{r_0\nu^2}D^2\theta
=\frac{s\eta k}{3\nu^2}\cos(kL/2).
\tag{7}
```

The commutator vanishes there because the initial gradient of $`v_L`$ is zero. Resolving the local derivatives gives zero for both orders in this fixed-$`X`$ pair by periodicity and the constant longitudinal expansion. In E2 the mean of $`\mathcal T\mathcal D_1v`$ instead contains $`r_0\eta^2/(36\nu^2)`$. The [short-wave sequence](STAGE-E6-MIXED-DIPOLE.md#3-equal-means-and-opposite-mixed-derivatives) with $`\eta=1/k`$ has third spatial brightness derivative of size $`k^2`$. It falls outside Eq. (5).

## 4. Which velocity changes in the linked views?

**Local coordinates.** Neither view in Fig. 19 contains $`j_L`$. At the E2 crest the two local expansion rates are unity, $`Dj=0`$ and $`P=S=0`$. The local energy, expansion, shear and quadrupole rates coincide for both signs by the [moment equations](STAGE-E4-STRESS-RESPONSE.md). At the E6 node even the initial local $`Y`$ differs. Equation (6) alone cannot assign different arrows in Fig. 19.

There is a direct test using the [E4 octopole](STAGE-E4-STRESS-RESPONSE.md#3-equal-inputs-unequal-rates). Its data $`F_s=1+s c\cos(kx)P_3(z)`$ have the flat frame, zero flux and zero stress everywhere initially. At the same node the two skies are locally identical. The octopole $`o=s(2r_0c/35)\cos(kx)`$ has opposite gradients. Since $`\dot\Pi=-Do`$ there, the common local point $`(h,P,S,\Delta\Omega_r)=(1,0,0,0)`$ admits

```math
(\dot h,\dot P,\dot S,\partial_\tau\Delta\Omega_r)
=(\dot{\bar h},s\,2kc/35,0,0).
\tag{8}
```

The signed quadrupole is a coordinate in both transverse views. The normalised shear and radiation fraction rates initially agree. This calculation uses the same axes on a different admissible family. The original D19 solution and its trajectories are unchanged.

**Resolved coordinates.** Return to the fixed-$`X`$ E6 node. Define $`h_L=(X_L+2Y_L)/3`$, $`S_L=2(X_L-Y_L)/(3h_L)`$, $`P_L=\Pi_L/r_L`$ and $`\Delta\Omega_{r,L}=r_L/(3h_L^2)-\bar\Omega_r`$. These are ratios formed from the means. Put $`d=Y-1`$ and $`d_e=s\alpha\cos(kL/2)`$, the common endpoint value of $`d`$. The constrained equations give

```math
\dot X=\dot{\bar h}+\tfrac12d^2,\qquad
\dot Y=\dot{\bar h}-3d-\tfrac32d^2,\qquad
\dot{\bar h}=(-3-r_0/3+\lambda)/2
```

at the anchor. The mean of $`d^2`$ is $`\alpha^2/2`$. For $`Y`$ the expansion covariance contributes $`\alpha^2`$ and the moving boundary contributes $`-d_e`$. Both corrections vanish for $`X`$. Thus $`\dot X_L=\dot{\bar h}+\alpha^2/4`$ and $`\dot Y_L=\dot X_L-d_e`$. The energy equation gives $`\dot r_L=-4r_0`$ and the stress rate averages to zero since both the flux gradient and $`X-Y`$ have zero mean. Therefore

```math
\begin{aligned}
\dot h_L&=\dot{\bar h}+\alpha^2/4-2d_e/3,&
\dot P_L&=0,\\
\dot S_L&=2d_e/3,&
\partial_\tau\Delta\Omega_{r,L}&=-r_0\alpha^2/6+4r_0d_e/9 .
\end{aligned}
\tag{9}
```

At the common resolved point the sign of the initial shear rate is undetermined even with $`X_c=1`$ and $`\dot j_L=0`$. The expansion and radiation fraction rates differ too. The common quadratic terms in Eq. (9) must be retained. The *whole* velocity does not reverse.

| Initial datum | Component | $`L=\pi/8`$ | $`L=\pi/4`$ |
|---|---|---:|---:|
| E2 crest | $`\dot j_L/(2k\alpha)`$ | $`s`$ | $`-s`$ |
| E6 node | $`\dot j_L`$ | 0 | 0 |
| E6 node | $`3\nu^2\mathcal D_1\mathcal T v_L/(\eta k)`$ | $`-s`$ | $`s`$ |
| E6 node | $`3\dot S_L/(2\alpha)`$ | $`-s`$ | $`s`$ |

The scaled entries assume nonzero amplitudes. Setting the amplitudes to zero in Eqs. (6)–(9) restores FL. The transverse rates vanish while the FL expansion continues. The [algebraic check](../scripts/verify_projection.py) integrates the angular equation and differentiates inside the fixed-offset integral independently of the endpoint calculation. The [E2](../outputs/E2-pair.csv) and [E6](../outputs/E6-node.csv) tables check Eqs. (6) and (7). They contain no measurement of Eq. (9).

**Consequence.** Equation (5) bounds the possible departures in radiation. It does not select a tangent. The two resolved profiles lose the transverse expansion at the ends, while the local coordinates omit a spatial octopole derivative. A predictive state would have to distinguish these data or supply their effects through a justified evolution law. This leaves open whether coarse-graining the coupled system can generate the required regularity.
