# 技能规范功能导航

[角色卡](role-card.md) · [职责与交接](functional-description.md) · [模块清单](member.json) · [角色边界](boundary.md)

这里按使用者查阅的规范和站点行为划分功能点。涉及[组长职责](../../references/group-leadership.md)或[任务工具实现](../任务工具/feature-map.md)的变更交给对应维护人。

按 `roleId / moduleId / featureId` 定位功能。核心文件表列出关键入口和职责，依赖仅供查阅。修改范围以模块文件写集、角色边界、项目授权和本次指派的交集为准。

<a id="entry"></a>

## 技能入口 `entry`

`FLOW-ENTRY` 帮助使用者判断何时启用技能，并完成安装和首次使用。 · 确认适用场景 → 安装技能 → 进入项目

| 功能点 | 流程标识、说明与主要步骤 |
| --- | --- |
| [识别适用任务](../../SKILL.md) `route` | `FLOW-ENTRY-ROUTE` 说明哪些请求适用本技能，以及组长和组员分别需要读取的资料。 · 识别用户请求 → 确定当前职责 → 选择必读资料 |
| [引导安装与首次使用](../../README.md) `onboard` | `FLOW-ENTRY-ONBOARD` 提供中英文安装指引、首次使用示例和项目路径说明。 · 选择使用环境 → 确认项目路径 → 运行示例命令 |

<!-- ANS-CORE-FILES -->
**功能点核心文件表**

| 功能点 | 核心文件 | 函数或章节 | 职责 | 类型 |
| --- | --- | --- | --- | --- |
| 识别适用任务 | [`SKILL.md`](../../SKILL.md) | `ANS Governed Construction` | 声明技能适用范围和两层团队职责 | 入口 |
| 识别适用任务 | [`SKILL.zh.md`](../../SKILL.zh.md) | `组长怎样开始` | 引导组长核对分工、讲解方案和安排执行 | 文档 |
| 识别适用任务 | [`SKILL.zh.md`](../../SKILL.zh.md) | `组员怎样接手` | 说明组员接单要核对的资料和权限 | 文档 |
| 识别适用任务 | [`README.md`](../../README.md) | `两层团队` | 从用户视角解释组长、组员、模块和功能点 | 文档 |
| 引导安装与首次使用 | [`README.md`](../../README.md) | `安装与更新` | 提供个人安装、项目子模块与更新命令 | 入口 |
| 引导安装与首次使用 | [`README.md`](../../README.md) | `先试用` | 给出首次使用和查看项目的入口 | 文档 |
| 引导安装与首次使用 | [`SKILL.zh.md`](../../SKILL.zh.md) | `项目审计` | 说明如何打开当前项目的地图并检查分工 | 文档 |
<!-- ANS-CORE-FILES-END -->

**模块文件写集**

- [`SKILL.md`](../../SKILL.md)
- [`SKILL.zh.md`](../../SKILL.zh.md)
- [`README.md`](../../README.md)

<a id="team-rules"></a>

## 组员协作与文件边界 `team-rules`

`FLOW-TEAM-RULES` 说明如何分配模块、限定文件权限，以及何时需要跨组员协作。 · 明确分工 → 核对权限 → 约定交接

| 功能点 | 流程标识、说明与主要步骤 |
| --- | --- |
| [说明组员与模块归属](../../references/role-card.md) `ownership` | `FLOW-TEAM-RULES-OWNERSHIP` 区分组长与组员职责，说明模块、功能点和文件写集的归属。 · 识别责任组员 → 确认模块 → 列出功能和写集 |
| [说明边界与清单的交集](../../references/module-boundary.md) `boundary` | `FLOW-TEAM-RULES-BOUNDARY` 说明角色边界第 1 节、YAML 副本、模块写集和任务授权之间的关系。 · 核对角色边界 → 比对模块与配置 → 确定任务范围 |
| [说明接单、评审和返工](../../references/workflow.md) `lifecycle` | `FLOW-TEAM-RULES-LIFECYCLE` 说明四类工作的接单条件、修复通道、评审和跨组员交接规则。 · 判断工作类型 → 核对接单条件 → 评审或返工 |

<!-- ANS-CORE-FILES -->
**功能点核心文件表**

| 功能点 | 核心文件 | 函数或章节 | 职责 | 类型 |
| --- | --- | --- | --- | --- |
| 说明组员与模块归属 | [`references/role-card.md`](../../references/role-card.md) | `从角色找到功能` | 说明从卡片、清单和导航定位功能职责 | 入口 |
| 说明组员与模块归属 | [`references/bootstrap-workflow.md`](../../references/bootstrap-workflow.md) | `已有项目` | 说明已有分工如何接入新的团队工具 | 文档 |
| 说明组员与模块归属 | [`角色卡/技能规范/docs/feature/role-groups.md`](docs/feature/role-groups.md) | `当前过程` | 解释组别标签和两层协作方式 | 文档 |
| 说明边界与清单的交集 | [`references/module-boundary.md`](../../references/module-boundary.md) | `角色边界与模块写集` | 说明边界、模块、项目授权与任务写集如何取交集 | 入口 |
| 说明边界与清单的交集 | [`角色卡/技能规范/docs/feature/boundary-yaml.md`](docs/feature/boundary-yaml.md) | `实际流程` | 说明修改边界时如何同步 YAML 副本 | 文档 |
| 说明边界与清单的交集 | [`scripts/team.py`](../../scripts/team.py) | `bind_node` | 对照任务工具的模块范围检查 | 只读依赖 |
| 说明接单、评审和返工 | [`references/workflow.md`](../../references/workflow.md) | `接单与确认` | 区分工作类型与所需确认 | 入口 |
| 说明接单、评审和返工 | [`references/workflow.md`](../../references/workflow.md) | `修复快速通道` | 界定小范围修复的接单和回退条件 | 文档 |
| 说明接单、评审和返工 | [`references/meeting.md`](../../references/meeting.md) | `跨组员讨论` | 说明跨角色评审、争议和交接方式 | 文档 |
| 说明接单、评审和返工 | [`references/action-policy.md`](../../references/action-policy.md) | `Four Decisions, in Order` | 核对行动范围和执行授权 | 文档 |
<!-- ANS-CORE-FILES-END -->

**模块文件写集**

- [`references/role-card.md`](../../references/role-card.md)
- [`references/bootstrap-workflow.md`](../../references/bootstrap-workflow.md)
- [`references/module-boundary.md`](../../references/module-boundary.md)
- [`references/meeting.md`](../../references/meeting.md)
- [`references/workflow.md`](../../references/workflow.md)
- [`references/action-policy.md`](../../references/action-policy.md)
- [`角色卡/技能规范/docs/feature/role-groups.md`](docs/feature/role-groups.md)
- [`角色卡/技能规范/docs/feature/boundary-yaml.md`](docs/feature/boundary-yaml.md)

<a id="architecture"></a>

## 五层框架与接口规范 `architecture`

`FLOW-ARCHITECTURE` 约定五层框架的调用方向，以及跨模块接口和共享组件的维护责任。 · 划分职责 → 确定调用关系 → 明确接口归属

| 功能点 | 流程标识、说明与主要步骤 |
| --- | --- |
| [解释五层调用方向](../../references/architecture.md) `layers` | `FLOW-ARCHITECTURE-LAYERS` 解释入口、流程、服务和资源层的调用方向，以及共享模型的用途。 · 识别业务入口 → 追踪逐层调用 → 核对共享模型 |
| [说明接口与共享组件归属](../../references/api-spec.md) `interfaces` | `FLOW-ARCHITECTURE-INTERFACES` 为公开接口、共享目录和装配入口标明维护人及使用约定。 · 识别共享能力 → 核对接口约定 → 确认维护人 |

<!-- ANS-CORE-FILES -->
**功能点核心文件表**

| 功能点 | 核心文件 | 函数或章节 | 职责 | 类型 |
| --- | --- | --- | --- | --- |
| 解释五层调用方向 | [`references/architecture.md`](../../references/architecture.md) | `Five-Layer Source Tree` | 解释五层目录、共享模型和调用关系 | 入口 |
| 解释五层调用方向 | [`references/architecture.md`](../../references/architecture.md) | `Layer Internal Structure` | 定义各层内部的组织方式 | 文档 |
| 解释五层调用方向 | [`references/entrypoint.md`](../../references/entrypoint.md) | `Root Application Entry File` | 限定根入口的装配和启动职责 | 文档 |
| 说明接口与共享组件归属 | [`references/api-spec.md`](../../references/api-spec.md) | `Exports` | 记录对外接口、参数和调用约定 | 入口 |
| 说明接口与共享组件归属 | [`references/api-spec.md`](../../references/api-spec.md) | `Dependencies` | 登记调用方依赖和约束 | 文档 |
| 说明接口与共享组件归属 | [`references/shared-directories.md`](../../references/shared-directories.md) | `Shared-Component Document` | 规定共享组件说明和维护责任 | 文档 |
| 说明接口与共享组件归属 | [`references/architecture.md`](../../references/architecture.md) | `Shared Contract and Public-Export Rules` | 核对跨模块调用与公开导出规则 | 文档 |
<!-- ANS-CORE-FILES-END -->

**模块文件写集**

- [`references/architecture.md`](../../references/architecture.md)
- [`references/shared-directories.md`](../../references/shared-directories.md)
- [`references/api-spec.md`](../../references/api-spec.md)
- [`references/entrypoint.md`](../../references/entrypoint.md)

<a id="delivery"></a>

## 任务操作与验证规范 `delivery`

`FLOW-DELIVERY` 说明任务状态如何推进，以及测试和验收分别需要哪些证据。 · 查询任务状态 → 核对操作条件 → 检查交付证据

| 功能点 | 流程标识、说明与主要步骤 |
| --- | --- |
| [说明任务命令与状态](../../references/task-operations.md) `commands` | `FLOW-DELIVERY-COMMANDS` 说明任务命令的请求参数、依赖条件、返回结果和拒绝原因。 · 选择命令 → 核对请求与依赖 → 解读执行结果 |
| [说明测试与验收依据](../../references/evidence.md) `proof` | `FLOW-DELIVERY-PROOF` 区分技术评审、开发自测、独立测试和验收结论的证据要求。 · 确认验证环节 → 比对证据要求 → 标明缺口 |

<!-- ANS-CORE-FILES -->
**功能点核心文件表**

| 功能点 | 核心文件 | 函数或章节 | 职责 | 类型 |
| --- | --- | --- | --- | --- |
| 说明任务命令与状态 | [`references/task-operations.md`](../../references/task-operations.md) | `配置与实际命令` | 说明 CLI 请求、凭证和命令行为 | 入口 |
| 说明任务命令与状态 | [`references/task-operations.md`](../../references/task-operations.md) | `计划与依赖` | 说明可派发的节点与依赖要求 | 文档 |
| 说明任务命令与状态 | [`references/coordination.md`](../../references/coordination.md) | `Separate States from Events` | 区分任务状态和事件历史 | 文档 |
| 说明任务命令与状态 | [`scripts/task_ops.py`](../../scripts/task_ops.py) | `main` | 对照命令入口、参数和实际退出码 | 只读依赖 |
| 说明测试与验收依据 | [`references/evidence.md`](../../references/evidence.md) | `What counts as evidence` | 定义可复核的证据内容 | 入口 |
| 说明测试与验收依据 | [`references/proposal-review.md`](../../references/proposal-review.md) | `评审与处置` | 说明提案评审结论及处理方式 | 文档 |
| 说明测试与验收依据 | [`references/testing.md`](../../references/testing.md) | `Who Owns Tests` | 划分开发自测与独立测试职责 | 文档 |
| 说明测试与验收依据 | [`references/task-operations.md`](../../references/task-operations.md) | `实际检查与三种验收结论` | 区分通过、返工与证据不足 | 文档 |
<!-- ANS-CORE-FILES-END -->

**模块文件写集**

- [`references/proposal-review.md`](../../references/proposal-review.md)
- [`references/testing.md`](../../references/testing.md)
- [`references/task-operations.md`](../../references/task-operations.md)
- [`references/coordination.md`](../../references/coordination.md)
- [`references/evidence.md`](../../references/evidence.md)
- [`角色卡/技能规范/docs/feature/role-authority-split.md`](docs/feature/role-authority-split.md)

<a id="documentation"></a>

## 功能文档与工程记录 `documentation`

`FLOW-DOCUMENTATION` 组织功能说明、变更历史、工程规则和工作记录，便于追溯决策。 · 识别记录类型 → 确定维护位置 → 更新文档和链接

| 功能点 | 流程标识、说明与主要步骤 |
| --- | --- |
| [组织功能说明与变更历史](../../references/feature-point.md) `features` | `FLOW-DOCUMENTATION-FEATURES` 按模块定位功能说明，通过流程标识、核心文件表和文档链接追踪实现及变更。 · 选择模块 → 查找流程和核心文件 → 追溯历史记录 |
| [区分工程法案和工作备忘](../../references/project-rules.md) `records` | `FLOW-DOCUMENTATION-RECORDS` 区分项目法案和工作备忘的维护人、依据和更新时机。 · 判断适用范围 → 确认维护人 → 选择记录位置 |

<!-- ANS-CORE-FILES -->
**功能点核心文件表**

| 功能点 | 核心文件 | 函数或章节 | 职责 | 类型 |
| --- | --- | --- | --- | --- |
| 组织功能说明与变更历史 | [`references/feature-point.md`](../../references/feature-point.md) | `每份功能文档的顺序` | 定义用途、流程、实现定位和演变历史的顺序 | 入口 |
| 组织功能说明与变更历史 | [`references/feature-point.md`](../../references/feature-point.md) | `核心文件表` | 说明如何登记关键文件、入口和跨模块依赖 | 文档 |
| 组织功能说明与变更历史 | [`references/documentation.md`](../../references/documentation.md) | `把当前功能与历史连起来` | 规定功能索引与变更文档的相互链接 | 文档 |
| 区分工程法案和工作备忘 | [`references/project-rules.md`](../../references/project-rules.md) | `写清每条规则` | 定义项目约束的适用范围和核对方式 | 入口 |
| 区分工程法案和工作备忘 | [`references/role-memo.md`](../../references/role-memo.md) | `记录什么` | 界定组员备忘录的内容与维护时机 | 文档 |
| 区分工程法案和工作备忘 | [`角色卡/技能规范/docs/feature/project-rules-memo.md`](docs/feature/project-rules-memo.md) | `项目法案与角色备忘录支持` | 说明两类记录的分工和演变 | 文档 |
<!-- ANS-CORE-FILES-END -->

**模块文件写集**

- [`references/documentation.md`](../../references/documentation.md)
- [`references/feature-point.md`](../../references/feature-point.md)
- [`references/project-rules.md`](../../references/project-rules.md)
- [`references/role-memo.md`](../../references/role-memo.md)
- [`角色卡/技能规范/docs/feature/project-rules-memo.md`](docs/feature/project-rules-memo.md)
- [`角色卡/技能规范/feature-map.md`](feature-map.md)
- [`角色卡/技能规范/functional-description.md`](functional-description.md)
- [`角色卡/技能规范/memo.md`](memo.md)

<a id="viewers"></a>

## 旧版查看工具指南 `viewers`

`FLOW-VIEWERS` 为已有项目说明旧索引、架构查看器和仪表盘的适用条件。 · 判断资料类型 → 选择查看工具 → 核对展示限制

| 功能点 | 流程标识、说明与主要步骤 |
| --- | --- |
| [说明旧项目资料的查询与展示](../../references/project-context.md) `local` | `FLOW-VIEWERS-LOCAL` 说明本地索引、旧架构查看器与当前 Markdown 导航的查询方式。 · 识别资料来源 → 选择查询入口 → 查看项目资料 |
| [说明 Dashboard 的可选用法](../../references/dashboard.md) `dashboard` | `FLOW-VIEWERS-DASHBOARD` 说明仪表盘的同步方式、可展示内容和使用限制，不涉及后端修改。 · 核对同步条件 → 查看展示数据 → 确认使用限制 |

<!-- ANS-CORE-FILES -->
**功能点核心文件表**

| 功能点 | 核心文件 | 函数或章节 | 职责 | 类型 |
| --- | --- | --- | --- | --- |
| 说明旧项目资料的查询与展示 | [`references/project-context.md`](../../references/project-context.md) | `AI 查询和修改用同一个工具` | 提供本地索引与功能流程的查询方法 | 入口 |
| 说明旧项目资料的查询与展示 | [`references/role-architecture-viewer.md`](../../references/role-architecture-viewer.md) | `生成和打开` | 说明如何按需生成和打开旧架构查看器 | 文档 |
| 说明旧项目资料的查询与展示 | [`references/role-card.md`](../../references/role-card.md) | `从角色找到功能` | 对照当前角色卡导航和清单 | 只读依赖 |
| 说明 Dashboard 的可选用法 | [`references/dashboard.md`](../../references/dashboard.md) | `Optional Per-Project Workflow` | 说明选择仪表盘同步前需核对的条件 | 入口 |
| 说明 Dashboard 的可选用法 | [`references/dashboard.md`](../../references/dashboard.md) | `Display Behavior` | 解释仪表盘展示的角色和任务信息 | 文档 |
| 说明 Dashboard 的可选用法 | [`references/dashboard.md`](../../references/dashboard.md) | `Local Read-Only Boundary` | 界定本地仪表盘的读取范围 | 文档 |
<!-- ANS-CORE-FILES-END -->

**模块文件写集**

- [`references/project-context.md`](../../references/project-context.md)
- [`references/role-architecture-viewer.md`](../../references/role-architecture-viewer.md)
- [`references/dashboard.md`](../../references/dashboard.md)

<a id="site"></a>

## 中英文介绍页 `site`

`FLOW-SITE` 维护中英文介绍页、安装命令复制和静态站点的发布配置。 · 更新双语内容 → 检查页面交互 → 核对发布配置

| 功能点 | 流程标识、说明与主要步骤 |
| --- | --- |
| [同步双语页面和站点地图](../../site/index.html) `pages` | `FLOW-SITE-PAGES` 同步两个语言入口、安装示例和站点地图，核对布局与链接。 · 修改双语页面 → 同步站点地图 → 核对入口和链接 |
| [维护命令复制与反馈](../../site/main.js) `copy` | `FLOW-SITE-COPY` 复制安装命令并反馈结果，剪贴板不可用或脚本未运行时仍可手动复制。 · 查看安装命令 → 尝试复制 → 反馈结果或手动复制 |
| [维护静态站点发布声明](../../.github/workflows/pages.yml) `publish` | `FLOW-SITE-PUBLISH` 检查静态站点的发布内容和路径，实际发布需要另行授权。 · 检查工作流 → 核对发布目录 → 确认发布范围 |

<!-- ANS-CORE-FILES -->
**功能点核心文件表**

| 功能点 | 核心文件 | 函数或章节 | 职责 | 类型 |
| --- | --- | --- | --- | --- |
| 同步双语页面和站点地图 | [`site/index.html`](../../site/index.html) | `install` | 展示中文安装命令和更新入口 | 入口 |
| 同步双语页面和站点地图 | [`site/en/index.html`](../../site/en/index.html) | `install` | 同步英文安装说明与命令 | 入口 |
| 同步双语页面和站点地图 | [`site/style.css`](../../site/style.css) | `.install-grid` | 控制安装区在不同宽度的布局 | 实现 |
| 同步双语页面和站点地图 | [`site/sitemap.xml`](../../site/sitemap.xml) | — | 声明站点公开页面地址 | 配置 |
| 维护命令复制与反馈 | [`site/main.js`](../../site/main.js) | `[data-copy]` | 绑定复制操作，按成功或失败反馈结果 | 实现 |
| 维护命令复制与反馈 | [`site/index.html`](../../site/index.html) | `command-agents` | 提供中文页可手动选取的原始命令 | 入口 |
| 维护命令复制与反馈 | [`site/en/index.html`](../../site/en/index.html) | `command-agents` | 提供英文页可手动选取的原始命令 | 入口 |
| 维护命令复制与反馈 | [`site/style.css`](../../site/style.css) | `.copy` | 定义复制按钮样式 | 实现 |
| 维护静态站点发布声明 | [`.github/workflows/pages.yml`](../../.github/workflows/pages.yml) | `deploy` | 限制发布分支，指定站点目录和部署步骤 | 配置 |
| 维护静态站点发布声明 | [`角色卡/技能规范/docs/feature/public-landing-page.md`](docs/feature/public-landing-page.md) | `代码位置与发布流程` | 记录静态资源范围与发布流程 | 文档 |
<!-- ANS-CORE-FILES-END -->

**模块文件写集**

- [`site/index.html`](../../site/index.html)
- [`site/en/index.html`](../../site/en/index.html)
- [`site/style.css`](../../site/style.css)
- [`site/main.js`](../../site/main.js)
- [`site/sitemap.xml`](../../site/sitemap.xml)
- [`.github/workflows/pages.yml`](../../.github/workflows/pages.yml)
- [`角色卡/技能规范/docs/feature/public-landing-page.md`](docs/feature/public-landing-page.md)

## 历史参考

[旧版管理分工记录](docs/change/2026-10-22_change_five-role-model.md)

保留原始版本与证据。带日期的历史材料不在本次模块写集内。
