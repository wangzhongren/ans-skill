# 验收功能导航

[角色卡](role-card.md) · [职责与交接](functional-description.md) · [模块清单](member.json) · [角色边界](boundary.md)

这里按标准和候选结论划分功能点。确认标准后，验收组员独立核对[测试报告](../测试/feature-map.md)和实现证据，使用专用验收接口提交判断。

按 `roleId / moduleId / featureId` 定位功能。核心文件表列出关键入口和职责，依赖仅供查阅。修改范围以模块文件写集、角色边界、项目授权和本次指派的交集为准。

<a id="criteria"></a>

## 验收基线与标准 `criteria`

`FLOW-CRITERIA` 在实施前明确本次验收的版本、范围、判断标准和证据要求。 · 确认验收对象 → 拆分标准 → 指定证据

| 功能点 | 流程标识、说明与主要步骤 |
| --- | --- |
| [确认验收对象与版本](docs/acceptance/criteria.md) `baseline` | `FLOW-CRITERIA-BASELINE` 核对需求、方案或修复基线，区分本次必需项和未选项。 · 读取确认记录 → 比对版本 → 确定验收范围 |
| [定义可核对的标准](docs/acceptance/criteria.md) `criteria` | `FLOW-CRITERIA-CRITERIA` 逐项定义预期行为、反例、必须覆盖的节点和证据类型。 · 拆分验收项 → 描述预期与反例 → 指定验证依据 |

<!-- ANS-CORE-FILES -->
**功能点核心文件表**

| 功能点 | 核心文件 | 函数或章节 | 职责 | 类型 |
| --- | --- | --- | --- | --- |
| 确认验收对象与版本 | [`角色卡/验收/docs/acceptance/criteria.md`](docs/acceptance/criteria.md) | `实施前` | 记录确认过的需求、版本、范围与非目标 | 入口 |
| 确认验收对象与版本 | [`角色卡/验收/functional-description.md`](functional-description.md) | `验收职责与交接` | 确认独立验收的输入和责任边界 | 文档 |
| 定义可核对的标准 | [`角色卡/验收/docs/acceptance/criteria.md`](docs/acceptance/criteria.md) | `逐条标准` | 逐项说明触发条件、预期与应拒绝的行为 | 入口 |
| 定义可核对的标准 | [`references/evidence.md`](../../references/evidence.md) | `Acceptance gates` | 对照各阶段验收条件 | 只读依赖 |
<!-- ANS-CORE-FILES-END -->

**模块文件写集**

- [`角色卡/验收/docs/acceptance/criteria.md`](docs/acceptance/criteria.md)
- [`角色卡/验收/functional-description.md`](functional-description.md)

<a id="verdict"></a>

## 证据复核与验收结论 `verdict`

`FLOW-VERDICT` 根据已确认标准复核候选版本和证据，给出结论与复验范围。 · 锁定候选版本 → 逐项核验证据 → 记录结论

| 功能点 | 流程标识、说明与主要步骤 |
| --- | --- |
| [复核证据与候选是否匹配](docs/acceptance/results.md) `evidence` | `FLOW-VERDICT-EVIDENCE` 核查执行环境、原始输出、依赖和未测范围能否证明当前候选的行为。 · 比对版本 → 核查原始输出 → 标记证据缺口 |
| [给出结论与复验范围](docs/acceptance/results.md) `verdict` | `FLOW-VERDICT-VERDICT` 按标准记录通过、返工或证据不足，并指出下一步需要复验的内容。 · 汇总逐项判断 → 给出结论 → 列明复验范围 |

<!-- ANS-CORE-FILES -->
**功能点核心文件表**

| 功能点 | 核心文件 | 函数或章节 | 职责 | 类型 |
| --- | --- | --- | --- | --- |
| 复核证据与候选是否匹配 | [`角色卡/验收/docs/acceptance/results.md`](docs/acceptance/results.md) | `交付时` | 关联标准、候选、实际结果和原始输出 | 入口 |
| 复核证据与候选是否匹配 | [`references/task-operations.md`](../../references/task-operations.md) | `环境证据v2：核对执行者的实际环境` | 复核运行环境和证据是否仍匹配 | 只读依赖 |
| 复核证据与候选是否匹配 | [`scripts/task_ops.py`](../../scripts/task_ops.py) | `evidence_valid` | 对照任务工具核验报告和检查日志的条件 | 只读依赖 |
| 给出结论与复验范围 | [`角色卡/验收/docs/acceptance/results.md`](docs/acceptance/results.md) | `适用条件` | 根据证据和反例判断结果，明确复验范围 | 入口 |
| 给出结论与复验范围 | [`角色卡/验收/docs/acceptance/criteria.md`](docs/acceptance/criteria.md) | `实施前` | 对照事先确定的标准和覆盖要求 | 只读依赖 |
| 给出结论与复验范围 | [`references/evidence.md`](../../references/evidence.md) | `Independent acceptance` | 核对独立判断和验收身份要求 | 只读依赖 |
<!-- ANS-CORE-FILES-END -->

**模块文件写集**

- [`角色卡/验收/docs/acceptance/results.md`](docs/acceptance/results.md)
- [`角色卡/验收/feature-map.md`](feature-map.md)
- [`角色卡/验收/memo.md`](memo.md)

## 历史参考

[分权验收标准](docs/acceptance/2026-10-19_role-authority-split-criteria.md) · [对应版本的验收结论](docs/acceptance/2026-10-19_role-authority-split-result.md)

保留原始版本与证据。带日期的历史材料不在本次模块写集内。
