# Continue on main

## Current situation

**v1.7.0 · E3 under review.** The last accepted scientific checkpoint is [E2 at 7c7461919277fb1b671d5f05a70e0cff8f4754f8](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/7c7461919277fb1b671d5f05a70e0cff8f4754f8).

The last verified release is [v1.0.0](https://github.com/timgebbie/almost-FLRW-dynamical-system/releases/tag/v1.0.0) at [da8a99ed4494786e18e060fbec30714d86005ddd](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/da8a99ed4494786e18e060fbec30714d86005ddd). The tag is fixed. Read the [triage](AUDIT.md#project-plan-triage), [scientific deliverables](PROJECT-PLAN.md#scientific-deliverables), [version roadmap](PROJECT-PLAN.md#version-roadmap) and [policy](VERSION_POLICY.md#13-current-and-future-situation). Expect 142 outputs on main and 65 at the tag. Keep the private research archive separate.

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

**Review** E3 under review. E1 and E2 are accepted. The stress response limits prediction of the dipole.

**Current task — [scientific review of E3](PROJECT-PLAN.md#next-gate).** Read the [acceptance record](AUDIT.md#e1-and-e2-acceptance), [derivation](supplementary-materials/STAGE-E3-WIDTH-EVOLUTION.md) and [audit](AUDIT.md#e3-review).

1. Check the window identity and the factor of two in the initial flux acceleration on both widths. Reproduce [Fig. 22](README.md#f22--the-pressure-gradient-hidden-by-a-window).
2. Inspect the [balance](diagnostics/E3-balance.csv), [scores](diagnostics/E3-scores.csv) and [refinements](diagnostics/E3-refinement.csv). Separate the initial reconstruction from the two instantaneous E2 benchmarks.
3. Check the signed second derivative against the [regional requirements](PROJECT-PLAN.md#radiation-smallness-at-each-length). Retain the nine sampled E2 entries. No new regional bound follows.

**Proposed v1.8.0 after review.** Derive the stress response balance. Test whether the supplied initial information determines its rate or provides a controlled error estimate. Stop at the first independent source.

Keep the [effective phase space](PROJECT-PLAN.md#effective-phase-space-and-reconstruction) open. D17 tests one instantaneous projection. Record which observables a candidate state predicts and what correlations or memory are missing. Delay reconstruction under uncertainty and possible KAM barriers are conditional research questions. Neither is a conclusion of D17.

New derivative surveys and angular extensions remain deferred. Keep the rotating question visible. Preserve the two [reference windows](config/e1.json) and the signed stress. Keep angular rank, null-cone observations, proper resolution and grid refinement distinct.

Use `vX.Y.Z` for ordinary checkpoints. Keep status separate. Reserve `-rc.N` for the [final pre-release review](VERSION_POLICY.md#24-release-candidates). Record any change of scope or convention separately with the maintainer decision. No release is scheduled.

Prepend new reviews and update the index in [AUDIT](AUDIT.md). Keep earlier evidence, failures and qualifications. Track local and live rendering separately. Use main, preserve frozen sources and reserve tags for explicit approval. This is the sole live handoff.
