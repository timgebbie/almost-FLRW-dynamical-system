# Continue on main

## Current situation

**v1.3.0 · D18 accepted.** The last accepted scientific checkpoint is [D18 at 28a17704aaf25e50fd02e3d542e813c627a626b4](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/28a17704aaf25e50fd02e3d542e813c627a626b4).

The last verified release is [v1.0.0](https://github.com/timgebbie/almost-FLRW-dynamical-system/releases/tag/v1.0.0) at [da8a99ed4494786e18e060fbec30714d86005ddd](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/da8a99ed4494786e18e060fbec30714d86005ddd). The tag is fixed. Read the [triage](AUDIT.md#project-plan-triage), [scientific deliverables](PROJECT-PLAN.md#scientific-deliverables), [version roadmap](PROJECT-PLAN.md#version-roadmap) and [policy](VERSION_POLICY.md#13-current-and-future-situation). Expect 118 outputs on main and 65 at the tag. Keep the private research archive separate.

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

**Review** D18 accepted. The finite-time estimate assumes smooth plane solutions and small initial departures in the full brightness.

**Current task — [linked views](PROJECT-PLAN.md#next-gate).** The maintainer accepted the three-panel design. Reproduce it from the [D17 histories](outputs/D17-comparison.csv) and the D4 plane evolution. Label the crest and trough by the sign of the initial quadrupole. Verify the shear rates, radiation fraction offsets and the [node comparison](outputs/D17-sites.csv). Preserve the camera and colour conventions. Keep the initial amplitude and regional smallness parameter distinct.

Keep the sufficient bounds and the geometric response distinct. D18 gives no numerical threshold for the individual runs. Distinguish the 62 diagnostics from the unknown dimension of a predictive state. The [README diagram](README.md#conceptual-framework) describes the proposed scale comparison for v1.5.0. The two surfaces use fixed physical resolution. D4 excludes rotation by symmetry.

Keep the [effective phase space](PROJECT-PLAN.md#effective-phase-space-and-reconstruction) open. D17 tests one instantaneous projection. Record which observables a candidate state predicts and what correlations or memory are missing. Delay reconstruction under uncertainty and possible KAM barriers are conditional research questions. Neither is a conclusion of D17.

New derivative surveys and angular extensions remain deferred. For each proposed addition identify which question in the [roadmap](PROJECT-PLAN.md#version-roadmap) it answers and what observation would change the stability conclusion. Keep the rotating problem visible. Record what the [scale comparison](PROJECT-PLAN.md#connection-to-the-covariant-rg-project) would need from each trajectory. No smoothing prescription has been selected.

Use `vX.Y.Z` for ordinary checkpoints. Keep status separate. Reserve `-rc.N` for the [final pre-release review](VERSION_POLICY.md#24-release-candidates). Record any change of scope or convention separately with the maintainer decision. No release is scheduled.

Prepend new reviews and update the index in [AUDIT](AUDIT.md). Keep earlier evidence, failures and qualifications. Track local and live rendering separately. Use main, preserve frozen sources and reserve tags for explicit approval. This is the sole live handoff.
