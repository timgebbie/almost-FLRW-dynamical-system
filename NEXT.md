# Continue on main

## Current situation

**v1.0.0 · first software baseline.** [Accepted candidate](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/64fbc0771ec70ffb99814097df9852fe260b6c66) · [Release review](AUDIT.md#release-review) · [Scope](RELEASE-NOTES.md) · [Version policy](VERSION_POLICY.md#13-current-and-future-situation). The full build verifies 65 outputs. Confirm the tag target against the recorded release SHA when resuming from a tagged copy. Keep the private research archive separate.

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

Start with the rank-three radiation equation. Derive a sufficient regional estimate for three ordered derivatives or identify the uncontrolled spatial, angular and connection terms. Test the estimate against D3. The comparison criterion alone cannot establish the required bounds. Keep the remaining Ricci and Bianchi constraint propagation problem open until it is derived.

Prepend new reviews and update the index in [AUDIT](AUDIT.md). Keep earlier evidence, failures and qualifications. Track local and live rendering separately. Use main, preserve frozen sources and reserve tags for explicit approval. This is the sole live handoff.
