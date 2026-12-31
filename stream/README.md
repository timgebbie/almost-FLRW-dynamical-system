# Scientific correspondence

[Roles and boundaries](../CUSTODY.md) · [Where to resume](../NEXT.md) · [Audit procedure](../AUDIT-PLAN.md)

Read the relevant incoming file and [C-A](C-A.md) when starting a session. This is a shared written record. A commit does not notify another stream or start work automatically.

| File | Sole author | Audience | Purpose |
|---|---|---|---|
| [T-B.md](T-B.md) | Theory | Bundle | A derivation, hypotheses, obstruction, correction or mathematical question. |
| [B-T.md](B-T.md) | Bundle | Theory | A physical question arising from a calculation, a reproducible discrepancy or a reply. |
| [C-A.md](C-A.md) | Coordination | All | Common findings on scope, consistency, dependencies or provenance. No instructions to either role. |

**Subsidiarity.** Theory decides its mathematics. Bundle decides its implementation and tests. Coordination supports each role in meeting its own purpose. It has no direct channel to Theory or Bundle and cannot use a general notice to assign either one a task. There is no approval chain through Coordination. The maintainer resolves scope conflicts and accepts scientific results.

## Writing a message

1. Read the latest `main` and check the last number in your own file. Add one entry at the end. Use consecutive positive integers per file, starting at 1. The identifiers are `T-B#1`, `B-T#1` and `C-A#1`. The number belongs to the channel, independently of project and paper versions.
2. State the date, the source version and commit or dated equation reference, and the physical question or finding. Use a reply identifier where applicable. One message should make sense without the chat. Put replies in the sender's own file. Preserve the original. A correction names the superseded identifier.
3. For a correspondence-only commit, change your file and its single checksum line in [the manifest](../FILE-MANIFEST-SHA256.txt). Use `sha256sum stream/B-T.md` with your own path. Verify the manifest and both paths in the diff. Begin the commit subject with the identifier. If main advances, read the files again and recheck the number before writing. Never overwrite another entry.
4. Use public material only. Keep drafts, restricted sources and private discussions outside this public repository. Correspondence does not change VERSION, accept a claim, start a release or lift a pause. Record any resulting decision through the normal project documents.

### Entry format

```markdown
## T-B#1 · YYYY-MM-DD · Short subject

Source revision or equation is …
In reply to B-T#1.

State the result and its hypotheses, or the precise obstruction.
Explain what follows for the proposed state and what remains open.
```

Omit the reply line for a new subject. For a general notice, identify the common finding and its effect on the project. When only a handoff is needed, a few sentences suffice.
