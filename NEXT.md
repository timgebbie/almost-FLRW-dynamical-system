# Continue on main

## Current situation

**Start with the [joint comparison](PROJECT-PLAN.md#next-gate).** Follow the contrast at fixed incoming wavelength. Separately vary that wavelength at fixed physical resolution. Read the [planning decision](AUDIT.md#classical-curvature-and-matter-growth) and [epoch limits](PROJECT-PLAN.md#epochs-and-domain-of-validity) first. No new simulation or scientific version has been opened.

**The Bundle review of [T-B#2](stream/T-B.md) is complete.** Read [E7](supplementary-materials/STAGE-E7-PROJECTION.md) and its [audit](AUDIT.md#e7-review). All 45 plus seven ordered radiation norms inherit a finite-time bound under the strong D18 assumptions. The same two mean profiles can still have different resolved shear rates. The separate Paper and Letter belong to Theory.

Read the [decision criteria](PROJECT-PLAN.md#next-gate), [planning amendment](AUDIT.md#planning-review), [responsibilities](CUSTODY.md) and any [common notices](stream/C-A.md). Check the [incoming file](stream/T-B.md) for subsequent corrections. Follow the [correspondence convention](stream/README.md).

**When asked for a project audit**, follow [AUDIT-PLAN.md](AUDIT-PLAN.md). Check alignment first. Review the physics and mathematical narrative, the current records and the software independently. Record evidence and limits before classifying any correction. Maintenance does not reopen scientific development.

**v1.11.0 · E7 under review.** The [v1.10.1 baseline](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/1d62b9bce73c55a390a46c9c91dc8aada19ca374) contains the planning amendment and window input checks. The last accepted checkpoint is [E5, v1.9.0](AUDIT.md#e5-acceptance) at [c88f177f](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/c88f177f59e26bd4f325a7bba002d165f1655592).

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

**Review** E7 under review. E6 remains under separate review. E5 is accepted. New simulations remain paused.

**Separate E6 review.** Read the [decision criteria](supplementary-materials/PROJECT-EVIDENCE.md#e6-review-criteria), [Fig. 24](README.md#f24--what-a-vanishing-dipole-can-conceal), its [derivation](supplementary-materials/STAGE-E6-MIXED-DIPOLE.md) and the [scientific review](AUDIT.md#e6-review).

1. Verify the scalar and momentum constraints of the fixed-expansion pair. Use Eq. (6) to explain the signs from the second spatial derivative of the expansion.
2. Compare the [node histories](outputs/E6-node.csv) with the [checks](diagnostics/E6-comparison.csv). Separate the order of the two derivatives from the order of differentiation and resolution.
3. Review the conditional estimate in Eq. (8). Keep the central connection distinct from the connection reconstructed from the window area.

### When to resume

**First analytical task.** For the [proposed pair](PROJECT-PLAN.md#growing-matter-contrast) check positivity, momentum, Weyl data, conserved mass, initial contrast acceleration and the FL limit. Use the [curvature balance](PROJECT-PLAN.md#curvature-at-fixed-resolution) to distinguish curvature, its derivatives and a failure of the radiation estimate. Test which matter and momentum data can be [matched](PROJECT-PLAN.md#matching-the-resolved-matter-and-geometry). Report a common controlled interval or identify the missing step in the [history](PROJECT-PLAN.md#one-representation-of-the-history). An initial sign alone cannot establish nonlinear growth.

**E7 decision.** Review [Eqs. (5)–(9)](supplementary-materials/STAGE-E7-PROJECTION.md#2-resolution-and-the-physical-connection). The [independent check](scripts/verify_projection.py) runs with `python scripts/verify_projection.py` in the locked environment and as part of the reference build.

1. Distinguish inheritance from generation. The D18 bound assumes common smooth existence and strong initial data. The central connection is supplied by the solution.
2. Compare the different tangents in the [velocity table](README.md#which-way-does-the-state-move). E4 uses the local quadrupole axis. E6 uses ratios of transported means. Keep Fig. 19 as the original local comparison.
3. For any proposed extension, identify how it predicts the endpoint contribution to the shear rate and how the added data evolve consistently with the constraints. No further component survey, numerical experiment or version is scheduled.

Keep the [photon-only reference](PROJECT-PLAN.md#backgrounds-and-sources) fixed for this review. Treat additional species as a separate comparison. Routine reproduction and documented corrections remain available.

Keep the [effective phase space](PROJECT-PLAN.md#effective-phase-space-and-reconstruction) open. The number of bounded derivatives does not determine its dimension.

New derivative surveys and angular extensions remain deferred. Keep the rotating question visible. Preserve the two [reference windows](config/e1.json) and the signed stress. Keep angular rank, null-cone observations, proper resolution and grid refinement distinct.

Use `vX.Y.Z` for ordinary checkpoints. Keep status separate. Reserve `-rc.N` for the [final pre-release review](VERSION_POLICY.md#24-release-candidates). Record any change of scope or convention separately with the maintainer decision. No release is scheduled.

Prepend new reviews and update the index in [AUDIT](AUDIT.md). Keep earlier evidence, failures and qualifications. Track local and live rendering separately. Use main, preserve frozen sources and reserve tags for explicit approval. This is the sole live handoff.
