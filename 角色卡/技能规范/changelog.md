# 技能规范角色变更记录

- 2026-10-19：按用户取消组长层级、改由统筹直接协调的决定，更新 boundary 中四条仍描述现行双级调度/组长职责的产品指南用途；只改 `references/meeting.md`、`task-operations.md`、`coordination.md`、`built-in-assembly.md` 的用途说明，文件所有权与权限不变。Doc: [boundary.md](boundary.md)、[boundary.yaml](boundary.yaml)。

- 2026-10-19：依据用户新增策划角色的请求，增加 `references/planning-role.md` 的精确写入路径；该指南由技能规范角色维护，用于说明用户目标与产品流程方案的策划职责及与技术架构、调度、执行、测试和验收的分工。现有角色权责拆分功能/变更文档可承载相应记录，无新增宽泛目录权限。Doc: [boundary.md](boundary.md)、[boundary.yaml](boundary.yaml)。

- 2026-10-19：按用户后续决定，移除技能规范卡片的组长/组员身份与默认组内调度；`group` 仅作分类，规范角色仍只维护产品规则。角色模板和旧组内协作指南的产品更新由技能规范角色维护。Doc: [role-card.md](role-card.md)、[boundary.md](boundary.md)、[boundary.yaml](boundary.yaml)。

- 2026-10-19：依据用户确认的角色职责拆分和已确认方案，明确本角色只维护用户可读规则、模板和产品流程；团队建卡归 ANS Governance（现人事），全局派发归统筹调度，CLI 开发、独立测试和最终验收分别归其所有者。本角色组长职责限于技能维护组。Doc: [role-card.md](role-card.md)、[角色职责拆分方案](../项目管理/docs/design/2026-10-19_design_role-authority-split.md)。

- 2026-10-19：依据用户确认拆分团队组建（现人事）、统筹调度与独立验收职责，并保留项目管理的架构/公共代码职责及测试、组长的既有业务职责；为后续技能规范工作增加八份参考文档及本轮功能/变更文档的精确白名单。仅做边界准备，未授权程序测试目录。Doc: [boundary.md](boundary.md)、[boundary.yaml](boundary.yaml)。

- 2026-10-16：按用户要求补充同名 boundary.yaml，角色卡引用双格式；增加本轮双格式指南、参考副本与功能/修改文档的具体范围。YAML 不增加任何写入权限。Doc: [boundary.md](boundary.md)、[boundary.yaml](boundary.yaml)。

- 2026-10-14：按客户确认的组长方案，单角色技能维护组由本角色兼任组长；增加组长指南、相邻会议/调度说明、本轮修改记录及本组获准会议纪要的明确范围。业务权限仍限自身边界。Doc: [role-card.md](role-card.md)、[boundary.md](boundary.md)。

- 2026-10-14：按客户确认的扁平角色分组方案，角色卡增加“组别：技能维护组”，添加组别功能及修改记录的单文件白名单。组别不授予权限；本轮技能规则维护仍限现有产品白名单。Doc: [role-card.md](role-card.md)、[boundary.md](boundary.md)。

- 2026-10-10：移除角色卡导航中的本轮交付进度，保留稳定的功能导航与当前说明链接。Doc: [role-card.md](role-card.md)。
- 2026-10-10：本角色卡已接入[项目法案指南](../../references/project-rules.md)、[角色 memo 指南](../../references/role-memo.md)、共同的[项目工程法案](../项目管理/docs/project-rules.md)、本角色 memo 和[本地治理覆盖](../governance-boundary.md)；链接现有功能导航及功能说明。授权仍限本轮，不构成永久自动派发。Doc: [role-card.md](role-card.md)。
- 2026-10-10：将“项目法案与角色备忘录支持”记录为本角色负责的 ANS 技能产品功能；该记录作成时功能说明待建，后续已建立，见[当前功能说明](docs/feature/project-rules-memo.md)。Doc: [role-card.md](role-card.md)。

- 2026-10-10：创建本角色卡、边界与变更记录；授权依据为用户明确委派实施已确认方案并限定本轮角色范围。该授权不是永久自动派发授权。记录依据：[role-card.md](role-card.md) 与 [边界](boundary.md)。

## 2026-10-20 — 工作流缺口文档授权

依据用户 2026-10-20 授权，仅为本角色增加以下定点工作文档写入路径：`角色卡/技能规范/docs/fix/2026-10-20_fix_workflow-gaps.md`。其他角色路径及未列程序路径仍按原边界管理；本次不修改角色身份或组别。

## 2026-10-20：中英文静态宣传页

用户确认 P1＋LP-D1，包含 OPT-EN，并授权实现、测试、双仓库相关变更及 GitHub Pages 发布。复用技能规范角色，增加6个精确页面/发布文件和1份功能说明；同步角色职责、边界 Markdown 与 YAML。已有 README/功能导航路径仅用于本次站点入口和导航。本次不授予后台、CLI、独立测试、任务状态或 GitHub 账户管理权限，不更新本地技能安装。

## 2026-10-22：五内置管理角色模型的边界扩展

用户确认采用五个内置管理角色（沟通、策划、招募（现人事）、调度、验收）后，技能规范角色需要维护新增的沟通规则与行动/客户沟通规则。为 `references/communication-role.md`（沟通内置管理角色的规则与默认写权）和 `references/action-policy.md`（行动选择与客户沟通规则）各增加精确的单文件写入路径，并同步 Markdown 与 YAML 副本。本次只做治理边界授权，不修改技能正文、不创建其他角色，也不扩展其他角色或程序路径的权限。Doc: [boundary.md](boundary.md)、[boundary.yaml](boundary.yaml)。

## 2026-10-22：角色定义类参考移交团队组建（现人事）

用户纠正治理原则：**角色不能写自己的角色定义**。角色卡、边界以及定义角色职责和权限的规则参考都是治理资料，只能由 ANS 团队组建（招募，现人事）维护；技能规范也不得代改。据此将下列角色定义类参考从本角色边界移出，交由团队组建（现人事）唯一维护：`references/communication-role.md`、`references/planning-role.md`、`references/team-formation.md`、`references/scheduler.md`、`references/acceptance-role.md`、`references/project-role.md`、`references/test-role.md`、`references/built-in-assembly.md`、`references/built-in-boundary.md`、`references/built-in-boundary.yaml`、`references/governance-changelog.md`。本角色只保留共享入口、格式、流程和宣传页文档（包括 `references/action-policy.md`），不再维护任何角色职责、权限或边界定义；角色卡同步删除“维护治理参考”的旧表述。上一条 2026-10-22 授权中的 `references/communication-role.md` 由本次调整取代，`references/action-policy.md` 继续由本角色维护。Doc: [boundary.md](boundary.md)、[boundary.yaml](boundary.yaml)、[role-card.md](role-card.md)。

## 2026-10-22：共享架构参考归属技能规范

用户确认 `references/architecture.md` 是共享五层架构与模块组织参考，不是角色定义。将该文件精确加入本角色 Section 1 与同名 YAML 副本；本次只调整边界归属，不修改正文，正文中旧的架构归属表述留待后续技能规范任务处理。Doc: [boundary.md](boundary.md)、[boundary.yaml](boundary.yaml)。

## 2026-10-22：五内置管理角色返工的治理记录更正与边界补充

依据 2026-10-22 返工计划 `docs/scheduling/2026-10-22_five-role-rework.md` 的 B4、R1、R2，由 ANS 团队组建（招募，现人事）更正本角色治理记录并补充精确路径：

- **B4 更正**：`references/architecture.md` 的正文已在同一候选的后续轮次实际修改，不再保留“只调整边界归属、不修改正文”的记录。实际差异为：`common/shared/` 归属改为按统筹团队计划建立的项目管理（技术架构）角色；产品方案与架构设计归策划并写入 `docs/planning/`；只有该角色建立后才由其维护实现层 `docs/architecture.md` 与技术契约；跨角色共享复用在该角色未建立时由统筹判断团队计划。逐行依据见 `git diff HEAD -- references/architecture.md`。
- **B4 路径**：增加 `角色卡/技能规范/docs/change/2026-10-22_change_five-role-model.md` 精确单文件路径，由技能规范记录本候选内其所属共享文档的实际正文修改与依据。
- **R1 归属**：增加 `references/project-context.md`、`references/role-architecture-viewer.md`、`references/dashboard.md` 三个共享旧工具说明的精确单文件路径。三者按 legacy 处理，仅客户明确要求时使用；正文由技能规范更新为默认阅读路径以策划方案为准。
- **R2 更正**：`references/project-rules.md`、`references/role-memo.md` 已实际存在，删除“待新增单文件/接入后方可创建”的过期标记，改为一般单文件并写清用途。此前创建授权依据未能从现有记录核实，本次只确认现状与归属，不补造历史授权。

Doc: [boundary.md](boundary.md)、[boundary.yaml](boundary.yaml)。

## 2026-10-22 — 运行架构与上下文隔离

客户窗口只加载沟通角色；本工作角色由统筹调度启动独立上下文，只接收自己的角色、边界、授权、任务输入和交付要求，不在同一上下文切换为其他角色；不直接接受沟通派活、授权或启动。角色卡执行原则同步本条；不改变角色身份、边界或程序权限。Doc: [role-card.md](role-card.md)。

## 2026-10-22 — 入口文档同步：实施方案与调研方案归策划

客户确定方案级写作归属后，本角色维护的共享入口与流程文档同步写明：所有实施方案和调研方案由策划写；统筹只写团队计划和任务计划书，按调研方案安排已授权的只读调查；实现设计仍由按团队计划建立的项目管理（技术架构）角色在已确认架构下细化。涉及 `SKILL.md`、`SKILL.zh.md`、`README.md`、`references/documentation.md`、`site/index.html`、`site/en/index.html`。不新增角色、边界或程序权限。Doc: [SKILL.md](../../SKILL.md)、[README.md](../../README.md)。

## 2026-11-03 — 四类工作与修复窄快速通道的共享入口、流程参考与文档规则

依据客户选定并指示直接实施的 P1 方案 `角色卡/策划/docs/design/2026-11-03_design_four-work-types.md`（912 行，SHA-256 `1ab5e0593f0c92e5389deefdcea7c2c324cd3de44fec387c0e945a2634f3daab`）、客户选择记录 `docs/communication/2026-11-03_communication_four-work-types.md` 和统筹计划 `docs/scheduling/2026-11-03_p1-direct-implementation.md` 第 3.1、3.2 节，本轮技能规范按 S1–S10 实施 P1：`SKILL.md`、`SKILL.zh.md`、`README.md`、`references/workflow.md`（详细规则单一来源）、`references/action-policy.md`、`references/proposal-review.md`、`references/documentation.md`、`site/index.html`、`site/en/index.html` 和 `角色卡/技能规范/memo.md` 为工作区可见的修改；内容一致性由独立复核核对，本记录不作验收结论。本条由 ANS 人事按统筹计划 A21 追加，替代未获路径授权的 S15 变更记录。D1–D3 按 P1 原样保留；闸门 2 未逐项单独确认；四份 `references/documentation-*` 指南仍无 Section 1、`docs/fix`/`docs/change` 仍无目录授权、未创建 `references/work-types.md`。不新增角色、边界或权限；未改代码/测试。Doc: [SKILL.md](../../SKILL.md)、[workflow.md](../../references/workflow.md)、[documentation.md](../../references/documentation.md)。

## 2026-11-05 — 取消闸门 2（角色指派确认）的技能规范批次登记

依据客户直接指令记录 `docs/communication/2026-11-05_communication_cancel-gate-2.md`（客户原话：“这个团队计划现在不用我审批了，直接开干”“我的意思就是ANS-skill 闸2”“现在取消”；该记录自述不是闸门确认）和统筹计划 `docs/scheduling/2026-11-05_cancel-gate-2.md` 第 3.1 节（S1–S15），技能规范本轮批次范围覆盖 15 个文件：`SKILL.md`、`SKILL.zh.md`、`README.md`、`references/workflow.md`（详细规则单一来源）、`references/bootstrap-workflow.md`、`references/documentation.md`、`references/proposal-review.md`、`references/action-policy.md`、`references/meeting.md`、`references/coordination.md`、`references/project-context.md`、`references/role-architecture-viewer.md`、`references/dashboard.md`、`site/index.html`、`site/en/index.html`。目标规则：客户确认点改为闸门 0/1 两道；闸门 1 后统筹完成团队计划并直接派发/启动工作角色，沟通记录并通知客户；修复窄快速通道只跳过闸门 1，不再产生角色指派确认对象。本条由 ANS 人事按统筹计划 A15 追加，替代未获路径授权的新建技能规范变更记录（G5）；只登记批次范围与治理事实，实施由技能规范角色完成、独立验收只读复核，本条不表示实施或验收已完成，也不声称验收通过。不修改历史条目；不新增角色、边界或权限；未改代码/测试；未伪造闸门确认或实施授权。

## 2026-12-25 — 三角色模型（规划者 / 执行者 / 验收者）的技能规范批次登记

依据客户指令记录 `docs/communication/2026-12-25_communication_three-role-model.md`（闸门 1“确认全部”确认 P2 方案及推荐默认 O1–O14 全部，并给出实施授权）和实施计划 `docs/scheduling/2026-12-25_three-role-model-implementation.md` 第 2.4 节（S1–S29），本轮技能规范按客户确认的 P2 方案 `角色卡/策划/docs/design/2026-12-25_design_three-role-model.md`（999 行，SHA-256 `2aa5210a2aa4b6a8fcf0f2121615575f8f5076136e313c2879a578c11fb336b5`）实施三角色模型。O12 已选：本轮技能规范变更记录使用新建的精确路径 `角色卡/技能规范/docs/change/2026-12-25_change_three-role-model.md`（S28；该路径已由边界批次 B3/B4 加入 `角色卡/技能规范/boundary.md` 与 `boundary.yaml` 的 Section 1）。技能规范本轮批次范围覆盖 S1–S27 与 S29（S29 为可选私有 memo）：`SKILL.md`、`SKILL.zh.md`、`README.md`、`references/workflow.md`、`references/action-policy.md`、`references/proposal-review.md`、`references/documentation.md`、`references/meeting.md`、`references/coordination.md`、`references/evidence.md`、`references/task-operations.md`、`references/bootstrap-workflow.md`、`references/role-card.md`、`references/module-boundary.md`、`references/shared-directories.md`、`references/architecture.md`、`references/api-spec.md`、`references/feature-point.md`、`references/project-rules.md`、`references/role-memo.md`、`references/testing.md`、`references/group-leadership.md`、`references/project-context.md`、`references/role-architecture-viewer.md`、`references/dashboard.md`、`site/index.html`、`site/en/index.html`、`角色卡/技能规范/memo.md`；四份 `references/documentation-*.md` 无 Section 1，不修改。目标口径：内置管理角色改为规划者（`planner`）、执行者（`executor`）、验收者（`verifier`）三个；客户对话主上下文（客户窗口）只绑定规划者；客户接口与闸门 0/1 归规划者，团队方案写 `docs/planning/`，执行者是执行阶段唯一调度口，验收标准由规划者出、验收者据此派生 B1 并写唯一 B2，可并行启动 0–4 个只读证据子上下文；验收结论返回规划者作闭环决策；各阶段自招与 `归属 (owner)` 卡片头字段；四类工作、五条转换与 F1–F9 规则内容不变，只改角色映射；T0–T3 唯一定义仍为 `references/testing.md`，该文件的 `Gate 2: Dynamic Evidence Verification` 标题不改；`task_ops` 字段名与默认值不改。本条由规划者治理职责上下文按实施计划 A21 追加（该文件不在技能规范 Section 1，技能规范不写；G15）；只登记批次范围、路径与治理事实，实施由技能规范角色完成、验收由验收者按 B1/B2 判断，本条不表示实施或验收已完成，也不声称验收通过。不修改历史条目；未伪造闸门确认、实施授权或验收通过；未改代码/测试。

## 2026-12-25 — 三角色派活（工作清单 / 并行子代理 / 汇总审校）的技能规范批次登记

依据客户指令记录 `docs/communication/2026-12-25_communication_three-role-delegation.md`（客户原话“我现在觉得，这个规划，执行，和验收，三角色，不应该自己干活，而是派活，列举工作清单，并行开子代理干活，拿到结果在总结。”及追问回复“改”；闸门 1“确认全部”确认 P2 方案及推荐默认 O1–O9 全部并给出实施授权；该记录无独立闸门 0 确认段，如实披露、不补造）和实施计划 `docs/scheduling/2026-12-25_three-role-delegation-implementation.md` 第 2.4 节（S1–S19），本轮技能规范按客户确认的 P2 方案 `角色卡/策划/docs/design/2026-12-25_design_three-role-delegation.md`（809 行，SHA-256 `0b7c2ea163792ad91ab03b2e73902b3f76da03eff26fb83aaf3a1d4ab3a1349e`）实施三角色派活规则。O8-A 已选：本轮技能规范变更记录使用新建的精确路径 `角色卡/技能规范/docs/change/2026-12-25_change_three-role-delegation.md`（S18；该路径已由边界批次 BD1/BD2 加入 `角色卡/技能规范/boundary.md` 与 `boundary.yaml` 的 Section 1）。技能规范本轮批次范围覆盖 S1–S17、S18 与选做项 S19：`SKILL.md`、`SKILL.zh.md`、`README.md`、`references/workflow.md`（新增 `## Delegation Work Lists and Parallel Subagents` 作为通用规则单一来源，O2-A）、`references/role-card.md`、`references/module-boundary.md`、`references/documentation.md`、`references/testing.md`、`references/bootstrap-workflow.md`、`references/task-operations.md`、`references/action-policy.md`、`references/evidence.md`、`references/coordination.md`、`references/meeting.md`、`references/proposal-review.md`、`site/index.html`、`site/en/index.html`、`角色卡/技能规范/docs/change/2026-12-25_change_three-role-delegation.md`、`角色卡/技能规范/memo.md`（选做项）；四份 `references/documentation-*.md` 无 Section 1，不修改。目标口径：三个内置管理角色（规划者、执行者、验收者）先列工作清单、把可并行产出性工作派给同角色子上下文（规划者起草 `D1–D4`、验收者只读证据 `E1–E4`）或本阶段下属/执行阶段工作角色，主上下文汇总、审校、核对原始证据并判断；管理性产出（客户沟通与闸门记录、客户授权、工作清单、团队方案、验收标准定稿/B1、B2、闭环决策、最终写入、凭证）留主上下文；规划者并行起草上限 4（O3-A，主上下文与复核上下文不计），执行者不启用同角色起草（O5-A，并行来自执行阶段工作角色）且并行派发不新增固定数字默认（O9-A，沿用可用容量 + 逐角色授权/预留 + 写集/依赖/冲突检查），验收者沿用 0–4 只读证据子上下文与默认单上下文规则，小任务按 O6-A 允许主上下文直接起草并在工作清单记录理由；工作清单命名 `YYYY-MM-DD_work-list_<topic>.md`，位置为规划者 `docs/planning/`（本仓库覆盖 `角色卡/策划/docs/design/`）、执行者 `docs/scheduling/`、验收者 `docs/acceptance/`；不新建独立规则参考文件，不新增角色、不改名不合并（O10）、不改闸门 0/1 与客户实施授权、不改代码/测试，技能级治理职责执行方式不变（F7）。本条由规划者治理职责上下文按实施计划 A13 追加（该文件不在技能规范 Section 1，技能规范不写；G3，按上一轮 2026-12-25 三角色模型 G15 / 治理写集 A21 先例）；只登记批次范围、路径与治理事实，实施由技能规范角色完成、验收由验收者按 B1/B2 判断，本条不表示实施或验收已完成，也不声称验收通过。验证与缺口：技能规范批次按实施计划第 4 节自检并由验收者 B2 核对（链接/锚点、口径与重复定义扫描、残留分类、边界 MD/YAML 一致、`git diff --check`、写集与不变量核对），本条登记不代替验证证据；缺口为四份 `references/documentation-*.md` 无 Section 1（G4）、本仓库无 `.ans/project.json` 不启用任务（G5）、`task_ops` 字段名与默认值未改（G6）、无工具强制工作清单字段或并行上限（G12）、`references/testing.md` 的 `Gate 2: Dynamic Evidence Verification` 历史标题保留（G13）；不修改历史条目；未伪造闸门确认、实施授权或验收通过；未改代码/测试。Doc: [boundary.md](boundary.md)、[role-card.md](role-card.md)。
