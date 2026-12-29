# Continue on main

## Current situation

**v1.4.0 · D19 under review.** The last accepted scientific checkpoint is [D18 at 28a17704aaf25e50fd02e3d542e813c627a626b4](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/28a17704aaf25e50fd02e3d542e813c627a626b4).

The last verified release is [v1.0.0](https://github.com/timgebbie/almost-FLRW-dynamical-system/releases/tag/v1.0.0) at [da8a99ed4494786e18e060fbec30714d86005ddd](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/da8a99ed4494786e18e060fbec30714d86005ddd). The tag is fixed. Read the [triage](AUDIT.md#project-plan-triage), [scientific deliverables](PROJECT-PLAN.md#scientific-deliverables), [version roadmap](PROJECT-PLAN.md#version-roadmap) and [policy](VERSION_POLICY.md#13-current-and-future-situation). Expect 122 outputs on main and 65 at the tag. Keep the private research archive separate.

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

**Review** D19 under review. The linked design is agreed. The comparison concerns a smooth irrotational plane solution at fixed resolution.

**Current task — [scientific review of D19](PROJECT-PLAN.md#next-gate).** The [workshop is closed](AUDIT.md#workshop-decision). Review [Fig. 19](README.md#f19--from-the-fl-orbit-to-local-departures) alongside its [derivation](supplementary-materials/STAGE-D19-LINKED-VIEWS.md) and [checks](diagnostics/D19-checks.txt).

1. Confirm the signed shear rates and why the radiation fraction first separates at second order in proper time. Trace the same two sites in both views.
2. Use the [second node omitted from the figure](outputs/D17-sites.csv), the homogeneous D2 matches and the [D3 control](outputs/D9-scaling.csv) to test the loss of information. The [full period](outputs/D19-views.csv) retains both nodes.
3. Check the [D18 hypotheses](supplementary-materials/STAGE-D18-BOUNDS.md). The mesh is a projection of one irrotational solution. A uniform bound or a threshold for the run cannot be read off it. The 62 diagnostics do not give the dimension of a closed theory.

**After scientific acceptance.** The proposed v1.5.0 investigation starts with the longitudinal photon momentum balance. Define the same physical stress divergence at two proper lengths, with a frame, domain, transport and volume weight. Use exact FL as the first control. Compare resolving the divergence with taking the divergence of the resolved stress. Retain any discrepancy and check the constraints. Distinguish RW symmetry from FL dynamics. No window, rotating solution or RG fixed point has been chosen.

Keep the [effective phase space](PROJECT-PLAN.md#effective-phase-space-and-reconstruction) open. D17 tests one instantaneous projection. Record which observables a candidate state predicts and what correlations or memory are missing. Delay reconstruction under uncertainty and possible KAM barriers are conditional research questions. Neither is a conclusion of D17.

New derivative surveys and angular extensions remain deferred. For each proposed addition identify which question in the [roadmap](PROJECT-PLAN.md#version-roadmap) it answers and what observation would change the stability conclusion. Keep the rotating problem visible. Record what the [scale comparison](PROJECT-PLAN.md#connection-to-the-covariant-rg-project) would need from each trajectory. No smoothing prescription has been selected.

Use `vX.Y.Z` for ordinary checkpoints. Keep status separate. Reserve `-rc.N` for the [final pre-release review](VERSION_POLICY.md#24-release-candidates). Record any change of scope or convention separately with the maintainer decision. No release is scheduled.

Prepend new reviews and update the index in [AUDIT](AUDIT.md). Keep earlier evidence, failures and qualifications. Track local and live rendering separately. Use main, preserve frozen sources and reserve tags for explicit approval. This is the sole live handoff.
