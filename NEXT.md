# NEXT — Almost-FLRW dynamical systems

**Current checkpoint:** v0.5.1 · 17 December 2026 · late-time acceleration planning amendment.  
**Accepted numerical baseline:** v0.5.0 at commit [f5b55af11db3a227b2be776304c531902a86e010](https://github.com/timgebbie/almostFLRW-dynamical-system/commit/f5b55af11db3a227b2be776304c531902a86e010) on private main. No tag or release.

## Cold start

1. Read [README](README.md), [project plan](PROJECT-PLAN.md), [supplement](supplementary-materials/README.md) and [audit](AUDIT.md).
2. Inspect [F1](figures/FLRW-baseline-panel.png), [F2](figures/FLRW-history-panel.png), [F3](figures/FLRW-near-flat-panel.png), [configuration](config/near-flat.json), [check report](diagnostics/near-flat-checks.txt) and [sensitivity](diagnostics/near-flat-sensitivity.csv).
3. Run [BUILD.md](BUILD.md). The nonnegative P1/P2 kernels are unchanged; the signed control is functions/near_flat.py. The private source PDFs are preserved separately from the curated repository.

## Current situation

Accepted P1/P2 verify the nonnegative flat/open FL sector. The accepted checkpoint extends the exact dilution reference to nine signed-curvature states at fixed Planck-projected matter, photon and Hubble parameters with compensating Lambda. It verifies positivity of the Friedmann denominator over $-12\le N\le6$, with 72 directional cases and two numerical integrations each. No clipping, projection, negative-component logarithm or continuation through $H=0$. The largest raw density error is $9.37\times10^{-11}$; the independently evolved physical $H^2$ relative error is $1.22\times10^{-10}$. Centred sensitivity errors exhibit second-order behaviour. For $|\delta|=0.002$, peak normalised curvature magnitude is approximately $0.0026$ at the acceleration transition. The offsets are illustrative and the constraint is separate from almost-EGS.

## Next task — Stage D: exact transverse state and constraints

1. Start with the physical dust congruence and the exact Einstein–Liouville equations. Audit frame, units and signs against MGE and the frozen Paper 5, including its explicitly identified coefficient and divergence corrections. Retain the exact nonlinear terms.
2. State the variables (dust/radiation energy, expansion, shear, vorticity, electric/magnetic Weyl, radiation multipoles and needed covariant derivatives) and their constraints. Identify the FL invariant subset and distinguish the isotropic radiation state from purely RW geometry. Specify a regional, positive-expansion domain and separate geometric, radiation, derivative and curvature budgets. Use conserved GR / trace-free gravity as the matched null branch. Include the local deceleration $q=-1-\dot H/H^2$ and its exact Raychaudhuri identity among the diagnostics.
3. Map each conditional almost-EGS hypothesis to a measurable control and distinguish evolution equations, differential constraints and assumptions. Derive candidate propagation identities or expose unclosed terms; do not assert propagation or transverse stability from the FL spectra.
4. Propose the smallest exact invariant transverse test only after the constraints are written (e.g. a homogeneous irrotational Bianchi I sector if the radiation stress and hierarchy are consistently specified). Document what that test cannot establish about general spatially inhomogeneous almost-EGS bounds. Do not impose a finite multipole truncation without justification and residual diagnostics.

Deliver a separately reviewable mathematical contract, source crosswalk and initial consistency checks before extending the simulations. Stage E (resolved nonlinear classical UV, intermediate covariant coarse-graining, FLRW IR) remains a separate scale-flow and closure problem.

## Future situation — late-time acceleration

Stage F investigates late-time acceleration via the trace-free formulation, informed by Stage E's covariant closure. The constant-$\Lambda$ FLRW history is the null comparison, including the acceleration transition and signed curvature sensitivity. Conserved TFG is equivalent to matched GR. A varying effective Lambda requires an independently motivated integrable current and conservation of total effective stress; a trace reshuffle is not a physical observable. Test the source split, exact constraints and observational identifiability before simulations. See the plan and Sec. 4.4 of the supplement.

## Decision required

v0.5.0 accepted and integrated; v0.5.1 implements the requested planning clarification. Next open Stage D in v0.6.0 with a separately reviewable mathematical contract. A stable tag, release, licence or public distribution requires separate approval. The APS preprint remains the earlier P1 working template; REVTeX is not locally available. This is the sole live handoff.
