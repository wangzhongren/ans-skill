# 任务工具功能导航

[角色卡](role-card.md) · [模块写集与功能点](member.json) · [职责与交接](functional-description.md) · [角色边界](boundary.md)

人事命令见[组员管理](../../references/team-formation.md)。[模块写集](../../references/module-boundary.md)在任务预检和初始化时核对。派发与独立验收分别见[任务操作](../../references/task-operations.md)和[任务工具权限与证据](docs/feature/task-authority.md)。

<a id="team"></a>

## 组员管理 `team`

`FLOW-TEAM` 核定组员职责和模块归属，维护角色资料与可修改文件范围。 · 确认分工 → 校验边界 → 更新组员资料

| 功能点 | 流程标识、说明与主要步骤 |
| --- | --- |
| [招募具名组员](../../scripts/team.py) `recruit` | `FLOW-TEAM-RECRUIT` 为新组员生成角色卡、边界、模块清单和基础目录，保留已有文件。 · 提交组员定义 → 检查重名和归属 → 创建角色目录 |
| [查看组员与模块](../../scripts/team.py) `roster` | `FLOW-TEAM-ROSTER` 列出在岗组员的模块和功能点，跳过归档卡片。 · 读取角色登记 → 筛选在岗组员 → 汇总分工 |
| [核对模块写集](../../scripts/team.py) `scope` | `FLOW-TEAM-SCOPE` 检查模块写集是否超出角色边界，核对任务选择的功能点和文件。 · 读取模块清单 → 比对边界与任务 → 放行或拒绝 |
| [更新或归档组员](../../scripts/personnel.py) `manage` | `FLOW-TEAM-MANAGE` 修改组员姓名、组别或职责，离岗时保留原始资料和归档记录。 · 选择组员 → 核对在办任务 → 更新资料或归档 |
| [维护和移交模块与功能点](../../scripts/personnel.py) `modules` | `FLOW-TEAM-MODULES` 调整模块和功能点，移交模块时同步更新双方的资料与边界。 · 提交变更 → 检查在办任务与冲突 → 同步分工 |
| [维护文档与基础配置](../../scripts/personnel.py) `documents` | `FLOW-TEAM-DOCUMENTS` 允许组长维护角色资料、文档和基础配置，拒绝写入源码和独立证据。 · 提交修改 → 核对目标与权限 → 保存或拒绝 |

**模块文件写集**

- [`scripts/team.py`](../../scripts/team.py)
- [`scripts/personnel.py`](../../scripts/personnel.py)
- [`scripts/tests/test_team.py`](../../scripts/tests/test_team.py)

<a id="tasks"></a>

## 任务执行 `tasks`

`FLOW-TASKS` 把已批准的任务分配给组员，跟踪执行版本和验收证据。 · 核对计划 → 派发节点 → 复核结果

| 功能点 | 流程标识、说明与主要步骤 |
| --- | --- |
| [按模块和功能点派发](../../scripts/task_ops.py) `dispatch` | `FLOW-TASKS-DISPATCH` 派发前核对客户白板讲解、授权、依赖和模块写集，限制本次可修改的文件。 · 核对讲解与授权 → 核对依赖和写集 → 签发指派或拒绝 |
| [核对版本和验收证据](../../scripts/task_ops.py) `acceptance` | `FLOW-TASKS-ACCEPTANCE` 检查验收身份、候选版本和执行证据是否匹配。 · 确认验收身份 → 比对候选与证据 → 记录状态或拒绝 |

**模块文件写集**

- [`scripts/task_ops.py`](../../scripts/task_ops.py)
- [`scripts/coordination_store.py`](../../scripts/coordination_store.py)
- [`scripts/tests/test_task_ops.py`](../../scripts/tests/test_task_ops.py)
- [`scripts/validate_task_flow.py`](../../scripts/validate_task_flow.py)
- [`角色卡/任务工具/feature-map.md`](feature-map.md)
- [`角色卡/任务工具/functional-description.md`](functional-description.md)
- [`角色卡/任务工具/memo.md`](memo.md)
- [`角色卡/任务工具/docs/feature/task-authority.md`](docs/feature/task-authority.md)

<a id="map"></a>

## 项目地图与审计 `map`

`FLOW-MAP` 从角色清单建立项目地图，查找功能入口、文件归属和分工问题。 · 读取角色卡 → 汇总模块与写集 → 生成地图或报告

| 功能点 | 流程标识、说明与主要步骤 |
| --- | --- |
| [打开项目地图](docs/feature/map/open.md) `open` | `FLOW-MAP-OPEN` 组长刷新项目地图并调用默认浏览器，无法启动时返回本地链接。 · 指定项目目录 → 刷新地图 → 打开页面或返回链接 |
| [浏览角色与功能地图](docs/feature/map/explore.md) `explore` | `FLOW-MAP-EXPLORE` 从组员定位到模块，查看功能说明、流程和可修改文件。 · 选择组员 → 打开模块 → 查看功能和写集 |
| [反查文件归属](docs/feature/map/ownership.md) `ownership` | `FLOW-MAP-OWNERSHIP` 按文件路径找出负责的组员和模块，标出待归属、未创建和重复认领的文件。 · 输入文件路径 → 匹配模块写集 → 显示归属或异常 |
| [审计项目分工](docs/feature/map/audit.md) `audit` | `FLOW-MAP-AUDIT` 核对在岗角色、流程标识、文件边界和功能入口，支持只读检查。 · 读取清单 → 核对边界与冲突 → 输出审计结果 |

**模块文件写集**

- [`scripts/project_map.py`](../../scripts/project_map.py)
- [`assets/project-map/index.html`](../../assets/project-map/index.html)
- [`scripts/tests/test_project_map.py`](../../scripts/tests/test_project_map.py)
- [`角色卡/任务工具/docs/feature/map/open.md`](docs/feature/map/open.md)
- [`角色卡/任务工具/docs/feature/map/explore.md`](docs/feature/map/explore.md)
- [`角色卡/任务工具/docs/feature/map/ownership.md`](docs/feature/map/ownership.md)
- [`角色卡/任务工具/docs/feature/map/audit.md`](docs/feature/map/audit.md)

<a id="whiteboard"></a>

## 需求白板 `whiteboard`

`FLOW-BOARD` 组长派人前向客户讲清问题和方案，记录当前版本的讲解依据。 · 准备白板 → 向客户讲解 → 登记讲解记录

| 功能点 | 流程标识、说明与主要步骤 |
| --- | --- |
| [准备需求白板](../../references/whiteboard.md#准备内容) `prepare` | `FLOW-BOARD-PREPARE` 整理客户遇到的问题、改动或设计方案、操作步骤和验收条件。 · 说明问题 → 写明方案 → 生成白板 |
| [向客户讲解方案](../../references/whiteboard.md#讲解当前版本) `present` | `FLOW-BOARD-PRESENT` 在白板上分步展示方案和异常情况，圈画重点并记录讨论意见。 · 展示问题 → 演示方案 → 记录反馈 |
| [核对派发前的讲解记录](../../references/whiteboard.md#登记与派发) `record` | `FLOW-BOARD-RECORD` 绑定沟通出处、任务版本与白板摘要，阻止缺失或过期的讲解记录用于派发。 · 登记讲解出处 → 对照计划和白板 → 放行或拒绝派发 |

**模块文件写集**

- [`scripts/whiteboard.py`](../../scripts/whiteboard.py)
- [`assets/whiteboard/index.html`](../../assets/whiteboard/index.html)
- [`scripts/tests/test_whiteboard.py`](../../scripts/tests/test_whiteboard.py)
- [`references/whiteboard.md`](../../references/whiteboard.md)

## 历史参考

开发变更和证据见[分权变更记录](docs/change/2026-10-19_change_task-authority.md)。开发单测不等于固定测试或最终验收。

2026-10-19 的[固定测试报告](../测试/docs/change/2026-10-19_change_role-authority-split-validation.md)和[独立验收通过结论](../验收/docs/acceptance/2026-10-19_role-authority-split-result.md)对应当时的标准 v2 C1–C8，仅适用于该次候选。
