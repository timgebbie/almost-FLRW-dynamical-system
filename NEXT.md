# Continue on main

## Current situation

**v1.1.0-dev.6 · D14 under review.** The last accepted development checkpoint is [D13 at ab9b1600407bd4b4b54f6aa51dc015701f8bf479](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/ab9b1600407bd4b4b54f6aa51dc015701f8bf479). The last verified release is [v1.0.0](https://github.com/timgebbie/almost-FLRW-dynamical-system/releases/tag/v1.0.0) at [da8a99ed4494786e18e060fbec30714d86005ddd](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/da8a99ed4494786e18e060fbec30714d86005ddd). The tag is fixed. Read the [latest audit](AUDIT.md#d14-review), [D14 calculation](supplementary-materials/STAGE-D14-RESIDUAL.md), [Fig. 16](figures/Residual-panel.png), [checks](diagnostics/D14-checks.txt) and [version policy](VERSION_POLICY.md#13-current-and-future-situation). Expect 99 outputs on main and 65 at the tag. Keep the private research archive separate.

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

Review D14. Check the fixed incoming section, both angular transport terms, the rank-four trace subtraction and the lower eigenvalue bound. The rotation example tests the quadrupole algebra only. The rotating frame is kinematic. The coupled control is homogeneous Bianchi I.

D15 should derive the corresponding identity for the centred logarithm of positive received brightness. Compare it with the D1 and Paper 5 normalised moments on the same sky. Test a finite fourth moment, the effect of a small brightness floor and the conditions under which one set of hypotheses controls the other. Keep the rotation term and distinguish regional derivative information from a single sky. Audit what is independent of the entry section. Keep general constraint propagation and dynamical stability open.

Prepend new reviews and update the index in [AUDIT](AUDIT.md). Keep earlier evidence, failures and qualifications. Track local and live rendering separately. Use main, preserve frozen sources and reserve tags for explicit approval. This is the sole live handoff.
