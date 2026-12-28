# Proposed first public release

**Assessment at v0.13.0 · 28 December 2026 · private development**

## Proposed scope for v1.0.0

Release the reproducible dynamical systems study of FLRW and restricted departures from FLRW. The scientific unit is the set of equations, assumptions, tests and generated figures through D8. The working paper has its own version. The release would support the following claims.

| Evidence | Scope |
|---|---|
| F1, F1b, F2, F3 | Exact expanding FL reference, invariant faces, histories and signed near-flat control. The Planck reference uses a dust and photon projection. |
| F4–F7 | Restricted Bianchi I and plane experiments, streaming obstruction and derivative diagnostics. |
| F8–F9 | Tilted initial data, linear vector evolution and a forced quadratic rotation response, with a separate exact conditional bound. |
| F10 | Two constraint transport laws, an absorption criterion and the exact D3 control demonstrating why the criterion alone is insufficient. |

General nonlinear almost-EGS stability, global closed and contracting phase charts, scale evolution and a new late-time acceleration mechanism remain research questions. These belong in subsequent scientific milestones. A software tag would make no assertion of publication, formal certification or general stability.

## Gate D — reproduce and review

- [D8 audit](AUDIT.md#d8-review) records the evidence to review. The accepted D7 source is [6d8fac2](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/6d8fac2a5d33b4af0444b15059ecee688d72fb1e).
- A rebuild starting with empty output folders regenerated all 65 Python reference files byte for byte using Python 3.12.16, including the P2 pilot. The two-page APS draft built with Tectonic 0.17.0, with typesetting warnings. Its P1-era verification remarks predate the completed P2 evidence.
- The private source-paper PDFs are absent from the curated repository. No private PDF is required to run the Python scripts. Only the complete working archive includes them. Never attach that archive to the public release.
- The connector returned 17 commits through D7. The changed-file lists contained 129 distinct paths. All PDFs in those lists were generated figures. A limited pattern scan of the returned diffs found no matching tokens or private-key headers. The D8 changes were reviewed separately. Before publication, check the final Git history and metadata, including authorship, links, institutional contact details and unpublished attributions. This preliminary inspection cannot certify all historical bytes.
- The baseline APS manuscript in preprint/ covers F1. Decide whether its present text, references to the working Paper 5, and related private project links are suitable for public reading. Removing text from the latest tree alone would leave earlier commits visible.
- The maintainer decides the terms for code, original figures and text. There is no adopted repository licence at this checkpoint. Record the decision and prepare citation metadata. No redistribution terms for third-party sources are proposed.
- For the release candidate, use a clean copy of the exact proposed commit. Record its full SHA, platform, package versions and output of `python scripts/reproduce.py`. Review the rendered README and figures. The last internal browser attempt was signed out. Verify that public reproduction instructions work without private accounts or local paths.

## Gate E — approve and freeze

Propose **v1.0.0-rc.1** as a review checkpoint after acceptance of the D8 boundary. A separate candidate tag is optional. Prepare the release notes, citation, artefact list, checksums, provenance and known limitations. Where final version strings change generated files, rerun the build on the final tree. Record the resulting SHA outside that tree to avoid a self-reference.

Once explicitly approved, tag the tested commit as **v1.0.0**. Check the tag target and archive contents. The maintainer retains the decision and action to make the repository public. Keep the working-paper archive private. No tag, licence, publication or visibility change is authorised by this proposal.

## Draft release summary

The first release provides a Python implementation of expanding FL dynamics, invariant phase portraits and reproducible tests of selected departures from FLRW. The exact 1+3 covariant equations determine the physical variables. Restricted experiments separate vorticity dilution and shear stretching from the regional regularity needed for almost-EGS estimates. The documentation specifies assumptions and counterexamples, with source and numerical evidence for each figure.
