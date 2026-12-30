# Continue on main

## Current situation

**v1.9.0 · E5 under review.** Last accepted science at E4, [1864b930e15c0da47679d83c54551a9c63002a7b](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/1864b930e15c0da47679d83c54551a9c63002a7b). The [figure and citation amendment](AUDIT.md#physics-and-figure-audit) is at [a24ac61c84666d1d2972284a00e922fe4360bb2f](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/a24ac61c84666d1d2972284a00e922fe4360bb2f).

The last verified release is [v1.0.0](https://github.com/timgebbie/almost-FLRW-dynamical-system/releases/tag/v1.0.0) at [da8a99ed4494786e18e060fbec30714d86005ddd](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/da8a99ed4494786e18e060fbec30714d86005ddd). The tag is fixed. Read the [triage](AUDIT.md#project-plan-triage), [scientific deliverables](PROJECT-PLAN.md#scientific-deliverables), [version roadmap](PROJECT-PLAN.md#version-roadmap) and [policy](VERSION_POLICY.md#13-current-and-future-situation). Expect 151 outputs on main and 65 at the tag. Keep the private research archive separate.

### Resume from a fresh checkout

```sh
git clone --branch main https://github.com/timgebbie/almost-FLRW-dynamical-system.git
cd almost-FLRW-dynamical-system
git rev-parse HEAD
sha256sum -c FILE-MANIFEST-SHA256.txt
python3.12 scripts/check_control.py
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-lock.txt
python -m pip check
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python scripts/reproduce.py
sha256sum -c FILE-MANIFEST-SHA256.txt
```

For an archive start at the checksum command. See [BUILD](BUILD.md) for the reference environment. Record any differences before changing the reference files.

## Standing scientific requirements

Start with the exact 1+3 covariant equations, specified congruence, projection, commutators and constraints. Do not start from a metric solution or gauge-invariant perturbation scheme. Do not assume global equal-time surfaces. A local frame does not remove the need for compatible spatial data. Use the regional almost-EGS hypotheses of [Gebbie (2026a)](https://doi.org/10.5281/zenodo.24919391) for smallness. Preserve nonlinear terms in the governing equations. Identify restricted response calculations separately.

## Future situation

**Priority** Regional propagation of the almost-EGS bounds in the exact 1+3 system.

**Milestone** A single phase-space representation of the stability argument.

**Review** E5 under review. E4 is accepted. The third time derivative of the resolved longitudinal dipole is conditionally bounded at both lengths.

**Current task — [scientific review of E5](PROJECT-PLAN.md#next-gate).** Start with [Fig. 23 and the signed comparison](README.md#f23--how-a-hidden-octopole-reaches-the-dipole). Read [E4 acceptance](AUDIT.md#e4-acceptance) and [E5 evidence](AUDIT.md#e5-review).

1. Check the [estimate](supplementary-materials/STAGE-E5-RESOLVED-DIPOLE.md) against D18. Identify the stronger initial norm and the common interval.
2. Reproduce the [two integration methods](diagnostics/E5-bounds.csv) at both lengths. Check endpoint motion, constraint identities, positive energy and the FL zero.
3. Distinguish the signed [histories](outputs/E5-histories.csv) from the conditional bound. The remaining ordered norms require separate arguments.

**Proposed v1.10.0 after review.** Derive the two mixed first space and time derivatives of the resolved dipole in the central frame. Recover the commutator and the FL limit. Record any missing connection data before extending the claim.

Keep the [effective phase space](PROJECT-PLAN.md#effective-phase-space-and-reconstruction) open. D17 tests one instantaneous projection. Record which observables a candidate state predicts and what correlations or memory are missing. Delay reconstruction under uncertainty and possible KAM barriers are conditional research questions. Neither is a conclusion of D17.

New derivative surveys and angular extensions remain deferred. Keep the rotating question visible. Preserve the two [reference windows](config/e1.json) and the signed stress. Keep angular rank, null-cone observations, proper resolution and grid refinement distinct.

Use `vX.Y.Z` for ordinary checkpoints. Keep status separate. Reserve `-rc.N` for the [final pre-release review](VERSION_POLICY.md#24-release-candidates). Record any change of scope or convention separately with the maintainer decision. No release is scheduled.

Prepend new reviews and update the index in [AUDIT](AUDIT.md). Keep earlier evidence, failures and qualifications. Track local and live rendering separately. Use main, preserve frozen sources and reserve tags for explicit approval. This is the sole live handoff.
