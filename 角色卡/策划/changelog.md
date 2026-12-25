# 策划角色变更记录

- 2026-10-19：依据用户新增策划角色请求及主任务明确的责任划分新建角色。职责为用户目标、需求和完整产品流程方案；项目管理负责技术架构/实现设计与评审，统筹调度、开发、测试和验收各守自己的职责。只授予本角色导航、memo 与限定 `docs/design/` 目录权限；不创建本轮重复方案。Doc: [role-card.md](role-card.md)、[boundary.md](boundary.md)、[boundary.yaml](boundary.yaml)。

## 2026-10-22 — 五内置管理角色模型下的策划职责

按用户确认的五内置管理角色模型，策划职责扩展为产品方案、架构设计、共有业务契约和可核对完成标准；策划方案（产品方案＋架构设计）是独立验收的基线。项目管理改为按统筹团队计划建立的技术架构工作角色，只在已确认架构下做实现设计、技术契约和技术评审，不再默认拥有架构设计。同步更新角色卡与边界双格式中 `docs/design/` 的用途说明；路径不变，不新增角色或程序权限。Doc: [role-card.md](role-card.md)、[boundary.md](boundary.md)、[boundary.yaml](boundary.yaml)。

## 2026-10-22 — 返工裁决：本仓库策划路径与内置角色卡落地

依据 2026-10-22 返工计划及协调方转达的治理冲突，由 ANS 团队组建（招募，现人事）在角色定义与边界中明确：

- **写盘路径**：内置策划默认写 `docs/planning/`；本仓库以已接受的 Section 1 覆盖为 `角色卡/策划/docs/design/`，不并存第二套路径。现有产品方案、架构设计与共有契约继续留在 `角色卡/策划/docs/design/`，不迁移、不复制；如未来迁移，须先经治理更新本边界、角色卡和本记录。
- **角色卡与 memo**：内置策划在普通项目中不需要项目角色卡，也不建 `memo.md`；本仓库通过已接受的治理边界为内置策划保留项目角色卡、边界、`memo.md` 与功能导航，属于本仓库自用的项目本地落地，不改变技能默认，也不要求其他项目照做。通用依据见 `references/team-formation.md` 与 `references/planning-role.md`。

Doc: [role-card.md](role-card.md)、[boundary.md](boundary.md)、[boundary.yaml](boundary.yaml)。

## 2026-10-22 — 三道客户闸门中的策划职责

依据用户新增的流程要求，在角色定义中明确三道客户闸门：意图确认（闸门 0，沟通 → 客户）、方案确认（闸门 1，策划方案＋架构＋可验收标准 → 沟通 → 客户）和角色指派确认（闸门 2，统筹团队计划 → 沟通 → 客户）。策划只在闸门 0 后形成正式方案；方案完成后先交沟通取得闸门 1 确认，未确认前不进入团队规划或招募（现人事）；客户确认的版本是可追溯的验收基线。方案实质变更重开闸门 1，意图或范围实质变化由沟通重开闸门 0。同步更新角色卡开篇与执行原则；不改变角色身份、边界或程序权限。Doc: [role-card.md](role-card.md)、[planning-role.md](../../references/planning-role.md)、[communication-role.md](../../references/communication-role.md)。

## 2026-10-22 — 内置角色工作备忘录

依据用户新增要求，明确内置角色也维护自己的工作备忘录：策划默认路径为 `docs/planning/memo.md`，项目可通过已接受的治理边界覆盖到角色既有范围。memo 是角色私有的续接线索和已核事实，不是任务状态、不是角色定义、不写其他角色文档；它位于既有默认窄范围内，不扩大写权；策划完成工作后更新自己的 memo，属于交付的一部分。角色卡与边界路径不变。Doc: [planning-role.md](../../references/planning-role.md)、[role-card.md](role-card.md)。

## 2026-10-22 — 运行架构与上下文隔离

客户窗口只加载沟通角色；策划由沟通启动独立子代理上下文，只接收自己的角色、边界、授权、任务输入和交付要求，不在同一上下文切换为其他角色。工作角色只经统筹调度，策划不直接给工作角色派活、授权或启动。角色卡执行原则同步本条；不改变角色身份、边界或程序权限。Doc: [role-card.md](role-card.md)、[planning-role.md](../../references/planning-role.md)。

## 2026-10-22 — 实施方案与调研方案归策划

客户确定方案级的写作归属：**所有实施方案和调研方案都由策划写**。客户在闸门 1 确认的那一版策划方案（产品方案、架构设计、共有业务契约与完成标准）就是实施方案；需要先查清现状、根因、影响范围或可行性时，先写调研方案（要回答的问题、调查范围与入口、方法、需要的证据、停止条件和结果回填）。统筹只写团队计划和任务计划书，按调研方案安排已授权的只读调查；实现设计仍按现行模型由按团队计划建立的项目管理角色在已确认架构下细化。同步更新角色卡、`references/planning-role.md`、`references/authority-matrix.md` 与入口文档；不改变角色身份、边界或程序权限。Doc: [role-card.md](role-card.md)、[planning-role.md](../../references/planning-role.md)。

## 2026-10-22 — 策划方案复核记录纳入既有设计目录用途

依据客户通过闸门 2 确认并给出独立实施授权的团队计划 [2026-10-22_planning-proposal-review.md](../../docs/scheduling/2026-10-22_planning-proposal-review.md)（确认记录见 [2026-10-22_communication_planning-proposal-review.md](../../docs/communication/2026-10-22_communication_planning-proposal-review.md)）第 9.3 节，将既有 `角色卡/策划/docs/design/` 条件目录的用途从“产品方案、架构设计、共有业务契约与可验收标准”扩展为“产品方案、架构设计、共有业务契约、可验收标准，以及策划方案复核记录（含复核处置与走查记录）”。不新增路径，不改变目录范围；复核记录沿用 `YYYY-MM-DD_review_<topic>.md` 命名，仍由策划写、由沟通启动独立只读复核上下文，不改变角色身份、边界或程序权限。本条属于 N1a 边界批次，只记录目录用途变更；复核规则正文与其他角色定义由后续批次处理。Doc: [boundary.md](boundary.md)、[boundary.yaml](boundary.yaml)。

## 2026-10-22 — 闸门 1 前独立复核与边界说明段对齐

依据客户通过闸门 2 确认并给出独立实施授权的团队计划 [2026-10-22_planning-proposal-review.md](../../docs/scheduling/2026-10-22_planning-proposal-review.md) 的 N1b 批次，在角色卡执行原则与必读资料中加入闸门 1 前的独立只读复核：方案交沟通后由沟通启动同一策划角色的独立只读上下文，复核记录回作者逐项处置，复核只作建议、不替代闸门 1、不授予实施权限、不是验收基线；完整规则链接 `references/planning-proposal-review.md`，不复制清单。同时修正本角色边界表格下方的说明段，使其与已扩展的 `角色卡/策划/docs/design/` 用途一致：除产品方案、架构设计、共有业务契约和可核对完成标准外，也允许策划方案复核记录（含复核处置与走查记录）；路径和目录范围不变。Doc: [role-card.md](role-card.md)、[boundary.md](boundary.md)、[boundary.yaml](boundary.yaml)、[planning-proposal-review.md](../../references/planning-proposal-review.md)。

## 2026-11-03 — 四类工作中的变更、重构与判断权

依据客户选定并指示直接实施的 P1 方案 `角色卡/策划/docs/design/2026-11-03_design_four-work-types.md`（912 行，SHA-256 `1ab5e0593f0c92e5389deefdcea7c2c324cd3de44fec387c0e945a2634f3daab`）、客户选择记录 `docs/communication/2026-11-03_communication_four-work-types.md` 和统筹计划 `docs/scheduling/2026-11-03_p1-direct-implementation.md`（A18/A19），在角色卡执行原则与必读资料中增加：新建写完整方案；变更方案由本角色判断原要求是否不合理、不足或过时并写变更方案，经复核重开闸门 1；重构由本角色判断产品/流程结构并写结构方案（默认保持已确认外部行为），按复核与分层确认推进；修复不默认经过策划，所有者或验收提出“原要求不合理”或结构问题时才进入策划判断。判断权按 P1 3.3 保持：所有者判技术性质、策划判原要求/产品流程结构、项目管理（如建立）判实现层结构、统筹判归属/路由/闸门、验收只报告事实；策划不替客户宣布原要求无效。完整规则由 `references/workflow.md` 单一来源定义，本角色只写摘要并链接。D1–D3 按 P1 原样保留并披露；闸门 2 未逐项单独确认，不伪造记录。不新增角色、边界或权限；未改代码/测试。Doc: [role-card.md](role-card.md)、[planning-role.md](../../references/planning-role.md)、[workflow.md](../../references/workflow.md)。

## 2026-11-05 — 取消闸门 2（角色指派确认）

依据客户直接指令记录 `docs/communication/2026-11-05_communication_cancel-gate-2.md`（该记录自述不是闸门确认）和统筹计划 `docs/scheduling/2026-11-05_cancel-gate-2.md`（A13），取消本角色卡流程中的闸门 2 表述：闸门 1 后统筹完成团队计划并写入 `docs/scheduling/`，直接派发/启动工作角色；需要新招/拆分/合并/改边界时交人事按团队计划写/改角色卡和边界，沟通记录并通知客户。策划职责边界不变：仍只写产品方案、实施方案、调研方案、架构设计与共有契约，不派发、不建卡。闸门 0/1 保留；不新增角色、边界或权限；未改代码/测试；未伪造闸门确认。Doc: [role-card.md](role-card.md)、[planning-role.md](../../references/planning-role.md)。

## 2026-12-25 — 三角色派活规则下的策划边界说明同步

依据客户确认的 P2 三角色派活方案 `角色卡/策划/docs/design/2026-12-25_design_three-role-delegation.md`（SHA-256 `0b7c2ea163792ad91ab03b2e73902b3f76da03eff26fb83aaf3a1d4ab3a1349e`；客户在闸门 1 回复“确认全部”并给出实施授权，记录见 [2026-12-25_communication_three-role-delegation.md](../../docs/communication/2026-12-25_communication_three-role-delegation.md)）与统筹实施计划 [2026-12-25_three-role-delegation-implementation.md](../../docs/scheduling/2026-12-25_three-role-delegation-implementation.md) 第 2.3 节 BD5/BD6，同步本角色边界：`角色卡/策划/docs/design/` 行用途与说明段补充本轮派活规则下的工作清单（`YYYY-MM-DD_work-list_<topic>.md`）与起草草稿（`YYYY-MM-DD_draft_<topic>_<item>.md`）也落该目录，属于本角色工作文档；工作清单与草稿不是确认版本、不是验收基线、不是任务状态。仅同步用途/说明文字，不新增、不放宽本仓库 Section 1 路径，`角色卡/策划/docs/design/` 目录授权范围不变；本仓库自用策划角色不改名、不合并（O10 延续）；该说明不构成新授权，不改变角色身份、职责或程序权限；同名 YAML 同步。上一轮（2026-12-25 三角色模型）边界批次未追加本文件，本轮按更早边界批次（2026-10-22/2026-10-23）惯例补追加本条目，该差异按 F11 由本轮治理变更记录 [governance-changelog.md](../../references/governance-changelog.md)（治理写集 A12）披露；不修改旧条目。Doc: [boundary.md](boundary.md)、[boundary.yaml](boundary.yaml)。
