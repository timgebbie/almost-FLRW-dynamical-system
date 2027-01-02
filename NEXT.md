# Continue on main

## Current situation

**Review the conditional plane estimate in [T-B#2](stream/T-B.md).** Theory has supplied a statement and argument. Bundle must check the assumptions, the ordered tensor derivatives and the projected velocities. The full coupled problem remains open. The separate Letter belongs to Theory.

Read the [decision criteria](PROJECT-PLAN.md#next-gate), [planning amendment](AUDIT.md#planning-review), [responsibilities](CUSTODY.md) and any [common notices](stream/C-A.md). Check the [incoming file](stream/T-B.md) for subsequent corrections. Follow the [correspondence convention](stream/README.md).

**When asked for a project audit**, follow [AUDIT-PLAN.md](AUDIT-PLAN.md). Check alignment first. Review the physics and mathematical narrative, the current records and the software independently. Record evidence and limits before classifying any correction. Maintenance does not reopen scientific development.

**v1.10.1 · E6 under review.** The patch guards against invalid window inputs and checks the current audit entry independently of earlier reviews. The science remains at [v1.10.0](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/069eb5e07619370ffd05eeafabac00c5d131ba84). The last accepted checkpoint is v1.9.0 at [c88f177f59e26bd4f325a7bba002d165f1655592](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/c88f177f59e26bd4f325a7bba002d165f1655592). See [E5 acceptance](AUDIT.md#e5-acceptance) for the scientific result and documentation amendments.

The last verified release is [v1.0.0](https://github.com/timgebbie/almost-FLRW-dynamical-system/releases/tag/v1.0.0) at [da8a99ed4494786e18e060fbec30714d86005ddd](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/da8a99ed4494786e18e060fbec30714d86005ddd). The tag is fixed. Read the [triage](AUDIT.md#project-plan-triage), [scientific deliverables](PROJECT-PLAN.md#scientific-deliverables), [version roadmap](PROJECT-PLAN.md#version-roadmap) and [policy](VERSION_POLICY.md#13-current-and-future-situation). Expect 156 outputs on main and 65 at the tag. Keep the private research archive separate.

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

**Review** E6 under review. E5 is accepted. Theory has returned T-B#2 for independent review. New simulations remain paused.

**Review material.** Read the [decision criteria](PROJECT-PLAN.md#next-gate), [Fig. 24](README.md#f24--what-a-vanishing-dipole-can-conceal), its [derivation](supplementary-materials/STAGE-E6-MIXED-DIPOLE.md) and the [scientific review](AUDIT.md#e6-review).

1. Verify the scalar and momentum constraints of the fixed-expansion pair. Use Eq. (6) to explain the signs from the second spatial derivative of the expansion.
2. Compare the [node histories](outputs/E6-node.csv) with the [checks](diagnostics/E6-comparison.csv). Separate the order of the two derivatives from the order of differentiation and resolution.
3. Review the conditional estimate in Eq. (8). Keep the central connection distinct from the connection reconstructed from the window area.

### When to resume

**v1.11.0 is proposed and unopened.** The input required for review arrived in [T-B#2](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/911b773883f89a1ef50fba4dc7401e66430b4a7c). Record the review before extending the numerical work.

1. Reconstruct the D18 full-data estimate in the fixed plane frame. Check the E1 transport, positive denominator and derivative losses at both proper lengths. Include the [transverse connection](supplementary-materials/STAGE-E6-MIXED-DIPOLE.md#6-which-geometry-enters) on all indices.
2. Report the 45 smallness and seven fourth-moment bounds separately. Identify the first missing hypothesis if the argument fails. A result from strong initial data cannot by itself explain how general coarse-graining generates the bounds.
3. Recover the FL control, [E2 crest](outputs/E2-pair.csv) and [E6 node](outputs/E6-node.csv). State whether the ambiguity occurs in flux or in a coordinate of [Fig. 19](README.md#f19--from-the-fl-orbit-to-local-departures). Stop and record a negative result if there is no change in physical inference.

Keep the [photon-only reference](PROJECT-PLAN.md#backgrounds-and-sources) fixed for this review. Treat additional species as a separate comparison. Routine reproduction and documented corrections remain available.

Keep the [effective phase space](PROJECT-PLAN.md#effective-phase-space-and-reconstruction) open. The number of bounded derivatives does not determine its dimension.

New derivative surveys and angular extensions remain deferred. Keep the rotating question visible. Preserve the two [reference windows](config/e1.json) and the signed stress. Keep angular rank, null-cone observations, proper resolution and grid refinement distinct.

Use `vX.Y.Z` for ordinary checkpoints. Keep status separate. Reserve `-rc.N` for the [final pre-release review](VERSION_POLICY.md#24-release-candidates). Record any change of scope or convention separately with the maintainer decision. No release is scheduled.

Prepend new reviews and update the index in [AUDIT](AUDIT.md). Keep earlier evidence, failures and qualifications. Track local and live rendering separately. Use main, preserve frozen sources and reserve tags for explicit approval. This is the sole live handoff.
