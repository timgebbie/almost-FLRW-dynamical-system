# Version and Release Policy

**Status:** v1.8.0 under review on main, untagged · v1.0.0 released on 28 December 2026.
**Versioning convention:** Semantic Versioning (`MAJOR.MINOR.PATCH`)  
**Release tags:** `vMAJOR.MINOR.PATCH`  
**Scope:** Almost-FLRW dynamical systems; exact FLRW baseline and future covariant extensions.
**Project:** AlmostFLRW-DS (`timgebbie/almost-FLRW-dynamical-system`)
**Version identifier:** `1.8.0`
**Planning authority:** [Project plan](PROJECT-PLAN.md) and [README](README.md)

---

## 1. Purpose and scope

This document establishes a consistent policy for managing the development, validation, versioning, and release of a research or software repository.

Its objectives are to:

1. Maintain a verifiable history of repository development.
2. Distinguish development snapshots, release candidates, and accepted releases.
3. Preserve the provenance of source code, data, computational outputs, and associated documentation.
4. Govern development branches, integration, and release approval.
5. Establish explicit validation and reproducibility requirements.
6. Prevent unsupported claims about historical versions, numerical results, or scientific conclusions.
7. Maintain traceability between repository releases and associated external deliverables.

**Core principle:** A version identifier does not establish that a release exists, that validation has been completed, or that its contents have been accepted.

The existence of a version string, directory, commit message, or release plan must never be treated as sufficient evidence of an accepted release.

This policy does not itself authorise repository modifications, merges, tagging, publication, or changes to established results.

### 1.1 Project-specific application

The root `VERSION` tracks both the local project bundle and the proposed repository baseline. Source papers and eventual supplementary or manuscript revisions retain independent identities. The maintainer authorised initial population following the final project audit; use `main` and short-lived topic branches as needed. Apply gates proportionately to the declared scientific milestone: the first repository checkpoint preserves the P1 baseline, not a completed almost-FLRW stability proof. The local ZIP is not an accepted Git tag or release. Initial population was authorised for the development checkpoint; licensing, public dissemination and tagging require separate approval.

## 2. Version conventions

The repository follows Semantic Versioning using the form:

`MAJOR.MINOR.PATCH`

Accepted Git release tags use the prefix `v`.

Where applicable, a `VERSION` file and machine-readable release metadata may use the same version without the leading `v`.

### 2.1 Major versions

Increment `MAJOR` when a change establishes a materially different accepted baseline.

Examples include:

- Fundamental changes in scientific or functional scope.
- Incompatible interfaces, architectures, or data contracts.
- Replacement of core assumptions or modelling frameworks.
- Substantial restructuring that requires a new reproducibility baseline.
- Integration of independently developed components where the combined release establishes a new accepted baseline.

A major version requires explicit acceptance and sufficient evidence to reconstruct both the previous and new baselines.

### 2.2 Minor versions

Increment `MINOR` for separately reviewable extensions that remain compatible with the established major-version baseline.

Examples include:

- New validated features or capabilities.
- Additional computational methods or experiments.
- New analysis or reporting workflows.
- Compatible interfaces or documented functionality.
- Substantial validation or integration improvements that warrant a distinct release.

A minor version must have a clearly defined scope, reproducible evidence where applicable, and acceptance criteria.

### 2.3 Patch versions

Increment `PATCH` for corrections that do not intentionally introduce a new scientific claim, materially change an established design, or break supported interfaces.

Examples include:

- Bug fixes.
- Documentation corrections.
- Numerical stability improvements.
- Compatibility repairs.
- Minor refactoring.
- Corrections to packaging or release metadata.

**A patch is not automatically scientifically or computationally insignificant.**

Where a patch changes numerical outputs, reported evidence, or observable behaviour, those changes must be explicitly identified and validated.

A correction that materially changes the accepted scientific or functional baseline may require a minor or major release instead.

### 2.4 Release candidates

Ordinary development checkpoints use `vX.Y.Z`. Keep `VERSION` and the citation version as `X.Y.Z`. Record the scientific stage, review status and commit separately. No development suffix, build suffix or fourth numerical component is permitted. Classify a change by its scientific or functional scope under Secs. 2.1–2.3. A new stage does not automatically earn a patch, a minor version or a tag.

Reserve `vX.Y.Z-rc.N` for final evaluation of a substantial milestone immediately before an intended `vX.Y.Z` tag and release. The candidate is optional. Identify the intended tag, frozen scope, evidence and maintainer decision before entering that phase. Use a positive candidate number. A routine review, a repair or a plan is insufficient. A candidate can be withdrawn. Tagging and publication still require explicit approval under Sec. 10.

### 2.5 Documentation-only amendments

Documentation and planning changes may be committed independently of a scientific or functional release.

Such amendments must:

- Be recorded in the commit history.
- Preserve existing accepted results and artifacts.
- Update affected integrity metadata where applicable.
- Avoid changing scientific or functional version identifiers without justification.
- Avoid creating unnecessary or retrospective release tags.

Documentation updates do not automatically promote development work to accepted release status.

## 3. Distinct version identities

The following identifiers must be distinguished wherever they exist:

| Identifier | Meaning |
|---|---|
| Repository version | Version of the repository package, with acceptance recorded separately |
| Component version | Version of an individual module or workflow |
| Development snapshot | Identifiable work-in-progress source state |
| Release candidate | Final evaluation immediately before a planned tag and release |
| Git commit SHA | Exact source revision |
| Git release tag | Named reference to an accepted or explicitly designated version |
| Data version or fingerprint | Identity of the input dataset or source |
| Experiment or report identifier | Identity of a particular computational result |
| Documentation version | Revision of associated documents |
| Manuscript or external deliverable version | Independent version of a related publication or artifact |

These identifiers are not interchangeable.

A component version, manuscript revision, file name, or commit message is not evidence that a corresponding repository release exists.

Existing identifiers must be preserved in historical records unless a separately approved migration establishes a replacement.

## 4. Historical version ledger

A historical ledger must distinguish verified releases from reconstructed milestones, development candidates, and future proposals.

### 4.1 Evidence status definitions

- **Verified release:** An actual release or tag supported by repository history and its acceptance evidence.
- **Source-evidenced:** A version or milestone recorded in available source files or release metadata but not yet independently verified.
- **Commit-message-evidenced:** A milestone named by a commit message without sufficient evidence to establish its contents or release status.
- **Candidate:** A development or release-candidate milestone pending acceptance.
- **Historical placeholder:** A possible milestone requiring reconstruction; no release is asserted.
- **Proposed:** A planned future milestone not yet implemented or accepted.
- **Unverified:** An assertion for which the available evidence remains insufficient.

### 4.2 Version ledger template

For D9–D16 the version column uses reconciled project labels. The [original identifiers and commits](AUDIT.md#version-reconciliation) remain the historical record. The mapping assigns no retrospective tags, releases or scientific approvals.

| Version / stage | Scope or milestone | Evidence source | Status | Commit / tag | Verification |
|---|---|---|---|---|---|
| 0.1.0 | Initial proposal and two references | Local v0.1.0 archive | Source-evidenced | None asserted | Planning |
| 0.2.0 | Refined plan, Paper 5 added | Local v0.2.0 archive | Source-evidenced | None asserted | Planning |
| 0.3.0 | Python-first plan and draft policy | Local v0.3.0 archive | Accepted planning baseline | None asserted | Planning review |
| 0.3.1 | UV/IR future direction | Local v0.3.1 archive | Source-evidenced | None asserted | Documentation |
| 0.3.2 | P1 first working portrait | Local v0.3.2 archive | Delivered; positively reviewed | None asserted | P1 checks |
| 0.3.3 | P1 panel and repository template | Local v0.3.3 archive and remote main | Accepted development checkpoint | ffcddf583b693a101008f30d5e99bbd5b5a804d0; no tag | P1 rerun; P2 pilot |
| 0.4.0 | P2 scale-aware reconstruction and histories | Accepted v0.4.0 evidence and main integration | Accepted development checkpoint | 35c1ed2b28b91acf399896a6da3b9871b2d5a519; no tag | 120 directional cases and P1 regression |
| 0.5.0 | Signed near-flatness | Certified finite domain and sensitivity, F3 | Accepted development checkpoint | f5b55af11db3a227b2be776304c531902a86e010; no tag | 72 directional cases, two systems each, P1/P2 regressions |
| 0.5.1 | Deceleration definition; late-time TFG research direction | Maintainer-requested README and plan amendment | Accepted documentation patch | ea0ef2d5752d23b9b964134c9d721835219b9024; no tag | Numerical kernel, outputs and figures unchanged |
| 0.6.0 | D1 transverse state and constraint contract | Sourced curvature identity, angular and homogeneous data checks | Accepted development checkpoint | a6bd91019637c30847404e73cd736426c4379a93; no tag | 12 angular jets, 21 exact zonal coefficients, symbolic residual identities, 15 initial states, FL regressions |
| 0.7.0 | D2 restricted homogeneous transverse trajectories | Two independent kinetic and ODE forms, tangent and F4 | Accepted checkpoint | Main, no tag | 180 paired directional cases, 360 ODE integrations, FL regression |
| 0.8.0 | Regional derivative obstruction | Conditional estimates and F5 | Accepted checkpoint | Main, no tag | Rational moments, Taylor bound, quadrature, D2 checks |
| 0.9.0 | Plane symmetry | Stress feedback and F6 | Accepted checkpoint | main | Two anchors, independent resolution changes, FL and D2 controls |
| 0.10.0 | Regional regularity | F1b and F7 | Accepted checkpoint | main | Paired grids, margins, passive gains and source audit |
| 0.11.0 | Tilted vector sector | Exact initial data and first variation | Accepted checkpoint | main | D6 constraints, ordered derivatives, F8 |
| 0.12.0 | Covariant rotation response | Quadratic source and F9 | Accepted checkpoint | main | Worldline tests and optional embedding |
| 0.13.0 | Constraint transport | Conditional regional comparison and F10 | Accepted checkpoint | 23e277d1aac00bbfefb1dbc019d3c997bdeba64c | Two identities, comparison tests, D3 |
| 1.0.0-rc.1 | Study through D8 | [Candidate review](AUDIT.md#candidate-review) | Accepted candidate | 64fbc0771ec70ffb99814097df9852fe260b6c66 | Isolated rebuild and metadata validation |
| 1.0.0 | First software baseline | [Release review](AUDIT.md#release-review) | Verified release | [v1.0.0](https://github.com/timgebbie/almost-FLRW-dynamical-system/releases/tag/v1.0.0) at [da8a99ed4494786e18e060fbec30714d86005ddd](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/da8a99ed4494786e18e060fbec30714d86005ddd) | Reproduction and distribution checks |
| 1.1.0 | D9 octopole transport | [D9 review](AUDIT.md#d9-review) | Accepted checkpoint | 97e52efbe4dd2a46ac3a2931ebaded8b6c124811 | Local projection, transport and full reconstruction |
| 1.1.1 | D10 photon characteristics | [D10 review](AUDIT.md#d10-review) | Accepted checkpoint | d22a3e17ea86a2a7ff1abfd433207db14232022e | Angular projection, ordered words and reconstruction |
| 1.1.2 | D11 projected ray variations | [D11 review](AUDIT.md#d11-review) | Accepted checkpoint | 9c45dcaa0215a5123ac486454e618bad7bb13465 | Curved entry, rotating test frame and angular controls |
| 1.1.3 | D12 ordered second variations | [D12 review](AUDIT.md#d12-review) | Accepted checkpoint | 601973cb8dff11cce63591d33c9136c748842167 | Direction commutator, moving crossing and redshift symmetry |
| 1.1.4 | D13 ordered third variations | [D13 review](AUDIT.md#d13-review) | Accepted checkpoint | ab9b1600407bd4b4b54f6aa51dc015701f8bf479 | Six orders, redshift endpoints and radiation smallness audit |
| 1.1.5 | D14 integrated directional residual | [D14 review](AUDIT.md#d14-review) | Accepted checkpoint | 6b6fc1175938bb92e2695572229ab39f3189ec4e | Shear margin, angular transport and rotation commutator |
| 1.1.6 | D15 received brightness | [D15 review](AUDIT.md#d15-review) | Accepted checkpoint | be6fec625d25ceefef487317913ef2d98f890fa6 | Cubic null modes, rank mixing and positivity |
| 1.1.7 | D16 higher angular ranks | [D16 review](AUDIT.md#d16-review) | Accepted checkpoint | 016c49d1995c288882a7529c5c2e6e48d594b067 (reconciled), no tag | Sharp cubic shear bounds and rotation residual |
| 1.2.0 | D17 matched states | [D17 review](AUDIT.md#d17-review) | Accepted checkpoint | e1c1abda6e9115d694e4a98559b968525ee6555c, no tag | Common clock, constrained FL limit, spatial projection and D3 control |
| 1.3.0 | D18 finite-time estimate | [D18 acceptance](AUDIT.md#d18-acceptance) | Accepted checkpoint | 28a17704aaf25e50fd02e3d542e813c627a626b4, no tag | Smooth plane solutions and independent numerical replay |
| 1.4.0 | D19 linked phase portrait | [D19 acceptance](AUDIT.md#d19-acceptance) | Accepted checkpoint | f815c235c2db23d60f004e7b7184cd72a7cfcdbb, no tag | Signed trajectories and the initial radiation fraction balance |
| 1.5.0 | E1 proper windows | [E1 review](AUDIT.md#e1-review) | Accepted checkpoint | a094e1314a6e29de41e42244ff189686527fcf4d, no tag | Spatial and temporal commutators at two physical lengths |
| 1.6.0 | E2 flux prediction | [E2 review](AUDIT.md#e2-review) | Accepted checkpoint | 7c7461919277fb1b671d5f05a70e0cff8f4754f8, no tag | Conditional prediction and partial radiation inventory |
| 1.7.0 | E3 width evolution | [E3 review](AUDIT.md#e3-review) | Accepted checkpoint | 2208339875b55e4f6d0b5e8a94f98b5c359e58f1, no tag | Initial prediction and stress obstruction |
| 1.8.0 | E4 stress response | [E4 review](AUDIT.md#e4-review) | Under review | main, no tag | Spatial octopole term and initial component bound |

For every established historical milestone, record:

1. Exact version identifier.
2. Date, where independently established.
3. Full Git commit SHA, where available.
4. Source of evidence.
5. Functional or scientific contents.
6. Validation and reproducibility evidence.
7. Actual tag and release status.
8. Known uncertainties or unresolved provenance issues.

**Do not invent historical versions, release dates, or tags.**

An uncertain milestone remains unverified until sufficient evidence exists.

Do not rewrite repository history, move existing release tags, or create backdated releases to reconcile documentation with an assumed development history.

## 5. Repository-history reconciliation

Before accepting a reconstructed version history, examine the authenticated repository history and relevant historical artifacts.

Recommended read-only Git inspection commands:

    git status --short
    git branch --show-current
    git rev-parse HEAD
    git log --all --date=short --format="%H %ad %d %s" --reverse
    git tag --list --sort=version:refname
    git log --all -- VERSION CHANGELOG.md README.md

Where applicable, inspect relevant development branches without modifying them:

    git rev-parse <branch-ref>
    git merge-base <base-ref> <branch-ref>
    git diff --name-status <base-ref>...<branch-ref>
    git show <branch-ref>:VERSION

Replace placeholders with actual branch references.

A source archive without a `.git` directory provides evidence of the archived file tree but does not independently establish historical commits, branches, or tags.

Historical reconstruction should reconcile, where available:

- Git history and tag references.
- Version files.
- Changelogs and release notes.
- Release metadata.
- Archived distributions.
- Integrity manifests.
- Associated reports or publications.

Read-only inspection must not silently become repository modification. Fetches, checkouts, rebases, merges, resets, tag creation, and other state-changing operations require the appropriate authorisation.

**Acceptance:** A reconciled ledger with verified source identities, explicitly identified uncertainties, and no invented historical release claims.

## 6. Branch governance and integration

### 6.1 Branch responsibilities

The maintainer permits work directly on main. Mark work under review explicitly and record the last accepted commit in NEXT.md. Main may contain a tested development checkpoint awaiting scientific acceptance. After integration, verify that each old project branch tip is an ancestor of main and remove the merged branch. Retain any independent work. The merge rules below apply when a separate branch is used.

Development branches may contain:

- Unfinished implementation.
- Experimental methods.
- Candidate functionality.
- Unvalidated results.
- Documentation under review.

The existence of code on a branch does not mean it has been accepted into the repository baseline.

Branch ownership and review responsibilities must be respected.

Keep NEXT.md as the sole live handoff. Prepend the latest derivation and evidence in AUDIT.md, update its descending index, and preserve limitations and failed checks. Link the README to the scientific result and the evidence. Check the isolated snapshot and remote source separately. Distinguish local rendering, browser inspection and remote CI. A Python check does not confer formal certification.

### 6.2 Fixed-commit audits

Technical audits must identify the exact source revision being reviewed.

For each audit:

1. Record the full commit SHA.
2. Identify the comparison baseline.
3. Inspect the relevant source changes.
4. Examine the tests and validation evidence.
5. Identify dependencies and input requirements.
6. Separate implemented functionality from proposed work.
7. Record missing evidence and unresolved issues.
8. Preserve the audit findings.

Where appropriate, read-only inspection may use Git object inspection or archives rather than a branch checkout or merge.

### 6.3 Moving-branch rule

If a development branch advances after an audit, the later revision must be compared against the audited SHA.

Material changes require additional review.

Validation of an earlier revision does not automatically apply to a later revision.

### 6.4 Merge authorisation

Integration requires:

- Explicit approval from the relevant repository authority.
- Review of the base-versus-feature changes.
- Resolution of relevant conflicts.
- Confirmation of dependencies and source identities.
- Validation of the resulting integrated revision.
- Alignment of applicable release metadata.

A merge is not authorised merely because a branch contains apparently complete code or satisfactory documentation.

### 6.5 No silent promotion

Development candidates, experimental branches, and documentation commits must not silently become stable scientific or functional releases.

An accepted release must refer to its validated integrated commit, not an unreviewed or superseded development revision.

## 7. Development and release gates

Projects may adopt an appropriate sequence of release stages. The following gates provide a general framework; they do not prescribe a particular version sequence.

### Gate A — Baseline establishment

Identify the current accepted reference baseline.

Verify:

- Source identity and commit SHA.
- Available release metadata.
- Input-data provenance.
- Existing tests and validation records.
- Reference outputs and artifacts.
- Known limitations and unresolved issues.

**Acceptance:** A documented, identifiable reference baseline.

### Gate B — Scoped implementation

Define and implement the proposed change.

Record:

- Scope and motivation.
- Requirements and assumptions.
- Changed methods or interfaces.
- Affected components.
- Compatibility requirements.
- Expected and observed behaviour.
- Required tests.
- Known limitations.

Preserve the existing accepted baseline as a comparator where relevant.

**Acceptance:** A separately reviewable implementation with traceable source changes and tests.

### Gate C — Independent validation

Perform validation appropriate to the project, including as applicable:

- Unit tests and integration tests.
- Regression testing.
- Numerical or mathematical correctness checks.
- Verification of algorithms and assumptions.
- Edge-case and failure-path testing.
- Input and output consistency checks.
- Sensitivity and robustness analysis.
- Comparison against previous accepted results.
- Independent review of consequential claims.

Do not assume that a proposed correction achieves its intended result.

Report observed outcomes, including negative results, failures, and limitations.

**Acceptance:** Reviewable evidence that the implementation satisfies its declared criteria.

### Gate D — Integration and reproducibility

Validate the combined repository after approved integration.

Include as applicable:

- Cross-component consistency.
- Fresh-clone or clean-environment execution.
- Dependency and environment verification.
- Data-access and provenance checks.
- Build and distribution checks.
- Integrity-manifest verification.
- Reproduction of designated reference outputs.
- Documentation and version alignment.
- Security and disclosure review.
- Removal of unnecessary duplication without altering accepted results silently.

**Acceptance:** A reproducible, internally consistent package without unresolved release-blocking defects.

### Gate E — Stable release

Freeze the accepted source and evidence.

Prepare:

- Accepted source commit.
- Final version identifier.
- Versioned release metadata.
- Release notes.
- Verified integrity records.
- Distribution package.
- Reproduction instructions.
- Accepted validation results.
- Declared limitations.

Create the stable release tag only after the required acceptance decision.

**Acceptance:** An immutable, verifiable release corresponding to the accepted source revision.

### Gate F — Downstream conformity

Where the repository supports publications, reports, deployed systems, or other external deliverables, confirm that their claims and artifacts correspond to the accepted release.

Downstream revisions may occur after the repository release, provided that their status is recorded accurately.

Do not claim that an associated publication, report, or deployment has been updated before that update exists.

**Acceptance:** Traceable alignment between accepted repository evidence and associated deliverables, or an explicitly recorded pending status.

## 8. Reproducibility and evidence requirements

Each accepted release must provide sufficient information to reconstruct its declared results or functionality, subject to documented access restrictions.

### 8.1 Source provenance

Record:

- Full Git commit SHA.
- Repository version and tag.
- Source selection.
- Relevant component versions.
- Dependencies and environment.
- Build or execution commands.

### 8.2 Data and input provenance

Where applicable, identify:

- Data sources.
- Data versions or cryptographic fingerprints.
- Required configuration files.
- Input selection and preprocessing.
- Access restrictions.
- Missing or unavailable inputs.

Do not fabricate missing data, derived configurations, experiments, or validation outcomes.

### 8.3 Computational evidence

Where applicable, preserve:

- Experiment configurations.
- Random seeds and numerical settings.
- Test commands and outcomes.
- Reference results.
- Failure accounting.
- Output identifiers or hashes.
- Known numerical limitations.

Accepted historical results must not be silently overwritten.

When a change affects established results, produce a documented comparison stating what changed, what did not change, and why.

### 8.4 Distribution boundaries

Distinguish, where relevant:

- Source-only distributions.
- Comprehensive local archives.
- Private research data or restricted assets.
- Public reproducibility packages.

A private repository release does not by itself authorise public dissemination of restricted code, data, results, or third-party material.

Distribution requires the appropriate permissions.

## 9. Release metadata and integrity

Where these files or their equivalents exist, maintain consistency among:

- `VERSION`
- `README.md`
- `CHANGELOG.md`
- `VERSION_POLICY.md`
- Project and release metadata
- Dependency and environment specifications
- Integrity manifests
- Reproduction instructions
- Citation or publication metadata

This list is illustrative, not a requirement to introduce unused files.

### 9.1 Integrity manifests

When integrity manifests are used:

1. Generate fingerprints from the intended release source.
2. Verify fingerprints against the corresponding artifacts.
3. Preserve previous accepted manifests.
4. Investigate unexpected mismatches.
5. Avoid indiscriminate checksum replacement.
6. Record intentional changes and their justification.

### 9.2 Cross-platform integrity

Where relevant, distinguish differences arising from:

- Line-ending conventions.
- File encoding.
- Operating-system behaviour.
- Executable permissions.
- Dependency versions.
- Build environments.

A difference caused by platform representation should not automatically be classified as a scientific or functional source change.

Conversely, unexpected integrity failures must not be suppressed merely to complete a release.

Define a canonical hashing and checkout policy where cross-platform reproducibility is required.

### 9.3 Immutable release records

Once accepted, release tags and published artifacts must remain immutable.

A later correction requires a new appropriately versioned release or a clearly identified correction mechanism.

Do not silently replace artifacts associated with an accepted version.

## 10. Tagging and release acceptance

At each proposed stable milestone:

1. Confirm the scope and version increment.
2. Freeze the intended source revision.
3. Record its full commit SHA.
4. Verify all required development and validation gates.
5. Confirm the evidence and provenance records.
6. Verify the source distribution and integrity manifest.
7. Align the applicable version and documentation files.
8. Prepare release notes and a versioned archive.
9. Obtain explicit release approval.
10. Create the release tag and verify that it references the accepted commit.

The release record must distinguish:

- Proposed release.
- Release candidate.
- Accepted stable release.
- Published or distributed release.

These are separate statuses.

An accepted tag must not be inferred solely from a version string or commit message.

## 11. Associated documents and external deliverables

Repository versions and external deliverable revisions remain independent.

Where applicable, an accepted release record should identify:

| Field | Required record |
|---|---|
| Repository version | Accepted version |
| Git tag | Actual release tag |
| Commit SHA | Full immutable source identifier |
| Reference baseline | Previous accepted baseline |
| Scope of change | Functional or scientific changes |
| Verification evidence | Tests, audits, and reproduction records |
| Output identity | Report, artifact, or result identifiers |
| External deliverable | Publication, documentation, or deployment revision |
| Conformity status | Verified, pending, or not applicable |
| Limitations | Outstanding qualifications |

Changes to external deliverables that reveal a defect in accepted source or computational evidence must trigger an appropriate correction process.

Do not modify the evidence underlying an immutable release without creating a new traceable version.

### 11.1 Scientific sources and supplementary materials

The supplied fixed source papers and preprint retain their original identifiers; see [source provenance](source/README.md). The [supplement](supplementary-materials/README.md) begins as an aligned v0.3.3 edition. A future independent supplement or manuscript version must state the computational checkpoint it documents. The private working archive retains the supplied PDFs; the repository template holds citations and fingerprints only, pending distribution review. No unpublished source or external manuscript is altered.

## 12. Change control and authority

The repository's designated maintainers or authors retain responsibility for approving:

- Changes to accepted scope.
- Version promotions.
- Branch integration.
- Historical release classifications.
- Replacement of accepted results.
- Creation of release tags.
- Public distribution.
- Changes to provenance or integrity policies.

An audit, development plan, or automated workflow does not independently authorise these actions.

Any exception to this policy must be explicitly documented, justified, and approved.

A direction to proceed with a scientific stage does not authorise a change to the numbering convention, project objective or release status. Present a proposed change separately, record its justification and maintainer decision in the audit and preserve the prior record. Check each proposed calculation against the active problem in the project plan. State the physical question, assumptions, observable or bound, independent control and stopping condition. Record supporting calculations separately when they leave the primary question open.

## 13. Current and Future situation

### Current situation

The first software baseline is [v1.0.0](https://github.com/timgebbie/almost-FLRW-dynamical-system/releases/tag/v1.0.0) at [da8a99ed4494786e18e060fbec30714d86005ddd](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/da8a99ed4494786e18e060fbec30714d86005ddd). GitHub published the release on 28 December 2026. The maintainer accepted [D18 at 28a17704aaf25e50fd02e3d542e813c627a626b4](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/28a17704aaf25e50fd02e3d542e813c627a626b4). The [reconciliation](AUDIT.md#version-reconciliation) preserves the original identifiers. The [planning amendment](AUDIT.md#project-plan-triage) uses Sec. 2.5. The [D17 study](AUDIT.md#d17-review) adds a compatible method for comparing trajectories under Sec. 2.2. The [D18 study](AUDIT.md#d18-review) adds a restricted estimate and new comparison under the same provision. The acceptance record, README framework and workshop brief are [documentation amendments](AUDIT.md#d18-acceptance) under Sec. 2.5. The maintainer accepted [D19 at f815c235c2db23d60f004e7b7184cd72a7cfcdbb](https://github.com/timgebbie/almost-FLRW-dynamical-system/commit/f815c235c2db23d60f004e7b7184cd72a7cfcdbb). E1 and E2 are compatible physical comparisons under Sec. 2.2. The maintainer [accepted both](AUDIT.md#e1-and-e2-acceptance). The maintainer [accepted E3](AUDIT.md#e3-acceptance) including the documentation amendment. E4 is under review under Sec. 2.2. No candidate is active.

### Evidence accepted

The [release audit](AUDIT.md#release-review) covers eleven checks, two additional audits and 65 outputs. D9 passed twelve check scripts, two additional audits and a 70-output reconstruction. D10 passed thirteen check scripts, two further audits and a 76-output reconstruction. D11 passed fourteen check scripts, two further audits and an 82-output reconstruction. D12 passed fifteen check scripts, two further audits and an 87-output reconstruction. D13 passed sixteen check scripts, two further audits and a 93-output reconstruction. D14 passed seventeen check scripts, two further audits and a 99-output reconstruction. D15 passed eighteen check scripts, two further audits and a 106-output reconstruction. D16 passed nineteen check scripts, two further audits and a 111-output reconstruction. Its accepted claim is local shear recovery on the cubic family. D17 passed twenty check scripts, two further audits and a 115-output reconstruction. Its accepted claim concerns projection losses in matched states. D18 passed twenty-one checks, two further audits and a 118-output reconstruction. Acceptance covers conditional finite-time control in the smooth irrotational plane class. D19 passed 22 checks, two further audits and a 122-output reconstruction. The [acceptance](AUDIT.md#d19-acceptance) concerns the restricted linked representation and its interpretation.

### Future situation

**Priority** Regional propagation of the almost-EGS bounds in the exact 1+3 system.

**Milestone** A single phase-space representation of the stability argument.

**Review** E4 under review. E3 is accepted. The octopole gradient determines the initial rate of the stress response in the paired test.

The [project plan](PROJECT-PLAN.md#version-roadmap) is the single schedule of proposed versions, questions and acceptance tests. The ledger in Sec. 4 records actual work. The [v1.5.0 comparison](AUDIT.md#e1-review) adds a compatible physical window operator and reproducible tests under Sec. 2.2. The [planning audit](AUDIT.md#radiation-diagnostic-and-plan-audit) separates the prediction question from certification of the regional radiation bounds. The [v1.6.0 comparison](AUDIT.md#e2-review) tests prediction from instantaneous profiles. [E3](AUDIT.md#e3-review) tests the evolution of the missing width information in v1.7.0. [E4](AUDIT.md#e4-review) tests the stress response in v1.8.0. The proposed next test concerns a finite-time estimate. The [release milestone](PROJECT-PLAN.md#next-release-milestone) has no assigned tag or date.

| Change | Apply the convention |
|---|---|
| Clarify planning or record acceptance | Sec. 2.5 permits the same version. Update the audit and manifest. |
| Correct an existing result without extending its scope | Next patch, for example v1.8.1 after v1.8.0. Identify any numerical change and rerun affected checks. |
| Add a compatible method, investigation or substantive comparison | Next minor with patch zero. State its scientific question, product, comparator and stopping condition. A new experiment cannot be hidden in a patch. |
| Introduce an incompatible or materially different accepted baseline | Sec. 2.1 requires a separate decision and reproducible old and new baselines. The importance of a milestone alone does not select v2.0.0. |

If an intervening minor is needed, record which open question requires it and why in the audit. Reassign only unopened proposals in the plan. Keep accepted versions and their evidence intact. Align NEXT, the README and this section before proceeding. A proposed number does not change VERSION. Apply Sec. 2.4 only at an imminent, intended tag and release.

### Distribution

The [MIT licence](LICENSE.md) applies to original Python code only. Text and figures are reserved. GitHub reports the repository as public. The maintainer controls visibility and any new manuscript distribution. Do not attach the private research archive to a release.

### Next gate

Review the [comparison criteria](PROJECT-PLAN.md#next-gate) before commissioning any additional computation. Run the [control check](scripts/check_control.py) before the reference build. Keep [NEXT.md](NEXT.md) as the sole live handoff. Its current situation records the accepted source, evidence and any failed or deferred checks. Its future situation records the next objective and the criterion for accepting it. Prepend the detailed review to [AUDIT.md](AUDIT.md) and update its descending index.

## 14. Adoption and maintenance

The maintainer retains authority over scientific acceptance, stable tags, licensing and public distribution. [Section 13](#13-current-and-future-situation) records the present position. The version ledger in Sec. 4 and [audit](AUDIT.md) preserve earlier classifications and qualifications.

Future revisions to this policy must be traceable, reviewed, and consistent with existing accepted release records.

---

**Governing rule:** Historical provenance must be verified, development must be distinguishable from acceptance, and every accepted release must have an identifiable source, documented evidence, and explicit authorisation.

**A release is an evidenced and accepted state of the project, not merely a version number.**
