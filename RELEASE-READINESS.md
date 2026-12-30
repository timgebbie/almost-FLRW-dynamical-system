# First release review · v1.0.0

**28 December 2026 · accepted software baseline**
[Release notes](RELEASE-NOTES.md) · [Acceptance evidence](AUDIT.md#release-review) · [Version policy](VERSION_POLICY.md#gate-e--stable-release)

## Current situation

The accepted scientific baseline is [D8 at 23e277d](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/23e277d1aac00bbfefb1dbc019d3c997bdeba64c). The v1.0.0 scope is the reproducible study through D8. The derivations distinguish exact propagation from the restricted numerical experiments. The general rotating almost-EGS problem, global closed and contracting phase charts, scale evolution and new late-time source physics remain open.

| Check | Result |
|---|---|
| Reference inputs and reconstruction | Python 3.12.16, 14 pinned packages, eleven checks, two additional audits and twelve figure/data scripts. All 65 outputs reproduced byte for byte in the reference environment. |
| Scientific changes | No change to the equations, solvers, tolerances, numerical tables or figure content. The P1 report heading carries the software version. |
| Scope of reuse | The maintainer approved MIT for original code only. Text and figures are reserved. See [licence scope](LICENSE.md). |
| Citation | [CITATION.cff](CITATION.cff) validates against schema 1.2.0. It identifies v1.0.0. No DOI is asserted. |
| Manuscript | The historical P1 TeX source remains unchanged. It covers F1 only. The private working preview and three frozen papers are excluded from the repository. |
| Rendering | Local MathJax check for the README. Live rendering is assessed separately. No hosted build is claimed. |

## Public disclosure review

- Through D8, the GitHub connector returned 18 commits and 140 distinct changed paths. The PDF paths were generated figures only. A limited scan of the returned diffs found no matching access-token or private-key patterns. Some patches were unavailable. This check does not certify every historical byte.
- The [APS draft](preprint/main.tex) contains the author's institutional contact and a dated verification statement. [Source provenance](source/README.md) identifies the original nonlinear almost-EGS preprint and all three source fingerprints. The README links to related research repositories which may be private. The supplied scripts do not require access to these links.
- Public visibility would expose reachable history, including earlier versions of those disclosures and commit metadata. Confirm their suitability before changing visibility. Removing a file from the latest snapshot alone would leave its earlier content in history.
- Use only the curated repository archive for distribution. The separate research archive contains the source papers and must remain private.

## Decision and next gate

The maintainer accepted [RC1](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/64fbc0771ec70ffb99814097df9852fe260b6c66) and authorised the v1.0.0 tag and private GitHub release. Verify that the tag identifies the tested commit and that the release has the same target. Keep the commit and distribution fingerprints in the external verification record. The maintainer controls public visibility.

## Future situation

The next scientific question concerns control of three ordered derivatives of the radiation octopole. See [NEXT.md](NEXT.md) for the starting equations and acceptance criterion.
