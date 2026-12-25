# Evidence and Acceptance

## What counts as evidence

Evidence is the key code or key configuration that supports a conclusion.

In practice:

| Claim | Evidence |
|---|---|
| A bug is fixed | The diff that fixes it + the test that would have caught it |
| A module is safe to refactor | Existing test coverage + interface contract definitions |
| A boundary document's Section 1 is complete | A project file tree listing confirming no file is omitted |
| A dependency upgrade is backward-compatible | The changed import paths + passing downstream tests |
| A design decision is validated | The decision record + the specific runtime observation that motivated it |

## Evidence provenance (Governing Invariant #4)

Validation evidence is meaningful only for the exact candidate, environment, inputs, and policy that produced it. If any of these changes, the evidence becomes stale and must be re-collected.

## Verification by the Verifier

The [verifier](verifier-role.md) main context derives B1 before implementation from the same customer-confirmed proposal version (the acceptance criteria written by the planner) and judges the current candidate as pass, rework, or insufficient evidence (the single B2); the B2 conclusion returns to the planner and the executor, and the planner makes the closed-loop decision. Developers, assembly and the test role provide actual check results; an established technical-architecture worker role provides implementation-design review. The executor checks provenance and records/releases stages only from a matching current verifier pass conclusion. It cannot accept its own dispatch, and the technical-architecture role cannot accept its own shared implementation.

A report links task/stage, criteria and design versions, candidate identity, original evidence, unresolved gaps and its reasoned conclusion. Missing or stale evidence means insufficient evidence; observed noncompliance means rework. Both remain incomplete.

Parallel evidence gathering does not change what counts as evidence. Evidence collected by a verifier read-only evidence sub-context (E1–E4 are context numbers of the same verifier role, not roles) counts only after the verifier main context re-checks it against the same candidate, the same environment, the same command and the original output; a sub-context's own account is not evidence. The verifier main context makes the sole judgment and writes the only B2; sub-contexts give no pass/fail and write nothing. The verifier main context starts 0–4 read-only evidence sub-contexts (E1–E4, the same verifier role's context numbers) and receives their reports directly; the planner's customer summary cites only the B2 conclusion and evidence reviewed by the verifier main context. The full rules are defined only in [acceptance parallel evidence](acceptance-parallel-evidence.md); this guide only summarizes them.

## Delegated Outputs as Evidence

Delegation (work lists and parallel sub-agents/sub-contexts) does not change what counts as evidence, its provenance, or the rules for staleness and reuse:

- **Sub-agent and work-role outputs are raw evidence or drafts, not acceptance conclusions.** Execution-stage worker roles and verifier read-only evidence sub-contexts deliver check results, observations, file locations and original output; the responsible main context re-checks that raw evidence against the same candidate, environment, command and original output before adopting it. A sub-context's or worker's summary, self-report or account is neither evidence by itself nor an acceptance conclusion.
- **Drafts are not evidence or a baseline.** Planner same-role drafting sub-contexts (D1–D4) produce draft files only (`YYYY-MM-DD_draft_<topic>_<item>.md`). A draft is a working document: not a confirmed version, not a verification baseline and not evidence until the main context adopts it into the final document or record; the final document is written only by the main context, which verifies facts and sources before adopting. Drafts are never cited as acceptance evidence.
- **Verifier evidence sub-contexts are read-only and only supply evidence.** An evidence sub-context is read-only, has no write path, holds no `acceptanceToken`, gives no pass/fail and no conclusion, and does not dispatch; the verifier main context re-checks the decisive raw evidence, merges, resolves conflicts, judges each line and writes the only B2. The verifier main context starts 0–4 evidence sub-contexts; the default single context (0 sub-contexts, evidence gathered by the main context) remains allowed under the current thresholds.
- **Main contexts verify raw evidence.** Before adopting findings or drafts, the main context opens the decisive raw evidence and checks candidate, environment, command, exit codes and original output. Parallel availability or fallback never lowers evidence requirements, grouping boundaries or risk tiers, and parallel unavailability is neither a pass nor a failure.

The complete delegation rules are defined once in [Delegation Work Lists and Parallel Subagents](workflow.md#delegation-work-lists-and-parallel-subagents); the parallel evidence rules remain in [acceptance parallel evidence](acceptance-parallel-evidence.md). This section adds no new evidence class and does not change the invalidation or reuse rules above.

## Acceptance gates

A verified candidate requires:

- All changed paths authorized by Section 1 of the owning worker role's module boundary document, or by a built-in management role's reference default scope
- Required verification gates passed (tests, lint, type check)
- Current evidence and required documentation

Verification does not authorize commits, pushes, publication, deployment, merges, or external mutations.

## See also

- [ANS Governed Construction SKILL.md](../SKILL.md) — Governing Invariant #4, Execution Checkpoints
