# 测试功能导航

[角色卡](role-card.md) · [职责与交接](functional-description.md) · [模块清单](member.json) · [角色边界](boundary.md)

这里按测试场景组织功能点。被测行为由[任务工具](../任务工具/feature-map.md)等实现组员维护，通用规则见[项目法案](../../references/project-rules.md)和[工作备忘录](../../references/role-memo.md)。

按 `roleId / moduleId / featureId` 定位功能。核心文件表列出关键入口和职责，依赖仅供查阅。修改范围以模块文件写集、角色边界、项目授权和本次指派的交集为准。

<a id="cli"></a>

## 任务 CLI 集成验证 `cli`

`FLOW-CLI` 用集成场景验证任务命令、工作台、组长授权和返工复验行为。 · 准备隔离项目 → 执行命令 → 核对状态和证据

| 功能点 | 流程标识、说明与主要步骤 |
| --- | --- |
| [验证角色授权与派发](../../scripts/tests/test_role_authority_flow.py) `authorization` | `FLOW-CLI-AUTHORIZATION` 覆盖配置、凭证与版本校验，确认越权指派会被拒绝。 · 准备角色和凭证 → 提交指派 → 检查放行与拒绝 |
| [验证执行、报告和复验](../../scripts/tests/test_role_authority_flow.py) `lifecycle` | `FLOW-CLI-LIFECYCLE` 核对任务执行、报告、依赖放行和返工时旧证据失效的行为。 · 执行依赖节点 → 提交报告并触发返工 → 检查复验状态 |
| [验证工作台与页面管理](../../scripts/tests/test_workspace_cli.py) `workspace` | `FLOW-CLI-WORKSPACE` 通过真实命令验证五个内置页、自定义内容、访问限制与数据来源。 · 准备隔离项目 → 调用工作台命令 → 核对输出和边界 |

<!-- ANS-CORE-FILES -->
**功能点核心文件表**

| 功能点 | 核心文件 | 函数或章节 | 职责 | 类型 |
| --- | --- | --- | --- | --- |
| 验证角色授权与派发 | [`scripts/tests/test_role_authority_flow.py`](../../scripts/tests/test_role_authority_flow.py) | `test_init_does_not_mint_acceptance_and_rejects_override_or_equal_secret` | 验证组长与验收凭证分离 | 测试 |
| 验证角色授权与派发 | [`scripts/tests/test_role_authority_flow.py`](../../scripts/tests/test_role_authority_flow.py) | `test_credentials_are_not_role_names_scopes_or_project_keys` | 验证角色名、写集和项目密钥不能代替任务凭证 | 测试 |
| 验证角色授权与派发 | [`scripts/task_ops.py`](../../scripts/task_ops.py) | `authenticate` | 定位被测的组员身份校验 | 只读依赖 |
| 验证角色授权与派发 | [`scripts/tests/test_role_authority_flow.py`](../../scripts/tests/test_role_authority_flow.py) | `test_agent_creation_and_rework` | 核对首次派发与返工复用原智能体 | 测试 |
| 验证角色授权与派发 | [`scripts/tests/test_role_authority_flow.py`](../../scripts/tests/test_role_authority_flow.py) | `test_consent_is_per_attempt_on_reuse` | 核对授权只适用于当前执行者和批次 | 测试 |
| 验证执行、报告和复验 | [`scripts/tests/test_role_authority_flow.py`](../../scripts/tests/test_role_authority_flow.py) | `test_real_developer_builder_test_flow_and_event_producers` | 验证开发、装配、测试和报告的执行者 | 测试 |
| 验证执行、报告和复验 | [`scripts/tests/test_role_authority_flow.py`](../../scripts/tests/test_role_authority_flow.py) | `test_needs_work_cannot_be_bypassed_without_stop_and_retry` | 核对返工后的停止和重试要求 | 测试 |
| 验证执行、报告和复验 | [`scripts/tests/test_role_authority_flow.py`](../../scripts/tests/test_role_authority_flow.py) | `test_revision_invalidates_preflight_and_cannot_delete_dependencies_to_bypass` | 核对版本修订后的依赖和重新预检 | 测试 |
| 验证执行、报告和复验 | [`scripts/task_ops.py`](../../scripts/task_ops.py) | `operate` | 定位受测命令和任务状态转换 | 只读依赖 |
| 验证执行、报告和复验 | [`scripts/tests/test_role_authority_flow.py`](../../scripts/tests/test_role_authority_flow.py) | `test_cross_task_fifo_and_release` | 跨任务验证等待顺序和队首释放 | 测试 |
| 验证执行、报告和复验 | [`scripts/tests/test_role_authority_flow.py`](../../scripts/tests/test_role_authority_flow.py) | `test_expired_worker_is_revoked_and_context_restored` | 验证旧凭证撤销和新实例的上下文恢复 | 测试 |
| 验证工作台与页面管理 | [`scripts/tests/test_workspace_cli.py`](../../scripts/tests/test_workspace_cli.py) | `test_offline_build_and_open` | 核对内置页面、离线入口和打开流程 | 测试 |
| 验证工作台与页面管理 | [`scripts/tests/test_workspace_cli.py`](../../scripts/tests/test_workspace_cli.py) | `test_page_lifecycle_and_menu` | 创建、更新和移除页面并确认菜单顺序 | 测试 |
| 验证工作台与页面管理 | [`scripts/tests/test_workspace_cli.py`](../../scripts/tests/test_workspace_cli.py) | `test_leader_authorization_and_page_boundaries` | 核对身份、内置页与路径限制 | 测试 |
| 验证工作台与页面管理 | [`scripts/tests/test_workspace_cli.py`](../../scripts/tests/test_workspace_cli.py) | `test_task_activity_queue_briefing_and_audit` | 核对占用、队列、白板和审计数据 | 测试 |
| 验证工作台与页面管理 | [`scripts/tests/test_workspace_cli.py`](../../scripts/tests/test_workspace_cli.py) | `test_damaged_task_and_data_isolation` | 检查异常记录和敏感数据隔离 | 测试 |
| 验证工作台与页面管理 | [`scripts/tests/test_workspace_cli.py`](../../scripts/tests/test_workspace_cli.py) | `test_workspace_respects_a_previously_reserved_task_file` | 保护已在任务中预留的文件 | 测试 |
<!-- ANS-CORE-FILES-END -->

**模块文件写集**

- [`scripts/tests/test_role_authority_flow.py`](../../scripts/tests/test_role_authority_flow.py)
- [`scripts/tests/test_workspace_cli.py`](../../scripts/tests/test_workspace_cli.py)

<a id="regression"></a>

## 回归计划与结果记录 `regression`

`FLOW-REGRESSION` 根据变更风险选择回归场景，记录可复现结果和未覆盖范围。 · 界定影响范围 → 执行回归 → 交付验证记录

| 功能点 | 流程标识、说明与主要步骤 |
| --- | --- |
| [选择回归场景](docs/validation/regression.md) `coverage` | `FLOW-REGRESSION-COVERAGE` 从用户行为、模块交接和风险中选出正常路径与应拒绝的操作。 · 分析变更 → 识别风险 → 列出回归场景 |
| [记录复现与未测范围](docs/validation/regression.md) `results` | `FLOW-REGRESSION-RESULTS` 关联候选版本、命令、实际结果和阻塞原因，供验收组员复核。 · 绑定候选版本 → 记录执行结果 → 标明阻塞与未测项 |

<!-- ANS-CORE-FILES -->
**功能点核心文件表**

| 功能点 | 核心文件 | 函数或章节 | 职责 | 类型 |
| --- | --- | --- | --- | --- |
| 选择回归场景 | [`角色卡/测试/docs/validation/regression.md`](docs/validation/regression.md) | `检查范围` | 列出迁移、跨模块写入、身份和证据失效场景 | 入口 |
| 选择回归场景 | [`references/testing.md`](../../references/testing.md) | `Risk-Based Verification and Change Packages` | 按风险确定额外测试范围 | 只读依赖 |
| 记录复现与未测范围 | [`角色卡/测试/docs/validation/regression.md`](docs/validation/regression.md) | `记录要求` | 列明候选版本、运行环境、输出和阻塞原因 | 入口 |
| 记录复现与未测范围 | [`角色卡/测试/functional-description.md`](functional-description.md) | `测试职责与交接` | 明确原始输出、未测范围和复测记录交给谁 | 文档 |
| 记录复现与未测范围 | [`references/evidence.md`](../../references/evidence.md) | `What counts as evidence` | 对照原始证据的记录要求 | 只读依赖 |
<!-- ANS-CORE-FILES-END -->

**模块文件写集**

- [`角色卡/测试/docs/validation/regression.md`](docs/validation/regression.md)
- [`角色卡/测试/feature-map.md`](feature-map.md)
- [`角色卡/测试/functional-description.md`](functional-description.md)
- [`角色卡/测试/memo.md`](memo.md)

## 历史参考

[CLI 独立验证](docs/change/2026-10-19_change_role-authority-split-validation.md) · [工作流复测](docs/change/2026-10-20_change_workflow-fixes-validation.md)

- [分权方案](../../docs/design/2026-10-19_design_role-authority-split.md)与[分权功能说明](../技能规范/docs/feature/role-authority-split.md)
- [原版工程法案](../../docs/history/project-rules-v4.md)、[法案与备忘录说明](../技能规范/docs/feature/project-rules-memo.md)、[变更记录](../技能规范/docs/change/2026-10-10_change_project-rules-memo.md)与[验证设计](docs/design/2026-10-10_design_project-rules-memo-validation.md)

保留原始版本与证据。带日期的历史材料不在本次模块写集内。
