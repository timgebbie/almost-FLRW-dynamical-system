# First release review · v1.0.0-rc.1

**28 December 2026 · private candidate on main**
[Release notes](RELEASE-NOTES.md) · [Acceptance evidence](AUDIT.md#candidate-review) · [Version policy](VERSION_POLICY.md#gate-e--stable-release)

## Current situation

The accepted scientific baseline is [D8 at 23e277d](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/23e277d1aac00bbfefb1dbc019d3c997bdeba64c). The proposed v1.0.0 scope is the reproducible study through D8. The derivations distinguish exact propagation from the restricted numerical experiments. The general rotating almost-EGS problem, global closed and contracting phase charts, scale evolution and new late-time source physics remain open.

| Check | Result at candidate preparation |
|---|---|
| Reference inputs and reconstruction | Python 3.12.16, 14 pinned packages, eleven checks, two additional audits and twelve figure/data scripts. All 65 outputs reproduced byte for byte in the reference environment. |
| Scientific changes | No change to the equations, solvers, tolerances, numerical tables or figure content. The P1 report heading carries the candidate version. |
| Scope of reuse | The maintainer approved MIT for original code only. Text and figures are reserved. See [licence scope](LICENSE.md). |
| Citation | [CITATION.cff](CITATION.cff) validates against schema 1.2.0. It identifies the candidate and has no stable DOI or release date. |
| Manuscript | The historical P1 TeX source remains unchanged. It covers F1 only. The private working preview and three frozen papers are excluded from the repository. |
| Rendering | Local MathJax check for the README. Live rendering on GitHub was deferred. No hosted build is claimed. |

## Public disclosure review

- Through D8, the GitHub connector returned 18 commits and 140 distinct changed paths. The PDF paths were generated figures only. A limited scan of the returned diffs found no matching access-token or private-key patterns. Some patches were unavailable. This check does not certify every historical byte.
- The [APS draft](preprint/main.tex) contains the author's institutional contact and a dated verification statement. [Source provenance](source/README.md) identifies the unpublished Paper 5 and all three source fingerprints. The README links to related research repositories which may be private. The supplied scripts do not require access to these links.
- Public visibility would expose reachable history, including earlier versions of those disclosures and commit metadata. Confirm their suitability before changing visibility. Removing a file from the latest snapshot alone would leave its earlier content in history.
- Use only the curated repository archive for a future release. The separate research archive contains the source papers and must remain private.

## Decision and next gate

1. Review this candidate and decide whether the historical P1 template, institutional contact, Paper 5 attribution and related-project links may remain visible. If the scope changes, review the affected files and record a new candidate.
2. On approval of the stable scope update the version, citation, notes, P1 report and checksums together. Rebuild the final snapshot in a clean environment. Record the immutable SHA, output comparison, archive fingerprints and any skipped checks outside the tree.
3. With explicit authority, tag the tested stable commit `v1.0.0` and verify its target and the contents of the distribution archive. The maintainer controls the separate visibility change. Never use the private working archive as a release asset.

No release candidate tag is needed to review this checkpoint. The candidate itself has no stable release status.
