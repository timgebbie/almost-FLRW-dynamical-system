# Continue on main

## Current situation

**v1.0.0-rc.1 · private candidate.** [Accepted D8](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/23e277d1aac00bbfefb1dbc019d3c997bdeba64c) supplies the scientific baseline. Read the [candidate review](AUDIT.md#candidate-review), [release notes](RELEASE-NOTES.md), [licence scope](LICENSE.md) and [remaining decisions](RELEASE-READINESS.md#decision-and-next-gate). No tag or release has been made.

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

Review the public disclosure list and candidate evidence before preparing the final stable tree. Verify the candidate commit against the separately recorded SHA before using its build evidence. No tag or public distribution without separate authorisation. For the next scientific extension, start with the rank-three radiation equation and identify what controls three ordered derivatives through the next-rank streaming term. Test a sufficient transport hypothesis against D3 and retain all angular and connection terms. Determine what further estimates are needed for the Ricci and Bianchi residuals. Do not infer regional regularity from the absorption test.

Prepend new reviews and update the index in [AUDIT](AUDIT.md). Keep earlier evidence, failures and qualifications. Track local and live rendering separately. Use main, preserve frozen sources and reserve tags for explicit approval. This is the sole live handoff.
