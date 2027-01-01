# ANS Skill

面向 Codex 和 Claude Code 的 AI 开发技能。组长直接和用户确认需求、设计架构、招募并调度组员。每位组员有角色名称，负责一组模块。每个模块列出允许修改的文件和面向用户或系统的功能点。

[中文使用指南](SKILL.zh.md) · [Skill 入口](SKILL.md) · [组长招募示例](references/team-formation.md) · [中英文介绍页](https://wangzhongren.github.io/ans-skill/)

[本仓库组长与四名组员的实际分工](docs/architecture.md) · [项目文档索引](docs/README.md) · [完整人事命令](references/team-formation.md#人员与模块变更)

## ANS 项目工作台

直接打开[本仓库的离线工作台](docs/workspace/index.html)，或在技能仓库执行下方命令。将 `.` 换成你的项目根目录即可查看其他项目。

```sh
python scripts/task_ops.py --root . open-workspace
```

| 页面 | 可查看的内容 |
| --- | --- |
| [项目地图](docs/workspace/index.html#pageId=project-map) | 从组员找到模块和功能点，按文件反查影响 |
| [需求白板](docs/workspace/index.html#pageId=whiteboard) | 讲解问题和方案，切换已保存的任务版本，圈画或导出批注 |
| [团队成员](docs/workspace/index.html#pageId=members) | 查看组员的分工、智能体绑定、当前占用与排队情况 |
| [任务看板](docs/workspace/index.html#pageId=tasks) | 按任务和节点查看进展，定位已有白板 |
| [审计报告](docs/workspace/index.html#pageId=audit) | 筛选文件归属、功能资料及任务记录问题 |

工作台使用本地快照。`build-workspace` 刷新数据，`list-pages` 查看菜单，`open-page` 直达指定页面。无需联网或启动服务。组长可以创建架构图、数据页和隔离运行的 HTML 页面，单独修改菜单或数据。详见[页面管理命令和 ANS 接口](references/workspace.md)。

## 项目地图与审计

可以直接对组长说“打开项目地图”，也可以在技能仓库执行以下命令，刷新并打开[独立项目地图](docs/project-map.html)。

```sh
python scripts/task_ops.py --root . open-project-map
```

打开目标项目的 `docs/project-map.html` 后，可以从功能找实现，也可以从文件查影响。以本仓库的[组员管理](角色卡/任务工具/feature-map.md#team)为例。

1. 按 `/` 搜索 `FLOW-TEAM-RECRUIT`，选择“招募具名组员”。在流程下方查看核心文件表，找到招募入口 `recruit`、校验函数 `validate_member` 和配套测试。
2. 点选 `scripts/team.py`，检查哪些功能使用这个文件、各自负责什么。按功能返回对应的流程和组员。
3. 在「模块写集」核对可分配范围，在「审计结果」检查缺表、越界、重复关联或待归属文件。跨模块的只读依赖不会扩大任何人的写集。

只生成页面用 `project-map`。只读检查用 `project-map --check`，输出完整 JSON。地图命令不需要组长凭证或初始化团队。详见[扫描范围与退出码](references/team-formation.md#项目地图与审计)。

## 派人前的需求白板

组长必须先用[白板](docs/whiteboard.html)向客户讲清问题和改动方案或设计方案，再指派组员。可以逐步演示、圈画、写批注，导出白板副本、讲解记录或内容 JSON。

```sh
python scripts/task_ops.py --root . open-whiteboard
```

上面打开的是讨论稿。正式任务用 `--task` 生成版本白板，讲解后通过 `record-briefing` 登记真实沟通出处。缺少记录、白板内容变化或方案改版都会阻止派发。见[组长白板操作](references/whiteboard.md)。

## 两层团队

| 身份 | 负责的事 |
| --- | --- |
| [组长](references/group-leadership.md) | 确认目标和范围，设计方案与共有契约，管理技术设计、工程约束和基础配置，创建、调整或归档组员，安排实施、测试、验收和返工，向用户交付 |
| [组员](references/role-card.md) | 以 `roleId` 和 `roleName` 标识，维护自己的模块和功能点，在任务写集内工作，提交检查结果 |

例如用户要支持“保存工单后继续编辑”。组长先确认草稿的数据和恢复行为，再检查谁维护草稿与发布。实际团队只有两层，下面的模块和功能点用于组织工作。

```text
组长
├── 工单开发 tickets
│   ├── 草稿 draft     写集 [src/save.py, src/load.py]
│   │   ├── 保存草稿 save
│   │   └── 打开草稿 load
│   └── 发布 publish   写集 [src/post.py]
│       └── 提交工单 post
└── 质量验证 qa
    └── 回归 regression   写集 [test/tickets/regression.py]
        └── 重新打开已保存草稿
```

遇到“保存草稿”的修改，组长可以只指派 `src/save.py`。若还需改打开逻辑则增加对应任务。发布文件归另一模块，即使属于同一组员也不能顺手修改。测试与独立验收由相应组员承担，保留执行者不能验收自己的约束。

## 先试用

在业务项目中可以直接提出需求。

> 使用 $ans-governed-construction，为工单设计保存和恢复草稿的方案。先检查现有组员、模块和写集。

也可以从技能仓库运行以下命令，将路径替换为业务项目的实际目录。

```sh
python scripts/task_ops.py --root <项目目录> list-members
python scripts/task_ops.py --root <项目目录> init-team
python scripts/task_ops.py --root <项目目录> create-member --request -
```

第一条命令只读取已有组员。首次启用招募时由可信操作端运行第二条命令，私下保存一次性返回的组长凭证。第三条由组长通过标准输入提交包含凭证和组员定义的 JSON。详见[可直接改用的请求及任务节点](references/team-formation.md)。

工具在 `角色卡/<roleId>/` 或已有的 `role-cards/` 下生成以下文件。

| 文件 | 用途 |
| --- | --- |
| `role-card.md` | 名称、职责与协作规则 |
| `member.json` | 按组员、模块、功能点登记分工。模块用 `writeSet` 声明文件范围，功能点用 [`coreFiles`](references/team-formation.md#功能点核心文件表) 标明关键文件、入口和职责 |
| `boundary.md`、`boundary.yaml` | 角色授权上限与结构化副本 |
| `feature-map.md`、`docs/feature/<moduleId>/<featureId>.md` | 功能导航和每个功能点的说明 |
| `functional-description.md`、`memo.md` | 职责交接与工作线索 |

`create-member` 返回配置候选片段，保留原项目的授权审核。角色登记不会修改业务源码或直接启动代理。

## 一名组员，一个长期智能体

例如工单开发正在修复草稿保存，发布功能也需要他时，组长把发布任务放入同一队列。草稿验收通过后，组长取出队首，重新核对授权，唤醒原来的开发智能体。不同组员仍可并行工作。

| 场景 | 组长操作 |
| --- | --- |
| 首次派发 | 查 `agent-status` 和宿主实例，用真实 `workerId` 绑定组员 |
| 新任务或返工 | `dispatch` 复用原智能体，每个批次签发新凭证 |
| 组员忙碌 | 按先后顺序等待。释放后根据 `nextQueued` 重派队首，可用 `cancel-queue` 撤销等待 |
| 智能体失效 | 确认停止后 `expire-agent` 撤销旧指派，按交接资料恢复上下文并绑定新实例 |

任务工具维护[绑定与队列](references/task-operations.md#长期智能体与队列)，组长通过[宿主工具](references/group-leadership.md#复用组员智能体)实际续接或创建智能体。

## 人事与文件权限

策划、统筹调度和项目管理统一归组长。使用 `update-member` 与 `remove-member` 管理在岗组员，通过模块和功能点命令维护分工。移交模块前运行 `check-conflicts`，再执行 `transfer-module`。组员离岗后保留原目录和历史资料。

组长使用 `write-leader-file` 维护文档、角色说明、`README.md` 和 `.gitignore`，使用 `update-config` 维护并发上限、方案路径和额外源码保护目录。角色定义与边界通过人事命令同步。所有源码和测试只读，工具可以登记源码路径，不会代写实现。宿主需同时限制组长的直接文件写入。详见[组长边界](references/built-in-boundary.md)。

## 从需求到交付

1. 组长确认意图与范围，提出方案、架构、契约与完成条件。按[工作流](references/workflow.md)处理新建、修复、变更和重构。用户已明确的小修复可按原有快速通道处理。
2. 组长选择、招募组员并核对归属。按组员、模块和功能点拆分节点，明确版本、精确文件、检查与依赖。派人前必须用白板向客户讲解问题和改动或设计方案，登记真实沟通出处，并核对实施授权和独立预检。
3. 组员确认版本和文件范围，实施、自测并报告。跨模块修改拆成不同节点，跨组员任务安排独立测试。
4. 验收组员依据当前版本和原始证据判断通过、返工或证据不足。组长协调补证和交付。任务工具的完整参数见[操作手册](references/task-operations.md)。

## 角色管责任，分层管代码

以保存工单草稿为例：

| 需要完成的事 | 负责角色 | 代码职责 |
| --- | --- | --- |
| 接收页面输入 | 工单角色 | Interface：入口 |
| 组织保存过程、处理结果 | 工单角色 | Pipeline：流程组合 |
| 检查内容和业务规则 | 工单角色 | Service：业务规则 |
| 读写草稿记录 | 存储角色 | Provider：外部资源 |
| 定义草稿数据 | 指定的 Model 拥有者 | Model：供各层共享的数据定义 |

运行时遵守以下调用方向：

```text
Interface → Pipeline → Service → Provider
Model 供各层共享
```

角色边界落实到具体业务文件，以及明确归属的 common 和测试目录，调用通过约定好的公开入口完成。一个功能不必在每层新建文件；已有项目沿用实际目录，不为套模板搬迁代码。

业务层次、框架和已有代码目录保持不变。角色的私有复用能力继续放 `common/<role-id>/`。跨组员能力由组长指定维护组员并沿用 `common/shared/` 和公开契约。详见[五层规则](references/architecture.md)。

## 已有项目如何兼容

- 原角色名称、编号、组别、工作文档、`boundary.md` 第 1 节和任务记录继续使用。没有 `member.json` 的旧卡可原样接任务。选择迁移时按[已有角色](references/role-card.md#已有角色)逐个接入。
- 原有沟通、策划、人事、调度和项目管理职责归组长。旧配置保留 `schedulerRoleId`。开发、测试、装配、验收等专业组员继续按实际分工执行。
- 组长持有招募凭证和相应任务调度凭证，独立验收凭证继续分开。`task_ops` 检查通过它提交的操作。直接文件写入仍需宿主控制，跨任务的文件冲突需由组长另外核对。
- 本仓库已移除三张旧管理卡，方案、交接和职责变更记录可从[项目文档索引](docs/README.md)查阅。当前组织规则以本版 [SKILL.md](SKILL.md) 为准。

## 安装与更新

安装需要 Git。日常说明直接阅读 Markdown，在支持 Mermaid 的预览器里查看流程图，不需要账号或服务端。运行权限预检和任务工具需要 Python 3.10+；只阅读 Markdown 不需要启动服务。业务项目可以使用其他语言。安装时保留整个仓库。

Codex 个人安装到 `~/.agents/skills/ans-governed-construction`，macOS / Linux：

```sh
mkdir -p "$HOME/.agents/skills"
git clone https://github.com/wangzhongren/ans-skill.git "$HOME/.agents/skills/ans-governed-construction"
```

Claude Code 个人安装到 `~/.claude/skills/ans-governed-construction`，macOS / Linux：

```sh
mkdir -p "$HOME/.claude/skills"
git clone https://github.com/wangzhongren/ans-skill.git "$HOME/.claude/skills/ans-governed-construction"
```

Codex 的 Windows PowerShell 示例：

```powershell
New-Item -ItemType Directory -Force "$HOME/.agents/skills" | Out-Null
git clone https://github.com/wangzhongren/ans-skill.git "$HOME/.agents/skills/ans-governed-construction"
```

团队需要固定技能版本时，在业务仓库根目录安装为子模块：

```sh
git submodule add https://github.com/wangzhongren/ans-skill.git .agents/skills/ans-governed-construction
git submodule update --init --recursive
```

更新前先保留和处理本地改动。**个人安装**且工作区干净时，按实际安装位置选择一条更新命令：

```sh
git -C "$HOME/.agents/skills/ans-governed-construction" pull --ff-only  # Codex
git -C "$HOME/.claude/skills/ans-governed-construction" pull --ff-only  # Claude Code
```

**项目子模块**由团队维护者确认升级后，在业务仓库根目录执行：

```sh
git submodule update --remote .agents/skills/ans-governed-construction
git add .agents/skills/ans-governed-construction
```

核对新版本后，将子模块版本变更提交到业务仓库。其他成员使用 `git submodule update --init --recursive` 跟随仓库已固定的版本。

安装或更新后，下一轮对话可使用。运行可选工具时，Windows 若只有 `python` 命令，就把 `python3` 换成 `python`。

## 任务工具与可选旧工具

多角色任务使用 `task_ops` 时，新任务写入一份 `docs/scheduling/<任务 ID>.md`，包含计划、步骤状态和事件历史，可以随项目提交到 Git。项目授权配置仍使用一份 `.ans/project.json`；本地锁和检查输出保存在被忽略的 `.ans/runtime/`。换机器后能读历史，但运行中的工作和本地检查证据需重新核对。详见[任务操作说明](references/task-operations.md)。

角色可以把自己的功能导航、备忘录、职责说明，以及工作需要的接口报告和其他文档列入任务。每个文件必须同时获角色权限、适用的模块写集、项目配置和本次任务允许。整个目录有权限，也要列清这次具体改哪些文件。其他角色的资料、角色卡、权限文件和任务状态仍受保护。

换终端查看结果时，仅 PATH 写法不同不会再误报检查失效；真正的程序、配置、相关输入或证据变了，结果仍会失效。旧检查只有环境摘要，仍按旧方式核对，不会自动升级。新检查的执行环境记录若丢失或损坏，需要按流程重新检查。细节见[任务操作说明](references/task-operations.md)。

[旧 JSON 架构 HTML](references/role-architecture-viewer.md)、Dashboard、云端同步、角色消息和历史文档查询按需要保留，不默认启动，也不要求维护旧 JSON 或项目理解索引。本轮没有改造旧工具使其读取新的 Markdown 导航。需要这些工具时，查阅 [Dashboard 指南](dashboard/README.md)；云端上传仍由用户手动决定。

开发本技能时，在技能仓库根目录运行：

```sh
python3 -m unittest discover -s scripts/tests -p test_team.py -v
python3 -m unittest discover -s scripts/tests -q
```

内存 DOM 交互测试使用 Node.js，HTTP 测试需要允许临时绑定本机端口。代码测试与真实浏览器视觉检查分别记录。

## 设计来源与进一步阅读

Wang, Zhongren. 2026. *Role-First Software Governance: Asymmetric Authority Boundaries for AI-Native Agent Systems*. Zenodo 预印本，2026-09-18。DOI：10.5281/zenodo.22824700。[论文记录与 PDF](https://zenodo.org/records/22824700)。

- [中文技能说明](SKILL.zh.md)
- [工作流与四类工作规则](references/workflow.md)
- [五层调用规则](references/architecture.md)
- [角色卡与文件边界](references/role-card.md)
- [四类文档的写法](references/documentation.md)
- [跨角色任务操作](references/task-operations.md)
- [设计与变更记录](doc/)

本项目以 [MIT 许可证](LICENSE)开源。
