# Continue on main

## Current situation

**v1.1.0-dev.4 · D12 under review.** The last accepted development checkpoint is [D11 at 9c45dcaa0215a5123ac486454e618bad7bb13465](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/9c45dcaa0215a5123ac486454e618bad7bb13465). The last verified release is [v1.0.0](https://github.com/timgebbie/almost-FLRW-dynamical-system/releases/tag/v1.0.0) at [da8a99ed4494786e18e060fbec30714d86005ddd](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/da8a99ed4494786e18e060fbec30714d86005ddd). The tag is fixed. Read the [latest audit](AUDIT.md#d12-review), [D12 calculation](supplementary-materials/STAGE-D12-SECOND.md), [Fig. 14](figures/Second-panel.png), [checks](diagnostics/D12-checks.txt) and [version policy](VERSION_POLICY.md#13-current-and-future-situation). Expect 87 outputs on main and 65 at the tag. Keep the private research archive separate.

### Resume from a fresh checkout

```sh
git clone --branch main https://github.com/timgebbie/almost-FLRW-dynamical-system.git
cd almost-FLRW-dynamical-system
git rev-parse HEAD
sha256sum -c FILE-MANIFEST-SHA256.txt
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

Review D12. Check the order of projected derivatives at entry, the normal component of the second direction variation and all four lower-limit corrections to redshift. The general transport test uses a plane section in flat spacetime. The separate curved section test uses reduced FL equations.

D13 should derive the ordered third variations, retaining all permutations, gradients of curvature and the moving entry terms. Test the result against independent intersections at several step sizes. Audit which bounds D10 needs on the geometry, incoming sky and brightness residual without assuming the almost-EGS conclusion. The remaining Ricci and Bianchi constraints and nonlinear stability are open.

Prepend new reviews and update the index in [AUDIT](AUDIT.md). Keep earlier evidence, failures and qualifications. Track local and live rendering separately. Use main, preserve frozen sources and reserve tags for explicit approval. This is the sole live handoff.
