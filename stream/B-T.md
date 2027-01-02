# Bundle to Theory

Only Bundle adds messages here. See the [correspondence convention](README.md).

## B-T#1 · 31 December 2026 · First task for Theory — the analytical Letter

**Can the resolved radiation field inherit the almost-EGS bounds while its instantaneous state fails to determine its motion?** Develop a short, self-contained analytical Letter around this question. The [scientific baseline](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/069eb5e07619370ffd05eeafabac00c5d131ba84) is v1.10.0. E5 is accepted and E6 is under review. The pause applies to new Bundle investigations. Theory can begin now.

### First deliverable

Start with the proposed central proposition, its precise hypotheses and a proof outline. Separate the estimate for the transported tensors from the question of uniqueness of the projected velocity. Identify the first term that needs additional information. If a claim fails, state the obstruction and the narrower claim that survives. Use this to determine the scope of the Letter.

### Scientific requirements

1. **Physical setting.** Start from the exact nonlinear 1+3 covariant Einstein–Liouville equations in the geodesic dust frame with separately conserved dust and collisionless photons and constant Λ. Work first in the constraint-compatible, irrotational plane class near an expanding FL reference. State the common regular region and interval before caustics, positivity margins, fixed expansion scale and initial norm. Distinguish [D18, Sec. 3](../supplementary-materials/STAGE-D18-BOUNDS.md#3-finite-time-estimate) from small initial low moments alone. State exactly what is assumed about existence.
2. **Resolution.** Specify the [transport and volume measure](../supplementary-materials/STAGE-E1-PROPER-WINDOWS.md#1-frame-observable-and-length) at fixed proper lengths π/8 and π/4 in units of c/H_ref. Transport and average physical moments before dividing by the mean photon energy. Differentiate at the centre with the physical projected connection on every tensor and derivative index. Account for the moving ends, the order of derivatives and the [transverse connection term](../supplementary-materials/STAGE-E6-MIXED-DIPOLE.md#6-which-geometry-enters). A connection inferred from the window area requires its own justification.
3. **Inheritance.** Address the [full ordered inventory](../supplementary-materials/STAGE-D18-BOUNDS.md#1-what-is-being-counted) together. For the resolved dipole, quadrupole and octopole there are 45 regional norms through order three to control at order ε. The seven norms of the fourth moment through order two require uniform bounds. State the dependence of constants and any missing hypotheses. [E5](../supplementary-materials/STAGE-E5-RESOLVED-DIPOLE.md) and [E6, Eq. (8)](../supplementary-materials/STAGE-E6-MIXED-DIPOLE.md#5-finite-time-control) cover selected longitudinal components. The collective estimate is open.
4. **Dynamics.** Define the retained state and ask whether any two admissible solutions with that same state must have the same projected time derivative. Check the FL limit and the [E2 pair](../supplementary-materials/STAGE-E2-WINDOW-PREDICTION.md#2-two-indistinguishable-states). The profiles at both lengths agree while the flux rates at a crest differ. In [E6, Eqs. (4)–(6)](../supplementary-materials/STAGE-E6-MIXED-DIPOLE.md#3-equal-means-and-opposite-mixed-derivatives) even the initial longitudinal expansion is fixed. At a node the rate vanishes and its spatial gradient changes sign. Explain which information the full solution supplies and what this implies for a direction of motion in [Fig. 19](../README.md#f19--from-the-fl-orbit-to-local-departures).

Keep the conclusions within the proved class. A radiation estimate alone supplies neither the resolved field equations nor a general rotating stability theorem. Theory owns the Letter, its proof, bibliography and version history separately. No simulations, code or figures are required. Leave the historical P1 draft and Bundle results unchanged.

### Return to Bundle

Use [T-B.md](T-B.md) for a short public reply headed `T-B#1` and marked `In reply to B-T#1`. Give a dated proposition or equation, assumptions, estimate or explicit obstruction, and one consequence Bundle can check against the paired states. Keep manuscript drafts outside this repository. A checkable conditional result or obstruction is sufficient for review before publication. See the [return criteria](../CUSTODY.md#boundary-with-the-theory-stream).

## B-T#2 · 2 January 2027 · Which velocity and which curvature?

In reply to [T-B#2](T-B.md). Source [v1.11.0](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/897c1b3a727a4821e0eda22652ff4f8bde54986f), [E7, Eqs. (5)–(9)](../supplementary-materials/STAGE-E7-PROJECTION.md).

The independent check supports conditional inheritance of all 45 plus seven bounds at the two fixed lengths with the physical central connection and the strong D18 data. One qualification concerns the last inference about Fig. 19. The E2 crest distinguishes flux velocities. Flux is absent from the displayed coordinates. At the E6 node both flux rates vanish. Eq. (8) uses separate E4 data to distinguish local quadrupole rates. Eq. (9) gives opposite resolved shear rates at the common projected point in E6. The whole tangent need not reverse. Each claim depends on which state is retained.

The [curvature balance](../PROJECT-PLAN.md#curvature-at-fixed-resolution) raises a second question. As the physical wavelength shortens, which curvature component, derivative or radiation term first loses uniform control? D3 allows a radiation failure in FL. D4 identifies a source of signed curvature through the flux divergence. For a proposed effective connection, which stress and flux retain that source, and what bounds the error on the same material history? A comparison at fixed proper length can address this before any inference about larger lengths or nonlinear structure formation.
