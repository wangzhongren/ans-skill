# 角色边界与模块写集

`boundary.md` 第 1 节列出组员可负责的最大范围。模块必须有精确的 `writeSet`，只能缩小该范围。文件归属由组长核定。模块为一组相关功能点服务，可以跨越原有代码层。

```text
任务 writeSet ⊆ 指定模块 writeSet ∩ 组员边界 Section 1 ∩ 项目 writeFiles
```

例如草稿模块的写集为 `src/save.py` 和 `src/load.py`。派发保存操作时可只列 `src/save.py`。发布模块即使属于同一组员，也不允许在本节点改写它的 `src/post.py`。功能点描述业务行为，不增加写权。每个目标文件都有且只有一个负责模块。组长按依赖拆分跨模块节点，读集允许重叠。

功能点的 [`coreFiles`](team-formation.md#功能点核心文件表) 记录实现位置和只读依赖。普通行的精确路径须在本模块 `writeSet` 中。引用外部模块的路径只能标为 `dependency`。多处引用同一文件时仍由一个模块维护。核心文件表不会增加任务权限，也不会自动把任务范围缩至表内文件。若需修改依赖，交给文件所属模块另行处理。

`member.json` 的[结构与示例](team-formation.md)适用于新增或已迁移的组员。组长创建或维护第 1 节及同名 YAML，保留旧卡和已批准的目录规则。旧项目没有清单时继续按第 1 节、配置与任务三者校验。

## Same-Name YAML Copy

When the team leader creates or adjusts a boundary, it creates or updates a YAML copy beside it with the same basename and `.yaml` extension, for example `boundary.md` and `boundary.yaml`, in the same delivery. Existing boundaries receive a copy at their next authorized the team leader maintenance; do not batch-migrate old examples. Markdown is the only maintained and authorized source. YAML is a synchronized copy for readers that need structured data; it is not a second permission source. Do not create YAML copies for other Markdown documents just because they are structured or contain tables.

Use this small structure:

```yaml
source: boundary.md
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

`notes` is an ordered list of the boundary source's non-table statements that affect permission, scope, or precedence. Preserve their original wording and order rather than summarizing them. This includes statements before the table, such as the role's overall scope, and after the table, such as default read-only rules, conditional-entry limits, ownership restrictions, or override precedence. Include the built-in leader reference's role scope and responsibilities there. Do not use notes to add a grant that the Markdown does not contain.

When the Markdown and YAML differ, the mismatch must be fixed in the corresponding leader-maintained artifact before the pair is accepted. Existing authorized work continues to use the Markdown boundary. A YAML mismatch never widens access or blocks an already authorized task. `task_ops` currently reads Markdown; do not claim it reads or enforces this YAML. This documentation rule does not add a parser, CLI, configuration system, or program-level permission check.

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
| Conditional directory | `角色卡/<role>/docs/` | Member-owned design, change and fix history |

**Files not listed in or covered by an accepted directory in Section 1 are read-only by default.** To mutate an uncovered file, the AI must first propose updating Section 1 — a change subject to the same evidence and acceptance gates as code changes. Directory entries use explicit project-relative paths and responsibilities, not a blanket `src/` or `common/` grant. Ownership must not overlap, including a file grant inside another role's directory.

The leader owns the project design documents and designates one implementation member to maintain `common/shared/`, its tests and its [shared-component catalog](shared-directories.md).

New role boundaries use feature-map and existing docs scopes; do not require architecture JSON or project-understanding SQLite entries. If the user explicitly works with a legacy SQLite store, any existing accepted row scope still covers only that role's rows, not schema changes or peers' records. Documents and diagrams do not grant write permissions. Legacy viewers remain opt-in and cannot expand authority.

### Role work documents and protected governance

Explicitly cover each worker role's own `feature-map.md`, `memo.md` and `functional-description.md` by exact root file paths. Include `api-spec.md` when real exported/shared capabilities or assembly interfaces make it applicable. Collaboration roles describe actual duties and document handoffs; an explicit, evidenced API non-applicability decision avoids invented code or exports. Add only actual bounded own docs scopes. These grants do not open the entire role directory. A work document also needs explicit module and task coverage when selected for a modular assignment.

The leader maintains role cards, member.json, boundaries, synchronized YAML and the root governance changelog. Other roles' roots and files, `.ans/`, task/scheduling state and custom registered governance paths stay protected from ordinary execution even if a broad common/test/docs entry would contain them. Legitimate scheduler management scopes may participate in complete ownership checks, but state still changes only through Store, never ordinary execution writeFiles. Check directory intersections across all registered actual Section 1 permissions before selecting current files, including nested role roots, protected filenames under docs and prefix-similar paths. Preserve existing exact business-source and private common/test rules.

The existing configuration's complete `roleDefinitions.requiredWorkDocuments` lists exact expected files for [read-only preflight](task-operations.md); it grants nothing and does not restrict future dated docs already covered by accepted directories. Actual task work files must additionally be precise approved writeFiles and node writeSet entries. Missing paths return to the team leader; preflight cannot edit Section 1. Markdown remains the sole authority and YAML remains its synchronized copy.

### Private abstractions

Keep private abstractions within the approved scope. For cross-role reuse, the leader assigns a shared module and an owner. Domain contracts stay in Model or their relevant layer.

### Companion file: `functional-description.md`

Each member records local implementation details in `functional-description.md` and private work notes in `memo.md`. The leader maintains `docs/project-rules.md`, `docs/architecture.md` and `docs/planning/`. New members keep current behavior and history in `docs/feature/<moduleId>/<featureId>.md`. See [feature-point.md](feature-point.md).

## Leader responsibilities

The leader can maintain project documentation, basic settings and role governance through [team operations](team-formation.md). The leader has read-only access to source, tests and build scripts, including shared code, regardless of configuration.

- Layer business source remains listed by exact file. The exception is an explicitly owned `common/<role-id>/` or project-owned `common/shared/` subtree. Dedicated role-owned test directories, including the fixed test role's integration/regression directory, may also be granted explicitly. Supporting and governance locations (`docs/`, role directories, the skill's own `references/`) may use bounded directory entries.
- Adding or removing files inside an accepted directory does not require a boundary rewrite. Adding a new directory scope, changing an owner or adding/removing individually listed paths requires the team leader to update Section 1. Editing the content of an already permitted file does not require a boundary rewrite. Task scope and customer-confirmed designs still apply to both forms of ownership.
- The boundary document obeys the same evidence and acceptance gates as code changes.

## See also

- [Role card](role-card.md)
- [ANS Governed Construction SKILL.md](../SKILL.md)
