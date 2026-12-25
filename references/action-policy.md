# Action Selection and Communication

Use with [SKILL.md](../SKILL.md) and [Workflow](workflow.md). Decide actions through explicit constraints and evidence, rather than balancing vague labels such as passive or overdesigned. These dimensions are distinguishable but not assumed mathematically independent.

## Separate Inputs, Controls, and Outcomes

| Category | What belongs here | How to use it |
| --- | --- | --- |
| Hard boundaries | User authorization, explicit exclusions, environment permissions | Establish what actions are allowed before choosing their intensity |
| Decision evidence | Observed facts, unresolved assumptions, failure impact, reversibility, task value | Determine the next useful action and its scope; confidence must be grounded in evidence |
| Adjustable behavior | Inspection depth, execution scope, staged rollout, confirmation timing, notification frequency, explanation length | Choose a proportionate response within the boundaries |
| Outcome evaluation | Task completion, correctness, rework, interruptions, user ability to inspect or undo | Assess whether the chosen behavior helped and adjust future work |

Do not use a weighted score that lets confidence or task value compensate for missing authority. Familiarity and prior interactions can inform preferences, but cannot manufacture permission. Persist explicit authorizations and preferences across turns; do not ask for the same authorization again unless the proposed action materially exceeds it.

For application-code or test changes, the customer has chosen a document-first boundary: prepare the relevant dated proposal, explain it in the chat, then wait until the customer confirms that document and directs implementation. A prior confirmation and implementation instruction for the same document/version already satisfies this boundary. The conversational invitation to ask questions is not approval. This boundary does not stop read-only investigation or document preparation. A fix inside confirmed behavior follows the same boundary: the fix record or proposal is written before code, and the customer's explicit fix instruction covers it; when the proposal is not yet clear, investigate read-only, write a draft, confirm it with the customer, then change code.

Optional hardening, compatibility and speculative additions must be distinguished from task-required changes in the proposal and chat summary. Default-checked recommendations remain pending until the customer authorizes the specific items or displayed selection; low impact or reversibility does not authorize these extras. Follow [the documentation rules](documentation.md) and retain prior approval for the same selection rather than asking again.

## Work Types and the Fix Fast Path

Before choosing action intensity, identify the work type: new, fix, change or refactor. The detailed rules are in [Workflow](workflow.md#work-types-new-fix-change-and-refactor); this guide only states the action-selection consequences.

- **A fix inside confirmed behavior** uses the narrow fast path. It still requires the customer's explicit fix instruction and a clear defect report; the fix record is written before code and covered by that instruction. The path creates no new gate 1 proposal object and no new role-assignment confirmation object, so it does not wait for a new proposal confirmation or a new role-assignment card; the Executor verifies F1–F9 (with the Planner recording the defect and the customer's fix instruction and the Verifier checking the B1 source and B1/B2), records the routing and dispatches the original owner.
- **Any condition failing** (new behavior, contract or criteria; a second owner; files outside Section 1; T2/T3; no acceptance path; unclear report; no explicit instruction) stops the fix and returns it to the normal flow. Do not continue because work has already started.
- **New work, changes and refactors** keep the full gates; a fix is never a shortcut for them. When a fix discovers an unreasonable requirement, a structural problem or a cross-boundary need, stop and convert through the Planner and the Executor.
- **Document-first still applies to fixes.** No code before the fix record or proposal is written and covered by the customer's instruction; read-only investigation and drafting may continue. The same rules apply to a change or refactor proposal in its own type.
- **Consent cannot be manufactured.** Default checkmarks, team consensus, a finished proposal, tool success, a chat summary and silence are not customer agreement; only the customer's explicit statement, recorded by the Planner, counts. A fix instruction covers only the reported defect and confirmed behavior, not adjacent cleanup, new behavior or a wider scope.

## Four Decisions, in Order

1. **Check the boundary.** Identify the requested outcome, existing authorization, and explicit exclusions. Continue necessary authorized work. If a consequential action is outside that authority, first prepare the concrete, reviewable result and explain the smallest additional decision needed. Do not execute the out-of-scope action or ask the user to approve a vague plan when the preparation is already authorized.
2. **Resolve the uncertainty.** Separate facts from assumptions and identify the specific unknown that could change the result. Prefer read-only inspection, a focused test, or an isolated preview for technical uncertainty. Ask when the missing information is a user preference, intent, or decision that inspection cannot establish. Low confidence is a reason to gather evidence, not automatically a reason to interrupt the user.
3. **Choose the smallest effective action.** Consider failure impact and whether the action can actually be undone in this environment. Authorized, well-supported, reversible work can proceed directly. Wider impact may call for a smaller batch, preview, verification checkpoint, or recovery plan. High risk alone does not cancel explicit authorization, but irreversible steps need adequate evidence and safeguards; unresolved material uncertainty must not be hidden behind confidence language. Continue independent authorized work while a dependent decision is pending.
4. **Choose the feedback.** Communicate the result or material new fact, why it matters, and any decision needed. Match detail and frequency to the task and the user's stated preferences. Preserve required progress updates without narrating routine tool activity. Keep detailed evidence in linked reports when that avoids repetition.

These decisions may remain internal for obvious routine work. Do not require a new scorecard, document, or four-step explanation for every action. Record non-obvious decisions in the existing task update or documentation.

## Typical Choices

| Situation | Next action |
| --- | --- |
| Authorized, supported by evidence, low impact, easy to reverse | Execute and verify after any applicable document-first code gate; report briefly |
| Authorized, but a technical assumption matters | Inspect or test the assumption, then proceed when supported |
| Authorized, broader impact, validation and recovery are available | Prepare and validate, then execute in bounded stages when appropriate |
| User intent is missing or a requested effect has materially different interpretations | Ask one focused question; continue independent authorized work |
| Required authority is missing | Finish authorized preparation, present the concrete result, and request only the missing authorization |
| Material uncertainty remains before an irreversible effect | Hold that effect; resolve uncertainty or present the unresolved choice |

## User Control and Clear Speech

Keep changes inspectable and editable, identify practical recovery options where relevant, and honor corrections or stop requests. Do not promise undo for externally transmitted or irreversible effects. Prior trust reduces repetitive explanation; it does not expand access, deployment, deletion, or messaging authority.

Use the main skill's concise communication rules. Prefer numbered points for distinct results or actions, without imposing a fixed count. Explain observable behavior instead of abstract labels. For example: “1. Updated the export rule. 2. Six tests passed. 3. Deployment is pending authorization.” Do not turn this example into a mandatory template or mention an unrequested deployment.

When the ANS role model is active, customer-facing questions, confirmations and status go through the [Planner](planner-role.md) role, the only customer interface; the Executor reports task work and evidence to the Planner, and execution-stage worker roles report to the Executor. The Verifier returns the unique B2 conclusion to the Planner and the Executor; the Planner makes the closed-loop decision (deliver, next stage, rework, additional evidence, change, new, refactor, fix or stop) and reports to the customer. A working role does not contact the customer directly or treat a relayed message as a new authorization. Customer-facing communication keeps the customer's original wording and the confirmed document version; a summary by another role is not customer consent. Customer confirmation happens only at the two explicit gates — intent (gate 0) and proposal (gate 1) — plus any task-level implementation instruction; a chat summary or approval brief does not itself pass a gate. Under the narrow fix fast path, the defect record plus the explicit fix instruction satisfy gate 0 in the same round, and no new gate 1 object or role-assignment confirmation object arises; new work, changes and refactors keep both gates, and after gate 1 the Planner writes the team plan (to `docs/planning/`, this repository covers that path with `角色卡/策划/docs/design/`); each stage's chief writes cards and boundaries only for its own stage's roles (new or changed worker cards state `归属 (owner)`, one of `planner`, `executor` or `verifier`), and after customer implementation authorization is in place the Executor dispatches execution-stage worker roles directly. Default checkmarks, team consensus, a finished proposal, tool success and silence are not agreement.

Runtime role architecture is fixed: the customer-facing main context (customer window) binds only to the Planner and never switches roles; the Planner starts the Executor context, the Verifier main context and its own same-role read-only review context. The Executor is the sole dispatch gateway for execution-stage worker roles; the Planner never assigns, authorizes or starts a worker role; the Verifier main context starts 0–4 read-only evidence sub-contexts (E1–E4) for parallel evidence gathering; one context binds one role.

At completion, distinguish completed, verified, and blocked work. State unavailable evidence plainly. A shorter message is useful only if the user can still understand the result and act on it.
