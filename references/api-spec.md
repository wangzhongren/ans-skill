# API Specification Format

The leader maintains [product and architecture plans](planning-role.md) and [technical contracts](project-role.md). Each member documents actual exports, compatibility and evidence in its `api-spec.md`, including any assigned shared components. Assembly checks both the design and the reports against the implementation.

## Applicability

Require a root `api-spec.md` for actual code capabilities exported to other roles, shared capabilities (including `common/shared/`), or assembly interfaces. Role names alone do not decide applicability. A pure planning, scheduling, test or acceptance role without such interfaces can declare `apiSpec: not-applicable`, with a nonempty, verifiable `apiSpecReason` in the existing configuration's role registration. Do not create fictitious exports or unused Provider/Service layers to satisfy a template.

For `apiSpec: required`, include the role's exact root API path in `requiredWorkDocuments` and explicitly cover it in actual boundary Section 1. Members check applicability and the leader prepares registration. This list checks permission coverage only, never grants writes. Both required and non-applicable decisions need an actual responsibility reason. A proposed interface and pending tests remain marked as proposed/pending. Collaboration handoffs without program interfaces belong in functional-description, which remains a default work document. See [bootstrap](bootstrap-workflow.md) and [task operations](task-operations.md).

## Template

Use the project's actual programming language and naming conventions. Replace the illustrative descriptions with real signatures and paths; do not invent an exported class or function.

```markdown
# API Specification: <Role name>

## Design Reference
- Canonical integration document, contract ID/revision, and acceptance reference.
- Implementation status and unresolved deviations; a proposed API is not a completed export.

## Exports
- Declared public entry path, operation/signature, input/output types, and allowed caller layer.
- Error behavior, relevant lifecycle guarantees, and implementation readiness.

## Dependencies
- Required capability/contract, its owning role, entry path, and readiness/version.
- Shared Model contracts as read-only references; identify their primary owner.

## Public Types
- Supported types exposed through the declared public entry or shared Model API.
- Do not require consumers to import private abstract or implementation files.

## Assembly Notes
1. Identify the wiring file's architectural layer and authorized owner.
2. Describe how that file obtains only its immediately lower-layer capability.
3. State required initialization order and resource ownership.
4. Describe readiness, shutdown, and failure propagation through adjacent layers.

## Verification
- Relevant contract/integration test commands and current results or pending checks.
```

A game project's Pipeline may register steps in a game loop, but that is a project-specific example, not a universal startup contract. Likewise, `.ts` signatures or any specific framework API are examples only.

## Rules

- Members document their own interfaces. The leader owns shared design decisions and coordinates any affected modules or boundary changes. Technical implementation details remain with the appointed owner.
- Assembly reads only the participating API specifications before dependent wiring; access to a specification does not permit cross-layer imports.
- Incomplete implementations or stale tests must be marked explicitly. Update affected consumers and invalidate evidence when contracts change.

## See also

- [Role card](role-card.md)
- [Application assembly](built-in-assembly.md)
