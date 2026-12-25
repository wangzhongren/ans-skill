# Application Assembly Role

This reference describes how the Executor defines a project's assembly capability role when the Planner's team plan calls for one. Assembly is an executor-stage worker role (`归属 (owner): executor`): the Planner decides whether the team needs this role in the team plan written to `docs/planning/` (this repository overrides that path with `角色卡/策划/docs/design/`), under the [five-dimension judgment and decision table](planner-role.md#五维判断与决策表); the Executor creates and maintains the role card, boundary and YAML copy for this executor-stage role within the team plan's write-set ceiling and does not decide role creation itself or add roles outside the plan. The Executor dispatches this role by the team plan and its [work list](workflow.md#delegation-work-lists-and-parallel-subagents) in `docs/scheduling/` (work item, output, write set, dependencies, parallel or sequential, status; only the Executor main context updates the work list). No role writes its own role definition. The assembly role writes only the wiring files, build configuration and work documents assigned in its accepted Section 1. This is not a blanket write grant: resolve concrete paths into the project's accepted `boundary.md` Section 1. Keep the instructions below in the role card or companion description, not extra sections in a capability boundary document. A new or modified role card carries the required card-header field `归属 (owner): executor` (see [role card](role-card.md#owner-field-and-stage-ownership)).

## Files to Assign

| Responsibility | Required ownership decision |
| --- | --- |
| Application or package entry | The actual language/toolchain entry path; do not require `main.ts` or create an executable for a library |
| Layer-local assembly | Specific Interface/Pipeline wiring files where needed, with no duplicate owner |
| Build and test setup | Concrete manifest, configuration, and test-runner files needed by this project |
| Startup verification | Language-native startup and wiring smoke tests; cross-role, full-flow and regression suites belong to the fixed test role |
| Usage instructions | The actual README or startup guide path |

Do not copy generic descriptions such as "Project config files" into a whitelist as if they were exact paths. Each source or configuration file must have a resolved owner and task scope.

## Reading and Construction

Read the Planner's confirmed product proposal and architecture design (in the Planner's accepted scope, default `docs/planning/`; this repository overrides it with `角色卡/策划/docs/design/`), and the participating roles' current `api-spec.md` files, to understand exports, dependency requirements, and lifecycle contracts. When the Planner's team plan has established a project-management (technical-architecture) role, also read that role's accepted implementation designs and technical contracts under the confirmed architecture. Read source when specifications are incomplete or verification requires it. Ownership documents may be inspected for routing; they do not grant this role mutation authority over another role's files.

Role ownership and architectural call authority are independent. The assembly role may own several wiring files, but each file can import or construct only capabilities allowed by its own layer:

```text
root startup entry -> Interface startup/lifecycle API
Interface wiring   -> Pipeline
Pipeline wiring    -> Service public entry
Service wiring     -> Provider public entry
Model              -> globally shared, without upward operational dependencies
```

The entry holds an Interface lifecycle handle, not Service or Provider objects. No central factory may import all layers to bypass these rules. Reading every relevant API specification is not permission for main to call every API. Cross-role scope changes return to the Executor, who reports them to the Planner; the Planner revises the team plan in `docs/planning/` (this repository: `角色卡/策划/docs/design/`), and each stage's superior updates its own stage's role cards and boundaries. The Executor does not add roles or widen write-set ceilings outside the team plan.

## Scheduling and Verification

For coordinated work, the Executor authorizes and reserves early setup and final integration as separate stages of this role. This role reports directly to the Executor and does not schedule peers. Assembly workers never receive dispatch or acceptance credentials. Return candidate-specific evidence and dependency requests to the Executor; architecture-design questions go to the Planner, implementation-design questions go to an established project-management role, and acceptance judgments to the Verifier. Cross-role scope changes return to the Executor first: the Executor reports them to the Planner, the Planner revises the team plan in `docs/planning/`, and the Executor updates only the role cards of its own stage (executor-stage roles) named in that plan.

**Dispatch and parallel conditions.** The Executor dispatches this role through the team plan and its [delegation work lists](workflow.md#delegation-work-lists-and-parallel-subagents) in `docs/scheduling/`; each work item records output, write set, dependencies, parallel or sequential, and status, and only the Executor main context updates the work-list state. Parallel dispatch happens only when write sets are disjoint, contracts are agreed, dependencies are ready, authorization and reservation are in place, and capacity is available; otherwise items run sequentially or queue, reusing the existing capacity, per-role authorization/reservation and write-set/dependency/conflict checks without adding a fixed numeric default. Parallelism does not change write-set isolation (`boundary.md` Section 1 ∩ approved `writeFiles` ∩ node `writeSet`, narrowing only) or verification: the Verifier still makes the sole acceptance judgment from B1/B2, and this role's reports are raw evidence, not acceptance conclusions.

1. Prepare the minimal approved build and test environment early, so capability roles can run their required tests. Dependencies need not all be known in advance; update owned configuration as verified needs emerge.
2. Wait for agreed API contracts before writing dependent wiring. Work against compatible doubles can support isolated preparation, but does not establish integration success.
3. Integrate only after participating implementations pass their gates. Unrelated roles need not finish first. Apply [dependency-aware scheduling](bootstrap-workflow.md#dependency-aware-scheduling).
4. Follow [entrypoint.md](entrypoint.md) for startup, partial-failure cleanup, repeated shutdown, import safety, and the real-start smoke test. Verify cross-layer wiring with actual implementations in an appropriate isolated environment.
5. Hand the runnable candidate and setup instructions to the [fixed test role](test-role.md), through the Executor, for independent cross-role, full-flow and regression checks. Assembly smoke checks do not replace those checks. Existing accepted test ownership changes only through the Planner's written team plan, executed by the Executor for executor-stage roles; do not take over old suites silently.

## See also

- [Role card](role-card.md)
- [Planner role](planner-role.md)
- [Executor role](executor-role.md)
- [Verifier role](verifier-role.md)
- [Workflow: Delegation Work Lists and Parallel Subagents](workflow.md#delegation-work-lists-and-parallel-subagents)
- [Project management role](project-role.md)
- [API specification](api-spec.md)
- [Module boundary](module-boundary.md)
