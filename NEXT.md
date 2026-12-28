# Continue on main

## Current situation

**v1.1.0-dev.1 · D9 under review.** The last verified release is [v1.0.0](https://github.com/timgebbie/almost-FLRW-dynamical-system/releases/tag/v1.0.0) at [da8a99ed4494786e18e060fbec30714d86005ddd](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/da8a99ed4494786e18e060fbec30714d86005ddd). The tag is fixed. The development tree adds the [octopole calculation](supplementary-materials/STAGE-D9-OCTOPOLE.md), [Fig. 11](figures/Octopole-panel.png) and [test record](diagnostics/D9-checks.txt). Read the [latest audit](AUDIT.md#d9-review) and [version policy](VERSION_POLICY.md#13-current-and-future-situation). Expect 70 outputs on main and 65 at the tag. Keep the private research archive separate.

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

Review D9 before extending it. Verify the coefficients, the projected commutators, the distinction between bounded and small derivatives and the role of the fixed comparison parameter. The estimate requires external regularity. Direct rotation drops out of the norm, while its derivatives remain.

D10 should derive a sufficient characteristic estimate for the full brightness with three ordered derivatives. Identify the data, angular deflection, redshift and geometry bounds separately. Recover all three D9 scalings and expose any loss of derivatives or circular assumption. Do not infer the remaining Ricci and Bianchi constraints or nonlinear almost-EGS stability from this calculation.

Prepend new reviews and update the index in [AUDIT](AUDIT.md). Keep earlier evidence, failures and qualifications. Track local and live rendering separately. Use main, preserve frozen sources and reserve tags for explicit approval. This is the sole live handoff.
