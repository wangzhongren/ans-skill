# ANS 开发技能

系统只有**组长、组员**两层。组长负责与用户沟通、设计架构方案、调用工具招募组员、拆分任务和调度。组员有自己的角色名称、稳定编号和工作范围。测试、装配、验收都可以是组员的专业分工。一个上下文固定一种身份。

组长兼任策划、统筹调度与项目管理，维护实现架构、工程法案、角色资料、项目文档及受限基础配置。调用[人事工具](references/team-formation.md)调整或归档组员、维护功能点与移交模块。组长只能读取源码和测试，禁止自授执行权限、直接修改程序或改写独立证据。宿主负责隔离直接写入。

## 项目工作台

用户要求“打开工作台”时，组长在技能目录运行 `python scripts/task_ops.py --root <项目目录> open-workspace`。打开某一页用 `open-page --request -`，指定 `pageId`。五个内置页分别为项目地图 `project-map`、需求白板 `whiteboard`、团队成员 `members`、任务看板 `tasks` 和审计报告 `audit`。只更新离线快照用 `build-workspace`。打开失败时提供返回的本地链接。

组长用 `list-pages` 查菜单，按[工作台指南](references/workspace.md)使用 `create-page`、`update-page`、`update-page-data`、`update-menu` 和 `remove-page` 管理自定义展示。通过私密标准输入提交 `leaderToken`。自定义 HTML 只在隔离页面中运行。查看白板与登记讲解是两个独立步骤。

## 项目审计

需要独立地图时，组长从技能目录运行 `python scripts/task_ops.py --root <项目目录> open-project-map`，刷新地图并调用默认浏览器。若 `opened` 为 `false`，把返回的本地链接交给用户。只生成页面时用 `project-map`，只读核对用 `project-map --check`。无需初始化团队，检查结果不改变权限。见[项目地图与审计](references/team-formation.md#项目地图与审计)。

创建或维护角色卡时，在 `member.json` 中为模块和每个功能点分别填写用途与结果 `description`、项目内唯一的流程标识 `flowId` 和有序步骤 `flow`。改名或移交时保留流程标识。详见[组员清单示例](references/team-formation.md#创建组员)。

给每个功能点登记[核心文件表](references/team-formation.md#功能点核心文件表) `coreFiles`，列出路径、类型、职责及实际函数或章节。引用其他模块的文件时用 `dependency` 标明只读依赖。派发前从文件反查关联功能，核对改动影响。用 `update-feature` 维护清单，变更后刷新地图。表内引用不授予写权。

## 组长怎样开始

**派人前必须用白板向客户讲解。** 先用客户的场景说明现状、问题和影响，再展示改动方案或设计方案、关键步骤、异常处理和验收条件。向客户展示白板并实际讲解，记录可追溯的沟通出处。适用于新建、变更、重构、快速修复及宿主直接指派的工作。不得只发链接、打开本地页面或自行填写虚构的讲解记录。每个任务版本用 [`open-whiteboard` 与 `record-briefing`](references/whiteboard.md) 绑定本次讲解。白板或方案有变动时重新讲解。客户确认与实施授权仍单独核对。

1. 明确目标、约束、现状与验收条件。保留已有的有效授权。新建、变更和重构按[工作流程](references/workflow.md)确认意图与方案，已明确的小修复按原有快速通道处理。组长直接负责需求、调研、产品和架构方案。
2. 在技能仓库运行 `python scripts/task_ops.py --root <项目目录> list-members`。先复用能负责该功能的组员。缺少能力时按[招募说明](references/team-formation.md)初始化组长凭证并用 `create-member` 创建组员。建卡只登记职责。
3. 将每个任务节点分给**一个组员的一个模块下的一个功能点**。核对写集、依赖、检查命令和现有权限。跨模块改动拆成多个节点，跨组员的公共接口先确定契约。收到实施授权后按[任务工具](references/task-operations.md)派发。
4. **一个项目内，一个组员绑定一个长期智能体。** 每次派工、返工或补测前查[绑定和队列](references/task-operations.md#长期智能体与队列)，用宿主工具按原 ID 续接。上一轮对话结束后也要复用。跨任务、跨模块遇忙按顺序排队，释放后由组长取队首重新校验并派发。
5. 无绑定才首次创建。只有确认原智能体失效且已停止，才能撤销旧指派，按交接资料恢复上下文并换绑。宿主直接派工也遵守[复用步骤](references/group-leadership.md#复用组员智能体)。由独立组员核对结果，向用户说明已验证的行为与缺口。

## 组员怎样接手

读取[角色卡](references/role-card.md)、`boundary.md` 第 1 节、存在时的 `member.json`、功能导航、任务要求和项目约束。核对派发的版本、模块、功能点、文件和检查项。

```text
组长
├── 工单开发（组员，roleId=tickets）
│   ├── 草稿模块，写集 [src/save.py, src/load.py]
│   │   ├── 保存草稿
│   │   └── 打开草稿
│   └── 发布模块，写集 [src/post.py]
│       └── 提交工单
└── 质量验证（组员，roleId=qa）
    └── 回归模块，写集 [test/tickets/regression.py]
        └── 提交后校验
```

任务可写文件取角色边界、模块写集、项目配置与本次任务写集的交集。上例中的“保存草稿”只派发 `src/save.py` 时，同模块的 `src/load.py` 和发布模块的 `src/post.py` 都不能修改。组员遇到范围外工作交回组长，不能自行招募、转派或扩权。完成后更新已获准的[功能说明](references/feature-point.md)，报告变更、检查命令、实际结果和未测范围。

## 代码框架保持不变

`Interface → Pipeline → Service → Provider`，Model 供各层共享。入口、流程、业务规则和外部资源按已有[五层约定](references/architecture.md)协作。一个组员、一个模块都能跨层。沿用既有目录与 common 归属，无需为每个模块搬文件或创建五套代码。

## 旧项目

已有角色卡、编号、组别、功能导航、边界和未模块化任务继续使用。旧卡名称优先使用已配置的 `roleName`，缺失时读卡片标题或目录名。旧卡中关于沟通、策划、人事、统筹、项目管理的独立管理指令均归组长办理，专业职责和文件边界保留。选择模块化时按[迁移说明](references/role-card.md#已有角色)处理。
