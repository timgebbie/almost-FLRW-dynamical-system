# Continue on main

## Current situation

**v1.1.0-dev.2 · D10 under review.** The last accepted development checkpoint is [D9 at 97e52efbe4dd2a46ac3a2931ebaded8b6c124811](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/97e52efbe4dd2a46ac3a2931ebaded8b6c124811). The last verified release is [v1.0.0](https://github.com/timgebbie/almost-FLRW-dynamical-system/releases/tag/v1.0.0) at [da8a99ed4494786e18e060fbec30714d86005ddd](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/da8a99ed4494786e18e060fbec30714d86005ddd). The tag is fixed. Read the [latest audit](AUDIT.md#d10-review), [D10 calculation](supplementary-materials/STAGE-D10-CHARACTERISTICS.md), [Fig. 12](figures/Characteristics-panel.png), [checks](diagnostics/D10-checks.txt) and [version policy](VERSION_POLICY.md#13-current-and-future-situation). Expect 76 outputs on main and 65 at the tag. Keep the private research archive separate.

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

Review D10. The entry map includes angular deflection and the change of crossing time. The estimate permits a finite fourth moment only with an appropriate transported cancellation or independent control of its contribution. Check that no geometric conclusion has been used as its own hypothesis.

D11 should derive the first projected variation of the photon path, direction and accumulated redshift. Show where the projected connection curvature, shear and vorticity enter. Recover the tilted FL intersection derivative and distinguish rigid sky rotation from angular mixing. Identify which higher derivatives still require independent estimates. The remaining Ricci and Bianchi constraints and general nonlinear almost-EGS stability are open.

Prepend new reviews and update the index in [AUDIT](AUDIT.md). Keep earlier evidence, failures and qualifications. Track local and live rendering separately. Use main, preserve frozen sources and reserve tags for explicit approval. This is the sole live handoff.
