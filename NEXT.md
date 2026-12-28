# Continue on main

## Current situation

**D8 · v0.13.0 · development.** [D7 accepted](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/6d8fac2a5d33b4af0444b15059ecee688d72fb1e). No release or tag. Start with the [latest review](AUDIT.md#d8-review), [claim status](AUDIT.md#claim-status), [D1 conventions](supplementary-materials/STAGE-D-CONTRACT.md) and [D8 analysis](supplementary-materials/STAGE-D8-ABSORPTION.md). Inspect F10.

### Resume from a fresh checkout

```sh
git clone --branch main https://github.com/timgebbie/almost-FLRW-dynamical-system.git
cd almost-FLRW-dynamical-system
git rev-parse HEAD
sha256sum -c FILE-MANIFEST-SHA256.txt
python -m pip install -r requirements.txt
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python scripts/reproduce.py
sha256sum -c FILE-MANIFEST-SHA256.txt
```

For an archive start at the checksum command. See [BUILD](BUILD.md) for the reference environment. Record any differences before changing the reference files.

## Standing scientific requirements

Start with the exact 1+3 covariant equations, specified congruence, projection, commutators and constraints. Do not start from a metric solution or gauge-invariant perturbation scheme. Do not assume global equal-time surfaces. A local frame does not remove the need for compatible spatial data. Use Paper 5 regional almost-EGS hypotheses for smallness. Preserve nonlinear terms in the governing equations. Identify restricted response calculations separately.

## Future situation

Review the [proposed v1.0.0 boundary](RELEASE-READINESS.md) before deciding on a release candidate. No tag or public distribution without separate authorisation. For the next scientific extension, start with the rank-three radiation equation and identify what controls three ordered derivatives through the next-rank streaming term. Test a sufficient transport hypothesis against D3 and retain all angular and connection terms. Determine what further estimates are needed for the Ricci and Bianchi residuals. Do not infer regional regularity from the absorption test.

Prepend new reviews and update the index in [AUDIT](AUDIT.md). Keep earlier evidence, failures and qualifications. Track local and live rendering separately. Use main, preserve frozen sources and reserve tags for explicit approval. This is the sole live handoff.
