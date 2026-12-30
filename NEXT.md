# Continue on main

## Current situation

**v1.6.0 · E2 under review.** The last accepted scientific checkpoint is [D19 at f815c235c2db23d60f004e7b7184cd72a7cfcdbb](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/f815c235c2db23d60f004e7b7184cd72a7cfcdbb).

The last verified release is [v1.0.0](https://github.com/timgebbie/almost-FLRW-dynamical-system/releases/tag/v1.0.0) at [da8a99ed4494786e18e060fbec30714d86005ddd](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/da8a99ed4494786e18e060fbec30714d86005ddd). The tag is fixed. Read the [triage](AUDIT.md#project-plan-triage), [scientific deliverables](PROJECT-PLAN.md#scientific-deliverables), [version roadmap](PROJECT-PLAN.md#version-roadmap) and [policy](VERSION_POLICY.md#13-current-and-future-situation). Expect 135 outputs on main and 65 at the tag. Keep the private research archive separate.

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

Start with the exact 1+3 covariant equations, specified congruence, projection, commutators and constraints. Do not start from a metric solution or gauge-invariant perturbation scheme. Do not assume global equal-time surfaces. A local frame does not remove the need for compatible spatial data. Use Paper 5 regional almost-EGS hypotheses for smallness. Preserve nonlinear terms in the governing equations. Identify restricted response calculations separately.

## Future situation

**Priority** Regional propagation of the almost-EGS bounds in the exact 1+3 system.

**Milestone** A single phase-space representation of the stability argument.

**Review** E2 under review. E1 and E2 await scientific acceptance. D19 remains the last accepted checkpoint.

**Current task — [scientific review of E2 and E1](PROJECT-PLAN.md#next-gate).** Read the [planning audit](AUDIT.md#radiation-diagnostic-and-plan-audit), [E2 derivation](supplementary-materials/STAGE-E2-WINDOW-PREDICTION.md) and [E1 balance](supplementary-materials/STAGE-E1-PROPER-WINDOWS.md). The unmodified E1 study is at [a094e13](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/a094e1314a6e29de41e42244ff189686527fcf4d).

1. Reproduce [Fig. 21](README.md#f21--what-information-survives-averaging) and the two signs on the paired data. Verify that the predictors have no access to endpoints or later observations. The joined profile is a spatial reconstruction.
2. Recheck the [precision report](diagnostics/E2-resolution.csv), especially the separate area and constraint errors. Keep the D4 and E1 controls.
3. Compare [the inventory](diagnostics/E2-inventory.csv) with the [definition](PROJECT-PLAN.md#radiation-smallness-at-each-length). Nine of the 45 smallness entries were sampled. No uniform bound, numerical threshold or rotating result follows.

**Proposed v1.7.0 after review.** Derive the evolution of the signed flux response to width. Withhold later neighbouring profiles. Test the dipole time derivative, area and constraints. Record the first missing correlation or higher derivative before extending the state.

Keep the [effective phase space](PROJECT-PLAN.md#effective-phase-space-and-reconstruction) open. D17 tests one instantaneous projection. Record which observables a candidate state predicts and what correlations or memory are missing. Delay reconstruction under uncertainty and possible KAM barriers are conditional research questions. Neither is a conclusion of D17.

New derivative surveys and angular extensions remain deferred. Keep the rotating question visible. Preserve the two [reference windows](config/e1.json) and the signed stress. Keep angular rank, null-cone observations, proper resolution and grid refinement distinct.

Use `vX.Y.Z` for ordinary checkpoints. Keep status separate. Reserve `-rc.N` for the [final pre-release review](VERSION_POLICY.md#24-release-candidates). Record any change of scope or convention separately with the maintainer decision. No release is scheduled.

Prepend new reviews and update the index in [AUDIT](AUDIT.md). Keep earlier evidence, failures and qualifications. Track local and live rendering separately. Use main, preserve frozen sources and reserve tags for explicit approval. This is the sole live handoff.
