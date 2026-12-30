# Local expansion, sky selection and distance samples

[Project plan](../PROJECT-PLAN.md#future-situation) · [Source provenance](../source/README.md) · [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) · [Gebbie (2026b)](https://doi.org/10.5281/zenodo.25784272)

[Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391), Sec. III, sets conditional regional geometric bounds. [Gebbie (2026b)](https://doi.org/10.5281/zenodo.25784272), Eqs. (3) and (6), gives a way to ask what part of that geometry enters a local redshift measurement. The following controls are proposed for interpretation of Stages E and F.

## Stage E

Fix the physical congruence and an event. Use the photon propagation direction $`e^a`$ and a non-negative angular weight normalised to unit integral. Define $`m^a=\langle e^a\rangle_W`$ and $`Q^{ab}=\langle e^{\langle a}e^{b\rangle}\rangle_W`$. The local redshift rate and its angular mean are

```math
\begin{aligned}
\mathcal Z_u(e)&=H+A_a e^a+\sigma_{ab}e^a e^b,\\
\langle\mathcal Z_u\rangle_W&=H+A_a m^a+\sigma_{ab} Q^{ab},
\qquad H=\Theta/3.
\end{aligned}
```

The catalogue direction towards the source reverses the dipole sign. Vorticity drops out of this symmetric contraction but affects direction transport. The quadrupole here belongs to the angular weight. It is distinct from the radiation quadrupole sourcing shear.

**A test using the D4 frame.** Dust is geodesic. With longitudinal direction cosine $`\mu`$ and expansion eigenvalues $`X,Y,Y`$ in reference units, direct contraction gives

```math
\frac{\langle\mathcal Z_u\rangle_W-H}{H_{\rm ref}}
=(X-Y)\left(\langle\mu^2\rangle_W-\tfrac13\right).
```

A uniform sky returns $`H`$. A longitudinal pencil returns $`H_{\rm ref}X`$, a transverse pencil $`H_{\rm ref}Y`$. All windows agree at the isotropic E3 anchor even though the hidden stress changes the subsequent response. For a regional bound on shear, Cauchy–Schwarz gives $`|\langle\mathcal Z_u\rangle_W-H|\leq\|\sigma\|\,\|Q\|`$ in this dust frame. A small offset in one window cannot establish the reverse bound. At fixed weights compare physical lengths only after specifying a frame and a consistent resolved geometry.

| Operation | What changes | What it tests |
|---|---|---|
| Sky selection | Weight at one event | Projection of local kinematics |
| Finite ray | Fields and direction along the path, with endpoint observers specified | Accumulated redshift |
| Scalar domain average | Chosen domain and spatial volume measure | Domain evolution and backreaction under its own hypotheses |
| Stage E spatial resolution | Proper width and transported fields on matched events | Commutators, correlations and reconstruction of an effective state |

Angular rank, redshift and optical depth do not determine a unique proper width. No conversion to a scale flow follows.

## Stage F

[Gebbie (2026b)](https://doi.org/10.5281/zenodo.25784272), Secs. IV–V, suggests two tests before interpreting a change in a Hubble estimate.

1. Hold the ray, emitter and receiver fixed. For photon momentum $`p^a`$ write $`E_u=-p_a u^a`$. Factor the physical ratio as

```math
1+z_{\rm obs}
=\left(\frac{E_{\rm em}}{E_u}\right)_{\rm em}
\exp\left(\int_{\rm em}^{\rm obs}\mathcal Z_u\,dt_u\right)
\left(\frac{E_u}{E_{\rm obs}}\right)_{\rm obs},
\qquad dt_u=E_u\,d\lambda .
```

Changing the intermediate threading must leave the product invariant. Replacing a physical observer is a different experiment.

2. Use the conserved constant-$`\Lambda`$ reference first. Vary angular and radial selection at fixed dynamics. Then compare any independently justified effective source to that reference using the same sample, optical distance, endpoint prescription and estimator. A fitted $`H_0`$ needs this finite-depth information. The local formula alone cannot decide a change in $`q`$, an effective exchange current or a trace-free acceleration mechanism.

The restricted linear example in [Gebbie (2026b)](https://doi.org/10.5281/zenodo.25784272) is outside the evolution model. These controls neither supply the missing E3 stress response nor close the field equations.
