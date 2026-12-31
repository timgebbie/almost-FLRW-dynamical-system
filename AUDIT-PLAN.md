# Project audit procedure

Use this procedure when asked to audit the project, at a scientific decision point and before a release review. Record findings in [AUDIT.md](AUDIT.md) with the newest review first. [CUSTODY.md](CUSTODY.md) assigns responsibilities. [NEXT.md](NEXT.md) is the live starting point. This procedure adds no research stage.

## 1. Establish the question and baseline

**Purpose.** Determine which constraint-compatible departures from FL remain small under exact nonlinear $`1+3`$ evolution, and what information a phase-space representation retains at a specified proper length. Distinguish the regional almost-EGS hypotheses, their propagation, the geometric response and the closure of a resolved state.

1. Read the [scientific objective](PROJECT-PLAN.md#scientific-objective), [deliverables](PROJECT-PLAN.md#scientific-deliverables), current and future situation, [last review](AUDIT.md) and [version policy](VERSION_POLICY.md#2-version-conventions). Restate the physical question, the change since the last accepted result and the most important open inference.
2. Identify the repository, branch and exact revision under audit. Check the working tree before editing. Record the last accepted checkpoint, published tag and proposed work separately. Preserve unrelated changes. Inspect the difference from the accepted baseline, including added files and deletions.
3. **Test alignment.** For each active item, say which physical question it answers, which equation or constraint it uses and what changes for the phase portrait if it succeeds or fails. Identify support work as such. Defer any new component study with no consequence for an inference. If scope has drifted, record the discrepancy and return to the accepted objective before extending the project.

Run all three reviews below for a project audit. For a narrower request, state the coverage and what was left unchecked. Check the five responsibilities in [CUSTODY](CUSTODY.md) through the evidence below. Bundle conducts this repository audit. Theory remains responsible for its own proof. Coordination may report common concerns without directing either role.

## 2. Theory, mathematical verification and physical narrative

**Read as a physicist.** Start with the [README](README.md) and the [supplement](supplementary-materials/README.md), including stage derivations, captions, references and the scientific content of any manuscript that is being used. Read the overview without the chronology. Can a reader explain the result, why it follows, its assumptions and what remains unresolved?

- Begin with the physical congruence, projected derivatives, sources and constraints. Preserve the RW geometry and FL dynamics distinction. Identify any symmetry, threading or local integration assumption. Flag metric-first reasoning, an imposed global time slice, a perturbative replacement of an exact equation, and any claim about rotation inferred solely from an irrotational model.
- For each current claim, follow the source edition and equation through the local derivation. Recheck signs, normalisation, dimensions, derivative order, transport of tensor indices, initial compatibility, propagation, limiting cases and counterexamples. Distinguish assumptions from conclusions and conditional estimates from numerical evidence. State the extent of independent verification.
- Identify the family, region, physical scale, common interval and dependence of constants. Separate $`\epsilon`$ from a run amplitude, near-flatness and numerical tolerance. Check redshift, positivity, regularity and inverse margins where needed. A failure of a sufficient radiation bound need not be geometric growth.
- At fixed length, follow time along the dust. At fixed events, compare lengths. Record the window, transport, normalisation, connection, residuals and retained variables. Test whether equal projected states can have different velocities. Do not infer a dimension, separatrix, closed scale flow or infrared attraction from a projection.
- Follow the narrative from question to equation, evidence, physical inference and limitation. Keep the newest results first in the README. Inspect each figure, table, caption and cross-reference. Identify exact curves, computed samples, imposed controls and schematic surfaces. Move procedural detail to the supporting record. Check that the supplement supplies the argument and any exceptions. Use meaningful authors, titles, persistent identifiers and equation or section locators.
- Check local mathematics and the rendered GitHub pages, including equation tags, headings, links and legibility. Record which pages were actually inspected. Preserve dated source documents and distinguish them from live summaries.

**Deliver** a short list of claims that stand, require qualification or fail. Identify the first missing hypothesis or term and its effect on a trajectory. The external theory stream owns its Letter. Apply the [return criteria](CUSTODY.md#boundary-with-the-theory-stream) to any proposed import.

## 3. Coordination, planning and project cohesion

**Read as the next maintainer.** Follow the links from NEXT without the chat.

- Compare the objective, current priority, milestone, roles, accepted evidence, active review, proposed versions and stop or restart conditions across the live records. Check README, supplement edition, plan, custody, policy, audit, next steps, change log, version, citation and configuration. A future proposal must not read as an active assignment. Separate project versions, manuscript editions and release tags.
- Check [stream](stream/README.md) for missed replies, consecutive identifiers, correct authorship and scope, including the restriction on Coordination. Find stale instructions, duplicate handoffs, obsolete counts or branch names, completed tasks still in the future tense, dead links, orphan artefacts and incomplete build routes. Distinguish a frozen reference or historical failure from a stale live claim. Check stage numbering, labels and manifests against the files and Git history.
- Verify provenance, private-source boundaries, licences and the evidence for tags and release statements. Check for merged topic branches and build debris. Preserve unique work, the accepted ledger, negative results and the tagged baseline.
- Make one next decision explicit. Record the owner, input, success or failure criterion and the reason for a pause. An audit does not open the next scientific line.

**Deliver** the live discrepancies, their repairs and any decision reserved for the maintainer. The plan remains the single schedule.

## 4. Software, implementation and validation

**Read as an independent reproducer.** Review all changed code and the shared routines it calls. Trace at least one central claim from the equations to the inputs, implementation, raw results, checks, plot and caption. State any limits on code coverage.

1. Check units, signs, axes, frame conventions, constraints, derivative discretisation and boundary terms. Inspect solver settings, initial data, random seeds, domain guards, non-finite values, zero denominators, tolerances and failure paths. Verify that plotting and normalisation cannot hide drift or silently manufacture agreement.
2. Compare with analytic limits, sign changes, matched states and an independent formulation where available. Check sampling, refinement and uncertainty. Report shared code and data. Reproduction, numerical accuracy and agreement with observations are separate findings.
3. Use a clean checkout or archive and follow [BUILD.md](BUILD.md). Keep the reference outputs untouched. Use the pinned environment. Run the control self-test, manifest checks before and after and the complete reference build. Check the tracked inventory against the manifest as well as checking each hash. Investigate differences before updating any reference output.
4. For a defect, reproduce it, add a regression case, test a valid control, then rerun affected comparisons. Compare changed outputs with the baseline by file and meaning. Report any numerical differences, even for a patch.

```sh
git status --short --branch
git rev-parse HEAD
python scripts/check_control.py --self-test
sha256sum -c FILE-MANIFEST-SHA256.txt
python -m pip check
python scripts/reproduce.py
sha256sum -c FILE-MANIFEST-SHA256.txt
```

The two Git commands apply to checkouts. For an archive record its source commit and compare its inventory directly. Locate the clean environment instructions in BUILD before running Python.

**Deliver** the code paths examined, tests and controls run, failures, repeatability, output differences and untested cases. A matching checksum alone establishes file identity.

## 5. Decide, repair and verify

Apply [Secs. 2.1–2.5](VERSION_POLICY.md#2-version-conventions) to the actual change. Use the smallest justified scope.

| Finding | Action |
|---|---|
| Review only, or a clarification of records with unchanged results and behaviour | Retain the version under Sec. 2.5. Record the review and any documentation amendment. |
| Correction within the existing claim or interface | Increment PATCH, for example v1.10.0 to v1.10.1. Supply the regression and disclose changed evidence. |
| A new compatible method, scientific result or substantial validation workflow | Increment MINOR and reset PATCH, for example v1.10.1 to v1.11.0. Name the question, scope, comparator and stopping condition. Reconcile unopened proposals before starting. |
| Incompatible scope, assumptions or baseline | Preserve both baselines and refer the decision to the maintainer under Sec. 2.1. |

Use ordinary `vX.Y.Z` checkpoints. Reserve `-rc.N` for final evaluation immediately before an intended tag. Neither an audit nor a passing build accepts a scientific result or authorises a release.

**Close the loop.** Prepend one dated entry to AUDIT with the source commit, comparison baseline, purpose, findings by review, actions, evidence, residual risks and next decision. Update its index and claim table where affected. Reconcile the affected live records and integrity metadata, rerun the checks, examine the final diff and confirm the remote revision. Keep a pause in force unless its scientific condition has been met.
