# Scientific source provenance

| Frozen source | Identity and role |
|---|---|
| PhysRevD.59.083506.pdf | Maartens, Gebbie & Ellis, Phys. Rev. D 59, 083506 (1999), https://doi.org/10.1103/PhysRevD.59.083506 — nonlinear covariant equations |
| PhysRevD.60.023502.pdf | Goliath & Ellis, Phys. Rev. D 60, 023502 (1999), https://doi.org/10.1103/PhysRevD.60.023502 — FLRW reference |
| Paper5-Almost-EGS-v1.0.0.pdf | T. Gebbie (2026a), Nonlinear almost-Ehlers–Geren–Sachs limits, preprint v1.0.0 (5 December 2026), [10.5281/zenodo.24919391](https://doi.org/10.5281/zenodo.24919391) — conditional transverse geometry |

SHA256SUMS records the three supplied files, verified unchanged in the private working archive. The curated template omits their bytes pending permission review. No source has been revised or replaced.

## Additional reference for Stages E and F

T. Gebbie (2026b), *Frame covariance and angular selection of the local Hubble rate*, 30 December 2026, [10.5281/zenodo.25784272](https://doi.org/10.5281/zenodo.25784272). The supplied manuscript is `Paper6-Covariant-H0-v1.0.0.pdf` (SHA-256 `ec35a36d6d292fa25f6f6717ebdc0e9687a9334e07f3b718e6b189db2772450e`). Zenodo labels the deposit v1. The public record has restricted files.

The author supplied the two identifiers and manuscripts. The almost-EGS file agrees with the existing digest. The local Hubble rate preprint informs the [observational comparison](../supplementary-materials/LOCAL-REDSHIFT.md). It is an additional reference, outside the three frozen inputs. No manuscript is distributed here or required to run the checks.


## Background reference record

The upstream CMBR reproducibility project supplies the zeroth-order expansion history. The dynamical systems calculation uses a physical dust frame for the transverse tests. No perturbative threading choice enters the FL density parameters.

| CMBR version | Background source and Git blob | Reference comparison |
|---|---|---|
| v1.7.0, used here | [flrw.py](https://github.com/timgebbie/frame-covariant-cmb-reproducibility/blob/9c87471e930c0da0f4bce37f7b2bcafad14109a4/functions/background/flrw.py), `b844e8d1668eb08112f51e6688e46aeb4621375f` | [Photon-only stamp](https://github.com/timgebbie/frame-covariant-cmb-reproducibility/blob/9c87471e930c0da0f4bce37f7b2bcafad14109a4/reference/REFERENCE-STAMP-v1.2.0.md), retained at v1.7.0 |
| v1.8.0, prospective comparison | [flrw.py](https://github.com/timgebbie/frame-covariant-cmb-reproducibility/blob/e16698e67106af91b738e206dcb4851cd492275e/functions/background/flrw.py), `811cb8514396dc0a4d398a97899f17876cd31a22` | [Massless-neutrino stamp](https://github.com/timgebbie/frame-covariant-cmb-reproducibility/blob/e16698e67106af91b738e206dcb4851cd492275e/reference/REFERENCE-STAMP-v1.8.0.md) |

The v1.7.0 `PLANCK_MODEL` corresponds to `PLANCK_MODEL_PHOTONS` in v1.8.0. In v1.8.0 `PLANCK_MODEL` adds massless neutrinos. The [stored density vector](../config/p1.json) remains unchanged. [Comparison criteria](../PROJECT-PLAN.md#backgrounds-and-sources) apply before any extension. The [covariant conventions](https://github.com/timgebbie/frame-covariant-cmb-reproducibility/blob/9c87471e930c0da0f4bce37f7b2bcafad14109a4/supplementary-materials/part-II-physics/scope/conventions.tex) and [historical preprint source](../preprint/README.md) are pinned to the same v1.7.0 revision as the control.
