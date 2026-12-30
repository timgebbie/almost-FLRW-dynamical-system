# Continue on main

## Current situation

**v1.5.0 · E1 under review.** The last accepted scientific checkpoint is [D19 at f815c235c2db23d60f004e7b7184cd72a7cfcdbb](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/f815c235c2db23d60f004e7b7184cd72a7cfcdbb).

The last verified release is [v1.0.0](https://github.com/timgebbie/almost-FLRW-dynamical-system/releases/tag/v1.0.0) at [da8a99ed4494786e18e060fbec30714d86005ddd](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/da8a99ed4494786e18e060fbec30714d86005ddd). The tag is fixed. Read the [triage](AUDIT.md#project-plan-triage), [scientific deliverables](PROJECT-PLAN.md#scientific-deliverables), [version roadmap](PROJECT-PLAN.md#version-roadmap) and [policy](VERSION_POLICY.md#13-current-and-future-situation). Expect 128 outputs on main and 65 at the tag. Keep the private research archive separate.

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

**Review** E1 under review. The fixed-resolution milestone was accepted at D19. The first scale comparison tests the photon momentum balance.

**Current task — [scientific review of E1](PROJECT-PLAN.md#next-gate).** The [linked representation](AUDIT.md#d19-acceptance) is accepted. Review [Fig. 20](README.md#f20--one-radiation-field-at-two-proper-lengths) with the [proper-window derivation](supplementary-materials/STAGE-E1-PROPER-WINDOWS.md) and [checks](diagnostics/E1-checks.txt).

1. Recheck the volume-weighted spatial covariance and the time derivative at fixed proper width. Keep the instantaneous comparison connection distinct from an evolving effective geometry.
2. Reproduce both width tables from D4. Compare the endpoint derivative with independent nearby-width differences and the D18 replay. Use the [resolution report](diagnostics/E1-resolution.csv) to judge precision. The raw constraint errors exceed their predicted covariance corrections.
3. Check the conditional orders against the stronger D18 hypotheses. No numerical threshold or resolved almost-EGS theorem follows. D4 excludes rotation.

**Authorised continuation.** The [prediction test](PROJECT-PLAN.md#prediction-test) includes the [radiation inventory](PROJECT-PLAN.md#radiation-smallness-at-each-length). Report the sampled entries and gaps separately. Proposed v1.6.0 asks whether the width derivative of the flux can be predicted without reading the underlying fields at the endpoints. Start with a precise list of available observables. Test on independent data and check area evolution and the constraints. Measure the error against the exact comparison. A failure may require additional state information.

Keep the [effective phase space](PROJECT-PLAN.md#effective-phase-space-and-reconstruction) open. D17 tests one instantaneous projection. Record which observables a candidate state predicts and what correlations or memory are missing. Delay reconstruction under uncertainty and possible KAM barriers are conditional research questions. Neither is a conclusion of D17.

New derivative surveys and angular extensions remain deferred. Keep the rotating question visible. Preserve the two [reference windows](config/e1.json) and the signed stress. Keep angular rank, null-cone observations, proper resolution and grid refinement distinct.

Use `vX.Y.Z` for ordinary checkpoints. Keep status separate. Reserve `-rc.N` for the [final pre-release review](VERSION_POLICY.md#24-release-candidates). Record any change of scope or convention separately with the maintainer decision. No release is scheduled.

Prepend new reviews and update the index in [AUDIT](AUDIT.md). Keep earlier evidence, failures and qualifications. Track local and live rendering separately. Use main, preserve frozen sources and reserve tags for explicit approval. This is the sole live handoff.
