# Continue on main

## Current situation

**v1.8.0 · E4 under review.** The last accepted scientific checkpoint is [E3 at 2208339875b55e4f6d0b5e8a94f98b5c359e58f1](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/2208339875b55e4f6d0b5e8a94f98b5c359e58f1).

The last verified release is [v1.0.0](https://github.com/timgebbie/almost-FLRW-dynamical-system/releases/tag/v1.0.0) at [da8a99ed4494786e18e060fbec30714d86005ddd](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/da8a99ed4494786e18e060fbec30714d86005ddd). The tag is fixed. Read the [triage](AUDIT.md#project-plan-triage), [scientific deliverables](PROJECT-PLAN.md#scientific-deliverables), [version roadmap](PROJECT-PLAN.md#version-roadmap) and [policy](VERSION_POLICY.md#13-current-and-future-situation). Expect 148 outputs on main and 65 at the tag. Keep the private research archive separate.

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

**Review** E4 under review. E3 is accepted. The octopole gradient determines the initial rate of the stress response in the paired test.

**Current task — [scientific review of E4](PROJECT-PLAN.md#next-gate).** Read the [acceptance](AUDIT.md#e3-acceptance), [stress balance](supplementary-materials/STAGE-E4-STRESS-RESPONSE.md) and [review](AUDIT.md#e4-review).

1. Reproduce [Fig. 23](README.md#f23--how-a-hidden-octopole-reaches-the-dipole). Keep the node and the crest distinct. Check both widths and the sign of the octopole divergence.
2. Compare the [onset estimates](diagnostics/E4-onset.csv), including half amplitude. Inspect the [mixed control](diagnostics/E4-balance.csv) for volume transport, covariance and constraint errors.
3. Check the factor of three from the moving ends. The estimate links two components at the initial event. The [regional requirements](PROJECT-PLAN.md#radiation-smallness-at-each-length) remain unchanged.

**Proposed v1.9.0 after review.** Test whether the D18 hypotheses control the resolved third dipole derivative throughout a common interval at both lengths. Include motion of the ends and division by photon energy. Identify any missing estimate before adding variables.

Keep the [effective phase space](PROJECT-PLAN.md#effective-phase-space-and-reconstruction) open. D17 tests one instantaneous projection. Record which observables a candidate state predicts and what correlations or memory are missing. Delay reconstruction under uncertainty and possible KAM barriers are conditional research questions. Neither is a conclusion of D17.

New derivative surveys and angular extensions remain deferred. Keep the rotating question visible. Preserve the two [reference windows](config/e1.json) and the signed stress. Keep angular rank, null-cone observations, proper resolution and grid refinement distinct.

Use `vX.Y.Z` for ordinary checkpoints. Keep status separate. Reserve `-rc.N` for the [final pre-release review](VERSION_POLICY.md#24-release-candidates). Record any change of scope or convention separately with the maintainer decision. No release is scheduled.

Prepend new reviews and update the index in [AUDIT](AUDIT.md). Keep earlier evidence, failures and qualifications. Track local and live rendering separately. Use main, preserve frozen sources and reserve tags for explicit approval. This is the sole live handoff.
