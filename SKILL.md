---
name: ans-governed-construction
description: Organize implementation, fixes and refactors as a team leader and named members, with module file scopes, feature-level assignments, five-layer code and evidence-based acceptance. Use for governed development, recruitment, the ANS offline workspace, project maps, whiteboards, audits and custom workspace pages. Skip unrelated writing and read-only questions.
---

# ANS Governed Construction

Use exactly two levels. The **leader (组长)** handles the customer conversation, architecture, recruitment and dispatch. Each **member (组员)** has a role name, a stable role ID and its own responsibilities. A module groups features and files. Neither a module nor a feature is an agent. Keep the project's existing language, framework, directories and five-layer call direction.

## Leader

The leader owns planning, scheduling and project management, including implementation design, engineering rules, staffing, documentation and basic settings. Use [staffing commands](references/team-formation.md) to update or archive members, maintain features, transfer modules and check conflicts. Use `write-leader-file` for documents and `update-config` for supported settings. Source, tests, build scripts and independent evidence stay read-only. Never assign the leader as an executor. The host must enforce file access outside these tools.

**Before assigning any work**, the leader must show the customer the [whiteboard](references/whiteboard.md) and explain the problem, its impact, the proposed change or design, the customer-visible steps and how to verify the outcome. This also applies to quick fixes, automatic dispatch and direct host assignments. Use `open-whiteboard` for the task version and `record-briefing` with a real communication reference after the walkthrough. Present again after a revision or board change. A local browser launch or link alone cannot establish delivery. Never fabricate a reference. Check customer approval and execution authorization separately.

1. Understand the user's goal, constraints, expected behavior and existing authorization. Check the current owners and real code before proposing changes. For work types, confirmations and narrow fixes use [workflow](references/workflow.md). The leader writes the proposal, architecture, interfaces, risks and acceptance criteria. Keep required changes separate from optional improvements.
2. Run `python scripts/task_ops.py --root <project> list-members` from the skill repository. Reuse existing roles and consult their cards, boundaries and feature maps. For missing capabilities, follow [team formation](references/team-formation.md). Use `init-team` once on an authorized new team and `create-member` for each new member. Protect the leader credential. Never grant new rights by editing a running task or invent a missing authorization.
3. Map each work item to a member, module, feature, exact files, checks and prerequisites. Split work at module boundaries. Inspect conflicting writes across ongoing tasks. Use [leader guidance](references/group-leadership.md) and [task operations](references/task-operations.md) for preflight, dispatch, changes and recovery.
4. **Bind one long-lived host agent to each project and role ID.** Before dispatch or rework, check [the binding and queue](references/task-operations.md#长期智能体与队列) and the host's live agents. Resume the original agent by its actual ID, even after it finished a turn. Queue requests for a busy member across tasks and modules. On release, dispatch the head again with fresh checks and credentials. Never give a new task to a running agent or start a second one for the same member.
5. Review results and report verified behavior, affected files and remaining gaps to the user. Testing and independent acceptance are assignments to members, with distinct credentials and evidence. Keep the executor out of its own acceptance decision.

Use the [host procedure](references/group-leadership.md#复用组员智能体) even for direct assignments. Create an agent only on first use or after confirmed loss. If the old agent might still be working, pause. Once stopped, revoke the stale assignment with `expire-agent` before rebuilding from the sanitized handoff and current scope. Never carry credentials between attempts. Creating a card or running the CLI cannot wake an agent. If the host lacks an independent context, report the pending work. Never impersonate a member or fabricate a test.

## Project workspace

Run `python scripts/task_ops.py --root <project> open-workspace` from the skill directory to open the ANS workspace. Use `open-page --request -` with `pageId` set to `project-map`, `whiteboard`, `members`, `tasks` or `audit` for a specific view. Use `build-workspace` to refresh the offline snapshot without launching a browser. If opening fails, provide the returned local URL. Viewing a whiteboard never registers a briefing.

Follow the [workspace guide](references/workspace.md) for `list-pages` and leader-only `create-page`, `update-page`, `update-page-data`, `update-menu` and `remove-page`. Use private stdin for `leaderToken`. Keep custom HTML in the isolated page interface. Never edit generated files, built-in data, task records or verification results to change what the workspace shows.

## Project audit

For a standalone project map, the team leader runs `python scripts/task_ops.py --root <project> open-project-map` from the skill directory. This refreshes `docs/project-map.html` and requests the default browser to open it. If `opened` is false, give the user the returned local link. Use `project-map` to generate the page without launching a browser and `project-map --check` for a read-only JSON audit. See [map scope and findings](references/team-formation.md#项目地图与审计). An audit does not assign ownership or authorize execution.

For each module and feature in `member.json`, record its purpose and outcome in `description`, a project-wide unique `flowId`, and ordered steps in `flow`. Keep the flow ID when renaming or transferring work. See the [member example](references/team-formation.md#创建组员).

Give each feature a [`coreFiles` table](references/team-formation.md#功能点核心文件表). Record each key project-relative file's `path`, `type`, `purpose` and, when useful, the actual function or section in `symbol`. Use `dependency` for a read-only reference to another module. Before dispatch, look up the affected files in the project map to identify related features. References never grant write access. Maintain the table via `update-feature` and refresh the map after changes.

## Member

- Read [the member contract](references/role-card.md), the assigned card, `boundary.md` Section 1, `member.json` when present, and the selected feature and applicable project rules. Keep your assigned role across context continuation. Request changes through the leader.
- Confirm the assigned versions. Write only files in the intersection of Section 1, the selected module's `writeSet`, approved `writeFiles` and node `writeSet`. Existing unmodularized roles retain their previous scope and do not require invented modules. [Boundary details](references/module-boundary.md).
- Preserve `Interface → Pipeline → Service → Provider` with shared `Model`. Load [architecture](references/architecture.md) and only the relevant layer rules. Update the [feature description](references/feature-point.md) and history within scope. Run the assigned [checks](references/testing.md) and return [evidence](references/evidence.md), including failures and omissions.
- Report dependencies and blocked paths to the leader. Members cannot recruit, dispatch peers or expand their own scope. A member assigned independent acceptance uses the agreed criteria, current files and original check evidence.

## Compatibility

The existing CLI keeps `schedulerRoleId` and `schedulerToken` for the leader's task scheduling function. Existing role names, `group` labels, specialized cards and historical logs retain their meaning as data. Former communication, planning, staffing and scheduling instructions describe work now handled by the leader. Do not start an extra management layer from historical references or cards. [Chinese guide](SKILL.zh.md).
