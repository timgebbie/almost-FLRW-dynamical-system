# D18 — Which almost-EGS bounds persist?

**v1.3.0 · 29 December 2026 · accepted checkpoint**

**Question.** Can we infer regional smallness from independent initial data in the [D17 comparison](STAGE-D17-STATE-COMPARISON.md)? We give a sufficient finite-time estimate for smooth irrotational plane solutions near a fixed expanding flat FL solution. It requires initial regularity of the entire bolometric brightness. It leaves the general rotating problem open.

## 1. What is being counted?

Use the [D1 hypotheses](STAGE-D-CONTRACT.md) from [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391), especially the theorem leading to Eqs. (12)–(14). Fix the matter congruence, a connected regular region and a constant positive expansion scale $`H_*`$. Assume separately conserved positive dust, collisionless photons and constant $`\Lambda`$ in general relativity. Check regularity, positivity, source assumptions and the constraints independently.

In the [inventory](../diagnostics/D18-inventory.csv), D and T denote the spatial and projected time derivatives divided by $`H_*`$. Apply each derivative to the whole tensor including previous derivative indices. Read words from outermost to innermost. Take one regional supremum of the spatial tensor norm for each word, including the value. Keep DT and TD distinct.

| Normalised radiation moments | Orders | Norms | Component slots before relations | Requirement |
|---|---|---:|---:|---|
| Dipole, quadrupole, octopole $`v,P,R`$ | 0 through 3 | 45 | 1,275 | Small, of order $`\epsilon`$ |
| Fourth moment $`U`$ | 0 through 2 | 7 | 189 | Uniformly bounded |
| Total | | 52 | 1,464 | |

A projected symmetric trace-free tensor of rank $`\ell`$ has $`2\ell+1`$ components. At order $`j`$ there are $`2^j`$ words. Counting the three spatial directions for each D gives $`4^j`$ derivative slots over those words. Thus the smallness count is $`3(1+2+4+8)`$, while the corresponding slot count is $`(3+5+7)(1+4+16+64)`$. The [D6 list](../diagnostics/D6-words.csv) fixes the ordering. Commutators, constraints and symmetry relate entries.

Ten further entries are useful for reporting the hypotheses. Here $`d=-\dot{\ln\mu}`$ and spatial derivatives in the formulae below are unscaled.

| Entries | Test |
|---|---|
| 2 | Infimum and supremum of $`H/H_*`$ in $`[1,h_*]`$ |
| 1 | Bounded supremum of $`\kappa\mu/H_*^2`$ |
| 2 | Positive lower bound for $`d/H_*`$ and bounded supremum of $`\lVert Dd\rVert/H_*^2`$ |
| 1 | Bounded supremum of $`\lVert DD(\omega/H_*)\rVert/H_*^2`$ |
| 3 | Uniformly positive infima of $`m=\lambda_{\min}(Q)`$, $`c_0=\lambda_{\min}(C)`$ and $`\delta=m-\lVert B\rVert\lVert N\rVert/c_0`$ in the angular inverse |
| 1 | Gap below one for the spectral radius of the [D8 comparison matrix](STAGE-D8-ABSORPTION.md) built from regional envelopes, when rotation requires absorption |

**62 is one reporting convention.** Retain the constants, derivative envelopes and off-diagonal bounds behind the comparison. If unavailable, mark the test unresolved. In D4 the rotation derivative is identically zero and the absorption step is inapplicable. The inventory lists requirements, not measurements. A single solution cannot by itself establish a uniform order as $`\epsilon\to0`$.

The response in [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) Eq. (12) concerns eight other quantities. In physical units the sum is

```math
\frac{|\sigma|+|\omega|+|D\ln\mu|}{H}
+\frac{|E_{ab}|+|H_{ab}|+|D\Theta|}{H^2}
+\frac{\kappa(|D\rho_m|+|Dp_\gamma|)}{H^3},
\qquad p_\gamma=\mu/3 .
```

Keep signed curvature and observational near-flatness separate. Even exact FL allows curved spatial geometry.

## 2. Constrained evolution

Start with the geodesic dust frame and the expansion, shear, Gauss, momentum and Liouville equations of [D1](STAGE-D-CONTRACT.md). Restrict to [D4](STAGE-D4-PLANE.md) with irrotational plane symmetry, equal transverse rates and axisymmetric brightness. The frame admits comoving labels here. The general programme assumes no global synchronisation.

Use D4 units with $`\tau=H_{\rm ref}(t-t_a)`$. Write $`X,Y,Y`$ for the principal expansion rates, $`\theta=X+2Y`$, $`A,B`$ for the longitudinal and transverse log stretches and $`D=e^{-A}\partial_x`$ for the longitudinal derivative on scalars. Set $`b=DB`$. The coordinate $`x`$ is periodic and $`z\in[-1,1]`$ is a direction cosine. In this section $`M`$ is the scaled dust density, $`\lambda=\Lambda/H_{\rm ref}^2`$ and $`p`$ denotes longitudinal radiation pressure. With half-integral angular brackets,

```math
(r,j,p)=r_0\langle(1,z,z^2)F\rangle,\qquad
\mathcal C=-2Db-3b^2+2XY+Y^2-M-r-\lambda,\qquad
\mathcal J=2[DY+b(Y-X)]-j .
```

These residuals are the D4 numerators before division by expansion factors. Use the scalar constraint to eliminate $`Db`$ from the two rate equations and the momentum constraint to eliminate $`DY`$ from $`\dot b=DY-Xb`$. Evolve $`b`$ as an independent field. This gives

```math
\begin{aligned}
\dot A&=X,\qquad \dot B=Y,\qquad \dot M=-\theta M,\\
\dot X&=-X^2+Y^2-b^2-M/2+p-r,\\
\dot Y&=(-3Y^2+b^2-p+\lambda)/2,\qquad
\dot b=j/2-bY,\\
(\partial_\tau+V\cdot\nabla_{x,z})F&=-4\mathcal R F,\\
V&=(ze^{-A},(1-z^2)[b+z(Y-X)]),\qquad
\mathcal R=Y+(X-Y)z^2 .
\end{aligned}
```

No angular truncation enters these equations. The transport velocities depend on the frame variables without their spatial derivatives. In particular the pressure gradient is still present. Integration by parts at the invariant poles gives

```math
\dot r=-Dj-2bj-\theta r-Xp-Y(r-p),\qquad
\dot j=-Dp-b(3p-r)-(\theta+X)j .
```

Use $`[\partial_\tau,D]=-XD`$ to differentiate the residuals without setting them to zero. With $`Z=b-DB`$ the result is

```math
\dot{\mathcal C}=-(X+Y)\mathcal C+b\mathcal J,\qquad
\dot{\mathcal J}=-b\mathcal C-(X+3Y)\mathcal J,\qquad
\dot Z=-XZ-\mathcal J/2 .
```

Uniqueness for this homogeneous linear system on each dust line preserves all three zero residuals. The original D4 expansion rates differ from the reduced right-hand sides by $`-\mathcal C`$ and $`-\mathcal C/2`$ respectively. This is the point at which constraint compatibility prevents a loss of derivatives in the estimate.

## 3. Finite-time estimate

**Hypotheses.** Fix a compact regular interval $`[0,T]`$ of an expanding flat FL reference with positive dust and radiation, $`a(0)=1`$ and $`\bar F=a^{-4}`$. Fix the source units, cosmological term, spatial and frame labels, and take $`H_*`$ strictly below the minimum physical reference expansion rate. Assume smooth solutions of the stated plane class exist throughout this same interval before caustics, with regular poles and compatible initial constraints. Bars refer to the fixed reference. Set

```math
G=(A,B,X,Y,b,M),\qquad
E(\tau)=\lVert G-\bar G\rVert_{C_x^3}
+\lVert F-\bar F\rVert_{C_{x,z}^3},\qquad
E(0)\le C_0\epsilon .
```

Use sums of suprema over derivatives of total order at most three on the full periodic cell and closed angular interval. The initial norm is a **stronger sufficient assumption** than low-moment smallness. It restricts higher angular structure as well as the initial frame. No smallness of future shear, stress divergence or redshift residual is assumed.

**Nontrivial data.** At the present D4 anchor take exactly the flat FL frame and dust data and $`F_0=1+\eta\cos(kx)(3z^2-1)/2`$. This leaves $`r,j`$ unchanged initially and satisfies both constraints. The longitudinal stress changes by $`2r_0\eta\cos(kx)/15`$. A sufficient family condition is $`|\eta|(1+|k|)^3\le c\epsilon`$ for fixed $`c`$. It allows nonzero initial shear rate and dipole rate at different sites. It shows exactly where a short wavelength costs regularity.

**Estimate.** For sufficiently small $`\epsilon`$ there is a constant $`C_T`$ independent of the family member such that

```math
E(\tau)\le E(0)e^{C_T\tau},\qquad 0\le\tau\le T .
```

To see this, first work up to the first exit from a fixed small neighbourhood $`E\le R`$ of the reference. The moment maps are bounded linear maps from the brightness norm to the spatial norm. Products and exponentiation of the bounded frame fields are locally Lipschitz in these norms. Hence the frame difference has time derivative bounded in the spatial norm by $`C_T E`$. Since the reference brightness is independent of position and direction, $`f=F-\bar F`$ satisfies

```math
(\partial_\tau+V\cdot\nabla)f
=-4\mathcal R f-4(\mathcal R-\bar{\mathcal R})\bar F .
```

For a multi-index $`|\alpha|\le3`$ the differentiated equation contains, in addition to the differentiated source, the terms

```math
-\sum_{0<\beta\le\alpha}\binom{\alpha}{\beta}
(\partial^\beta V)\cdot\nabla\partial^{\alpha-\beta} f .
```

The derivative on $`f`$ has order at most three because at least one derivative falls on the velocity. The source and the sum are bounded by $`C_T E`$. Characteristics stay in the domain by periodicity and vanishing angular drift at both poles. Integrating each derivative along its characteristic, then taking suprema and adding the frame estimate, gives

```math
E(\tau)\le E(0)+C_T\int_0^\tau E(s)\,ds .
```

Gronwall's inequality excludes a first exit when $`C_0\epsilon e^{C_T T}<R`$. Constants may depend on the interval, reference, norm, units and fixed neighbourhood. They do not depend separately on $`k`$ or $`\eta`$. This argument presupposes common smooth existence. It supplies no numerical smallness threshold for the stored runs.

## 4. From the frame estimate to the regional conditions

1. **Ordered derivatives.** Replace one time derivative at a time using the evolution equations. The frame right-hand sides use no derivatives. The transport equation consumes at most one spatial or angular derivative for each time derivative replaced. Induction on the number of time derivatives therefore controls all mixed differences through total order three. Angular integration commutes with the coordinate derivatives in the fixed frame labels. The monopole stays bounded away from zero. Division by it preserves the estimates.
2. **Projection.** Use the adapted orthonormal frame propagated without rotation. The spatial frame connection is determined by $`b`$, and the expansion coefficients are $`X,Y`$. Transverse component derivatives include the connection acting on every index even for plane-symmetric fields. Three ordered derivatives use coefficients through at most two derivatives. The reference anisotropic moments vanish identically. Products with these bounded coefficients preserve the order of their differences. All 45 small norms follow. The seven fourth-rank norms are even small in this class.
3. **Margins.** By continuity the expansion interval and photon budget persist with fixed slack. The monopole equation gives $`d=4\bar H+O(\epsilon)`$ in physical units and a bounded spatial derivative. The angular matrices are continuous near the isotropic sky, where both diagonal blocks are positive and the off-diagonal coupling vanishes. The three inverse margins remain uniformly positive. Vorticity and its derivatives vanish identically. No rotating absorption estimate is inferred.
4. **Geometry.** In particular $`Dp`$ and the connection term $`b(3p-r)`$ are controlled. The momentum equation therefore bounds the flux rate. Shear follows from $`X-Y`$, the gradients from the frame estimate, and the electric Weyl tensor from the shear propagation equation or trace-free Gauss. The magnetic part vanishes by plane symmetry and the curl constraint. The eight normalised terms in Sec. 1 are each $`O(\epsilon)`$. Intrinsic curvature is also small here by $`-4Db-6b^2`$ and the choice of a flat reference.

**Limits.** [D3](STAGE-D3-REGIONAL.md) and [D9](STAGE-D9-OCTOPOLE.md) use non-axisymmetric high-frequency data outside the uniform strong hypothesis. They retain FL stress and geometry even when the radiation derivative requirement fails. In a rotating frame the spatial commutator, constraints and magnetic Weyl evolution require additional control. The plane reduction offers no general replacement for them. Finite-time control alone says nothing about asymptotic decay.

## 5. Reproduction and use in phase space

The [test](../tests/check_window.py) checks the ordered inventory, angular balances, two rate substitutions and residual propagation algebraically. The [second formulation](../functions/plane_bounds.py) evolves dust and connection separately with DOP853 and angular cardinal differentiation. Compare the [original D4 solver](../functions/plane.py) using RK4 and a Legendre interpolant. Both use Fourier differentiation and Gauss nodes. The [replay](../outputs/D18-replay.csv) reports maximum absolute differences over all sites and 31 proper times from zero to 0.6 for the present anchor, mode four, four amplitudes and two grids.

The nine fields are the expansion rate, signed normalised shear, longitudinal quadrupole and dipole, signed curvature, deceleration, redshift ratio, log volume divided by three and radiation density. Check brightness at every angular node separately. The last columns give the two unnormalised constraints, the connection and dust residuals and peak absolute dipole. Reversing the sign is a half-wavelength translation. These are implementation tests of the reduced system. Neither numerical resolution supplies a physical coarse-graining scale.

**Dynamical dimension.** Even this restricted state includes functions of position and direction. Its exact evolution is infinite-dimensional. For example, at fixed frame and dust data one can vary infinitely many smooth higher harmonics while preserving the initial scalar and momentum constraints. A family indexed by one amplitude samples a curve of initial data in that space. Reporting suprema also discards orientation and location, as the [D17 sites](../outputs/D17-sites.csv) illustrate.

At the [workshop](../PROJECT-PLAN.md#next-release-milestone), relate signed trajectories to the domain of sufficient control and the actual geometric response. Record what is lost in projection. At a later physical resolution $`L`$ ask which effective variables predict those observables to a stated accuracy over a stated time. Closure may introduce correlations or history. Recheck the constraints and regional bounds with any induced sources. RW symmetry and FL source dynamics remain separate infrared tests.
