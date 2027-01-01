# ANS 项目架构与团队分工

组长负责需求、架构、人事和调度。从[项目工作台](workspace/index.html)切换到项目地图、需求白板、团队成员、任务看板和审计报告。[独立地图](project-map.html)也可按组员列出模块，点击模块行查看功能点和文件写集。

每个模块在所属组员的 `member.json` 中声明精确的 `writeSet`。模块下的每个功能点用 [`coreFiles`](../references/team-formation.md#功能点核心文件表) 把流程关联到实际文件、函数或章节。下表的链接可同时查看核心文件表与模块写集。多个功能可引用同一文件，跨模块依赖为只读。任务只能选取所属模块写集内已获授权的文件。

地图将这两类信息分开索引。`files[].owners` 来自模块写集，用于确认谁能接手。`files[].features` 来自核心文件表，用于核对哪些功能需要复查。组长可以从 `scripts/team.py` 反查引用它的其他模块，再决定需要协调哪些组员。

| 组员 | 模块 | 模块编号 | 功能点 | 模块写集 |
| --- | --- | --- | ---: | ---: |
| [任务工具](../角色卡/任务工具/role-card.md) | 组员管理 | `team` | 6 | [3 个文件](../角色卡/任务工具/feature-map.md#team) |
| [任务工具](../角色卡/任务工具/role-card.md) | 任务执行 | `tasks` | 5 | [9 个文件](../角色卡/任务工具/feature-map.md#tasks) |
| [任务工具](../角色卡/任务工具/role-card.md) | 项目地图与审计 | `map` | 4 | [7 个文件](../角色卡/任务工具/feature-map.md#map) |
| [任务工具](../角色卡/任务工具/role-card.md) | 需求白板 | `whiteboard` | 3 | [4 个文件](../角色卡/任务工具/feature-map.md#whiteboard) |
| [任务工具](../角色卡/任务工具/role-card.md) | 工作台管理 | `workspace` | 3 | [3 个文件](../角色卡/任务工具/feature-map.md#workspace) |
| [技能规范](../角色卡/技能规范/role-card.md) | 技能入口 | `entry` | 2 | [3 个文件](../角色卡/技能规范/feature-map.md#entry) |
| [技能规范](../角色卡/技能规范/role-card.md) | 组员协作与文件边界 | `team-rules` | 3 | [8 个文件](../角色卡/技能规范/feature-map.md#team-rules) |
| [技能规范](../角色卡/技能规范/role-card.md) | 五层框架与接口规范 | `architecture` | 2 | [4 个文件](../角色卡/技能规范/feature-map.md#architecture) |
| [技能规范](../角色卡/技能规范/role-card.md) | 任务操作与验证规范 | `delivery` | 2 | [6 个文件](../角色卡/技能规范/feature-map.md#delivery) |
| [技能规范](../角色卡/技能规范/role-card.md) | 功能文档与工程记录 | `documentation` | 2 | [8 个文件](../角色卡/技能规范/feature-map.md#documentation) |
| [技能规范](../角色卡/技能规范/role-card.md) | 旧版查看工具指南 | `viewers` | 2 | [3 个文件](../角色卡/技能规范/feature-map.md#viewers) |
| [技能规范](../角色卡/技能规范/role-card.md) | 中英文介绍页 | `site` | 3 | [7 个文件](../角色卡/技能规范/feature-map.md#site) |
| [技能规范](../角色卡/技能规范/role-card.md) | 工作台界面 | `workspace-ui` | 7 | [4 个文件](../角色卡/技能规范/feature-map.md#workspace-ui) |
| [测试](../角色卡/测试/role-card.md) | 任务 CLI 集成验证 | `cli` | 3 | [2 个文件](../角色卡/测试/feature-map.md#cli) |
| [测试](../角色卡/测试/role-card.md) | 回归计划与结果记录 | `regression` | 2 | [4 个文件](../角色卡/测试/feature-map.md#regression) |
| [验收](../角色卡/验收/role-card.md) | 验收基线与标准 | `criteria` | 2 | [2 个文件](../角色卡/验收/feature-map.md#criteria) |
| [验收](../角色卡/验收/role-card.md) | 证据复核与验收结论 | `verdict` | 2 | [3 个文件](../角色卡/验收/feature-map.md#verdict) |

## 组长的工作

- 派发前在[需求白板](whiteboard.html)向客户说明问题和改动或设计方案。每个任务版本的[讲解记录](../references/whiteboard.md)与计划和白板绑定。

- 围绕用户目标组织场景、方案、技术契约与风险分析。需求与实施方案分别放在 `docs/communication/` 和 `docs/planning/`，项目决策以[工程法案](project-rules.md)为准。
- 通过 [team.py](../scripts/team.py) 读取成员和校验清单，使用 [personnel.py](../scripts/personnel.py) 处理成员变更、归属、冲突和管理文档。组长维护角色资料的权限与表中组员执行任务时的模块写集分别校验。
- 通过 [task_ops.py](../scripts/task_ops.py) 以 `schedulerRoleId=leader` 组织任务。一个执行节点对应一位组员的一个模块、一个功能点和具体写集。实施、测试、返工与交接都要核对候选及证据。验收组员使用 `acceptanceAuthority` 独立登记。
- [agent_dispatch.py](../scripts/agent_dispatch.py) 从项目任务记录查出组员的长期智能体和等待顺序。组长通过宿主续接同一个实例，释放后重新派发队首，确认实例失效才撤销并恢复。参见[调度协议](../references/task-operations.md#长期智能体与队列)。
- [coordination_store.py](../scripts/coordination_store.py) 单独写入任务记录，组长不手工改写记录或报告。命令示例见[人事工具](../references/team-formation.md)。

## 工作台的数据流

1. [任务入口](../scripts/task_ops.py)识别工作台命令。[页面管理](../scripts/workspace.py)负责核验组长凭证、处理菜单和自定义内容，并检查输出路径。
2. [快照采集](../scripts/workspace_data.py)复用项目地图的归属检查、白板的已保存内容、任务记录校验和组员派发索引。浏览器只读展示本次构建时的结果。生成工作台不会登记讲解或签发任务。
3. [页面模板](../assets/workspace/index.html)内嵌样式、交互程序和快照，支持直接从磁盘打开。[浏览器接口](../references/workspace.md#页面接口)供自定义页面读数据、请求跳转。写入由工具在项目目录内完成。

## 实现约束

保持 `Interface → Pipeline → Service → Provider` 的调用方向，由 Model 提供共享数据定义。组长负责契约和依赖设计。涉及 `src/`、`scripts/`、测试、共享代码或站点实现的变更，由持有相应写集的组员实施。

## 资料移交

原策划、统筹调度和项目管理职责已合并到组长。团队只保留上表四名组员。参见[项目文档索引](README.md)、[场景与方案复核](planning/review.md)、[依赖与写集核对](scheduling/plans/dependencies.md)和[交接记录](scheduling/plans/handoff.md)。历史材料中的分工只适用于当时的版本。
