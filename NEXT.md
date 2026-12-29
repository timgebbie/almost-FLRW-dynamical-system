# Continue on main

## Current situation

**v1.1.0-dev.7 · D15 under review.** The last accepted development checkpoint is [D14 at 6b6fc1175938bb92e2695572229ab39f3189ec4e](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/6b6fc1175938bb92e2695572229ab39f3189ec4e). The last verified release is [v1.0.0](https://github.com/timgebbie/almost-FLRW-dynamical-system/releases/tag/v1.0.0) at [da8a99ed4494786e18e060fbec30714d86005ddd](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/da8a99ed4494786e18e060fbec30714d86005ddd). The tag is fixed. Read the [latest audit](AUDIT.md#d15-review), [D15 calculation](supplementary-materials/STAGE-D15-LOG-BRIGHTNESS.md), [Fig. 17](figures/Log-brightness-panel.png), [checks](diagnostics/D15-checks.txt) and [version policy](VERSION_POLICY.md#13-current-and-future-situation). Expect 106 outputs on main and 65 at the tag. Keep the private research archive separate.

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

Review D15. Keep the normalised brightness moments of Paper 5 primary. The centred logarithm removes the incoming section but loses two shear modes at cubic amplitude seven. The exact FL sky has zero shear. The unit shear inputs probe the local kinetic response separately.

D16 should project the full log shear response onto ranks two, four and six for the D15 cubic sky. Track the missing diagonal components and test whether a joint map has a uniform smallest singular value on the stated family. Use consistent angular norms, retain rotation and separate local identifiability from regional derivative estimates. No hierarchy truncation. The coupled constraints and general stability problem remain open.

Prepend new reviews and update the index in [AUDIT](AUDIT.md). Keep earlier evidence, failures and qualifications. Track local and live rendering separately. Use main, preserve frozen sources and reserve tags for explicit approval. This is the sole live handoff.
