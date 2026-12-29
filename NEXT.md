# Continue on main

## Current situation

**v1.1.7 · D16 under review.** The last accepted development checkpoint is [D15 at be6fec625d25ceefef487317913ef2d98f890fa6](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/be6fec625d25ceefef487317913ef2d98f890fa6). The last verified release is [v1.0.0](https://github.com/timgebbie/almost-FLRW-dynamical-system/releases/tag/v1.0.0) at [da8a99ed4494786e18e060fbec30714d86005ddd](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/da8a99ed4494786e18e060fbec30714d86005ddd). The tag is fixed. Read the [recovery audit](AUDIT.md#configuration-and-scope-review), [D16 review](AUDIT.md#d16-review), [D16 calculation](supplementary-materials/STAGE-D16-LOG-RANKS.md), [Fig. 18](figures/Log-ranks-panel.png), [checks](diagnostics/D16-checks.txt) and [version policy](VERSION_POLICY.md#13-current-and-future-situation). Expect 111 outputs on main and 65 at the tag. Keep the private research archive separate.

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

**Review** D16 under review. The general fourth-harmonic extension is deferred.

First review D16 as a local recovery calculation. No new scientific work or candidate is implied by the version correction. The earlier proposal to generalise the log sky is on hold. Use [the project plan](PROJECT-PLAN.md#next-gate) for the next proposed study. Start with the D1 equations and D4/D5 stress feedback. List which Paper 5 derivative bounds can be evaluated independently on a common interval. Use exact FL and D3/D9 as controls. Report missing estimates before extending the model. Distinguish loss of radiation regularity from growth of geometrical departures.

Workshop the [single phase-space representation](PROJECT-PLAN.md#next-release-milestone) at the major milestone. Leave the projection and design open until then.

Use `vX.Y.Z` for ordinary checkpoints. Keep status separate. Reserve `-rc.N` for the [final pre-release review](VERSION_POLICY.md#24-release-candidates). Record any change of scope or convention separately with the maintainer decision. No release is scheduled.

Prepend new reviews and update the index in [AUDIT](AUDIT.md). Keep earlier evidence, failures and qualifications. Track local and live rendering separately. Use main, preserve frozen sources and reserve tags for explicit approval. This is the sole live handoff.
