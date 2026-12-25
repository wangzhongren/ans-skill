---
id: three-role-delegation-change
type: change
title: 三角色派活（工作清单 / 并行子代理 / 汇总审校）：技能规范写集 S1–S19 的实际变更记录
created: "2026-12-25"
updated: "2026-12-25"
timezone: Asia/Shanghai
status: implemented-unverified
related: [three-role-delegation-design]
events:
  - date: "2026-12-25"
    kind: implemented
    summary: 记录技能规范写集 S1–S19 的实际修改；自检与只读验证完成，独立验收 B2 尚未写出
---

# 三角色派活（工作清单 / 并行子代理 / 汇总审校）：技能规范写集 S1–S19 的实际变更记录

本记录对应分支 `feat/three-role-delegation` 上的未提交候选（基线 HEAD `bc1db48`），记录**技能规范角色本轮写集 S1–S19** 的实际修改。逐行差异以 `git diff HEAD -- <文件>` 为准；边界批次 BD1–BD9 与治理写集 A1–A14（A15 因 O2-B 未选不实施）由规划者治理职责（现行固定治理上下文）实施并另行记录，见[治理变更记录](../../../../references/governance-changelog.md)、[治理边界](../../../governance-boundary.md)与治理上下文追加的 [角色卡/技能规范/changelog.md](../../changelog.md)。

依据：[客户确认的 P2 方案](../../../策划/docs/design/2026-12-25_design_three-role-delegation.md)（809 行，SHA-256 `0b7c2ea163792ad91ab03b2e73902b3f76da03eff26fb83aaf3a1d4ab3a1349e`，闸门 1“确认全部”，推荐默认 O1–O9 全部 A）；[沟通记录](../../../../docs/communication/2026-12-25_communication_three-role-delegation.md)；[实施计划](../../../../docs/scheduling/2026-12-25_three-role-delegation-implementation.md) 第 2.4 节 S1–S19、第 3.3 节口径一致点与第 4 节验证要求；[B1 独立验收标准](../../../验收/docs/acceptance/2026-12-25_three-role-delegation-criteria.md)（只读对照）；[方案复核记录](../../../策划/docs/design/2026-12-25_review_three-role-delegation.md)（只作建议）。本记录不冒充验收通过；正式结论以 B2 结果为准。

## 1. 覆盖范围

本轮技能规范实际修改或新建 19 个文件（18 个必需 + 可选 S19；均在[技能规范边界](../../boundary.md) Section 1 内；S18 的精确路径由边界批次 BD1/BD2 先行列入 `boundary.md` Section 1 与同名 `boundary.yaml`）：

| 序号 | 文件 | 操作 |
| --- | --- | --- |
| S1 | [SKILL.md](../../../../SKILL.md) | 修改（含本轮小范围补充） |
| S2 | [SKILL.zh.md](../../../../SKILL.zh.md) | 修改 |
| S3 | [README.md](../../../../README.md) | 修改 |
| S4 | [references/workflow.md](../../../../references/workflow.md) | 修改（新增单一来源新节） |
| S5 | [references/role-card.md](../../../../references/role-card.md) | 修改 |
| S6 | [references/module-boundary.md](../../../../references/module-boundary.md) | 修改 |
| S7 | [references/documentation.md](../../../../references/documentation.md) | 修改 |
| S8 | [references/testing.md](../../../../references/testing.md) | 修改 |
| S9 | [references/bootstrap-workflow.md](../../../../references/bootstrap-workflow.md) | 修改 |
| S10 | [references/task-operations.md](../../../../references/task-operations.md) | 修改 |
| S11 | [references/action-policy.md](../../../../references/action-policy.md) | 修改 |
| S12 | [references/evidence.md](../../../../references/evidence.md) | 修改 |
| S13 | [references/coordination.md](../../../../references/coordination.md) | 修改 |
| S14 | [references/meeting.md](../../../../references/meeting.md) | 修改 |
| S15 | [references/proposal-review.md](../../../../references/proposal-review.md) | 修改 |
| S16 | [site/index.html](../../../../site/index.html) | 修改 |
| S17 | [site/en/index.html](../../../../site/en/index.html) | 修改 |
| S18 | 本文件 | 新建 |
| S19 | [角色卡/技能规范/memo.md](../../memo.md) | 修改（简短续接线索，非规则） |

明确未改：`references/` 下不属于 S4–S15 的文件（`planner-role.md`、`executor-role.md`、`verifier-role.md`、`authority-matrix.md`、`planning-proposal-review.md`、`acceptance-parallel-evidence.md`、`project-role.md`、`test-role.md`、`built-in-assembly.md`、`built-in-boundary.md/.yaml`、`governance-changelog.md` 等归治理写集 A1–A14）；角色卡/边界；代码与测试（`scripts/`、`test/`、`dashboard/`、`assets/`）；`site/style.css`、`site/main.js`、`site/sitemap.xml`；`.github/workflows/pages.yml`；`角色卡/技能规范/changelog.md`（归治理 A13）；历史记录（`doc/`、`docs/communication/`、`docs/scheduling/` 既有记录、既有设计与复核/验收文档）；方案 P2、复核记录、沟通记录、实施计划与 B1 标准；四份 `references/documentation-*.md`（既有缺口 G4）；`references/role-delegation.md`（O2-B 未选，不创建）。未 commit、未 push。

## 2. 实际修改摘要

| 文件 | 实际修改 |
| --- | --- |
| [SKILL.md](../../../../SKILL.md) | 在 `Built-in Management Roles` 表与默认写范围加入工作清单（`YYYY-MM-DD_work-list_<topic>.md`）与起草草稿（`YYYY-MM-DD_draft_<topic>_<item>.md`），在表后新增 **Delegation principle** 段（三个管理角色先列工作清单、把可并行产出派给同角色子上下文或本阶段下属、主上下文汇总审校判断；管理性产出留主上下文；并行条件；小任务例外；“工作清单记录实际并行数与理由”；完整定义只在 `references/workflow.md#delegation-work-lists-and-parallel-subagents` 定义一次）；Gate 1 段、三张角色/运行模型表与 **How each role delegates** 段加入 `D1–D4`（0–4）起草、`E1–E4`（0–4，不变、默认单上下文允许）、执行者不新增固定并发数字且不用同角色起草、输入契约与禁止事项；**Governing Invariants** 第 1、8 条补同角色子上下文与写集收窄句；**Runtime Role Architecture** 第 2 条补起草子上下文与五类输入，新增第 5 条（先列工作清单、并行上限、管理性产出留主上下文、禁止事项、并行不可用不等于通过或失败）；**Role Binding and Handoff** 交接表新增“规划者主上下文 → 规划者起草子上下文（D1–D4，0–4）”一行，复核行注明在汇总成稿后启动，执行阶段工作角色仍只由执行者调度；**The Planner's governance duty** 段补“本轮派活原则不改变治理职责的执行方式，不要求其列工作清单或另开同角色起草子上下文（F7）”；保留 `#built-in-management-roles`、`#built-in-role-ans-team-formation` 锚点与 `#work-types-and-the-fix-fast-path`、`#role-binding-and-handoff` 标题锚点。 |
| [SKILL.zh.md](../../../../SKILL.zh.md) | 与 SKILL.md 同口径的中文修改：入口段补规划者先列工作清单、`D1–D4` 起草与主上下文汇总写入；规划者/执行者/验收者默认写范围与职责补工作清单命名、起草草稿、并行派发与管理性产出留在主上下文，把“所有实施方案和调研方案都由规划者写”改为“由规划者负责并最终写入”；新增 **派活原则** 段（工作清单字段与状态、管理性产出边界、并行条件、上限、小任务与回退、输入契约与禁止事项、单一来源链接、治理职责不改变）；上下文绑定段与**运行架构硬规则**第 2 条补 `D1–D4` 与五类输入，新增第 5 条；第 3 节补起草草稿与工作清单位置。 |
| [README.md](../../../../README.md) | 角色分工表三行补先列工作清单、`D1–D4`/`E1–E4` 编号与上限、默认写范围含工作清单与草稿、管理性产出留主上下文；表后新增“管理角色先列工作清单，再并行派子代理，最后由主上下文汇总审校”段（工作清单位置与命名、上限、回退、输入契约、单一来源链接）；运行架构硬规则第 2 条补起草子上下文与五类输入；“日常开发怎样进行”第 1 步、“新项目”第 2/3/5 步与上下文段补派活流程；“按角色看架构”段说明工作清单/草稿位置；文件表新增工作清单与草稿行；“本仓库的实际分工”补“本轮三角色派活规则同样按 O10 不改名、不合并”；历史段落未改。 |
| [references/workflow.md](../../../../references/workflow.md) | **O2-A 单一来源**：新增 `## Delegation Work Lists and Parallel Subagents`（锚点 `delegation-work-lists-and-parallel-subagents`），完整定义原则与适用范围（治理职责上下文不改变执行方式）、管理性产出与产出性工作边界表、工作清单字段/格式/状态流转/位置/与其他记录和 `task_ops` 状态关系、子代理与子上下文类型（含不另设同角色只读调研子上下文、执行者不启用同角色起草）、并行条件、并行上限（规划 0–4（O3-A）、验收 0–4、执行者不新增固定数字（O9-A））、编号 `D1–D4`/`E1–E4`、输入契约与禁止事项、最小草稿/回报契约与失败语义（F8）、写集收窄与防冲突、回退与缺口披露（O1-A 仅限起草子上下文）、与闸门/团队方案/`task_ops` 的关系；`Runtime Role Architecture` 硬规则第 2 条与新增第 5 条、New/Change/Refactor 流程的规划者步骤、`Contracts Between Roles` 新增 C-9 工作清单契约、`Who Judges What` 的 Records 行同步；保留全部旧锚点。 |
| [references/role-card.md](../../../../references/role-card.md) | 新增 `## Built-in Management Roles, Work Lists, and Same-Role Sub-Contexts`：内置角色以参考文档即角色卡并管理式派活；同角色子上下文不是角色、不建卡/边界、不进入名册；写权只是主上下文从默认范围收窄到指定草稿路径；工作角色仍按 `归属 (owner)` 与 Section 1。 |
| [references/module-boundary.md](../../../../references/module-boundary.md) | 新增 `### Same-role sub-contexts and work lists`：同角色起草/证据子上下文不需要 Section 1；起草写权限是收窄而非新增路径；证据子上下文无写路径；工作角色边界机制不变；工作清单/草稿是普通工作文档，不替代 Section 1。 |
| [references/documentation.md](../../../../references/documentation.md) | 文档选择表增加“工作清单”与“起草草稿”两行及命名/位置（规划者 `docs/planning/`、执行者 `docs/scheduling/`、验收者 `docs/acceptance/`；草稿 `YYYY-MM-DD_draft_<topic>_<item>.md`）；说明二者不是四类正式文档、不是确认版本/验收基线/任务状态、不授予写权；规则链接 `workflow.md#delegation-work-lists-and-parallel-subagents`；四类正式文档写法不变。 |
| [references/testing.md](../../../../references/testing.md) | 新增 `### Delegation, Parallel Sub-Contexts and Evidence`：派活与并行不改变 T0–T3、证据要求/复用/全量回归规则；子上下文与工作角色产出的测试和检查是原始证据，仍由执行者入变更包、验收者核对判断；验收并行取证沿用 `acceptance-parallel-evidence.md`；保留 `## Gate 2: Dynamic Evidence Verification` 标题原样（G13）。 |
| [references/bootstrap-workflow.md](../../../../references/bootstrap-workflow.md) | 新增 `## Work List and Dispatch During Bootstrap`：bootstrap 属归属阶段上级管理性工作，主上下文先列工作清单再按团队方案派工；落卡/边界/同步副本/changelog 的最终写入留主上下文；bootstrap 路径、角色、验收与 `docs/` 脚手架规则不变。 |
| [references/task-operations.md](../../../../references/task-operations.md) | 新增 `## 派活、子上下文与任务状态`：`schedulerToken` 只在执行者主上下文、`acceptanceToken` 只在验收者主上下文，子上下文不持凭证、不调用任务接口；任务状态只经 `task_ops` 由主上下文写入；工作清单不是任务状态，启用 `task_ops` 时以任务记录为准；并行派发沿用逐角色授权、预留、精确 `writeFiles` 与节点 `writeSet`；不改程序字段、默认值与代码（G6）。 |
| [references/action-policy.md](../../../../references/action-policy.md) | 新增 `## Delegation and Work Lists`：管理角色默认派活、先列工作清单；起草子上下文不可用时按 O1-A 回退并披露缺口（只限起草子上下文，验收证据与执行阶段工作角色沿用现行规则）；内部派活不向客户提问；运行架构句补规划者同角色起草子上下文；闸门与授权规则不变。 |
| [references/evidence.md](../../../../references/evidence.md) | 新增 `## Delegated Outputs as Evidence`：子代理/工作角色产出是原始证据或草稿，不是验收结论；草稿不是证据或基线；验收者证据子上下文只读、只交证据；主上下文核对原始证据；不改变证据失效/复用规则。 |
| [references/coordination.md](../../../../references/coordination.md) | 新增 `## Work Lists and Reporting Paths`：工作清单记录派活与状态；同角色起草/证据子上下文只向启动它的主上下文回报，工作角色向执行者回报、执行者向规划者汇总；协调层级与表格结构不变。 |
| [references/meeting.md](../../../../references/meeting.md) | 补充派活规则不改变会议主持、参与和结论口径：主持人仍为规划者（客户/端到端）或执行者（任务级）主上下文，参与者在独立固定上下文发言；派活不增加会议角色或参会者。 |
| [references/proposal-review.md](../../../../references/proposal-review.md) | 新增 `## Delegation and the Review Object`：同角色起草子上下文不是提案所有者，草稿不直接进入审核；审核仍针对所有者（规划者主上下文）提交的提案；运行架构句与 S1/S4 同步；其余审核流程不变。 |
| [site/index.html](../../../../site/index.html) | 价值点 03、角色要点段与要点列表、“开始工作”总述与步骤 02/03/04、FAQ 新增条目补充“三个管理角色先列工作清单、并行开子代理、汇总审校判断”及 `D1–D4`/`E1–E4` 口径；页面结构、样式与脚本未改。 |
| [site/en/index.html](../../../../site/en/index.html) | 与中文页同口径英文修改：价值点 03、角色要点段与要点列表、“Start the work”总述与步骤 02/03/04、FAQ 新增条目；页面结构、样式与脚本未改。 |
| 本文件（S18） | 新建：本轮技能规范实际变更记录。 |
| [角色卡/技能规范/memo.md](../../memo.md) | 顶部简短记录本轮改动、验证结果与续接线索（私有备忘录，非规则、不扩大写权）。 |

## 3. 口径一致点核对（实施计划 §3.3）

| 口径 | 本轮技能规范文件的实际写法 |
| --- | --- |
| 单一来源（O2-A） | 通用原则、工作清单字段/格式/状态/位置、子代理类型、并行条件、上限、输入契约、最小草稿/回报契约与失败语义、防冲突、回退只在 `references/workflow.md#delegation-work-lists-and-parallel-subagents` 完整定义一次；S1–S3、S5–S15、S16–S17 只摘要并链接该锚点，无第二套完整字段表；未创建 `references/role-delegation.md`，现行规则未链接该路径。 |
| 工作清单（O7-A） | 字段为编号（`W1`…）、工作项、输出、负责子代理/子上下文、写集、依赖、并行或顺序、状态（可加备注）；状态集合为待派发 / 已派发（进行中）/ 已回报待汇总 / 已采纳（验收者为已复核）/ 返工 / 阻塞 / 已取消，只由主上下文更新；命名 `YYYY-MM-DD_work-list_<topic>.md`（执行者用 `YYYY-MM-DD_work-list_<task-or-topic>.md`），位置为规划者 `docs/planning/`（本仓库 `角色卡/策划/docs/design/` 覆盖）、执行者 `docs/scheduling/`、验收者 `docs/acceptance/`；工作清单不是客户闸门、团队方案、任务状态或验收基线；每个管理角色任务都形成工作清单（可最小一行或既有获准记录的一节）。 |
| 管理性产出与判断 | 客户沟通与闸门记录、客户授权、工作清单、团队方案、验收标准定稿与 B1、B2、决策与通知、最终写入、凭证（`schedulerToken`、`acceptanceToken`）留在主上下文；产出性起草/调研/取证/执行阶段实现可派；判断权分配不变；验收者按现行阈值与默认单上下文规则，0 个证据子上下文时主上下文自行取证不视为违反原则；技能级治理职责执行方式不变（F7）。 |
| 上限与编号 | 规划者并行起草 0–4（`D1–D4`，O3-A；主上下文与复核上下文不计）；验收者只读证据子上下文 0–4（`E1–E4`，不变）；执行者沿用现有可用容量与授权/预留/写集冲突检查，不新增固定数字（O9-A），不启用同角色起草（O5-A）；小任务可由主上下文直接起草并记录理由（O6-A）；工作清单记录实际并行数与理由。 |
| 输入契约与禁止事项 | 每次只传五类输入：角色、边界或收窄后的默认范围、授权、任务输入、交付要求；不传完整对话、客户聊天重放、其他子上下文结果或凭证；子上下文不联系客户、不声称闸门/授权/结论、不换角色、不越界写入、不持凭证、不派发或启动其他上下文、不改工作清单或最终文件、不 commit/push，只向启动它的主上下文回报。 |
| 回退与缺口（O1-A） | 规划者起草子上下文不可用时由主上下文回退完成起草，并在工作清单记录缺口（原因、受影响工作项、质量或时长影响），不得静默；回退只限起草子上下文，不改变验收证据子上下文（`acceptance-parallel-evidence.md` 默认单上下文与第 6、7 节）和执行阶段工作角色（现有保留待办规则）的规则；并行不可用不等于通过或失败，不降低证据要求或风险档位。 |
| 不变量与闸门 | 三角色与 `roleId`（`planner`、`executor`、`verifier`）不变；客户窗口只绑定规划者；只有闸门 0/1，闸门 2 仍取消；团队方案不是客户确认点；客户实施授权仍是派发前提；执行者是执行阶段工作角色唯一调度口；一个上下文一个角色；各阶段自招与 `归属 (owner)`；Section 1 唯一白名单、YAML 同步副本、未列只读、交集只能缩小。 |
| 选项已选 / 未选 | 按客户闸门 1“确认全部”的 O1–O9 推荐默认全部 A 实施；O1-B、O2-B（`references/role-delegation.md` / A15）、O3-B、O3-C、O4-B 作默认、O5-B、O6-B、O7-B、O8-B、O9-B 未出现在本轮技能规范文件。 |

## 4. 验证（2026-12-25，只读/一次性命令）

1. **空白检查：** `git diff --check` 退出码 0（输出仅 Git 的 LF/CRLF 提示，无空白错误）；新建未跟踪文件 S18 另行按 UTF-8 读取并检查（无行尾空白）。`git diff --check` 不覆盖未跟踪文件，特此说明。
2. **链接与锚点：** 对 `SKILL.md`、`SKILL.zh.md`、`README.md`、`site/index.html`、`site/en/index.html` 解析相对链接与 `#anchor`（只读 Python 一次命令，未写入仓库），共检查 205 个链接，0 个未解析、0 个锚点缺失；对 S18 本文件的相对链接另查 0 个未解析；C15 锚点清单全部存在（`references/workflow.md#delegation-work-lists-and-parallel-subagents`、`workflow.md#work-types-new-fix-change-and-refactor`、`#the-five-required-conversions`、`#fix-the-narrow-fast-path-inside-confirmed-behavior`、`SKILL.md#work-types-and-the-fix-fast-path`、`SKILL.md#role-binding-and-handoff`、`SKILL.md#built-in-management-roles`、`SKILL.md#built-in-role-ans-team-formation`、`planner-role.md#五维判断与决策表`、`executor-role.md#交接与旧项目迁移`、`testing.md#risk-based-verification-and-change-packages`）；`references/role-delegation.md` 不存在且未被链接。
3. **表格：** `SKILL.md`（6 张）、`SKILL.zh.md`（2 张）、`README.md`（3 张）表格逐行核对列数一致，0 个列数不一致；S18 本文件表格列数一致。
4. **HTML 结构：** 两个宣传页标签配平（0 个未闭合/错配），无重复 `id`，`step-number` 编号两组 01–04 连续，`<details>`/`<summary>` 各 6 个成对，页面结构与样式未改。
5. **口径与残留扫描：** 完整工作清单字段表只在 `references/workflow.md` 新节出现一次，其他现行文件为行内摘要或链接，无第二套完整字段表；`自己起草|自己取证|自己写方案|由规划者写全部章节` 在本轮修改的入口/参考/宣传页 0 命中；未选选项文字（`references/role-delegation.md`、执行者“建议默认 ≤4”、执行者同角色起草“可选 0–4”等）在技能规范文件 0 命中；`D1–D4`/`E1–E4`/`0–4` 在 SKILL.md、SKILL.zh.md、README、site 与角色参考口径一致；`Gate 2: Dynamic Evidence Verification` 标题保留（G13 允许残留）。
6. **写集核对：** 本轮技能规范实际改动为 S1、S2、S3、S4–S15、S16、S17、S18（新建）、S19；未改其他 `references/`、角色定义类参考、角色卡、边界、代码/测试、历史记录、方案/复核/沟通记录/实施计划/B1；未 commit、未 push。
7. **未运行程序测试：** 本轮只改文档与静态宣传页，未改代码或测试；按实施计划 §4.7，程序回归不是必需。
8. **未做：** B2 结果未写，未宣称正式验收通过。

## 5. 未做与缺口

- 治理写集 A1–A14（`planner-role.md`、`executor-role.md`、`verifier-role.md`、`authority-matrix.md`、`planning-proposal-review.md`、`acceptance-parallel-evidence.md`、`project-role.md`、`test-role.md`、`built-in-assembly.md`、`built-in-boundary.md/.yaml`、`governance-changelog.md`、`角色卡/技能规范/changelog.md`）与边界批次 BD1–BD9 由规划者治理职责（治理上下文）实施并另记；本记录只覆盖 S1–S19。
- 四份 `references/documentation-*.md` 类型指南仍不在任何角色 Section 1 内（既有缺口 G4），本轮未改、未宣称已更新。
- `references/role-delegation.md` 未创建（O2-B 未选）；不新增独立规则参考路径。
- `task_ops` 程序字段名与省略默认值未改（G6 兼容残留），文档继续要求显式配置 `schedulerRoleId: executor` 与 `acceptanceAuthority.roleId: verifier`。
- 工作清单字段与并行上限没有工具强制校验（G12），由角色自查、验收 B1/B2 与交付复核承担。
- 验收并行取证的完整规则仍在 `references/acceptance-parallel-evidence.md`（治理写集 A6 更新），本记录与入口文件只链接、不重复。
- 本仓库自用角色按 O10 不改名、不合并，既有卡文、功能导航与当前功能文档中的旧称谓属已披露残留（O10 残留）。
- 未写正式验收结论；B2 结果由验收者按同一份 B1 在技能规范与治理写集都完成后另写。

## 6. 与验收、方案和治理记录的链接关系

- 验收标准：`角色卡/验收/docs/acceptance/2026-12-25_three-role-delegation-criteria.md`（[链接](../../../验收/docs/acceptance/2026-12-25_three-role-delegation-criteria.md)）；B2 结果路径：`角色卡/验收/docs/acceptance/2026-12-25_three-role-delegation-result.md`（待验收者写）。
- 方案与复核：[P2 三角色派活方案](../../../策划/docs/design/2026-12-25_design_three-role-delegation.md)、[复核记录](../../../策划/docs/design/2026-12-25_review_three-role-delegation.md)。
- 实施计划：[2026-12-25 三角色派活实施计划](../../../../docs/scheduling/2026-12-25_three-role-delegation-implementation.md)。
- 沟通记录：[2026-12-25 三角色派活沟通记录](../../../../docs/communication/2026-12-25_communication_three-role-delegation.md)。
- 治理变更记录：[references/governance-changelog.md](../../../../references/governance-changelog.md)、[治理边界](../../../governance-boundary.md)、[角色卡/技能规范/changelog.md](../../changelog.md)、[技能规范边界](../../boundary.md)。
- 状态：本候选未 commit、未 push；是否通过以 B2 唯一总体结论为准。
