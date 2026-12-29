# Continue on main

## Current situation

**v1.1.0-dev.5 · D13 under review.** The last accepted development checkpoint is [D12 at 601973cb8dff11cce63591d33c9136c748842167](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/601973cb8dff11cce63591d33c9136c748842167). The last verified release is [v1.0.0](https://github.com/timgebbie/almost-FLRW-dynamical-system/releases/tag/v1.0.0) at [da8a99ed4494786e18e060fbec30714d86005ddd](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/da8a99ed4494786e18e060fbec30714d86005ddd). The tag is fixed. Read the [latest audit](AUDIT.md#d13-review), [D13 calculation](supplementary-materials/STAGE-D13-THIRD.md), [Fig. 15](figures/Third-panel.png), [checks](diagnostics/D13-checks.txt) and [version policy](VERSION_POLICY.md#13-current-and-future-situation). Expect 93 outputs on main and 65 at the tag. Keep the private research archive separate.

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

Review D13. Check the two adjacent swaps, the fourteen lower-limit terms, the role of the common factor and the shear quadrupole. The endpoint tests cover FL and a flat rotating frame. The high-frequency sky example is manufactured.

D14 should use a common compatible incoming section and derive the Liouville derivative of the integrated residual after removing its received angular mean. Project its quadrupole. Retain angular transport by shear and rotation, test integration by parts on the sky and identify the exact bounds required. Separate a regional hypothesis from smallness along a single ray. Check whether the proposed radiation input already supplies the shear conclusion. Keep coupled constraint propagation and general nonlinear stability open.

Prepend new reviews and update the index in [AUDIT](AUDIT.md). Keep earlier evidence, failures and qualifications. Track local and live rendering separately. Use main, preserve frozen sources and reserve tags for explicit approval. This is the sole live handoff.
