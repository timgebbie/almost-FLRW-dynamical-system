# NEXT — Almost-FLRW dynamical systems

**Current checkpoint:** v0.4.0 · 17 December 2026 · P2 development checkpoint.  
**Preceding baseline:** v0.3.3 at commit ffcddf583b693a101008f30d5e99bbd5b5a804d0 on the private [repository](https://github.com/timgebbie/almostFLRW-dynamical-system).  
**Integration:** v0.4.0 accepted for integration on main on 17 December 2026; no tag or release.

## Cold start

1. Read [README](README.md), [project plan](PROJECT-PLAN.md), [supplement](supplementary-materials/README.md) and [audit](AUDIT.md).
2. Inspect [F1](figures/FLRW-baseline-panel.png), [F2](figures/FLRW-history-panel.png), [P2 configuration](config/p2.json), [check report](diagnostics/P2-checks.txt) and [solver sensitivity](diagnostics/P2-summary.csv).
3. Run the commands in [BUILD.md](BUILD.md). The exact P1 kernel is functions/flrw.py; independent numerical P2 systems are in functions/p2.py.

## Current situation

P1 regression passes unchanged. P2 meets all gates over $-12\le N\le6$: 15 histories × 2 directions × 4 solver settings. The maximum raw density error is $9.38\times10^{-8}$, constraint drift $9.40\times10^{-8}$ and independently evolved physical $H^2$ relative error $1.22\times10^{-10}$. SI dimensional Friedmann residual is below $3.08\times10^{-13}$. No projection or clipping. As predicted by the off-constraint evolution, roundoff can amplify and tighter tolerances need not reduce every raw error monotonically. F2 records density histories and acceleration crossings. The flat case retains the stamped photon-only Planck comparison; $N=0$ is today only there.

The accepted FL/RW distinction, independent curvature budget, frozen Paper 5 source and UV/IR formulation remain unchanged.

## Next task — signed near-flatness control

Extend the **exact dilution reference**, not the nonnegative tetrahedron, to signed curvature near the flat Planck-projected model. Use illustrative offsets $\Omega_{k0}=\pm0.002$ by adjusting $\Omega_{\Lambda0}$ at fixed matter and radiation densities; do not label these posterior samples. Establish $E^2(N)>0$ on the chosen expanding interval before normalising and check signed curvature and deceleration histories, their maxima, acceleration crossings and numerical constraint residual. Repeat at smaller offsets to verify leading sensitivity where valid. Record the boundary of the denominator-positive domain. No silent clipping, logarithm of a negative component, extrapolation across $H=0$, or interpretation as an almost-EGS perturbation. See Sec. 4.6 of the supplement.

## Future situation

Stage D: specify the physical dust frame, exact transverse state, constraints and conditional almost-EGS margins, distinguishing geometric controls from propagated bounds. Stage E: separate scale flow and covariant coarse-graining from exact classical UV to a candidate FLRW IR limit. Both remain future scientific work.

## Decision required

The maintainer accepted v0.4.0 and authorised the signed near-flatness experiment. The latter remains a separately reviewable candidate. The stable tag, release, licence and public distribution require separate approval. The APS preprint remains an earlier P1 working template; local REVTeX compilation remains unavailable. This is the sole live handoff.
