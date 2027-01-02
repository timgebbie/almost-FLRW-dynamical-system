# Scientific responsibilities

The repository studies how constrained almost-FLRW solutions evolve in the exact $`1+3`$ covariant equations. Its principal deliverable is a phase-space representation that distinguishes motion within FL, departure from FL and the conditions under which the departure stays small. A change of proper resolution asks which physical information survives.

[Resume](NEXT.md) · [Correspondence](stream/README.md) · [Audit procedure](AUDIT-PLAN.md) · [Scientific objective](PROJECT-PLAN.md#scientific-objective) · [Claims and limits](AUDIT.md#claim-status) · [Version policy](VERSION_POLICY.md)

## Who is responsible for what?

The maintainer, Tim Gebbie, decides scientific scope, accepts results and authorises releases. **Strict subsidiarity applies.** Each role decides how to meet its own objective within its remit. The other roles can supply evidence or ask a question. They cannot take over the work or require clearance through Coordination.

| Stream | Purpose and limits | Writes |
|---|---|---|
| **T · Theory** | Develop the physics and mathematics of the separate analytical Paper and Letter. State and prove the claims, test assumptions by mathematical argument and identify obstructions. No numerical experiments, simulations, implementation, plots or changes to Bundle results. | The separate manuscripts and [T-B](stream/T-B.md) only. |
| **B · Bundle** | This repository. Verify the specialisation of a theory result to the model, implement and test it, and explain what the phase portrait establishes. Maintain the code, evidence, scientific narrative and repository records. Leave both manuscripts to Theory. Verify each imported claim independently. | Repository work within scope and [B-T](stream/B-T.md). |
| **C · Coordination** | Support both roles in achieving their purposes. Identify common inconsistencies in scope, provenance or planning. No direct messages to either role, no task allocation, scientific adjudication or change to another role’s work. | Common notices in [C-A](stream/C-A.md) only. |

The [correspondence convention](stream/README.md) covers the matching checksum line for each entry. A message records information. It grants no authority to change the work of another stream.

### Five kinds of evidence

Keep the argument, its mathematical check, the implementation, the display and the independent comparison distinct. Record any shared input or computation.

| Role | Responsibility | Record |
|---|---|---|
| Physical theory | Specify the congruence, matter, exact equations, constraints, region and physical question. State what is assumed about the radiation field and what must follow for the geometry. The separate theory stream owns its analytical manuscripts and any general theorem proposed there. | [Project plan](PROJECT-PLAN.md) and [source conventions](source/README.md). Both manuscripts stay outside this repository. |
| Mathematical verification | Reconstruct the derivation used here. Check the hypotheses, units, signs, ordered derivatives, estimates, constraints and limiting cases. Distinguish an identity, a conditional estimate and a counterexample. | [Supplementary derivations](supplementary-materials/README.md) and the scope of each claim in [AUDIT](AUDIT.md). Mark any open step. |
| Numerical implementation | Translate the verified equations into specified variables and algorithms. State which terms are exact, restricted, prescribed or omitted. Preserve the inputs needed to repeat each calculation. | [Functions](functions), [configuration](config), [scripts](scripts), [histories](outputs) and [build](BUILD.md). |
| Visualisation | Explain what the reader can infer about a solution. Distinguish exact curves, sampled histories, projections and illustrative surfaces. Name the physical equation or bound and the limit of the inference. | [README](README.md), [figures](figures) and [figure evidence](supplementary-materials/FIGURE-EVIDENCE.md). |
| Validation | Test each claim against an appropriate independent comparison where available. Use exact solutions, constraint residuals, phase reversal and refinement to check the calculation. Identify shared solvers or inputs. An observational test also needs a defined observable, data and uncertainties. | [Tests](tests), [diagnostics](diagnostics), [audit](AUDIT.md). Reproduction checks the saved output. Report separately what has been compared with observations. |

## Boundary with the theory stream

This project supplies the constrained data, definitions and counterexamples at an identified revision. The separate Theory stream studies how a change of physical resolution might generate and propagate almost-FLRW conditions in the coupled system. [B-T#1](stream/B-T.md) records Bundle’s narrower two-window question. [T-B#2](stream/T-B.md) is the proposed answer for the plane class. Bundle records its independent check in [E7](AUDIT.md#e7-review). Theory retains responsibility for the Paper and Letter, their bibliographies, proofs and separate version history. The historical [P1 draft](preprint/README.md) remains separate.

For a result to be used here, identify the following in the existing derivation and audit.

1. Cite the dated source, proposition or equation. Record its frame, solution class, interval, scales and hypotheses.
2. Specify the comparison map, the connection on every tensor index, the variables actually retained and the information still supplied by the underlying solution.
3. Give the resulting bound and its uniformity, or identify a missing term with an example that distinguishes the two possibilities. State the consequence for a geometric variable or a phase-space direction.
4. Recheck the specialisation here. State a falsifiable prediction and a control, or explain why the projection has no unique predicted direction. A rejected closure is a useful result.

An imported proof can justify a bound on a projected quantity while its time derivative still depends on unresolved information. Keep those two claims separate. Reproducing a curve cannot close the missing equation.

## What counts as a phase-space result?

Use the [accepted linked views](README.md#f19--from-the-fl-orbit-to-local-departures) as the reference. Show the admissible data, the FL subset, the departure being followed and the domain of any estimate. Two admissible solutions at the same displayed point with different velocities require labelled alternatives or extra state data. A shaded surface alone cannot establish a stability boundary.

Worldline evolution at fixed proper length and a comparison across lengths answer different questions. Neither implies an infrared fixed point. Rotation requires its own spatial geometry and bounds. The local plane construction gives no general simultaneity prescription.

## Project records

[NEXT](NEXT.md) is the sole live handoff. [PROJECT-PLAN](PROJECT-PLAN.md) holds the scientific sequence. [AUDIT](AUDIT.md) records the evidence and decisions, newest first. [VERSION_POLICY](VERSION_POLICY.md) governs version identifiers, acceptance and publication. This file assigns responsibilities without creating a parallel plan or version sequence.
