# D16 — Where do the two missing shear components go?

**v1.1.7 · 29 December 2026 · accepted**

The [D15 cubic sky](STAGE-D15-LOG-BRIGHTNESS.md#3-a-singular-log-projection-at-finite-brightness) has two shear directions with zero logarithmic quadrupole response at amplitude seven. Each produces nonzero signals at ranks four and six. Combining ranks two and four suffices for every real amplitude in this family. Including rank six strengthens the bound.

## 1. Local equation and norms

Use the physical geodesic dust congruence, collisionless positive brightness and the horizontal rest connection of [D15](STAGE-D15-LOG-BRIGHTNESS.md#1-received-brightness-in-the-geodesic-dust-frame). At an event, write $`L=\ln I-\langle\ln I\rangle`$ in fixed brightness units, $`s_X=e^aX_{ab}e^b`$ for a spatial PSTF tensor, and $`K_{ab}=\varepsilon_{abc}\omega^c`$. Let $`P_J`$ be orthogonal projection onto the indicated degrees on the rest sphere. For degrees at least two, the scalar and dipole terms in the log equation drop out. The exact angular equation gives

```math
\begin{aligned}
R_L X &=4s_X-\tfrac12\nabla_S s_X\cdot\nabla_S L,\\
A_J X&=P_J R_L X,\qquad
A_J\sigma=P_J[-\mathcal H_e L+(Ke)\cdot\nabla_S L],\\
\mathcal H_e&=\partial_u^{\rm h}+e^aD_a^{\rm h}.
\end{aligned}
```

Indeed $`\nabla_S s_X=2(Xe-s_Xe)`$. The angular drift is $`-\nabla_S s_\sigma/2-Ke`$. No orthogonal time foliation is required. Use $`|X|^2=X:X`$ and $`\|f\|^2=\langle f^2\rangle`$ with uniform probability measure. Orthogonal degrees add in squared norm. In particular $`\|s_X\|^2=2|X|^2/15`$. D15 used the moment tensor. Since $`\langle e_{\langle a}e_{b\rangle}s_X\rangle=2X_{ab}/15`$, the rank-two singular values here equal $`\sqrt{15/2}`$ times the absolute D15 eigenvalues.

## 2. Exact angular response

In a local orthonormal triad suppose the centred log brightness at this event is

```math
L=aC_4,\qquad C_4=\sum_{i=1}^3 e_i^4-\frac35 .
```

Every finite real amplitude gives positive normalised brightness. Its ordinary brightness generally has infinitely many angular ranks. Write $`H_j=P_{\{j\}}(s_X C_4)`$. The product contains only degrees two, four and six by parity and the harmonic product rule. Applying the spherical Laplacian to the product gives

```math
\begin{aligned}
2\nabla_S s_X\cdot\nabla_S C_4
  &=(\Delta_S+26)(s_X C_4),\\
P_{\{2\}} R_L X&=4s_X-5aH_2,\\
P_{\{4\}} R_L X&=-\tfrac32 aH_4,\qquad
P_{\{6\}} R_L X=4aH_6 .
\end{aligned}
```

These three terms exhaust the shear response on this sky. This calculation imposes no closure on the radiation hierarchy.

Reflections separate the three off-diagonal modes from each other and from the diagonal plane. Axis permutations give equal gains on the off-diagonal modes and a scalar quadratic form on the trace-free diagonal plane. Thus for each rank the Gram matrix is diagonal in the [D1 basis](../functions/transverse.py) with multiplicities two and three. Tab. 1 gives the squared norms per unit input.

| Rank | Diagonal, multiplicity 2 | Off-diagonal, multiplicity 3 |
|---|---:|---:|
| 2 | $`32(a-7)^2/735`$ | $`32(2a+21)^2/6615`$ |
| 4 | $`128a^2/29645`$ | $`32a^2/29645`$ |
| 6 | $`1024a^2/33033`$ | $`42496a^2/1486485`$ |

**Tab. 1.** For a direct derivation use $`s=(x^2-y^2)/\sqrt2`$ or $`s=\sqrt2xy`$ and put $`p=s(x^4+y^4+z^4-3r^4/5)`$ with $`r^2=x^2+y^2+z^2`$. The Euclidean polynomial Laplacian gives the homogeneous extensions

```math
H_2=\frac{\Delta^2p}{504},\qquad
H_4=\frac{\Delta p-36r^2H_2}{22},\qquad
H_6=p-r^2H_4-r^4H_2 .
```

Each is harmonic. The two values of $`H_2/s`$ are $`4/35`$ and $`-8/105`$ as polynomial proportionality factors. Square the three responses and integrate monomials on the unit sphere. Odd powers vanish by reflection and

```math
\langle x^{2i}y^{2j}z^{2k}\rangle
=\frac{(2i-1)!!(2j-1)!!(2k-1)!!}{(2i+2j+2k+1)!!}.
```

The [symbolic check](../tests/check_log_ranks.py) performs these integrations exactly. At $`a=7`$ each missing unit diagonal input has rank-four and rank-six norms 0.45997 and 1.23246. At $`a=-21/2`$ the quadrupole loses all three off-diagonal directions. Both higher ranks vanish at zero amplitude, where rank two sees every component.

## 3. Sharp uniform estimates

Sum the rows of Tab. 1 within each column before taking the smaller result. For each convex quadratic $`Aa^2+Ba+C`$ the minimum is $`C-B^2/(4A)`$ at $`-B/(2A)`$. This gives the following minima over the whole real line.

| Ranks | Diagonal minimum squared | Off-diagonal minimum squared |
|---|---|---|
| 2 and 4 | $`128/665`$ at $`121/19`$ | $`288/2555`$ at $`-726/73`$ |
| 2, 4 and 6 | $`3712/3885`$ at $`143/37`$ | $`28064/21735`$ at $`-286/69`$ |

Consequently the sharp lower bounds on the smallest singular value are

```math
m_{24}=\sqrt{\frac{288}{2555}}\simeq0.33574,\qquad
m_{246}=\sqrt{\frac{3712}{3885}}\simeq0.97748 .
```

A rotation of the triad preserves both norms. For fixed sky and a projected data error of RMS size $`\delta`$, least squares changes the shear by at most $`\delta/m_J`$. Uncertainty in the sky itself can also change the operator.

## 4. What happens to rotation?

The angular rotation generator preserves degree. Here it gives a pure rank-four function. In the cubic frame each generator in the $`ij`$ plane produces a multiple of $`e_i e_j(e_i^2-e_j^2)`$. Reflections make this orthogonal to every shear response except possibly the matching off-diagonal one. Interchanging those two axes makes the rotation term odd and the remaining shear response even. Hence the rotation term is orthogonal to the entire shear image, also after projection onto either set of ranks.

Let $`A_J^+`$ denote the least-squares inverse. For this family alone the rotation contribution drops out of that inverse, giving

```math
\sigma=-A_J^+ P_J\mathcal H_e L,\qquad
|\sigma|\le m_J^{-1}\|P_J\mathcal H_e L\| .
```

The full equation still contains the rotation term. Omitting it from the forward model leaves a residual if it is nonzero. The cubic symmetry establishes no general insensitivity to vorticity.

## 5. Independent tests and physical scope

![Rank gains and minimum singular values for the cubic log sky](../figures/Log-ranks-panel.png)

[Fig. 18](../README.md#f18--where-do-the-missing-shear-components-go). At $`a=7`$ the rank-two signal vanishes for a diagonal shear mode in (a), while rank four still responds. The [lower bound for the combined projection](STAGE-D16-LOG-RANKS.md#3-sharp-uniform-estimates) in (b) stays positive for all five shear modes. On this cubic family the missing shear information is recoverable from higher angular ranks, provided the required brightness derivatives are available.

Left, the RMS response of a unit diagonal mode. Right, the smallest singular value across all five directions for each selection of ranks. Circles mark the missing quadrupole signals and the two sharp joint minima. Dotted horizontal lines show the uniform bounds.

The [numerical projection](../functions/log_ranks.py) applies the angular drift directly to the sky and projects onto 27 real orthonormal harmonics. The [scan](../outputs/D16-ranks.csv) checks all five columns and the angular remainder for 185 amplitudes at two resolutions. The [local trials](../outputs/D16-local.csv) rotate the cubic axes, supply mixed horizontal spatial derivatives and compute the time derivative from the unprojected kinetic equation. Each of eight orientations tests one unit mode at each of the two singular amplitudes and zero. This is repeated on both grids. The solver receives the resulting directional data, with the input shear withheld.

These local data do not prescribe a globally compatible spacetime. The exact homogeneous FL example of D15 has zero shear. The estimates require horizontal derivatives of the logarithmic moments. In particular the rank-six streaming term can involve spatial derivatives at ranks five and seven. A cubic sky at one event does not force those derivatives to vanish. Small low moments of normalised brightness alone do not supply the required data. The primary almost-EGS hypotheses remain those of [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391). Regional propagation, the coupled constraints and nonlinear stability are open.

[Configuration](../config/d16.json) · [Diagnostics](../diagnostics/D16-checks.txt) · [Figure PDF](../figures/Log-ranks-panel.pdf) · [Audit](../AUDIT.md#d16-review)
