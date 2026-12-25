# Module Boundary Document (模块边界文档)

A module boundary document defines a module's mutation scope. It is the single source of truth for what an AI role may create or modify. A role card's `group` / `组别` is classification only and never merges or expands independent scopes. No group-lead duty grants dispatch or permission authority.

A boundary document lives inside the worker role directory as `boundary.md`. It contains **only Section 1** — the mutation whitelist. Functional description, architecture, and ownership details go in a separate companion document (`functional-description.md`). The three built-in management role references — [planner-role.md](planner-role.md), [executor-role.md](executor-role.md) and [verifier-role.md](verifier-role.md) — are the exception: they carry their default scopes and responsibilities directly and need no project boundary. Worker roles, including a project-management role created on the planner's written team plan (`docs/planning/`; in this repository `角色卡/策划/docs/design/` covers it), follow the boundary structure below, each with its own grants: implementation architecture/shared code/tests for project management, or implementation/tests for capability and assembly roles. A reusable template grants none of these paths automatically.

## Same-Name YAML Copy

When a role's stage supervisor (归属阶段上级; the planner, executor or verifier for its own stage's subordinate roles) creates or adjusts a boundary within the planner's team plan, it creates or updates a YAML copy beside it with the same basename and `.yaml` extension, for example `boundary.md` and `boundary.yaml`, in the same delivery. The planner's governance duty (规划者的治理职责) does the same for built-in governance boundary pairs under a customer-approved governance change. Existing boundaries receive a copy at their next authorized stage-supervisor maintenance; do not batch-migrate old examples. Markdown is the only maintained and authorized source. YAML is a synchronized copy for readers that need structured data; it is not a second permission source. Do not create YAML copies for other Markdown documents just because they are structured or contain tables.

Use this small structure:

```yaml
source: built-in-boundary.md
section1:
  entries:
    - type: Conditional directory
      path: references/
      purpose: Maintain reference documents for role cards and boundary doc format
      condition: Conditional entries apply only when the task explicitly calls for creating or restructuring roles.
  notes:
    - Conditional entries apply only when the task explicitly calls for creating or restructuring roles. Routine feature work does not authorize governance artifact changes.
```

`source` is the sibling Markdown filename, relative to the YAML file. `section1.entries` has exactly one item per Section 1 table row, in the same order. Preserve each row's original `type`, `path`, and `purpose` text; remove only backticks used for Markdown presentation. Keep alternatives and descriptive or placeholder paths as written. Do not split an alternative into extra entries, normalize a path into a broader directory, or otherwise widen the scope. `condition` is optional and may contain only a condition stated by the source. If a condition also appears outside the table, preserve its full original sentence in `notes` too.

`notes` is an ordered list of the boundary source's non-table statements that affect permission, scope, or precedence. Preserve their original wording and order rather than summarizing them. This includes statements before the table, such as the role's overall scope, and after the table, such as default read-only rules, conditional-entry limits, ownership restrictions, or override precedence. Include the built-in [planner governance-duty boundary](built-in-boundary.md)'s role scope and responsibilities there. Do not use notes to add a grant that the Markdown does not contain.

When the Markdown and YAML differ, the mismatch must be fixed in the corresponding stage-supervisor artifact (for built-in governance boundaries, by the planner's governance duty) before the pair is accepted. Existing authorized work continues to use the Markdown boundary. A YAML mismatch never widens access or blocks an already authorized task. `task_ops` currently reads Markdown; do not claim it reads or enforces this YAML. This documentation rule does not add a parser, CLI, configuration system, or program-level permission check.

## Structure

Follow explicit user requirements first, then repository conventions, then language/toolchain conventions. Use OS locale only as a fallback for natural-language prose; never translate identifiers or change filenames solely because of locale.

### Section 1: Modifiable files and directories

The mutation whitelist. A table listing every file or directory the AI may create or modify, tagged by type and function.

| Type | Operable path | Function |
| --- | --- | --- |
| Single file | `src/module/service.py` | Business transformation |
| Owned directory | `src/common/<role-id>/` | Only this role's private helpers and framework code |
| Owned directory | `test/<role-id>/` | This role's assigned tests and test fixtures; no production code |
| Conditional directory | `docs/` | Task-specific documentation only |
| Single file | `角色卡/<role>/feature-map.md` | Owned feature navigation; state when no system feature is owned |
| Single file | `角色卡/<role>/memo.md` | This role's continuation clues |
| Single file | `角色卡/<role>/functional-description.md` | Actual duties, handoffs and document/code locations |
| Single file, when applicable | `角色卡/<role>/api-spec.md` | Real exported/shared capability or assembly-interface report |
| Conditional directory | `角色卡/<role>/docs/feature/` | Stable feature descriptions, flowcharts and history links |
| Conditional directory | `角色卡/<role>/docs/` | Owned design/change/fix history; an established project-management role also owns its implementation-architecture document |

**Files not listed in or covered by an accepted directory in Section 1 are read-only by default.** To mutate an uncovered file, the AI must first propose updating Section 1 — a change subject to the same evidence and acceptance gates as code changes. Directory entries use explicit project-relative paths and responsibilities, not a blanket `src/` or `common/` grant. Ownership must not overlap, including a file grant inside another role's directory.

For a project-management role created on the planner's team plan, the common-code directory is `src/common/shared/`, with its corresponding test directory and its own `docs/architecture/shared-components.md` and `docs/architecture.md`; the architecture design itself remains with the Planner ([planner-role.md](planner-role.md)) in `docs/planning/`. It cannot claim every role's common directory. See [shared-directories.md](shared-directories.md).

New role boundaries use feature-map and existing docs scopes; do not require architecture JSON or project-understanding SQLite entries. If the user explicitly works with a legacy SQLite store, any existing accepted row scope still covers only that role's rows, not schema changes or peers' records. Documents and diagrams do not grant write permissions. Legacy viewers remain opt-in and cannot expand authority.

### Role work documents and protected governance

Explicitly cover each worker role's own `feature-map.md`, `memo.md` and `functional-description.md` by exact root file paths. Include `api-spec.md` when real exported/shared capabilities or assembly interfaces make it applicable. Collaboration roles describe actual duties and document handoffs; an explicit, evidenced API non-applicability decision avoids invented code or exports. Add only actual bounded own docs scopes. These grants do not open the entire role directory. The three built-in management roles have no Section 1; their role references carry the default write scopes, and each keeps `memo.md` in the default scope listed in [role-memo.md](role-memo.md); that default scope is not a Section 1 grant.

Role cards, boundaries, synchronized YAML and root governance changelog remain stage-supervisor-owned governance artifacts: each role's stage supervisor (归属阶段上级) maintains them for its own stage's subordinate roles within the planner's written team plan; built-in role definition references, the authority matrix, the built-in boundary and governance change records are maintained only by the planner's governance duty (规划者的治理职责) under customer-approved governance changes; work roles never write their own role card or boundary. Other roles' roots and files, `.ans/`, task/scheduling state and custom registered governance paths stay protected from ordinary execution even if a broad common/test/docs entry would contain them. Legitimate executor management scopes (the executor's `docs/scheduling/` records) may participate in complete ownership checks, but state still changes only through Store, never ordinary execution writeFiles. Check directory intersections across all registered actual Section 1 permissions before selecting current files, including nested role roots, protected filenames under docs and prefix-similar paths. Preserve existing exact business-source and private common/test rules.

The existing configuration's complete `roleDefinitions.requiredWorkDocuments` lists exact expected files for [read-only preflight](task-operations.md); it grants nothing and does not restrict future dated docs already covered by accepted directories. Actual task work files must additionally be precise approved writeFiles and node writeSet entries. Missing paths return to the role's stage supervisor (归属阶段上级; a change beyond the team plan's write-set limits goes to the planner to revise the team plan); preflight cannot edit Section 1 and does not parse role-card text or the `owner` field. Markdown remains the sole authority and YAML remains its synchronized copy.

### Same-role sub-contexts and work lists

The three built-in management roles have no Section 1; their reference documents carry their default write scopes. Same-role sub-contexts started by a management role main context — the planner's drafting sub-contexts (D1–D4), the planner's same-role read-only review context, and the verifier's read-only evidence sub-contexts (E1–E4) — are contexts of the same role, not roles. They need no Section 1, no project boundary document, no `归属 (owner)` field and no role card; multiple contexts of one role do not add roles.

- A drafting sub-context's write permission is narrowed by the main context from the role's default scope (or an accepted project override directory) to the exact draft file path assigned in the work list. It is not a new Section 1 path and grants no write to final proposals, the team plan, the work list, gate/authorization/customer records, task state, governance files, business code or tests. When the tool cannot restrict sub-context writes, the sub-context returns the draft body in its report and the main context persists it.
- Read-only evidence and review sub-contexts have no write path; evidence sub-contexts hold no `acceptanceToken` and follow [acceptance-parallel-evidence.md](acceptance-parallel-evidence.md).
- The boundary mechanism for work roles is unchanged: a work role writes only its accepted Section 1 ∩ approved exact `writeFiles` ∩ node `writeSet` (only narrower); its owning stage supervisor maintains its card and boundary within the team plan; no sub-context or work role writes its own role card or boundary.
- Work lists (`YYYY-MM-DD_work-list_<topic>.md`) and drafting drafts (`YYYY-MM-DD_draft_<topic>_<item>.md`) are ordinary role work documents inside the role's default scope (or accepted override directory). They do not replace Section 1, add no boundary path and grant no write authority; naming and placement follow [documentation.md](documentation.md), and the single source for delegation rules is [workflow.md: Delegation Work Lists and Parallel Subagents](workflow.md#delegation-work-lists-and-parallel-subagents).

### Private abstractions

Within its Section 1 files and accepted private common directory, a role may create helpers, utilities, and internal types without listing each symbol or new internal filename in Section 1. These are private to that role. Start local when the current task is local; a concrete cross-role reuse need goes to the executor, which arranges routing; whether an established project-management role handles it, or the team plan needs a role change, is judged by the planner in the team plan ([five-dimension judgment and decision table](planner-role.md#五维判断与决策表)). There is no mandatory minimum caller count. Domain contracts still belong to Model or their relevant layer.

### Companion file: `functional-description.md`

Role-local module notes and key code locations live in `functional-description.md`; each role's private work clues live in its own `memo.md`. Project-wide engineering constraints belong in an established project-management role's `docs/project-rules.md` and require an explicit Section 1 path; without that role, no global rules path is invented. The companion description links the feature-map rather than duplicating feature flows. An established project-management role owns the implementation-level architecture in its own `docs/architecture.md`; product and architecture design remain in `docs/planning/`. Current behavior and history navigation for each feature live in `docs/feature/<feature-id>.md`; see [feature-point.md](feature-point.md).

## Stage Supervisors and Planner Governance Duty

- Layer business source remains listed by exact file. The exception is an explicitly owned `common/<role-id>/` or project-owned `common/shared/` subtree. Dedicated role-owned test directories, including the fixed test role's integration/regression directory, may also be granted explicitly. Supporting and governance locations (`docs/`, role directories, the skill's own `references/`) may use bounded directory entries.
- Adding or removing files inside an accepted directory does not require a boundary rewrite. Adding a new directory scope, changing an owner or adding/removing individually listed paths requires the role's stage supervisor (归属阶段上级) to update Section 1 within the planner's team plan; a change beyond the team plan's write-set limits goes to the planner to revise the team plan. Built-in governance boundary pairs are updated by the planner's governance duty under a customer-approved governance change. Editing the content of an already permitted file does not require a boundary rewrite. Task scope and customer-confirmed designs still apply to both forms of ownership.
- The boundary document obeys the same evidence and acceptance gates as code changes.

## See also

- [Role card](role-card.md)
- [Planner role](planner-role.md), [Executor role](executor-role.md), [Verifier role](verifier-role.md)
- [ANS Governed Construction SKILL.md](../SKILL.md)
