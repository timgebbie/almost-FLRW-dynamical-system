# Continue on main

## Current situation

**v1.1.7 · D16 accepted.** The last accepted scientific checkpoint is [D16 at 016c49d1995c288882a7529c5c2e6e48d594b067](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/016c49d1995c288882a7529c5c2e6e48d594b067).

The last verified release is [v1.0.0](https://github.com/timgebbie/almost-FLRW-dynamical-system/releases/tag/v1.0.0) at [da8a99ed4494786e18e060fbec30714d86005ddd](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/da8a99ed4494786e18e060fbec30714d86005ddd). The tag is fixed. Read the [triage](AUDIT.md#project-plan-triage), [scientific deliverables](PROJECT-PLAN.md#scientific-deliverables), [version roadmap](PROJECT-PLAN.md#version-roadmap) and [policy](VERSION_POLICY.md#13-current-and-future-situation). Expect 111 outputs on main and 65 at the tag. Keep the private research archive separate.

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

**Review** D16 accepted. The next scientific checkpoint is proposed.

**Resume with the [state comparison](PROJECT-PLAN.md#next-gate).** The first proposed minor is v1.2.0. Start with the [D1 contract](supplementary-materials/STAGE-D-CONTRACT.md), F1–F3 and the existing D2–D5 solutions. Identify the common state, constraints, admissible comparison events, FL limit and independent controls. Distinguish geometric FL from a fully isotropic sky. Compare the transverse geometry and the conditional radiation bounds separately. Stop at the first unmatchable quantity. Do not assign uncomputed variables a zero value.

No new derivative survey, angular extension or display design is an active task. For each proposed addition identify which question in the [roadmap](PROJECT-PLAN.md#version-roadmap) it answers and what observation would change the stability conclusion. Keep the rotating problem visible. Record what the [scale comparison](PROJECT-PLAN.md#connection-to-the-covariant-rg-project) would need from each trajectory. No smoothing prescription has been selected.

Workshop the [single phase-space representation](PROJECT-PLAN.md#next-release-milestone) with the maintainer at the agreed milestone. Bring a propagation result or a precise obstruction and the reproducible comparisons.

Use `vX.Y.Z` for ordinary checkpoints. Keep status separate. Reserve `-rc.N` for the [final pre-release review](VERSION_POLICY.md#24-release-candidates). Record any change of scope or convention separately with the maintainer decision. No release is scheduled.

Prepend new reviews and update the index in [AUDIT](AUDIT.md). Keep earlier evidence, failures and qualifications. Track local and live rendering separately. Use main, preserve frozen sources and reserve tags for explicit approval. This is the sole live handoff.
