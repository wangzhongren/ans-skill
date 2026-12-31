# 测试功能导航

[角色卡](role-card.md) · [职责与交接](functional-description.md) · [模块清单](member.json) · [角色边界](boundary.md)

这里按测试场景组织功能点。被测行为由[任务工具](../任务工具/feature-map.md)等实现组员维护，通用规则见[项目法案](../../references/project-rules.md)和[工作备忘录](../../references/role-memo.md)。

按 `roleId / moduleId / featureId` 定位工作。表中链接指向主要工作文件。每个模块下列出的文件是该模块写集的上限，实际修改还须符合项目配置与当次指派。

<a id="cli"></a>

## 任务 CLI 集成验证 `cli`

`FLOW-CLI` 用集成场景验证任务命令的授权、执行、返工和复验行为。 · 准备隔离项目 → 执行命令 → 核对状态和证据

| 功能点 | 流程标识、说明与主要步骤 |
| --- | --- |
| [验证角色授权与派发](../../scripts/tests/test_role_authority_flow.py) `authorization` | `FLOW-CLI-AUTHORIZATION` 覆盖配置、凭证与版本校验，确认越权指派会被拒绝。 · 准备角色和凭证 → 提交指派 → 检查放行与拒绝 |
| [验证执行、报告和复验](../../scripts/tests/test_role_authority_flow.py) `lifecycle` | `FLOW-CLI-LIFECYCLE` 核对任务执行、报告、依赖放行和返工时旧证据失效的行为。 · 执行依赖节点 → 提交报告并触发返工 → 检查复验状态 |

**模块文件写集**

- [`scripts/tests/test_role_authority_flow.py`](../../scripts/tests/test_role_authority_flow.py)

<a id="regression"></a>

## 回归计划与结果记录 `regression`

`FLOW-REGRESSION` 根据变更风险选择回归场景，记录可复现结果和未覆盖范围。 · 界定影响范围 → 执行回归 → 交付验证记录

| 功能点 | 流程标识、说明与主要步骤 |
| --- | --- |
| [选择回归场景](docs/validation/regression.md) `coverage` | `FLOW-REGRESSION-COVERAGE` 从用户行为、模块交接和风险中选出正常路径与应拒绝的操作。 · 分析变更 → 识别风险 → 列出回归场景 |
| [记录复现与未测范围](docs/validation/regression.md) `results` | `FLOW-REGRESSION-RESULTS` 关联候选版本、命令、实际结果和阻塞原因，供验收组员复核。 · 绑定候选版本 → 记录执行结果 → 标明阻塞与未测项 |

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
