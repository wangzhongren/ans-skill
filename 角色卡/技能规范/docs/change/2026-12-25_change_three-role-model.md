---
id: three-role-model-change
type: change
title: 三角色模型（规划者、执行者、验收者）：技能入口与宣传页的实际变更记录
created: "2026-12-25"
updated: "2026-12-25"
timezone: Asia/Shanghai
status: implemented-unverified
related: [three-role-model-design]
events:
  - date: "2026-12-25"
    kind: implemented
    summary: 记录技能规范写集 S1–S3、S26–S29 的入口、宣传页与变更记录修改；验证通过自检，独立验收 B2 尚未写出
---

# 三角色模型（规划者、执行者、验收者）：技能入口与宣传页的实际变更记录

本记录对应分支 `feat/three-role-model` 上的未提交候选（基线 HEAD `7467186`），记录**技能规范角色本轮写集**内共享入口、宣传页与本记录的实际修改。逐行差异以 `git diff HEAD -- <文件>` 为准；边界批次 B1–B7、治理写集 A1–A21（三份新角色参考 `references/planner-role.md`、`executor-role.md`、`verifier-role.md`、旧五份存根、权力矩阵、内置边界与治理变更记录等）由规划者治理职责上下文实施并另行记录，见[本角色边界](../../boundary.md)、[治理边界](../../../governance-boundary.md)与[治理变更记录](../../../../references/governance-changelog.md)。

依据：[客户确认的 P2 方案](../../../策划/docs/design/2026-12-25_design_three-role-model.md)（闸门 1“确认全部”，推荐默认 O1–O14 全部）；[沟通记录](../../../../docs/communication/2026-12-25_communication_three-role-model.md)；[实施计划](../../../../docs/scheduling/2026-12-25_three-role-model-implementation.md) 第 2.4 节 S1–S29、第 3.3 节口径一致点与第 4 节验证要求；[B1 独立验收标准](../../../验收/docs/acceptance/2026-12-25_three-role-model-criteria.md)（只读对照）。本记录不冒充验收通过；正式结论以 B2 结果为准。

## 1. 覆盖范围

本轮技能规范实际修改的 7 个文件（均在 `角色卡/技能规范/boundary.md` Section 1 内；S28 路径由边界批次 B3/B4 先行授权）：

| 序号 | 文件 | 操作 |
| --- | --- | --- |
| S1 | [SKILL.md](../../../../SKILL.md) | 修改 |
| S2 | [SKILL.zh.md](../../../../SKILL.zh.md) | 修改 |
| S3 | [README.md](../../../../README.md) | 修改 |
| S26 | [site/index.html](../../../../site/index.html) | 修改 |
| S27 | [site/en/index.html](../../../../site/en/index.html) | 修改 |
| S28 | 本文件 | 新建 |
| S29 | [角色卡/技能规范/memo.md](../../memo.md) | 修改（简短续接线索，非规则） |

明确未改：`references/` 下所有文件（S4–S25 属其他技能规范写集或治理写集，本轮本子任务写集不含）、角色卡/边界（除本记录路径已由 B3/B4 授权）、代码与测试（`scripts/`、`test/`、`dashboard/`、`assets/`）、`site/style.css`、`site/main.js`、`site/sitemap.xml`、`.github/workflows/pages.yml`、`角色卡/技能规范/changelog.md`（归治理 A21）、历史记录（`doc/`、`docs/communication/`、`docs/scheduling/`、既有设计/验收记录）、P2 方案、复核记录、沟通记录、实施计划与 B1 标准。未 commit、未 push。

## 2. 入口文档与宣传页的实际修改

| 文件 | 实际修改 |
| --- | --- |
| [SKILL.md](../../../../SKILL.md) | 把五个内置管理角色改为三个内置管理角色：规划者 Planner（`planner`）、执行者 Executor（`executor`）、验收者 Verifier（`verifier`），删除旧五角色表与五角色运行模型。客户对话主上下文（客户窗口）只绑定规划者，不切换到执行者/验收者/工作角色；客户接口与闸门 0/1 由规划者主持；规划者出项目方案、团队方案（`docs/planning/`，本仓库以 `角色卡/策划/docs/design/` 覆盖）与验收标准；执行者按团队方案为 `owner: executor` 工作角色落卡、授权、派发/启动、收证据、放行/返工；验收者按确认版本派生 B1、判 B2，需要时由验收者主上下文启动 0–4 个只读证据子上下文（E1–E4）。各阶段自招与卡片头字段 `归属 (owner)`（`planner`/`executor`/`verifier`，新建/修改卡必填，既有卡迁移前有效，工作角色不写自己的卡或边界）；闭环（验收结论返回规划者决策：交付、下一阶段、返工、补证、变更、新建、重构、修复或停止）；四类工作与修复窄快速通道 F1–F9 摘要只改角色映射；更新运行架构硬规则、激活、交接表、任务路由、会议、加载路由与可选 Code Atlas 表述。旧锚点 `<a id="built-in-role-ans-team-formation">` 保留为指向新三角色章节的别名锚点（不保留旧规则正文），并新增 `#built-in-management-roles`；保留 `#work-types-and-the-fix-fast-path`、`#role-binding-and-handoff` 及对应的 `references/workflow.md`、`references/testing.md`、`references/role-card.md`、`references/bootstrap-workflow.md` 锚点链接。任务工具段落说明登记内置三角色参考路径，并明确要求显式配置 `schedulerRoleId: executor` 与 `acceptanceAuthority.roleId: verifier`（披露 G6 字段名/默认值兼容残留）。 |
| [SKILL.zh.md](../../../../SKILL.zh.md) | 与 SKILL.md 同口径的中文入口修改：三角色与默认写范围、客户窗口只绑定规划者、两道闸门与团队方案（`docs/planning/`）、各阶段自招与 `归属 (owner)`、执行者执行阶段唯一调度口、验收者 B1/B2 与并行取证（验收者主上下文启动 0–4 个只读子上下文）、变更包直接交验收者主上下文并告知规划者（未启动时交规划者转交）、闭环决策、四类工作/F1–F9 角色映射、运行架构硬规则、按需技术审核、Meeting、preflight 与 `task_ops` 显式配置、三角色 memo 路径（`docs/planning/memo.md`、`docs/scheduling/memo.md`、`docs/acceptance/memo.md`）。删除旧五角色、旧角色参考链接与旧称谓。 |
| [README.md](../../../../README.md) | 首段与“角色管责任，分层管代码”改三角色；运行架构硬规则改“客户窗口只绑定规划者、执行者与验收者主上下文由规划者启动、执行者是执行阶段唯一调度口”；角色卡示例加入 `归属 (owner): executor`；角色分工表改为规划者/执行者/验收者＋按需建立的项目管理、开发/装配、固定测试；把原“招聘与边界调整由人事负责”改写为“各阶段自招与归属字段”；四类工作与修复窄通道、日常开发、新项目五步、按角色看架构、项目工程法案与角色备忘录、本仓库实际分工、按需技术审核、Meeting、文件表、历史 `doc/` 与新默认 `docs/` 说明、任务工具与链接清单同步改为三角色口径，并保留 2026-10-20 等历史段落说明（本仓库自用角色按 O10 不改名、不合并并披露残留）。 |
| [site/index.html](../../../../site/index.html) | 价值点 03 改“规划者/执行者/验收者”；“职责清楚”段落与四条要点改三个管理角色、客户窗口只绑定规划者、阶段自招与 `归属 (owner)`、并行验收；“开始工作”段改为三角色与两道闸门，步骤由 3 步改为 4 步（01 意图确认、02 方案确认、03 团队方案/阶段自招/执行、04 验收/并行取证/闭环，编号连续）；窄修复说明改规划者记录、执行者核实派发；FAQ 三条同步改三角色与验收者。HTML 标签与样式未改。 |
| [site/en/index.html](../../../../site/en/index.html) | 与中文页同口径的英文修改：角色说明、工作步骤 01–04、窄修复说明与 FAQ 三条；标签、样式与脚本未改。 |
| [角色卡/技能规范/memo.md](../../memo.md) | 顶部简短记录本轮改动、验证结果与续接线索（私有备忘录，非规则、不扩大写权）。 |

## 3. 口径一致点核对（实施计划 §3.3）

| 口径 | 本轮入口/宣传页的实际写法 |
| --- | --- |
| 三角色名称与 roleId | 统一为规划者 `planner`、执行者 `executor`、验收者 `verifier`；未出现第二套角色名或旧 ID 作为现行 ID。 |
| 客户窗口只绑定规划者 | SKILL.md / SKILL.zh.md 的运行架构硬规则第 1 条、README 硬规则第 1 条、宣传页要点一致；执行者、验收者不直接联系客户；一个上下文一个角色。 |
| 闸门只有 0/1 | 所有现行表述只写闸门 0（意图）与闸门 1（方案）；说明角色指派确认已于 2026-11-05 取消，不再作为客户确认点；团队方案不是客户确认点；客户实施授权仍是派发前提。未出现“闸门 2/三道闸门”。 |
| 团队方案与五维判断单一来源 | 团队方案写 `docs/planning/`（本仓库以 `角色卡/策划/docs/design/` 覆盖）；五维判断与决策表一律链接 `references/planner-role.md#五维判断与决策表`，未复制第二套定义。 |
| 各阶段自招与 `归属 (owner)` | 卡片头字段、取值 `planner`/`executor`/`verifier`、新建/修改卡必填、既有卡迁移前有效、工作角色不写自己的卡或边界；写集硬约束（Section 1 唯一白名单、YAML 同步副本、未列只读、交集只能缩小、执行者书面核对团队方案上限）在入口中保留并指向参考文件。 |
| 验收标准与 B1/B2 | 验收标准由规划者出；验收者从确认版本派生 B1（不增删、放宽、收紧）；三种结论；唯一 B2；并行取证由验收者主上下文启动 0–4 个只读子上下文（E1–E4，无写路径、无 `acceptanceToken`、不给结论、不派发）。 |
| 闭环与变更包交接 | 按方案 §4.6/§4.7 口径：执行者把变更包直接交验收者主上下文并告知规划者；验收者尚未启动时交规划者转交；验收结论返回规划者决策（交付、下一阶段、返工、补证、变更、新建、重构、修复或停止）。未照抄方案 §1.3 旧摘要措辞。 |
| 四类工作/五条转换/F1–F9 | 规则内容不变只改角色映射；单一来源仍指向 `references/workflow.md` 对应锚点；T0–T3 唯一定义仍指向 `references/testing.md`；未改 `Gate 2: Dynamic Evidence Verification` 标题。 |
| 任务工具字段 | 字段名与默认值不改；入口与 README 明确要求显式配置 `schedulerRoleId: executor`、`acceptanceAuthority.roleId: verifier` 并披露兼容残留（G6）。 |
| 旧五份角色参考 | 入口、README、宣传页不再链接旧五份存根；旧文件存根化由治理写集 A4–A8 负责。 |

## 4. 验证（2026-12-25，只读/一次性命令）

1. **空白检查：** `git diff --check` 退出码 0（输出仅 Git 的 LF/CRLF 提示，无空白错误）。
2. **链接与锚点：** 对 `SKILL.md`、`SKILL.zh.md`、`README.md` 解析相对链接与 `#anchor`，共检查 189 个链接，0 个未解析、0 个锚点缺失；检查时治理批次已落盘 `references/planner-role.md`（含 `### 五维判断与决策表`）、`references/executor-role.md`（含 `## 交接与旧项目迁移`）、`references/verifier-role.md`，链接与锚点均可解析；`SKILL.md` 内 `#built-in-management-roles`、`#built-in-role-ans-team-formation`、`#role-binding-and-handoff`、`#work-types-and-the-fix-fast-path` 锚点存在。
3. **HTML 结构：** 两个宣传页标签配平（0 个未闭合/错配），`step-number` 编号连续（01–04 两组），无重复 `id`，`<details>`/`<summary>` 数量配对。
4. **表格：** `SKILL.md`（6 张）、`SKILL.zh.md`（2 张）、`README.md`（3 张）表格均已逐行核对列数一致（0 个列数不一致）。
5. **旧术语扫描：** 对 5 个修改文件检索 `五个内置|五角色|五内置|five built-in|five-role`、`沟通角色|ANS 沟通|Communication role|ANS Communication`、`统筹调度|Scheduler`、`ANS 人事|People Operations|Team Formation`、`独立验收|Independent Acceptance`、`communication-role\.md|planning-role\.md|team-formation\.md|scheduler\.md|acceptance-role\.md`、`闸门 ?2|三道闸门|三个客户闸门|三道客户闸门|gate 2`：唯一命中为 `README.md` 第 189 行 `角色卡/统筹调度`（本仓库自用角色目录名，O10 不改名、不合并，属允许残留）；其余路径名 `docs/communication/`、`docs/scheduling/`、`docs/acceptance/`、代码字段 `schedulerRoleId` 等按方案允许清单保留。
6. **未运行程序测试：** 本轮只改文档与静态宣传页，未改代码或测试；按实施计划 §4.7，程序回归不是必需。未运行既有测试。
7. **未做：** 未 commit/push；未修改历史记录、方案 P2、复核记录、沟通记录、实施计划与 B1 标准；未写 B2 结果，未宣称验收通过。

## 5. 未做与缺口

- 三份新角色参考（`references/planner-role.md`、`executor-role.md`、`verifier-role.md`）、旧五份存根（A4–A8）、权力矩阵（A11）、内置边界（A15/A16）与治理变更记录（A17）由治理写集 A1–A21 负责，不在本记录范围；本记录写盘与验证时治理批次已开始落盘其中部分文件，最终以 B2 对候选的核对为准。
- `references/workflow.md`、`task-operations.md`、`role-card.md` 等共享参考（S4–S25）由其他技能规范写集负责；本记录只覆盖 S1–S3、S26–S29 七个文件。
- 四份 `references/documentation-*.md` 类型指南仍不在任何角色 Section 1 内（既有缺口 G4），本轮未改、未宣称已更新。
- `task_ops` 程序字段名与省略默认值未改（G6 兼容残留），本轮只在文档中要求显式配置执行者/验收者 roleId。
- 本仓库自用角色（`角色卡/策划`、`角色卡/统筹调度`、`角色卡/验收`、`角色卡/技能规范`、`角色卡/项目管理`、`角色卡/测试`、`角色卡/任务工具`）按 O10 不改名、不合并，既有卡缺 `归属 (owner)` 字段按迁移规则保持有效；其卡文、功能导航与当前功能文档中的旧称谓属已披露残留（O10-B 未选、未实施）。
- 未写正式验收结论；B2 结果由验收者按同一份 B1 在实施完成后另写。

## 6. 与验收、方案和治理记录的链接关系

- 验收标准：`角色卡/验收/docs/acceptance/2026-12-25_three-role-model-criteria.md`（[链接](../../../验收/docs/acceptance/2026-12-25_three-role-model-criteria.md)）；B2 结果路径：`角色卡/验收/docs/acceptance/2026-12-25_three-role-model-result.md`（待验收者写）。
- 方案与复核：[P2 三角色模型方案](../../../策划/docs/design/2026-12-25_design_three-role-model.md)、[复核记录](../../../策划/docs/design/2026-12-25_review_three-role-model.md)。
- 实施计划：[2026-12-25 三角色模型实施计划](../../../../docs/scheduling/2026-12-25_three-role-model-implementation.md)。
- 沟通记录：[2026-12-25 三角色沟通记录](../../../../docs/communication/2026-12-25_communication_three-role-model.md)。
- 治理变更记录：[references/governance-changelog.md](../../../../references/governance-changelog.md)、[治理边界](../../../governance-boundary.md)。
- 状态：本候选未 commit、未 push；是否通过以 B2 唯一总体结论为准。
