# Continue on main

## Current situation

**v1.1.0-dev.8 · D16 under review.** The last accepted development checkpoint is [D15 at be6fec625d25ceefef487317913ef2d98f890fa6](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/be6fec625d25ceefef487317913ef2d98f890fa6). The last verified release is [v1.0.0](https://github.com/timgebbie/almost-FLRW-dynamical-system/releases/tag/v1.0.0) at [da8a99ed4494786e18e060fbec30714d86005ddd](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/da8a99ed4494786e18e060fbec30714d86005ddd). The tag is fixed. Read the [latest audit](AUDIT.md#d16-review), [D16 calculation](supplementary-materials/STAGE-D16-LOG-RANKS.md), [Fig. 18](figures/Log-ranks-panel.png), [checks](diagnostics/D16-checks.txt) and [version policy](VERSION_POLICY.md#13-current-and-future-situation). Expect 111 outputs on main and 65 at the tag. Keep the private research archive separate.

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

Review D16. The cubic family admits uniform bounds for ranks 2 and 4 together and for ranks 2, 4 and 6. Keep the normalised brightness moments of Paper 5 primary.

D17 should take a general pure fourth harmonic of the centred logarithm at one event. Test whether ranks 2 and 6 together give a uniform shear estimate independent of the shape and amplitude. Check the degree-six harmonic of the product of the shear pattern and the fourth harmonic. Rotation preserves angular degree, but its rank-four contribution need no longer be orthogonal to the shear. Retain the full kinetic equation, fixed angular RMS norm, rotated controls and the isotropic limit. Identify which horizontal derivatives are needed. Keep regional almost-EGS hypotheses and constraint propagation separate.

Prepend new reviews and update the index in [AUDIT](AUDIT.md). Keep earlier evidence, failures and qualifications. Track local and live rendering separately. Use main, preserve frozen sources and reserve tags for explicit approval. This is the sole live handoff.
