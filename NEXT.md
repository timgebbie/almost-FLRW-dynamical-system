# NEXT — Almost-FLRW dynamical systems

**Current checkpoint:** v0.3.3 · 17 December 2026 · initial private repository development checkpoint.  
**Repository:** https://github.com/timgebbie/almostFLRW-dynamical-system (initialised from the audited development baseline).

## Cold start

1. Read [README](README.md), [project plan](PROJECT-PLAN.md) and [supplementary materials](supplementary-materials/README.md).
2. Inspect [F1](figures/FLRW-baseline-panel.png), [configuration](config/p1.json) and [P1 checks](diagnostics/P1-checks.txt).
3. Run the commands in [BUILD.md](BUILD.md). The initial kernel lives in functions/flrw.py.

## Current situation

P1 analytic reference, invariant sets, exact reduced spectra and short numerical smoke tests pass. The largest observed raw density error is 2.184e-11, constraint drift 8.882e-16 and relative H/H0 error 1.739e-11 (over N=0 to ±3 for three initial states). The panel uses analytic trajectories, not numerical interpolation. The flat trajectory is the stamped, neutrino-free Planck 2018 comparison model from CMBR reproducibility. The first preprint is a template; no preprint submission or proof outside FLRW is claimed.

The maintainer accepted the upfront FL/RW distinction: RW is geometry, FL adds dynamics. Preserve this separation, the independent curvature budget and the UV/IR formulation in all subsequent work.

## Next task — P2

Implement long-interval numerical comparison with the exact flow, independent dimensional Friedmann reconstruction and solver/tolerance sensitivity for representative histories, including boundary cases. Report drift and any failures without projection or clipping. Add density and deceleration histories as a companion figure. Follow the explicit test design in PROJECT-PLAN.md. A subsequent near-flatness control will treat signed small curvature separately from almost-EGS geometric bounds; do not extend the current simplex silently.

## Future situation

Stage D: formulate constraint-compatible transverse evolution using the physical dust frame and Paper 5's conditional almost-EGS diagnostics. Stage E: assess separate scale flow and covariant closure, from exact classical UV to a candidate FLRW IR limit. Neither is part of the P1 or P2 deliverable.

## Decision required

The maintainer authorised population following the final audit. Complete the P2 closure and clean-checkout test before requesting any stable release approval. No release, tag, licence or public distribution is authorised. See AUDIT.md and diagnostics/P2-pilot.csv for the scale-relative H² reconstruction issue. This is the sole live handoff; move completed scientific records into the supplement and changes into CHANGELOG.md rather than accumulating new handoff files.
