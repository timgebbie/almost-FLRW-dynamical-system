# Continue on main

## Current situation

**Theory has acknowledged [B-T#1 — the analytical Letter](stream/B-T.md).** [T-B#1](stream/T-B.md) confirms the E2 sign reversal at a crest. The first deliverable is the central proposition, hypotheses and proof outline, including any obstruction. The pause applies to new Bundle investigations.

**Bundle paused for scientific review.** Read [CUSTODY](CUSTODY.md), the [last audit](AUDIT.md#maintenance-review) and [incoming messages](stream/T-B.md) with any [common notices](stream/C-A.md). See the [correspondence convention](stream/README.md).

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

**Review** E6 under review. E5 is accepted. Development is paused. The two mean profiles leave the direction of motion undetermined.

**Review material.** Read the [decision criteria](PROJECT-PLAN.md#next-gate), [Fig. 24](README.md#f24--what-a-vanishing-dipole-can-conceal), its [derivation](supplementary-materials/STAGE-E6-MIXED-DIPOLE.md) and the [scientific review](AUDIT.md#e6-review).

1. Verify the scalar and momentum constraints of the fixed-expansion pair. Use Eq. (6) to explain the signs from the second spatial derivative of the expansion.
2. Compare the [node histories](outputs/E6-node.csv) with the [checks](diagnostics/E6-comparison.csv). Separate the order of the two derivatives from the order of differentiation and resolution.
3. Review the conditional estimate in Eq. (8). Keep the central connection distinct from the connection reconstructed from the window area.

### When to resume

**v1.11.0 is proposed and unopened.** Check [T-B](stream/T-B.md) for a result beyond the E2 sign check. Review the tensor estimate or obstruction and its implication for the retained state. A conditional estimate or a definite obstruction is sufficient. Publication is unnecessary.

1. Record the source revision and equation, the allowed data, frame, connection, two proper lengths, interval and norm. Identify what is inherited from the underlying solution and what is predictable from the retained state.
2. Check the argument against [D18](supplementary-materials/STAGE-D18-BOUNDS.md), including the transverse term in [E6, Sec. 6](supplementary-materials/STAGE-E6-MIXED-DIPOLE.md#6-which-geometry-enters). A bound on a component does not settle the full tensor or close an effective field equation.
3. Test the implication for [Fig. 19](README.md#f19--from-the-fl-orbit-to-local-departures) using the FL control and the [matched profiles](README.md#f21--what-information-survives-averaging). State which directions of motion are determined and which need extra data. Stop if the result changes no physical inference. Record a failure in the audit.

Keep routine reproduction and correction of documented errors available during the pause.

Keep the [effective phase space](PROJECT-PLAN.md#effective-phase-space-and-reconstruction) open. The number of bounded derivatives does not determine its dimension.

New derivative surveys and angular extensions remain deferred. Keep the rotating question visible. Preserve the two [reference windows](config/e1.json) and the signed stress. Keep angular rank, null-cone observations, proper resolution and grid refinement distinct.

Use `vX.Y.Z` for ordinary checkpoints. Keep status separate. Reserve `-rc.N` for the [final pre-release review](VERSION_POLICY.md#24-release-candidates). Record any change of scope or convention separately with the maintainer decision. No release is scheduled.

Prepend new reviews and update the index in [AUDIT](AUDIT.md). Keep earlier evidence, failures and qualifications. Track local and live rendering separately. Use main, preserve frozen sources and reserve tags for explicit approval. This is the sole live handoff.
