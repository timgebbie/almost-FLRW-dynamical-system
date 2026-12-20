# NEXT — Almost-FLRW dynamical systems

**Current checkpoint:** v0.7.0 · 20 December 2026 · Stage D2 restricted transverse trajectories.  
**Accepted baseline:** [v0.7.0 on private main](https://github.com/timgebbie/almostFLRW-dynamical-system/commit/392f3ac61ef29924c88b559e4ee1bf73724a00df). No tag or release.

## Cold start

1. Read [README](README.md), [plan](PROJECT-PLAN.md), [supplement](supplementary-materials/README.md), [D1 contract](supplementary-materials/STAGE-D-CONTRACT.md), [D2 supplement](supplementary-materials/STAGE-D2-BIANCHI-I.md) and [audit](AUDIT.md).
2. Inspect F1–F4, [D2 checks](diagnostics/D2-checks.txt), [solver summary](diagnostics/D2-summary.csv), [tangent](diagnostics/D2-tangent.csv) and [model table](diagnostics/D2-models.csv). Execute [BUILD.md](BUILD.md). D2 settings are in config/d2.json and equations in functions/bianchi.py.
3. The private frozen sources remain separately fingerprinted. Paper 5 convention and MGE coefficient/sign provenance are in D1. Do not amend the sources or older accepted benchmarks.

## Current situation

D1 accepted and integrated. D2 accepted: 15 signed shear/quadrupole pairs, two present-reference directions from N=0 and one independent early collisionless toy direction from N=-10. Full angular brightness via exact Killing characteristics, two independent angular coordinates and ODE systems (raw normalised vs independently evolved scaled physical energy and electric Weyl). All 180 directional cases (360 integrations) pass the stated finite-interval gates. The present backward shear grows, forward shear decays while photon anisotropy can remain; toy radiation coupling can reverse shear. Independent homogeneous FL tangent matches centred sensitivity. No multipole truncation, Friedmann projection or new gravity. Early toy is not a pre-decoupling prediction. No general regional propagation or stability follows from homogeneous evidence.

## Next task — D3 regional propagation formulation

1. Revisit the exact D1 Einstein–Liouville contract, Paper 5's hypothesised ordered derivative and inverse/absorption bounds. Define domain, regularity, physical congruence and fixed reference scale. Start irrotational; separate the fully general rotating case.
2. Formulate differential or integral propagation controls for low-rank amplitudes, spatial and temporal derivative budgets, redshift, curvature, shear and Weyl constraints. Identify explicitly where unresolved higher angular moments, connection, commutators or spatial derivative bounds enter; do not close the hierarchy by assumption.
3. Use the D1 sourced scalar-curvature identity and the D2 exact homogeneous reference as consistency checks; distinguish the local scalar q and observed expansion fits. Establish conditional estimates only under stated hypotheses; a finite homogeneous numerical sweep does not certify them. Choose the next explicit restricted inhomogeneous benchmark only after the closure and admissibility analysis.
4. Deliver a mathematical propagation and obstruction contract, relevant symbolic checks and a plan for a genuinely inhomogeneous test if warranted. Do not jump directly to a general discretised PDE.

## Future situation

Stage E is covariant coarse-graining, resolved classical UV / intermediate almost-FLRW / FLRW IR; distinguish scale flow from cosmological time. Stage F is physical late-time reacceleration in the preferred trace-free formulation with matched conserved GR as the null, motivated integrable current or identifiable effective stress and separately validated constraints. No non-null source yet.

## Integration status

D2 accepted. Proceed to D3. Stable tag, release, licence and public distribution require separate approval. Earlier APS P1 preprint remains; local REVTeX unavailable. This is the sole live handoff.
