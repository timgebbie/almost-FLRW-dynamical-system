# NEXT — Almost-FLRW dynamical systems

**Current checkpoint:** v0.6.0 · 17 December 2026 · Stage D1 exact transverse contract.  
**Accepted baseline:** [v0.5.1 on private main](https://github.com/timgebbie/almostFLRW-dynamical-system/commit/ea0ef2d5752d23b9b964134c9d721835219b9024). No tag or release.

## Cold start

1. Read [README](README.md), [plan](PROJECT-PLAN.md), [supplement](supplementary-materials/README.md), [D1 contract](supplementary-materials/STAGE-D-CONTRACT.md) and [audit](AUDIT.md).
2. Inspect F1–F3 in the README, [D1 checks](diagnostics/D1-checks.txt), [angular](diagnostics/D1-angular.csv) and [initial-state](diagnostics/D1-initial-states.csv) tables. Execute [BUILD.md](BUILD.md); D1 settings are in config/d1.json and diagnostics in functions/transverse.py.
3. The private source PDFs are fingerprinted and preserved separately. Paper 5 conventions and MGE signed Weyl/divergence and shear coefficients are recorded in the D1 contract.

## Current situation

The accepted FL exact and signed numerical benchmarks are unchanged. The D1 contract identifies the exact physical dust state, evolution and constraints with full photon brightness, regional almost-EGS hypotheses and separate near-flatness. An exact irrotational sourced scalar curvature law extends $\Omega_k'=2q\Omega_k$. Twelve positive angular jets, 21 rational zonal shear coefficient checks, symbolic curvature and restricted Hamiltonian/Weyl propagation identities, and fifteen homogeneous constraint-compatible initial data pass. The Bianchi I initial tests are not evolved solutions; there is no general constraint propagation or almost-EGS stability result.

## Next task — D2 homogeneous transverse trajectories

1. Implement the exact axisymmetric Bianchi I kinetic closure of D1 Sec. 5 using conserved spatial momenta and the $W^{-4}$ bolometric brightness relation. Compute physical $\mu$ and $\pi$ by quadrature from initial brightness, without finite multipole truncation.
2. Derive and test independent characteristic-moment and radiation energy evolution; compare the direct curvature/Einstein constraint and electric-Weyl residual without projection. Use the constrained positive expanding branch only, declared finite intervals and report failed gates.
3. Recover the accepted stamped flat FL model at zero initial shear and quadrupole. Vary signed shear and quadrupole independently with fixed physical reference densities/Lambda, solving for actual initial H. Check quadrature and solver convergence, preserve positivity and inspect $q,\sigma/H,E/H^2,P,U,d/H$ and inverse margins. Design an F4 panel only from validated trajectories.
4. Explicitly delimit D2 from D3: homogeneous data test expansion and angular couplings, not general inhomogeneous derivative or absorption controls. D3 requires a separate mathematical propagation analysis.

## Future situation

Stage E resolved classical UV / intermediate covariant coarse-graining / FLRW IR remains a distinct scale-flow problem. Stage F investigates late-time acceleration in the preferred trace-free-gravity formulation, with conserved GR/TFG as null, independently motivated integrable exchange or stress and identifiable source split. Do not prescribe varying Lambda or infer new gravity from the null curvature controls.

## Decision required

v0.6.0 D1 accepted for main integration; open D2 next. Stable tag, release, licence and public distribution require separate approval. The APS preprint remains the earlier P1 working template; local REVTeX unavailable. This is the sole live handoff.
