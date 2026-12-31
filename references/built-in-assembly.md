# Application Assembly Role

The leader can recruit a member to own application assembly, wiring and startup checks. Use [team formation](team-formation.md) and list the exact files for this module. Existing assembly assignments remain valid.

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

Read the leader's confirmed product proposal and architecture design (in the leader's accepted scope, default `docs/planning/`), and the participating roles' current `api-spec.md` files, to understand exports, dependency requirements, and lifecycle contracts. Read the leader's implementation design and technical contracts in `docs/architecture.md`. Read source when specifications are incomplete or verification requires it. Ownership documents may be inspected for routing; they do not grant this role mutation authority over another role's files.

Role ownership and architectural call authority are independent. The assembly role may own several wiring files, but each file can import or construct only capabilities allowed by its own layer:

```text
root startup entry -> Interface startup/lifecycle API
Interface wiring   -> Pipeline
Pipeline wiring    -> Service public entry
Service wiring     -> Provider public entry
Model              -> globally shared, without upward operational dependencies
```

The entry holds an Interface lifecycle handle, not Service or Provider objects. No central factory may import all layers to bypass these rules. Reading every relevant API specification is not permission for main to call every API. Cross-role scope changes return to the leader, who decides the team change and writes the plan in `docs/scheduling/` and updates the affected cards.

## Scheduling and Verification

The leader reserves early setup and final integration as separate assignments. Assembly members report candidate-specific evidence to the leader and route implementation questions to the technical owner. Their credentials allow neither dispatch nor acceptance.

1. Prepare the minimal approved build and test environment early, so capability roles can run their required tests. Dependencies need not all be known in advance; update owned configuration as verified needs emerge.
2. Wait for agreed API contracts before writing dependent wiring. Work against compatible doubles can support isolated preparation, but does not establish integration success.
3. Integrate only after participating implementations pass their gates. Unrelated roles need not finish first. Apply [dependency-aware scheduling](scheduler.md#调度循环).
4. Follow [entrypoint.md](entrypoint.md) for startup, partial-failure cleanup, repeated shutdown, import safety, and the real-start smoke test. Verify cross-layer wiring with actual implementations in an appropriate isolated environment.
5. Hand the runnable candidate and setup instructions to the [fixed test role](test-role.md), through the leader, for independent cross-role, full-flow and regression checks. Assembly smoke checks do not replace those checks. Existing accepted test ownership changes only through the leader's written team plan. Preserve existing test ownership until the handoff is approved.

## See also

- [Role card](role-card.md)
- [Leader architecture guidance](planning-role.md)
- [Leader project management](project-role.md)
- [API specification](api-spec.md)
- [Module boundary](module-boundary.md)
