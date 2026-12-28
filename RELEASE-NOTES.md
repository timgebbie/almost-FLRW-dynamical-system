# Almost-FLRW dynamical systems · v1.0.0-rc.1

**28 December 2026 · first release candidate · private review**

This candidate consolidates the [accepted v0.13.0 calculations](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/23e277d1aac00bbfefb1dbc019d3c997bdeba64c). The scientific results and all 13 figure pairs are unchanged. The version heading in the P1 verification report is the only change among the 65 reference outputs.

## Scientific scope

The exact 1+3 covariant equations specify the physical congruence, kinematic variables and radiation hierarchy. A separate description of the [assumptions and derivations](supplementary-materials/README.md) accompanies the figures.

| Figures | Result | Limit |
|---|---|---|
| F1, F1b, F2 and F3 | Expanding FL density flow, invariant faces, acceleration and signed curvature sensitivity | The reference is a Planck dust–photon projection. The signed test covers a finite interval. |
| F4–F7 | Bianchi I, free streaming and plane-symmetric transport | The examples do not supply uniform regularity for a general rotating region. |
| F8 and F9 | Exact tilted initial data, a linear vector response and a forced quadratic rotation response | The two-mode response omits full nonlinear evolution of the induced sectors. |
| F10 | Two kinematic constraint propagation laws and an almost-EGS comparison criterion | The synthetic comparison plane gives no measured radius for a rotating cosmology. |

In the exact D3 family the comparison matrix vanishes while third octopole derivatives grow without a uniform bound across the family. The initial low-moment assumptions alone therefore cannot establish the regional derivative estimates. General nonlinear stability remains open.

## Reproduce the candidate

Install Python 3.12.16 and follow the [reference build](BUILD.md#reference-build). No source-paper downloads, account credentials or external simulation data are needed after installing the dependencies. The reconstruction script verifies the snapshot and rebuilds the figures, diagnostics and tables in a temporary directory. Individual tests and the [audit](AUDIT.md#candidate-review) identify which claims each calculation supports.

## Changes since D8

- Pin the full Python dependency set and run the reconstruction from the code and input files alone. Check for missing or additional outputs, disabled assertions and mismatched file contents.
- Include the optional tilted-data embedding audit and the historical P2 accuracy pilot in the complete run.
- Add [software citation metadata](CITATION.cff), the [licence boundary](LICENSE.md) and a [release review](RELEASE-READINESS.md).
- Retain the historical [APS template](preprint/README.md) with its original date and scope. Its statement about outstanding trajectory validation predates P2. The current numerical evidence is in the [P2 report](diagnostics/P2-checks.txt).

## Citation and rights

Tim Gebbie (2026), *Almost-FLRW dynamical systems*, software version 1.0.0-rc.1. Record the exact commit used. MIT covers original Python code only. Text and figures are reserved. No stable tag, DOI or manuscript publication is claimed.
