# Continue on main

## Current situation

**v1.2.0 · D17 under review.** The last accepted scientific checkpoint is [D16 at 016c49d1995c288882a7529c5c2e6e48d594b067](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/016c49d1995c288882a7529c5c2e6e48d594b067).

The last verified release is [v1.0.0](https://github.com/timgebbie/almost-FLRW-dynamical-system/releases/tag/v1.0.0) at [da8a99ed4494786e18e060fbec30714d86005ddd](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/da8a99ed4494786e18e060fbec30714d86005ddd). The tag is fixed. Read the [triage](AUDIT.md#project-plan-triage), [scientific deliverables](PROJECT-PLAN.md#scientific-deliverables), [version roadmap](PROJECT-PLAN.md#version-roadmap) and [policy](VERSION_POLICY.md#13-current-and-future-situation). Expect 115 outputs on main and 65 at the tag. Keep the private research archive separate.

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

**Review** D17 under review. The comparison retains spatial data for later coarse-graining.

**Review [D17](AUDIT.md#d17-review) against the [aligned plan at a9d7f0cf0602aab01af41709fe652d1f02b23b08](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/a9d7f0cf0602aab01af41709fe652d1f02b23b08).** Read the [matched cases](supplementary-materials/STAGE-D17-STATE-COMPARISON.md), [site table](outputs/D17-sites.csv) and [checks](diagnostics/D17-checks.txt). The same local sky and geometry can have different dipole velocities. Recover the signed stress gradient and the full D4 spatial fields from the [replay](functions/state_comparison.py). Treat D3 as a separate exact FL geometry control.

After acceptance, use the [proposed v1.3.0 stability test](PROJECT-PLAN.md#next-gate) to ask what bounds the divergence of photon stress and its geometric response. Stop at the first missing estimate. Defer physical smoothing to the proposed v1.5.0 study.

Keep the [effective phase space](PROJECT-PLAN.md#effective-phase-space-and-reconstruction) open. D17 tests one instantaneous projection. Record which observables a candidate state predicts and what correlations or memory are missing. Delay reconstruction under uncertainty and possible KAM barriers are conditional research questions. Neither is a conclusion of D17.

No new derivative survey, angular extension or display design is an active task. For each proposed addition identify which question in the [roadmap](PROJECT-PLAN.md#version-roadmap) it answers and what observation would change the stability conclusion. Keep the rotating problem visible. Record what the [scale comparison](PROJECT-PLAN.md#connection-to-the-covariant-rg-project) would need from each trajectory. No smoothing prescription has been selected.

Workshop the [single phase-space representation](PROJECT-PLAN.md#next-release-milestone) with the maintainer at the agreed milestone. Bring a propagation result or a precise obstruction and the reproducible comparisons.

Use `vX.Y.Z` for ordinary checkpoints. Keep status separate. Reserve `-rc.N` for the [final pre-release review](VERSION_POLICY.md#24-release-candidates). Record any change of scope or convention separately with the maintainer decision. No release is scheduled.

Prepend new reviews and update the index in [AUDIT](AUDIT.md). Keep earlier evidence, failures and qualifications. Track local and live rendering separately. Use main, preserve frozen sources and reserve tags for explicit approval. This is the sole live handoff.
