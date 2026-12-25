# 2026-12-25 三角色派活（工作清单 / 并行子代理 / 汇总审校）实施计划与授权记录

- 计划标识：`three-role-delegation-2026-12-25`（调度计划标识，不是 `task_ops` 任务 ID；本仓库没有 `.ans/project.json`，本轮不创建任务 ID、不写全局调度状态或验收凭证）
- 计划角色：统筹调度（`scheduler`，固定上下文）
- 计划日期：2026-12-25
- 性质：实施计划、团队分工、授权与证据接收记录。本文件不是策划方案、不是闸门确认记录、不是验收标准或验收结论；只写在统筹 `docs/scheduling/` 条件目录内（`角色卡/统筹调度/boundary.md` Section 1 第 11 行；同名 YAML 副本同步列出该目录）。本文件不修改 `SKILL.md`、`SKILL.zh.md`、`README.md`、`references/`、角色卡、边界、代码或测试。
- 授权依据：`docs/communication/2026-12-25_communication_three-role-delegation.md`（客户原话 + “改” + 闸门 1“确认全部” + 实施授权）
- 已确认方案：`角色卡/策划/docs/design/2026-12-25_design_three-role-delegation.md`（P2，809 行，SHA-256 `0b7c2ea163792ad91ab03b2e73902b3f76da03eff26fb83aaf3a1d4ab3a1349e`，本计划写盘前实测一致）
- 复核记录：`角色卡/策划/docs/design/2026-12-25_review_three-role-delegation.md`（P1 首轮完整复核“建议修订后提交”；P2 再复核“建议提交客户确认”；残留 R1–R2 建议级、非阻塞）
- 基线：分支 `feat/three-role-delegation`，HEAD `bc1db48`；本计划写盘前工作区有 3 项未跟踪记录（沟通记录、方案 P2、复核记录）；写盘后新增本文件。
- 计划结论：客户已确认方案 P2 与推荐默认 O1–O9 全部并给出实施授权。按方案第 9、14 节分四步：① 边界批次 BD1–BD9（现行治理上下文）→ ② 验收者写 B1 标准 → ③ 技能规范写集 S1–S19 与治理写集 A1–A15 并行 → ④ 验收者写 B2 结果；返工退回对应实施者；最后由规划者记录并通知客户。统筹只写本文件、核对写集并接收证据。

## 0. 结论摘要

| 项目 | 结论 |
| --- | --- |
| 客户确认 | 闸门 1 确认 P2 方案及推荐默认 O1–O9 全部（客户原话“确认全部”），同时给出实施授权；记录在沟通记录“闸门 1 确认与实施授权（2026-12-25）”节（第 38–43 行）。 |
| 方案版本 | P2，809 行，SHA-256 `0b7c2ea163792ad91ab03b2e73902b3f76da03eff26fb83aaf3a1d4ab3a1349e`（与沟通记录、复核记录一致，写盘前重算一致）。 |
| 团队判断 | 不新增、不合并、不改名角色名册；本轮由现有固定角色按现有边界承接（边界批次 + 两个内容批次 + 验收 + 统筹计划）。技能级治理职责执行方式本轮不变（方案 §8.1 第 13 条、F7）。 |
| 边界批次 | BD1–BD9（10 个文件：BD7 含 MD/YAML 两文件）：现行治理上下文执行（`角色卡/governance-boundary.md` 绑定内置 ANS 规划者的治理职责）。O8-A 已选 → BD1–BD4、BD8–BD9 必做；BD5–BD7 为推荐/可选说明同步（不改路径、不新增授权；本轮按推荐纳入）。必须最先执行。 |
| 内容批次 | 技能规范 S1–S19（18 个必需文件：S1–S17 修改 + S18 新建；S19 可选）与治理写集 A1–A15（13 个文件 A1–A13 修改/追加；A14 非文件核对；A15 仅 O2-B，未选不实施）写集不相交，可并行。 |
| 验收 | O8-A 已选：验收者在边界批次完成后先写 B1 标准（`角色卡/验收/docs/acceptance/2026-12-25_three-role-delegation-criteria.md`），内容批次完成后写 B2 结果（`...-result.md`）；B2 前不宣称正式验收通过。 |
| 验证 | 按方案第 12 节：链接/锚点检查、口径与重复定义扫描（残留术语扫描与分类）、边界 MD/YAML 一致、`git diff --check`、`git diff --name-only`/`git status` 写集核对、不变量逐项核对、选项已选/未选核对、T3 说明；不改代码/测试。 |
| 缺口 | G1–G16 与 R1–R2 逐项记录（第 6 节）；另报告本轮只读核对的新发现 N1–N5。G16 已闭合（P2 再复核 + 闸门 1）；G15 因 O2-B 未选不适用；G7 部分闭合（闸门 1 已确认，闸门 0 无独立确认段如实披露）。 |
| 放行状态 | **已放行（B2 通过，2026-12-25）**：边界批次 BD1–BD9、B1 标准、技能规范 S1–S19、治理写集 A1–A13 与 B2 结果均已完成；B2 总体结论“通过”（C1–C18 全部 `pass`）；未 commit/push。详见 §5.2/§5.3。 |

## 1. 授权依据与边界

### 1.1 客户原话与确认记录

以下原话均引自 `docs/communication/2026-12-25_communication_three-role-delegation.md` 当前内容；本计划不新增、不改写客户原话。

| 序号 | 客户原话 | 本计划的理解 |
| --- | --- | --- |
| 1（原始指令） | “我现在觉得，这个规划，执行，和验收，三角色，不应该自己干活，而是派活，列举工作清单，并行开子代理干活，拿到结果在总结。” | 三个内置管理角色（规划者、执行者、验收者）改为管理者/调度者模式：先列工作清单，把可并行产出性工作派给并行子代理/子上下文，主上下文汇总、审校、判断。 |
| 2（沟通追问回复） | “改” | 把“三角色只派活不自己干活”的规则改到 ans-skill 仓库。 |
| 3（闸门 1 确认与实施授权） | “确认全部” | 确认对象：P2 方案 `角色卡/策划/docs/design/2026-12-25_design_three-role-delegation.md`（SHA-256 `0b7c2ea163792ad91ab03b2e73902b3f76da03eff26fb83aaf3a1d4ab3a1349e`）及推荐默认选项 O1–O9 全部；确认结果：通过闸门 1；客户同时给出实施授权；下一步：统筹实施计划 → 边界批次（新增本轮精确记录路径等）→ 验收 B1 标准 → 技能规范与治理写集并行实施 → 验收 B2 结果 → 规划者记录并通知客户（沟通记录第 38–43 行）。 |

### 1.2 已确认方案版本、哈希与选项

- 确认对象：`角色卡/策划/docs/design/2026-12-25_design_three-role-delegation.md`（P2，809 行），SHA-256 `0b7c2ea163792ad91ab03b2e73902b3f76da03eff26fb83aaf3a1d4ab3a1349e`（写盘前实测一致，与沟通记录、复核记录所载一致）。
- 复核记录：`角色卡/策划/docs/design/2026-12-25_review_three-role-delegation.md`（116 行）；P1 首轮完整复核结论“建议修订后提交”，作者处置 F1–F11 形成 P2；P2 再复核结论“建议提交客户确认”；残留 R1–R2 为建议级、非阻塞。复核结论只是建议，不替代闸门 1；闸门 1 已由客户“确认全部”完成（见 1.1 第 3 行）。
- 客户已选选项（O1–O9 推荐默认全部为 A）：

| 编号 | 客户选定的推荐默认（A） | 对实施写集的直接影响 |
| --- | --- | --- |
| O1 | A：规划者（及 O5-B 时执行者）同角色起草子上下文不可用时，主上下文回退完成起草并记录缺口；仅限起草子上下文，验收证据与执行阶段工作角色不受 O1 影响 | 写入规则文字；不实施 O1-B“严格停止” |
| O2 | A：通用规则单一来源写入 `references/workflow.md` 新节 `## Delegation Work Lists and Parallel Subagents`（锚点 `delegation-work-lists-and-parallel-subagents`）；不新建 `references/role-delegation.md` | **A15 不实施**；`references/role-delegation.md` 不创建、不进任何 Section 1；BD7 仅说明（不加新路径） |
| O3 | A：规划者并行起草上限 4（主上下文与复核上下文不计） | S/A 文档按 0–4（规划起草 4）口径写 |
| O4 | A：起草子上下文写各自互不相交草稿文件（`YYYY-MM-DD_draft_<topic>_<item>.md`），主上下文合并写最终 | 文档写草稿方式；O4-B 仅作“子上下文不能写文件时回报正文”的回退（方案 §5.5、C12），不作默认 |
| O5 | A：执行者不使用同角色起草子上下文（并行来自执行阶段工作角色；自身管理产出留主上下文） | 不出现“执行者同角色起草子上下文”的现行授权文字（不实施 O5-B） |
| O6 | A：小任务允许主上下文直接起草并在工作清单记录理由（O1-B 未选，O6-A 生效） | 文档写小任务例外与记录理由要求 |
| O7 | A：每个管理角色任务都形成工作清单（独立文件或既有获准记录的一节，允许最小一行） | 文档写“每个任务形成工作清单” |
| O8 | A：新增本轮精确记录路径：S18 变更记录 + 验收 B1/B2 三个精确路径（BD1–BD4；另按 BD8/BD9 追加角色 changelog） | BD1–BD4、BD8–BD9 必做；S18、B1、B2 三文件新建 |
| O9 | A：执行者并行派发不新增固定数字默认，沿用现有“可用容量 + 逐角色授权/预留 + 写集/依赖/冲突检查” | 不出现“执行者建议默认 ≤4”的规则文字（不实施 O9-B） |

- **未选选项不实施**（出现即视为越界）：O1-B（严格停止起草）；O2-B（新建 `references/role-delegation.md`、A15、BD7 新路径、A10/A11 新路径）；O3-B（上限 2）、O3-C（不设硬上限）；O4-B 作为默认写入方式（方案 §5.5/C12 的“不能写文件时回报正文”回退保留，不得写成默认）；O5-B（执行者同角色起草子上下文授权及“可选 0–4 个”表述）；O6-B（不允许小任务主上下文直接起草）；O7-B（仅派活 ≥2 项或并行时强制）；O8-B（不新增精确路径、聊天只读复核）；O9-B（执行者“规则建议默认同时不超过 4 个”文字）。

### 1.3 授权性质与不替代关系

1. **闸门 1 已确认。** 客户原话“确认全部”确认了 P2 方案及推荐默认 O1–O9 全部；记录在沟通记录的“闸门 1 确认与实施授权（2026-12-25）”节。本计划引用该记录，不新增、不改写、**不伪造任何闸门记录**。
2. **实施授权已给出。** 沟通记录载明“通过闸门 1；客户同时给出实施授权”，并列出下一步“统筹实施计划 → 边界批次 → 验收 B1 标准 → 技能规范与治理写集并行实施 → 验收 B2 结果 → 规划者记录并通知客户”。该授权覆盖本计划第 2 节全部写集（边界批次 BD1–BD9、技能规范 S1–S19、治理写集 A1–A15、验收 B1/B2）与验证工作。
3. **闸门 0 如实披露。** 本沟通记录没有独立的闸门 0 确认段（客户直接指令 + “改”的回复）；不把客户原话包装成闸门 0 确认、不补造（方案 G7，见第 6 节）。
4. **本计划不是方案、不是闸门记录、不是验收标准或结论。** 它是现行统筹调度角色在现行边界内写的实施计划、团队分工与授权记录；方案 P2 仍是本轮已确认版本与验收基线来源。
5. **实施授权不等于验收通过。** 正式验收结论只有验收者 B2 一个来源；B2 写出前，任何角色不得宣称正式验收通过。
6. **历史不改。** 沟通记录、P2 方案、复核记录与全部既有历史记录（见 1.4）原样保留；只在本轮允许的现行文件上修改，changelog 与治理变更记录只追加。
7. **越界即停。** 需要扩大写集、改变 Section 1 路径（超出 BD1–BD4 已授权范围）、改代码或测试、改写历史或需要客户重新决策时，立即停止并报告（第 3.5 节）。

### 1.4 实施边界（明确不改；方案 §9.4）

| 范围 | 处理 |
| --- | --- |
| `scripts/`、`test/`、`dashboard/`、`assets/`、`.github/`（除宣传页发布声明不动） | 不改；`task_ops` 程序字段名与默认值不改（G6）。 |
| `doc/` 全部历史 | 不改写、不追溯。 |
| `docs/communication/` 与 `docs/scheduling/` 历史记录 | 不改；本计划是 `docs/scheduling/` 本轮唯一新增文件。 |
| `角色卡/策划/docs/design/` 既有设计（含本方案 P2 与复核记录）及既有方案 | 不改写、不加注；R1–R2 不在方案原文上改，在实施文本中按修正口径处理（第 6 节）。 |
| `角色卡/验收/docs/acceptance/` 既有 B1/B2（含 2026-12-25 三角色模型 criteria/result） | 不改；只新增本轮 2026-12-25 派活的 criteria/result 两个文件（BD3/BD4 后）。 |
| 所有 `changelog.md` 与 `references/governance-changelog.md` 旧条目 | 只追加 2026-12-25 派活条目，不修改旧条目（BD8、BD9、A12、A13）。 |
| 四份 `references/documentation-design.md`、`documentation-feature.md`、`documentation-change.md`、`documentation-fix.md` | 不改、不宣称已更新（G4）。 |
| `references/testing.md` 的 `Gate 2: Dynamic Evidence Verification` 标题 | 不改名、不删除（S8 明确保留；G13）。 |
| `site/style.css`、`site/main.js`、`site/sitemap.xml`、`.github/workflows/pages.yml` | 不改。 |
| 7 张自用 `角色卡/*/role-card.md` 与自用角色功能导航/当前功能文档（如 `角色卡/技能规范/feature-map.md`、`角色卡/技能规范/docs/feature/role-authority-split.md` 等） | 不改（O10 延续）；仅 BD5/BD6、BD8/BD9 按边界批次同步 `角色卡/策划/boundary.*` 说明与 `角色卡/验收/changelog.md`、`角色卡/策划/changelog.md` 追加条目。 |
| 已安装技能副本、`ans-studio` 等其他仓库 | 不改；不在本轮授权范围。 |
| `.ans/` 任务与凭证 | 不创建、不启用（G5）。 |
| `references/role-delegation.md` | 不创建（O2-B 未选）；不加入任何 Section 1。 |
| commit / push | 不做；由客户或可信操作端决定。 |

## 2. 团队与写集

### 2.1 团队判断（按方案第 9、14 节）

- 判断依据：P2 方案 §9 精确写集与 §8 口径、§14 实施阶段划分；复用现行固定角色与现有固定上下文，不新增角色、不合并、不改名（O10 延续）。
- 方案 §9 引言口径：本节“技能规范”指本仓库自用 `角色卡/技能规范` 角色；“治理”指本仓库治理边界绑定的内置 ANS 规划者治理职责上下文（现行 `角色卡/governance-boundary.md` 绑定内置 ANS 规划者的治理职责（承接原 ANS 人事））；实现由现有固定角色在其 Section 1 内完成。
- 本轮自上而下是“治理上下文（边界）→ 验收（B1）→ 技能规范 ∥ 治理写集 → 验收（B2）→ 规划者收尾通知客户”。技能级治理职责仍按既有独立固定治理上下文执行，本轮不改变其执行方式（F7）：不要求治理上下文列工作清单或另开同角色起草子上下文。

### 2.2 固定角色分工

| 角色（现行） | 本轮职责 | 本轮写集 | 明确不写 |
| --- | --- | --- | --- |
| 现行治理上下文（固定绑定内置 ANS 规划者的治理职责，按 `角色卡/governance-boundary.md`） | 先执行边界批次 BD1–BD9；同一固定上下文继续执行治理写集 A1–A15。 | 第 2.3 节 BD1–BD9（10 文件）；第 2.5 节 A1–A13（13 文件）。 | 技能规范写集 S1–S19；代码、测试；历史记录；验收 B1/B2；本计划。 |
| 技能规范（固定绑定 `角色卡/技能规范`） | 执行技能规范写集 S1–S19（S18 在 BD1/BD2 后；S19 可选）。 | 第 2.4 节 18 个必需文件（+可选 S19）。 | 角色定义类参考、角色卡、边界、`角色卡/技能规范/changelog.md`（归治理 A13）、代码、测试、验收文件。 |
| 验收（固定绑定 `角色卡/验收`，O10 不改名） | 边界批次完成且 BD3/BD4 生效后先写 B1 标准；技能规范与治理写集完成后写 B2 结果；发现返工退回对应实施者。 | 第 2.6 节 2 个文件（criteria、result）。 | 实施者文件、角色定义、边界、代码、测试、本计划；不改标准、不代改。 |
| 统筹调度（本上下文） | 写本实施计划；核对写集、接收证据、披露缺口（G1–G16、R1–R2、N1–N5）。 | 仅本文件。 | 技能文件、角色定义、角色卡、边界、代码、测试、验收结论。 |
| 规划者（收尾；唯一客户接口） | 实施与 B2 完成后记录实施结果并通知客户（记录在客户通道 `docs/communication/`；不用作闸门或验收确认）。 | 收尾记录。 | 不修改实施文件；不伪造闸门/验收通过。 |

### 2.3 边界批次 BD1–BD9（先行；10 个文件；执行者：现行治理上下文）

| 序号 | 文件 | 操作 | 内容要点 |
| --- | --- | --- | --- |
| BD1 | `角色卡/技能规范/boundary.md` | 修改（O8-A 必做） | Section 1 新增精确单文件 `角色卡/技能规范/docs/change/2026-12-25_change_three-role-delegation.md`（本轮技能规范变更记录）；用途说明同步；不批量开放 `docs/change/` 目录；不列 `references/role-delegation.md`（O2-B 未选）。 |
| BD2 | `角色卡/技能规范/boundary.yaml` | 修改（O8-A 必做） | 与 BD1 同步（entries/notes 逐项一致）。 |
| BD3 | `角色卡/验收/boundary.md` | 修改（O8-A 必做） | Section 1 新增精确单文件 `角色卡/验收/docs/acceptance/2026-12-25_three-role-delegation-criteria.md`、`角色卡/验收/docs/acceptance/2026-12-25_three-role-delegation-result.md`（本轮 B1/B2）；保留既有 B1/B2（含 2026-12-25 三角色模型两文件）。 |
| BD4 | `角色卡/验收/boundary.yaml` | 修改（O8-A 必做） | 与 BD3 同步。 |
| BD5 | `角色卡/策划/boundary.md` | 修改（推荐，仅用途/说明文字，不改路径） | 在 `角色卡/策划/docs/design/` 行用途与说明段补充：工作清单（`YYYY-MM-DD_work-list_<topic>.md`）与起草草稿（`YYYY-MM-DD_draft_<topic>_<item>.md`）也落该目录，属于本角色工作文档；说明本轮派活规则不新增、不放宽本仓库 Section 1 路径，策划自用角色不改名；该说明不构成新授权。 |
| BD6 | `角色卡/策划/boundary.yaml` | 修改（推荐；与 BD5 同步） | 与 BD5 同步（notes/用途一致）。 |
| BD7 | `角色卡/governance-boundary.md` / `角色卡/governance-boundary.yaml`（2 文件） | 修改（可选说明；O2-A 时仅说明） | 追加/更新 2026-12-25 派活规则说明段：客户指令记录引用、治理上下文与技能规范/验收写集分工、无新路径（O2-A 时仅说明；O2-B 未选，不加 `references/role-delegation.md` 路径）；只追加，不改旧说明段与历史附录段。 |
| BD8 | `角色卡/验收/changelog.md` | 追加条目（O8-A 必做；BD3/BD4 后） | 追加 2026-12-25 派活规则条目：记录本轮验收边界新增的 B1/B2 精确路径（O8-A）；只追加、不改旧条目。上一轮（2026-12-25 三角色模型）未追加本文件，本轮按更早边界批次（2026-10-22/10-23）惯例补追加，并在治理变更记录披露差异（F11）。 |
| BD9 | `角色卡/策划/changelog.md` | 追加条目（O8-A 必做；BD5/BD6 后） | 追加 2026-12-25 派活规则条目：记录策划边界用途/说明文字同步（工作清单与草稿落该目录，不改路径）；只追加、不改旧条目；同上披露与上一轮先例的差异（F11）。 |

边界批次必须最先执行：本轮新增的技能规范变更记录路径（S18）与验收 B1/B2 两个路径当前不在任何 Section 1 内（G1、G2，本计划写盘前已只读核实，见 2.7）；未授权前任何人不能创建。BD1–BD4 均为“新增精确单文件”，不得顺带新增其他路径或放宽既有路径。BD5–BD7 为方案 §9.1 的推荐/可选说明项（C14“BD5–BD7 按选择”），不改变任何路径与权限；本轮按设计推荐纳入边界批次一并执行，如未执行须在交付报告中记录缺口，不影响 BD1–BD4、BD8–BD9 的强制。BD8/BD9 在方案 §9.1 行的操作写“推荐”，但 §9.1 引言只在 O8-B 时排除 BD8–BD9、C14 亦列其为写集（R1）；本计划口径：O8-A 已选，BD8/BD9 按边界批次必做执行（只追加）。

### 2.4 技能规范写集 S1–S19（执行者：技能规范；14 个文件在技能规范 Section 1 内；S18 需 BD1/BD2 先完成）

| 序号 | 文件 | 操作 | 必须完成的修改（要点；完整口径见方案 §8.2 同行与 §9.2 同行） |
| --- | --- | --- | --- |
| S1 | `SKILL.md` | 修改 | 管理角色与运行架构部分加入派活原则：三个内置管理角色先列工作清单、把可并行产出派给同角色子上下文/本阶段下属、主上下文汇总审校判断；管理性产出（客户沟通与闸门记录、授权、工作清单、团队方案、验收标准/B1、B2、决策与通知、最终写入、凭证）留主上下文；规划者可启动同角色起草子上下文 `D1–D4`（0–4）与既有复核上下文；验收者主上下文 0–4 证据子上下文 `E1–E4` 不变；执行者并行派执行阶段工作角色与自身管理性产出留主上下文；子代理输入契约、并行条件、上限、回退与缺口；更新 `Role Binding and Handoff` 交接表（增规划者→规划者起草子上下文；执行阶段工作角色仍只由执行者调度）、`Built-in Management Roles` 表与默认范围说明（工作清单/草稿文件名）、`Governing Invariants` 相关句；保留全部现有锚点（含 `#built-in-management-roles`、`#built-in-role-ans-team-formation`、`#work-types-and-the-fix-fast-path`、`#role-binding-and-handoff`）。 |
| S2 | `SKILL.zh.md` | 修改 | 与 S1 同口径中文修改：工作清单、并行子代理、管理性产出边界、上限与回退、输入契约；保留现有结构与链接。 |
| S3 | `README.md` | 修改 | 角色分工表与“日常开发怎样进行”“新项目”“按角色看架构”等段落加入管理角色先列工作清单、并行派子代理、汇总判断；说明工作清单位置与 `D1–D4`/`E1–E4` 编号；说明本仓库自用角色仍按 O10 不改名；不改变历史段落。 |
| S4 | `references/workflow.md` | 修改 | **O2-A 已选**：新增 `## Delegation Work Lists and Parallel Subagents` 作为通用单一来源：原则与适用范围（治理职责上下文不改变执行方式）、管理性产出 vs 产出性工作边界（含验收默认单上下文例外）、工作清单字段/格式/状态/位置、子代理类型（同角色起草、只读复核、只读证据、执行阶段工作角色、可选执行者起草仅 O5-B 不启用；不另设同角色只读调研子上下文，单次调研归同角色起草子上下文、持续角色归 `owner: planner` 下属）、并行条件、上限（验收 0–4、规划起草 0–4（O3）、执行者按现有可用容量（O9，不新增固定数字））、编号（`D1–D4`/`E1–E4`）、输入契约与禁止事项、**最小草稿/回报契约与失败语义（F8）**、写集收窄与防冲突、回退（O1 仅限起草子上下文；验收按 `acceptance-parallel-evidence.md`；工作角色按现有规则）、与闸门/团队方案/task_ops 关系；更新 `## Runtime Role Architecture` 硬规则（规划者主上下文启动同角色起草子上下文；规划者起草、汇总；复核上下文不变；验收者 0–4 证据子上下文；执行阶段工作角色只经执行者）；在 `## Contracts Between Roles` 增补工作清单契约（提供者：各管理角色主上下文；消费者：其子上下文/工作角色；内容：工作项/输出/负责/写集/依赖/并行或顺序/状态；失败语义：缺字段或写集重叠→不并行派发，顺序/合并/记录缺口）；更新 New/Change/Refactor 流程中规划者起草步骤为主上下文列清单、起草子上下文写草稿、主上下文汇总成稿；更新 `Who Judges What` 的 Records 行提及工作清单；保留全部旧锚点。 |
| S5 | `references/role-card.md` | 修改 | 内置管理角色按参考文件即角色卡；补充管理角色以工作清单和并行子代理工作、同角色子上下文不是角色、不建卡/边界、不增加角色数量；工作角色仍按 `归属 (owner)` 与 Section 1；不改现有模板结构。 |
| S6 | `references/module-boundary.md` | 修改 | 说明同角色起草/证据子上下文不需要 Section 1 或项目边界；起草子上下文的写权限是主上下文从角色默认范围收窄到指定草稿路径（不是新增 Section 1 路径）；证据子上下文无写路径；工作角色边界机制不变；工作清单/草稿是普通角色工作文档，不替代 Section 1。 |
| S7 | `references/documentation.md` | 修改 | 增加工作清单（`YYYY-MM-DD_work-list_<topic>.md`）与起草草稿（`YYYY-MM-DD_draft_<topic>_<item>.md`）的命名、位置与用途；说明它们不是确认版本、不是验收基线、不是任务状态；更新“放在谁的目录”与文档选择表相关行；不改变现有四类文档写法与交付说明。 |
| S8 | `references/testing.md` | 修改 | 补充：管理角色派活/并行子代理不改变 T0–T3 风险分档、证据要求、复用与全量回归规则；子代理/工作角色产出的测试与检查是原始证据，仍由执行者接收入变更包、验收者核对判断；保留 `Gate 2: Dynamic Evidence Verification` 标题原样。 |
| S9 | `references/bootstrap-workflow.md` | 修改 | bootstrap 时由归属阶段上级主上下文先列工作清单、按团队方案派工；落卡最终写入由主上下文（O5-B 未选，不写执行者同角色起草子上下文）；不改变 bootstrap 路径、角色、验收与 `docs/` 脚手架规则。 |
| S10 | `references/task-operations.md` | 修改 | 说明：`schedulerToken` 只在执行者主上下文、`acceptanceToken` 只在验收者主上下文，子上下文不持有凭证、不调用任务接口；任务状态只经 `task_ops` 由主上下文写入；工作清单不是任务状态（启用 task_ops 时以任务记录为准）；并行派发沿用逐角色授权、预留、精确 `writeFiles` 与节点 `writeSet`；不改程序字段、默认值与代码。 |
| S11 | `references/action-policy.md` | 修改 | 补充管理角色默认派活、先列工作清单；起草子上下文不可用时按 O1-A 回退并披露缺口（验收证据与执行阶段工作角色沿用现行规则，不受 O1 影响）；不因内部派活向客户提问；运行架构句补充规划者同角色起草子上下文；闸门与授权规则不变。 |
| S12 | `references/evidence.md` | 修改 | 补充：子代理/工作角色产出是原始证据或草稿，不是验收结论；草稿不是证据/基线；验收者证据子上下文只读、只交证据；主上下文核对原始证据；不改变证据失效/复用规则。 |
| S13 | `references/coordination.md` | 修改 | 补充工作清单记录派活与状态；同角色起草/证据子上下文只向启动它的主上下文回报；工作角色向执行者回报，执行者向规划者汇总；不改变协调层级与表格结构。 |
| S14 | `references/meeting.md` | 修改 | 会议主持仍为规划者（客户/端到端）或执行者（任务级）主上下文；参与者仍在独立固定上下文发言；派活不增加会议角色或参会者；不改变会议规则。 |
| S15 | `references/proposal-review.md` | 修改 | 说明实现提案审核对象/流程不变；同角色起草子上下文不是提案所有者，草稿不直接进入审核；审核仍针对所有者提交的提案；运行架构句与 S1/S4 同步。 |
| S16 | `site/index.html` | 修改 | 宣传页在角色/步骤/FAQ 中补充“三个管理角色先列工作清单、并行开子代理、汇总审校判断”的说明；不改变页面结构与样式。 |
| S17 | `site/en/index.html` | 修改 | 与 S16 同口径英文修改。 |
| S18 | `角色卡/技能规范/docs/change/2026-12-25_change_three-role-delegation.md` | 新建（O8-A 已选；仅 BD1/BD2 完成后） | 技能规范本轮实际变更记录：变更依据、覆盖文件与修改摘要、口径一致点、验证结果、未改范围、缺口。 |
| S19 | `角色卡/技能规范/memo.md` | 修改（可选） | 私有续接线索（非规则，不扩大写权）。 |

**明确不修改（技能规范）**：`references/documentation-design.md`、`documentation-feature.md`、`documentation-change.md`、`documentation-fix.md`（无 Section 1 的既有缺口，G4）；未列入 S1–S19 的其余参考（`references/architecture.md`、`api-spec.md`、`feature-point.md`、`project-rules.md`、`role-memo.md`、`shared-directories.md`、`group-leadership.md`、`project-context.md`、`role-architecture-viewer.md`、`dashboard.md`、`entrypoint.md`、`interface.md`、`model.md`、`provider.md`、`service.md`、`pipeline.md`、`functional-description.md`、`code-atlas.md`、`role-atlas.md` 等，未涉及派活语义）；`site/style.css`、`site/main.js`、`site/sitemap.xml`、`.github/`；代码与测试。技能规范不写 `角色卡/技能规范/changelog.md`（归治理 A13）、不写角色定义类参考、不写任何边界。若实施时发现某未列共享参考必须修改，按原规则停止并报告规划者修订写集，不得先改后补。

### 2.5 治理写集 A1–A15（执行者：规划者治理职责上下文 = 同一固定治理上下文；13 个文件）

| 序号 | 文件 | 操作 | 必须完成的修改（要点；完整口径见方案 §8.2 同行与 §9.3 同行） |
| --- | --- | --- | --- |
| A1 | `references/planner-role.md` | 修改 | 职责：加入“先列工作清单、开同角色起草子上下文 `D1–D4` 并行起草、主上下文汇总审校成稿”；默认写范围：加入工作清单与草稿文件名；项目方案段：改写为工作清单 + 起草子上下文 + 主上下文汇总/审校/冲突处理/最终写；明确团队方案、闸门 0/1、客户沟通、复核处置、闭环决策仍主上下文；复核规则链接不变；调研（单次调研归同角色起草子上下文，持续角色归 `owner: planner` 下属）与规划阶段下属规则；执行原则与不做什么（不把判断/最终写入/客户通道外包；不启动执行阶段工作角色；不启动验收者证据子上下文；技能级治理职责仍按既有独立固定治理上下文执行，本轮不改变其方式）；必读资料链接 `workflow.md` 新节（O2-A）；保留 `#五维判断与决策表` 锚点与原有结构。 |
| A2 | `references/executor-role.md` | 修改 | 职责：加入“接收后先列工作清单（执行阶段角色阶段/节点 + 自身管理项）”；并行派执行阶段工作角色作为原则（现有条件保留，不新增固定并发数字默认（O9-A）；O9-B 未选不写“建议默认 ≤4”）；明确自身落卡最终写入、`roleDefinitions`/候选配置、预检与书面核对、调度记录与 `task_ops` 状态、变更包确认与交接、放行/返工/补证/停止/转换、任务级会议留在主上下文；`schedulerToken` 不交子上下文；同角色起草子上下文不启用（O5-A，不写其现行授权）；默认写范围加入工作清单文件名（草稿文件名仅在 O5-B 时适用，不写）；工作清单状态与 `task_ops` 状态关系以 `task_ops` 为准；不做什么补充；保留 `#交接与旧项目迁移` 锚点。 |
| A3 | `references/verifier-role.md` | 修改 | 职责：加入“先列取证工作清单（与分配矩阵一致）、0–4 只读证据子上下文并行取证、主上下文汇总复核判唯一 B2”；明确 B1、B2、冲突处理与判断留主上下文；**明确验收者沿用现行阈值与默认单上下文规则：0 个证据子上下文时由主上下文自行取证不视为违反新原则（F5），本方案不新增必须并行要求**；默认写范围加入工作清单文件名（可与 B1/来源记录合并）；不做什么补充；链接 `workflow.md` 新节（O2-A）与 `acceptance-parallel-evidence.md`。 |
| A4 | `references/authority-matrix.md` | 修改/重写相关行 | 总原则加入派活原则及治理上下文不改变；角色矩阵新增“工作清单与并行派活”维度/列：规划者（工作清单、`D1–D4` 起草子上下文、同角色只读复核上下文、执行者/验收者主上下文、`owner: planner` 下属；不启动执行阶段工作角色）、执行者（工作清单、执行阶段工作角色唯一调度口；不启用同角色起草；不启动内置角色/其他阶段；凭证在主上下文；并行不新增固定数字（O9-A））、验收者（工作清单、`E1–E4` 0–4 只读证据子上下文、`owner: verifier` 下属；默认单上下文允许；不派发执行阶段）；管理性产出不外包清单；禁止事项补充（子上下文写最终文件/作判断/持凭证/联系客户等）；仍为汇总视图，不新增权限；保留 `planner-role.md#五维判断与决策表` 链接。 |
| A5 | `references/planning-proposal-review.md` | 修改 | 明确：起草子上下文不是作者、不启动复核、不处置复核发现；作者为规划者主上下文；复核上下文仍由主上下文在起草汇总成稿后启动；复核对象是主上下文汇总后的方案版本；起草/合并过程不替代复核；其余 OD/MK/L、轻量/完整、三种建议、作者处置、复用、缺口/豁免不变。 |
| A6 | `references/acceptance-parallel-evidence.md` | 修改 | 验收者取证工作清单与 workflow 工作清单字段/状态对齐（分配矩阵为核心，增加状态列，只由主上下文更新）；`E1–E4` 是同一验收者角色上下文编号；任务书/回报字段、分组、0–4、阈值、合并复核、冲突处理、候选冻结、来源记录、回退与缺口披露、唯一 B2 不变；补充“B1/B2 不由证据子上下文产生”。 |
| A7 | `references/project-role.md` | 修改（小同步） | 说明项目管理角色由执行者按团队方案和工作清单派发；并行条件、写集隔离与验收不变；链接更新。 |
| A8 | `references/test-role.md` | 修改（小同步） | 同上（测试角色由执行者按工作清单派发；证据与验收者 B1/B2 关系不变）。 |
| A9 | `references/built-in-assembly.md` | 修改（小同步） | 同上（装配角色按工作清单派发与并行条件）。 |
| A10 | `references/built-in-boundary.md` | 修改 | Section 1 三份角色参考的用途说明同步加入“工作清单、并行起草/取证委托与主上下文汇总”；O2-B 未选，不新增 `references/role-delegation.md` 路径；其余路径不变；说明段同步派活原则与 O10 不改名。 |
| A11 | `references/built-in-boundary.yaml` | 修改 | 与 A10 同步（entries/notes 一致）。 |
| A12 | `references/governance-changelog.md` | 顶部追加 | 2026-12-25 派活规则条目：客户原话与“改”、沟通记录引用、工作清单/并行子代理/汇总原则、写集批次、客户闸门 1 选项选择结果（引用沟通记录与本计划 §1.2 的实际记录，不伪造）、角色 changelog 是否追加的说明（BD8/BD9 与上一轮差异，F11）、未伪造确认、缺口与未改代码/测试；不改旧条目。 |
| A13 | `角色卡/技能规范/changelog.md` | 追加（治理上下文） | 追加 2026-12-25 派活规则条目：登记技能规范本轮批次、S18 变更记录路径（O8-A）、验证与缺口；该文件不在技能规范 Section 1，由治理上下文按上一轮（2026-12-25 三角色模型方案）G15 / 治理写集 A21 先例追加（F9）；只追加、不改旧条目。 |
| A14 | （非独立文件）链接与一致性核对 | 校验 | O2-A 已选：核对 `workflow.md#delegation-work-lists-and-parallel-subagents` 与 A1–A13/S1–S19 的链接/锚点互相解析；不核对 O2-B 的 `references/role-delegation.md`（未选、不存在）。 |
| A15 | （仅 O2-B）`references/role-delegation.md` | **未选，不实施** | O2-B 未选：不新建该文件；不在治理边界、默认内置边界或技能规范 Section 1 增加该路径；不出现“治理写集 A15 新建”的实际动作。 |

**明确不修改（治理写集之外）**：见 1.4；另 7 张自用角色卡不修改（O10）。

### 2.6 验收 B1/B2（执行者：验收者 = 固定绑定 `角色卡/验收` 上下文）

| 序号 | 文件 | 时机 | 要求 |
| --- | --- | --- | --- |
| B1 | `角色卡/验收/docs/acceptance/2026-12-25_three-role-delegation-criteria.md` | 边界批次 BD1–BD4（及 BD5–BD9）完成后、内容批次开始前 | 从客户确认的 P2 方案 §11 完成标准 C1–C18 派生（按客户选定 O1–O9 全 A：O2-A 时 C1/C15 核对 `references/workflow.md#delegation-work-lists-and-parallel-subagents`；C6 按 O3-A=4、O9-A 不新增固定数字；C4/C7/C8/C12 按 O5-A、O4-A、O6-A、O1-A）；不改写、不新增、不加严、不放宽；逐条写 ID、方案条目、需要的证据、判断口径。可按复核记录 R1–R2 注明解释口径（R1：O8-A 下 BD8/BD9 按边界批次必做执行；R2：O1-B 与 O6/O9 交互按正文口径）；不把 R1–R2 当作新增标准。 |
| B2 | `角色卡/验收/docs/acceptance/2026-12-25_three-role-delegation-result.md` | 技能规范与治理写集都完成后 | 按同一 B1、当前候选与原始证据逐行判 `pass` / `fail` / `insufficient evidence` / `not applicable`（须写依据），给出唯一总体结论（通过 / 返工 / 证据不足）。发现 `fail` 退回对应实施者（技能规范或治理上下文）；修正后按同一 B1 重判。B2 前不宣称正式验收通过。 |

### 2.7 写集不相交与 Section 1 现状核对（只读核对，2026-12-25）

**不相交/归属约定：**

- `references/role-card.md`、`workflow.md`、`module-boundary.md`、`documentation.md`、`testing.md`、`bootstrap-workflow.md`、`task-operations.md`、`action-policy.md`、`evidence.md`、`coordination.md`、`meeting.md`、`proposal-review.md`、`SKILL.md`、`SKILL.zh.md`、`README.md`、`site/index.html`、`site/en/index.html`、`角色卡/技能规范/memo.md` 归技能规范（S）。
- `references/planner-role.md`、`executor-role.md`、`verifier-role.md`、`authority-matrix.md`、`planning-proposal-review.md`、`acceptance-parallel-evidence.md`、`project-role.md`、`test-role.md`、`built-in-assembly.md`、`built-in-boundary.md`、`built-in-boundary.yaml`、`governance-changelog.md`、`角色卡/技能规范/changelog.md` 归治理（A）。
- `角色卡/技能规范/boundary.md` / `.yaml`、`角色卡/验收/boundary.md` / `.yaml`、`角色卡/策划/boundary.md` / `.yaml`、`角色卡/governance-boundary.md` / `.yaml`、`角色卡/验收/changelog.md`、`角色卡/策划/changelog.md` 归边界批次（治理上下文），技能规范与验收不写自己的边界。
- `references/role-delegation.md`：O2-B 未选，不归任何写集、不创建。
- 两个内容批次必须口径一致（第 3.3 节）。

**当前 Section 1 状态核对结果（写盘前实测）：**

| 目标 | 当前是否在对应 Section 1 | 依据与结论 |
| --- | --- | --- |
| BD1/BD2 `角色卡/技能规范/boundary.md` / `.yaml` | 是 | `角色卡/governance-boundary.md` Section 1 第 16–17 行；治理上下文可写。 |
| BD3/BD4 `角色卡/验收/boundary.md` / `.yaml` | 是 | 治理边界第 28–29 行。 |
| BD5/BD6 `角色卡/策划/boundary.md` / `.yaml` | 是 | 治理边界第 36–37 行。 |
| BD7 `角色卡/governance-boundary.md` / `.yaml` | 是 | 治理边界第 56–57 行（自身）。 |
| BD8/BD9 `角色卡/验收/changelog.md`、`角色卡/策划/changelog.md` | 是 | 治理边界第 30、38 行。 |
| S1–S17、S19 | 是 | 均在 `角色卡/技能规范/boundary.md` Section 1（第 7–54 行；如 `SKILL.md` 第 7 行、`workflow.md` 第 22 行、`role-card.md` 第 10 行、`module-boundary.md` 第 12 行、`documentation.md` 第 14 行、`testing.md` 第 16 行、`bootstrap-workflow.md` 第 11 行、`task-operations.md` 第 19 行、`action-policy.md` 第 27 行、`evidence.md` 第 21 行、`coordination.md` 第 20 行、`meeting.md` 第 18 行、`proposal-review.md` 第 15 行、`site/index.html` 第 48 行、`site/en/index.html` 第 49 行、`memo.md` 第 33 行）；YAML 镜像逐项一致。 |
| S18 `角色卡/技能规范/docs/change/2026-12-25_change_three-role-delegation.md` | 否（当前不存在，且不在 Section 1） | G1；BD1/BD2 新增精确单文件后由技能规范新建（Section 1 无 `docs/change/` 目录授权，不得批量开放）。 |
| A1–A13 | 是 | 治理边界第 39–41、44、48–55 行与第 18 行（`planner-role.md` 39、`executor-role.md` 40、`verifier-role.md` 41、`planning-proposal-review.md` 44、`acceptance-parallel-evidence.md` 48、`authority-matrix.md` 49、`project-role.md` 50、`test-role.md` 51、`built-in-assembly.md` 52、`built-in-boundary.md`/`.yaml` 53–54、`governance-changelog.md` 55、`角色卡/技能规范/changelog.md` 18）；YAML 镜像一致。 |
| A13 `角色卡/技能规范/changelog.md` | 是（治理边界第 18 行）；不在技能规范 Section 1 | G3；由治理上下文追加，技能规范不写。 |
| A14 | 非独立文件 | 校验项；由 A 批与 S 批共同满足。 |
| A15 `references/role-delegation.md` | 否（当前不存在；技能规范 Section 1 未列；治理边界未列） | O2-B 未选，不实施、不新增路径。 |
| B1/B2 两个 2026-12-25 验收文件 | 否（当前不存在，且不在 Section 1） | G2；BD3/BD4 新增精确单文件后由验收者写。验收边界现有第 18–19 行为上一轮（三角色模型）B1/B2，保留不动。 |
| 本计划 `docs/scheduling/2026-12-25_three-role-delegation-implementation.md` | 是 | 统筹边界 Section 1 条件目录 `docs/scheduling/`（`角色卡/统筹调度/boundary.md` 第 11 行；YAML 同步）。 |

**结论：** BD1–BD9 要改的 10 个边界文件全部在治理上下文自己的 Section 1 内，无“不能写的位置”；S、A 两批除 S18 外均在各自 Section 1 内，而 S18 与 B1/B2 正是由先行的边界批次 BD1–BD4 授权；S1–S17、S19 与 A1–A13 现有文件均已存在。

### 2.8 明确不修改（总表，方案 §9.4）

`scripts/`、`test/`、`dashboard/`、`assets/`、`.github/`（除宣传页发布声明不动）；`doc/` 全部历史；`docs/communication/` 与 `docs/scheduling/` 历史记录（本计划除外）；`角色卡/策划/docs/design/` 既有设计（含方案 P2、复核记录、既有方案）；`角色卡/验收/docs/acceptance/` 既有 B1/B2；所有 changelog 与 `governance-changelog.md` 旧条目；四份 `documentation-*.md`；`references/testing.md` 的 `Gate 2: Dynamic Evidence Verification`；7 张自用角色卡（O10）与功能导航/当前功能文档（O10 残留）；已安装技能副本；`ans-studio` 等其他仓库；`references/role-delegation.md`（O2-B 未选）。

## 3. 依赖与顺序

### 3.1 顺序

```text
① 边界批次 BD1–BD9（现行治理上下文，绑定内置 ANS 规划者的治理职责；10 文件）
   ├── BD1/BD2 → 授权 S18（技能规范变更记录）路径
   ├── BD3/BD4 → 授权本轮验收 B1/B2 两个路径
   └── BD8/BD9 → 角色 changelog 追加（只追加）
② 验收者写 B1 标准（角色卡/验收/docs/acceptance/2026-12-25_three-role-delegation-criteria.md）
③ 内容批次（可并行，写集不相交）：
     技能规范 S1–S19（S18 仅 BD1/BD2 后；S19 可选）
     治理写集 A1–A15（A14 非文件核对；A15 未选不实施）
④ 验收者写 B2 结果（角色卡/验收/docs/acceptance/2026-12-25_three-role-delegation-result.md）
   └── fail / 证据不足 → 退回对应实施者修正 → 按同一 B1 重判
⑤ 规划者记录实施结果并通知客户（客户通道 docs/communication/；不伪造闸门或验收确认）
```

### 3.2 各阶段进入/退出条件

| 阶段 | 进入条件 | 退出条件 |
| --- | --- | --- |
| ① 边界批次 BD1–BD9 | 本计划写盘（含客户实施授权，1.1–1.3） | 10 个边界文件按 BD1–BD9 完成且 MD/YAML 一致；S18 路径与 B1/B2 路径已生效；提交证据给统筹。 |
| ② B1 标准 | 边界批次完成（BD3/BD4 已授权验收文件路径） | criteria 文件落盘，覆盖 C1–C18 且未增删标准；提交给统筹。 |
| ③ 技能规范 ∥ 治理写集 | 边界批次完成 + B1 标准落盘 | S1–S17 修改、S18 新建（BD1/BD2 后）、S19（可选）；A1–A13 修改/追加、A14 核对完成；各自验证证据齐全。 |
| ④ B2 结果 | 技能规范与治理写集均完成 | result 文件落盘：逐行判断 + 唯一总体结论；无未处置 fail。 |
| ⑤ 收尾 | B2 写出且结论为通过 | 规划者在客户通道记录实施结果并通知客户；本计划 §5.2 证据接收表由统筹填写。 |

### 3.3 两批并行时的口径一致点

技能规范与治理写集并行期间，必须共享同一口径（以客户确认的 P2 方案与 O1–O9 全 A 为准）：

1. **不变量**：三个内置管理角色与 `roleId`（`planner`、`executor`、`verifier`）；无第四个内置管理角色；客户窗口只绑定规划者；规划者唯一客户接口；执行者执行阶段唯一调度口；一个上下文一个角色；各阶段自招与 `归属 (owner)`；Section 1 唯一白名单、YAML 同步副本、未列只读、交集只能缩小。
2. **闸门**：只有闸门 0（意图）与闸门 1（方案）；闸门 2 仍取消；团队方案不是客户确认点；客户实施授权仍是派发前提；默认勾选、团队共识、方案已写完、工具成功和沉默不是同意；不新增客户确认点。
3. **单一来源（O2-A）**：通用原则、工作清单字段/格式/位置/状态、子代理类型、并行条件、上限、输入契约、最小草稿/回报契约与失败语义、防冲突、回退只在 `references/workflow.md` 新节 `## Delegation Work Lists and Parallel Subagents`（锚点 `delegation-work-lists-and-parallel-subagents`）完整定义一次；其他文件只摘要并链接，无第二套完整字段表；不创建 `references/role-delegation.md`。
4. **管理性产出 vs 产出性工作**：客户沟通与闸门记录、客户授权、工作清单、团队方案、验收标准定稿/B1、B2、闭环决策、最终写入、凭证、各判断权必须主上下文；产出性起草/调研/取证/执行阶段实现可派；判断权分配不变；技能级治理职责上下文执行方式不变（F7）。
5. **工作清单（O7-A）**：字段为编号（`W1`…）、工作项、输出、负责子代理/子上下文、写集、依赖、并行或顺序、状态（可加备注）；负责取值枚举完整：`主上下文`、`D1–D4`、同角色只读复核上下文、`E1–E4`、本阶段下属 `<roleId>`、执行阶段工作角色 `<roleId>`（仅执行者工作清单），不得指派非本阶段角色；Markdown 表格；状态集合：`待派发` / `已派发（进行中）` / `已回报待汇总` / `已采纳（验收者为已复核）` / `返工` / `阻塞` / `已取消`，只由主上下文更新；位置：规划者 `docs/planning/`（本仓库覆盖 `角色卡/策划/docs/design/`）、执行者 `docs/scheduling/`、验收者 `docs/acceptance/`；命名 `YYYY-MM-DD_work-list_<topic>.md`；工作清单不是客户闸门、团队方案、任务状态或验收基线；每个管理角色任务都形成工作清单（可最小一行或既有获准记录一节）；执行阶段工作项状态对应以 `task_ops` 为准。
6. **子代理类型**：同角色起草子上下文（规划者 `D1–D4`；验收者只读证据 `E1–E4`；执行者同角色起草不启用（O5-A））与本阶段下属工作角色（`owner` = `planner` / `executor` / `verifier`）；不另设“同角色只读调研子上下文”（单次调研归 `D1–D4` 起草子上下文写调研草稿，持续角色归 `owner: planner` 下属）；同角色多上下文不增加角色数量、不建卡/边界；一个上下文一个角色。
7. **并行条件**：写集不相交、依赖已满足、上下文资源可用（授权/工具/容量）、角色与阶段允许、输入交付口径一致；不满足则顺序/合并/回退并记录；执行阶段工作角色并行沿用授权/预留/依赖/写集冲突检查。
8. **上限**：验收者证据子上下文 0–4 不变（主上下文不计），默认单上下文允许（0 个证据子上下文时主上下文自行取证不视为违反新原则，F5）；规划者并行起草 0–4（O3-A=4；主上下文与复核上下文不计；小任务 0 或 1）；执行者执行阶段派发不新增固定数字默认（O9-A），沿用可用容量 + 授权/预留 + 写集/冲突检查；工作清单记录实际并行数与理由；复核上下文不计入并行起草上限。
9. **输入契约与禁止事项**：只传角色、边界或默认范围（含起草子上下文收窄写集/证据只读范围）、授权、任务输入、交付要求；不传完整对话、客户聊天重放、其他子上下文结果（除非主上下文明确提供）、凭证；子上下文禁止联系客户、声称闸门/授权/结论、改角色、写越界文件、持凭证、派发或启动其他上下文、改工作清单/最终文件、commit/push；只向启动它的主上下文回报。
10. **规划者派活流程**：闸门 0 确认后（或只读准备）列工作清单，拆项目方案与调研；起草子上下文并行写互不相交草稿（O4-A，`YYYY-MM-DD_draft_<topic>_<item>.md`）或按 §5.5/C12 在不能写文件时回报正文；不写最终方案/团队方案/工作清单/闸门/客户记录；主上下文汇总、审校、合并成稿、逐项处置复核发现；复核上下文仍由主上下文在汇总后启动；起草子上下文不是作者、不启动复核、不处置复核发现（A5）；小任务按 O6-A 主上下文直接起草并记录理由（O1-B 未选，O6-A 生效）。
11. **最小草稿/回报契约与失败语义（F8）**：工作项编号、输入版本引用、草稿正文/文件路径、来源依据（区分已核实/推断/待核实）、假设与未决问题、未覆盖范围与限制、不含结论声明；缺字段/越界/含结论视为未完成 → 退回原起草子上下文返工一次或由主上下文在既有授权内补齐/按 O1-A 回退并记录缺口，不得当已采纳。
12. **回退（O1-A，范围仅限起草子上下文）**：规划者起草子上下文不可用 → 主上下文回退完成起草并在工作清单备注与对应记录写明原因、受影响工作项、是否影响质量/时长，不得静默；验收者证据子上下文不可用沿用 `references/acceptance-parallel-evidence.md` 第 6、7 节（默认单上下文、回退单上下文并记录缺口），不受 O1 影响；执行阶段工作角色无法启动沿用 `references/executor-role.md` 现有规则（准备交接、保留待办并报告），不受 O1 影响；不得为并行降低证据要求、改分组边界或降风险档位；并行不可用不等于通过或失败。
13. **执行者派活**：按团队方案与工作清单拆执行阶段工作角色阶段/节点及自身管理项；并行派各执行阶段工作角色；自身落卡最终写入、`roleDefinitions`/候选配置、预检与书面核对、调度记录、`task_ops` 状态写入、变更包确认与直接交接、放行/返工/补证/停止/转换记录、任务级会议留在主上下文；`schedulerToken` 不交子上下文；不启动内置角色或其他阶段；不启用同角色起草子上下文（O5-A）。
14. **验收者派活**：B1 由验收者主上下文派生（不派）；按 B1 与变更包列取证工作清单（与分配矩阵一致、含状态）；开 0–4 个只读证据子上下文 `E1–E4` 并行取证；主上下文合并、复核原始证据、冲突处理、逐行判断、写唯一 B2；子上下文只读、无写路径、无 `acceptanceToken`、不给结论、不派发；B2 唯一；阈值/回退/缺口披露不变；工作清单状态只由主上下文更新。
15. **验证与任务**：派活/并行不改变 T0–T3、证据要求、复用与全量回归规则；子代理产出是原始证据或草稿；`Gate 2: Dynamic Evidence Verification` 标题不变；`task_ops` 字段名与默认值不改，文档继续要求显式配置 `schedulerRoleId: executor`、`acceptanceAuthority.roleId: verifier`（G6）；本仓库无 `.ans/project.json`，不启用任务（G5）；不改代码/测试；不 commit/push。

### 3.4 返工与证据

- 实施者各自向统筹回报：实际改动文件清单（与写集逐项对应）、检索与链接检查结果、`git diff --check` 退出码、未完成项与越界风险、声明未改代码/测试/边界外文件、未 commit/push、未宣称验收通过。
- B2 发现 `fail`：验收者只报告事实（哪条标准未满足、证据是什么），退回对应实施者；实施者修正后按同一 B1 重判；不重新分类、不扩大需求、不改标准。
- 同一问题两次修正仍 `fail`：停止，交规划者/统筹判断。

### 3.5 停止条件（任一出现即停止并报告）

1. 需要修改的文件不在实施者当前 Section 1 内（含边界批次完成前要创建 S18、B1/B2 两个 2026-12-25 文件）。
2. 需要新增、合并、改名角色，或改变角色名册、边界路径（超出 BD1–BD4 授权）、程序权限。
3. 需要修改代码、测试、`scripts/`、`dashboard/`、`assets/`，或进入 `ans-studio` 等其他仓库、同步已安装副本。
4. 需要改写历史记录、历史 changelog 条目、既有设计/验收文档、方案 P2/复核记录/沟通记录原文。
5. 需要启用未选选项（O1-B、O2-B/A15/`references/role-delegation.md`、O3-B/O3-C、O4-B 作默认、O5-B、O6-B、O7-B、O8-B、O9-B）。
6. 发现客户确认与实际文件状态存在歧义、需要客户重新决策，或需要客户新增治理同意（新增或扩大任何角色权力）。
7. 需要修改本计划写集、顺序或验证标准。

停止时保留已完成且未越界的改动，记录事实与缺口，交统筹；统筹报告规划者/沟通按客户渠道处理，不自行扩权或补造确认。

## 4. 验证要求（方案第 12 节）

由各实施者自检、验收者 B2 核对；可运行一次性只读检查命令，**不把检查脚本写进仓库、不改代码**。

### 4.1 链接与锚点检查（只读）

1. 对修改后的现行 Markdown 与 HTML（`site/index.html`、`site/en/index.html`）解析相对链接，确认目标文件存在；对带 `#anchor` 的链接确认目标标题存在。
2. 重点核对方案 §11 C15 锚点清单：
   - 新单一来源（O2-A）：`references/workflow.md#delegation-work-lists-and-parallel-subagents` 存在并被角色参考（`planner-role.md`、`executor-role.md`、`verifier-role.md`）链接；
   - 旧锚点仍可解析：`workflow.md#work-types-new-fix-change-and-refactor`、`#the-five-required-conversions`、`#fix-the-narrow-fast-path-inside-confirmed-behavior`、`SKILL.md#work-types-and-the-fix-fast-path`、`SKILL.md#role-binding-and-handoff`、`SKILL.md#built-in-management-roles`、`planner-role.md#五维判断与决策表`、`executor-role.md#交接与旧项目迁移`、`testing.md#risk-based-verification-and-change-packages`。
   - 写盘前只读基线：上述旧锚点标题当前均存在（如 `planner-role.md` 第 149 行 `### 五维判断与决策表`、`executor-role.md` 第 195 行 `## 交接与旧项目迁移`、`testing.md` 第 9 行 `### Risk-Based Verification and Change Packages`），`workflow.md` 当前无与 `delegation-work-lists-and-parallel-subagents` 冲突的标题；实施不得破坏这些锚点。
3. O2-B 未选：确认 `references/role-delegation.md` 未被创建、未出现在任何 Section 1、未被现行规则当作存在文件链接。
4. 判断口径：0 个未解析的现行链接；新增与旧锚点均可解析。

### 4.2 口径与重复定义扫描（残留术语扫描与分类）

对现行规则文件（`SKILL.md`、`SKILL.zh.md`、`README.md`、`references/` 现行参考、`site/index.html`、`site/en/index.html`、本轮修改的边界文件）检索并分类：

1. **工作清单字段表重复**：检索 `负责子代理/子上下文`、`并行或顺序`，确认完整字段/模板只在 `references/workflow.md` 新节定义一次，其他文件只链接或摘要，输出命中文件与分类。
2. **工作清单命名与位置**：检索 `工作清单|work-list|draft_` 在 `planner-role.md`、`executor-role.md`、`verifier-role.md`、`workflow.md`、`documentation.md`、`task-operations.md`、`authority-matrix.md`、`SKILL.md`、`SKILL.zh.md`、`README.md` 的命中，确认三处位置（规划者 `docs/planning/` 本仓库覆盖 `角色卡/策划/docs/design/`、执行者 `docs/scheduling/`、验收者 `docs/acceptance/`）与命名一致。
3. **数字一致**：检索 `D1–D4|E1–E4|0–4|4 个|最多 4|maximum of 4`，确认验收 0–4、规划起草 0–4（O3-A）、执行者按 O9-A 不新增固定数字；无自相矛盾。
4. **矛盾句检索**：`自己起草|自己取证|自己写方案|由规划者写全部章节`（若出现须限定为旧规则/历史/例外）；确认无“子上下文给结论/写 B2/持凭证/联系客户/写最终文件/派发”的现行授权；确认 O1-A 回退只限起草子上下文，未套到验收证据或执行阶段工作角色；确认未出现未选选项文字（尤其 O5-B 执行者同角色起草、O9-B 执行者“建议默认 ≤4”、O2-B `role-delegation.md`、O8-B 口径）。
5. **基线**：写盘前只读扫描 `工作清单|work-list|draft_` 在当前 `SKILL.md`、`SKILL.zh.md`、`README.md`、`references/`、`site/` 命中为 0——实施后的命中全部来自本轮改动，便于分类。
6. **允许清单**（方案 §9.4、C16）：历史记录（`doc/`、`docs/communication/`、`docs/scheduling/` 既有记录含本计划、既有设计与复核/验收文档、changelog 与治理变更记录旧条目、边界历史说明段）；本方案 P2、复核记录、沟通记录、本计划及实施文本中的旧称谓对照；`references/testing.md` 的 `Gate 2: Dynamic Evidence Verification`（G13）；`task_ops` 字段名与路径名（`schedulerRoleId`、`schedulerToken`、`acceptanceAuthority`、`acceptanceToken`、`docs/scheduling/`、`docs/acceptance/`）；本仓库自用角色旧称谓与功能导航/当前功能文档（O10 残留，如 `角色卡/技能规范/feature-map.md`、`角色卡/技能规范/docs/feature/role-authority-split.md`、`角色卡/策划/feature-map.md`）。
7. 允许清单外不得有命中；交付报告给出检索命令、命中文件与逐条分类（已修改 / 允许残留 / 待处理）。

### 4.3 边界 MD/YAML 一致性

对改动过的边界对解析条目，比较 `type`/`path`/`purpose`/`notes` 与顺序逐项一致：

- `角色卡/技能规范/boundary.md` / `.yaml`（BD1/BD2：新增 S18 精确单文件；不得列 `references/role-delegation.md`）
- `角色卡/验收/boundary.md` / `.yaml`（BD3/BD4：新增本轮 B1/B2 两精确单文件；既有条目保留）
- `角色卡/策划/boundary.md` / `.yaml`（BD5/BD6：仅用途/说明文字；路径不变）
- `角色卡/governance-boundary.md` / `.yaml`（BD7：仅追加说明段；O2-A 无新路径）
- `references/built-in-boundary.md` / `.yaml`（A10/A11：用途说明同步；路径不变）

另核对：新增精确路径只出现在一个 Section 1（S18 只在技能规范边界；B1/B2 只在验收边界）；未批量开放 `docs/change/` 或 `docs/acceptance/` 目录；`references/role-delegation.md` 不出现在任何 Section 1。

### 4.4 差异与空白检查（`git status` / `git diff`）

1. `git diff --check` 退出码为 0。
2. `git diff --name-only` 与 `git status --porcelain` 对照第 2 节写集逐项核对：改动只应出现在
   - 边界批次 10 文件（BD1–BD9，其中 BD7 为 MD+YAML 两文件）；
   - 技能规范 S1–S17 + S18（18 文件）+ 可选 S19；
   - 治理 A1–A13（13 文件；A14 非文件、A15 不实施）；
   - 验收 B1/B2（2 文件）；
   - 本计划（1 文件）。
   合计 44 个必需变更/新增文件（执行可选 S19 则 45 个；其中新增文件为 S18、B1、B2、本计划 4 个），另加写盘前已存在的 3 项未跟踪记录（沟通记录、方案 P2、复核记录，不改），工作区预期约 47 项（含可选 S19 为 48 项）。
3. 确认无 `scripts/`、`test/`、`dashboard/`、`assets/`、`.github/` 改动；无已安装副本、`ans-studio` 等其他仓库改动；无 `references/role-delegation.md`。
4. changelog 与治理变更记录仅追加：`git diff` 中旧条目逐字不变，只有顶部/末尾新增（BD8、BD9、A12、A13）。
5. 时序：S18 只能发生在 BD1/BD2 之后；B1/B2 只能发生在 BD3/BD4 之后；验收边界既有两文件（三角色模型 criteria/result 路径）未被修改。

### 4.5 不变量核对（逐项书面核对，方案 §8.1 13 条）

1. 三个内置管理角色与 `roleId`（`planner`、`executor`、`verifier`），没有第四个内置管理角色。
2. 客户对话主上下文（客户窗口）只绑定规划者，不切换到执行者、验收者或工作角色；规划者唯一客户接口；执行者、验收者不直接联系客户。
3. 两道客户闸门（闸门 0 意图、闸门 1 方案）及其顺序；闸门 2 仍取消；团队方案不是客户确认点；客户实施授权仍是派发前提；默认勾选、团队共识、方案已写完、工具成功和沉默不是同意。
4. 执行者是执行阶段工作角色的唯一调度口；规划者不直接给执行阶段工作角色派活、授权或启动；各阶段上级只调度本阶段下属。
5. 一个上下文只绑定一个角色；同角色多上下文不增加角色数量。
6. 各阶段自招与 `归属 (owner)` 字段；工作角色不写自己的角色卡或边界；角色卡授予上下文不是写权；Section 1 唯一写入白名单、`boundary.yaml` 同步副本、未列路径只读、任务执行范围是交集且只能缩小。
7. 规划者写产品方案/实施方案/调研方案/架构设计/共有业务契约/验收标准/团队方案；验收者从确认版本派生 B1（不增删、放宽、收紧）、判唯一 B2；验收结论返回规划者闭环决策。
8. 规划者主上下文启动同角色独立只读复核上下文；复核只作建议、不替代闸门 1、不是实施授权、不是验收基线。
9. 验收并行取证 0–4 个只读证据子上下文（`E1–E4`）、唯一主上下文判断、唯一 B2、只读、无 `acceptanceToken`、无写路径、阈值/回退/缺口披露。
10. 四类工作（新建/修复/变更/重构）、五条转换、修复窄快速通道 F1–F9、判断权分配、T0–T3 唯一定义、实现提案审核、证据失效与复用。
11. `task_ops` 程序字段名与默认值不变（`schedulerRoleId`、`schedulerToken`、`acceptanceAuthority`、`acceptanceToken`；兼容残留 G6）；项目须显式配置 `schedulerRoleId: executor`、`acceptanceAuthority.roleId: verifier`。
12. 不新增客户确认点、不新增角色、不新增程序权限、不改代码/测试。
13. 技能级治理职责仍为独立固定治理上下文，按治理边界与客户明确同意的治理变更执行；本轮不改变其执行方式（F7）。

另核对：未改代码/测试；历史未改写；未伪造任何闸门、团队方案、实施授权、B1/B2 或验收通过；未 commit/push。

### 4.6 选项已选 / 未选核对

- 已选（全部推荐默认 A）：O1-A、O2-A、O3-A、O4-A、O5-A、O6-A、O7-A、O8-A、O9-A。
- 未选（不实施）：O1-B；O2-B（`references/role-delegation.md` / A15 / BD7 新路径 / A10、A11 新路径）；O3-B、O3-C；O4-B 作默认（§5.5/C12 回退除外）；O5-B；O6-B；O7-B；O8-B；O9-B。
- 交付报告列明已选/未选；未选选项出现即视为越界。

### 4.7 风险档位与验收方式（T3）

- 本变更为规则/治理变更，按 `references/testing.md` 属 **T3**；除第 4.1–4.6 节文档核对，如环境可用可运行既有程序测试作为回归记录（非必需，因代码未改；如运行，记录命令、环境、退出码与结果）。
- O8-A 已选：验收者按方案 §11 完成标准派生 B1 并写 B2；B2 前不宣称正式验收通过；O8-B 未选。
- 不改代码/测试：`scripts/`、`test/`、`dashboard/`、`assets/` 无 diff。

## 5. 完成定义与证据接收

### 5.1 本轮完成的最低条件

1. 边界批次 BD1–BD9 完成（O8-A：BD1–BD4、BD8–BD9 必做；BD5–BD7 推荐说明同步，未执行须披露），边界 MD/YAML 一致，S18 与 B1/B2 三个精确路径已授权。
2. 验收 B1 标准在边界批次后、内容批次前落盘。
3. 技能规范 S1–S17 + S18 与治理写集 A1–A13 + A14 完成（S19 可选；A15 未选不实施）。
4. 第 4 节验证通过：链接/锚点 0 未解析现行链接；残留扫描允许清单外无命中；`git diff --check` 退出码 0；写集核对无越界；不变量逐项书面核对通过；选项已选/未选核对通过；未改代码/测试。
5. 验收者写出 B2 结果，逐行判断与唯一总体结论齐全；无未处置 `fail`。
6. 规划者记录实施结果并通知客户；G1–G16、R1–R2、N1–N5 在交付/证据中如实披露。

### 5.2 证据接收表（实施与 B2 后由统筹填写）

| 批次 | 实施角色 | 完成状态 | 证据摘要 | 越界/缺口 | 接收结论 |
| --- | --- | --- | --- | --- | --- |
| 边界批次 BD1–BD9 | 现行治理上下文（绑定内置 ANS 规划者的治理职责） | 完成 | 10 文件按 BD1–BD9 完成：`角色卡/技能规范/boundary.md`/`.yaml` 新增 S18 精确单文件（MD 第 46 行 / YAML 第 122–124 行）并追加说明段（MD 第 59 行 / YAML 第 154 行）；`角色卡/验收/boundary.md`/`.yaml` 新增本轮 B1/B2 两精确路径（MD 第 20–21 行 / YAML 第 44–49 行），既有三角色模型条目保留；`角色卡/策划/boundary.md`/`.yaml` 仅用途/说明同步（路径未变，MD 第 9、17 行 / YAML 第 12、17 行）；`角色卡/governance-boundary.md`/`.yaml` 追加 2026-12-25 派活规则说明段（MD 第 65 行 / YAML 第 152 行，无新路径）；`角色卡/验收/changelog.md`、`角色卡/策划/changelog.md` 末尾各追加 2026-12-25 派活条目（+4/−0）。5 对边界 MD/YAML 全部 `type`/`path`/`purpose`/`notes` 逐项一致（B2 §3.2、C14）；新路径唯一归属、未批量开放目录、`references/role-delegation.md` 未创建。BD5–BD7 按推荐执行，无缺口。 | 无越界；非阻塞观察见 §5.3 | 接收：完成；放行进入 B1 标准与内容批次 |
| B1 标准 | 验收 | 完成 | `角色卡/验收/docs/acceptance/2026-12-25_three-role-delegation-criteria.md`（244 行，SHA-256 `c3d2ea0eb254b4cd3f849e44557bc7f6c802ed7872a1215e87936dac9d96563a`）；从 P2 §11 C1–C18 按 O1–O9 全 A 派生、未增删标准；写盘晚于边界批次、早于内容批次（B2 §3.8 哈希链与 mtime 佐证）。 | 无 | 接收：B1 落盘；放行进入内容批次 |
| 技能规范 S1–S19 | 技能规范 | 完成 | 18 个必需文件完成（S1–S17 修改 + S18 新建 `角色卡/技能规范/docs/change/2026-12-25_change_three-role-delegation.md`，116 行，SHA-256 `294f70e4a34f43be1e4308eb212bbe65d0ed5683ab91dadba3cc7958de93f3b4`）；S19 可选亦完成（`角色卡/技能规范/memo.md` 修改）；O2-A 单一来源 `references/workflow.md` 新节 `## Delegation Work Lists and Parallel Subagents`（720 行，锚点被三份角色参考链接；B2 C1/C15）；期间多次因 API 429 中断，由续接与收尾子批次补齐。 | 无越界；残留均在 B2 §3.4 允许清单 | 接收：完成 |
| 治理写集 A1–A15 | 规划者治理职责上下文（同一固定治理上下文） | 完成 | A1–A13 共 13 文件完成（三角色参考、`authority-matrix.md`、`planning-proposal-review.md`、`acceptance-parallel-evidence.md`、`project-role.md`/`test-role.md`/`built-in-assembly.md`、`built-in-boundary.md`/`.yaml`、`references/governance-changelog.md` 顶部追加 +23/−0（新条目第 3–24 行）、`角色卡/技能规范/changelog.md` 末尾追加 +4/−0）；A14 链接/锚点核对通过（B2 §3.3：变更/新增 40 个 Markdown + 2 个 HTML，924 条相对链接 0 未解析、0 缺失锚点，C15）；A15 因 O2-B 未选不实施（`references/role-delegation.md` 不存在、不在任何 Section 1）。 | 无越界 | 接收：完成 |
| B2 结果 | 验收 | 完成 | `角色卡/验收/docs/acceptance/2026-12-25_three-role-delegation-result.md`（235 行，SHA-256 `8fc8f05525db6d9381b05d62c585670d61dc3fbc43cb23673582ab45c8204e61`）；总体结论“通过”；C1–C18 全部 `pass`（18/18）；无 `fail`/`insufficient evidence`/`not applicable`；单上下文完成，未启动 E1–E4（B1 允许）；未运行程序测试（未改代码，非必需）。 | 非阻塞观察 5 项见 §5.3 | 接收：通过（冻结候选 47 条 + B2 文件第 48 条） |
| 统筹核对 | 统筹调度 | 完成 | 候选：分支 `feat/three-role-delegation`，HEAD `bc1db48` + 工作区；冻结快照 47 条（41 个已修改跟踪文件 + 6 个未跟踪文件）+ B2 为第 48 条（排序 `status` 快照 SHA-256 `1eafa899fcb46e2f4b7e7843242014b06c53f35fb195e328282fba2fb56d924a`、`git diff HEAD` 568,136 字节 SHA-256 `f67ceb690dcbed067831b1aa3863016b409187b4e5311f3bb545e325ddfc6484`，B2 §1.2）；当前 `git status --porcelain` 48 条（41 M + 7 ??）；`git diff --check` 退出码 0；无 `scripts/`、`test/`、`dashboard/`、`assets/`、`.github/`、`doc/` 改动；本次只填写本文件 §0/§5.2/§5.3。 | — | 放行：按 B2“通过”记录；未 commit/push |

### 5.3 放行/完成状态（2026-12-25 B2 后填写）

- 当前状态：**已放行（B2 通过）**。实施与独立验收均已完成；未 commit/push（由客户或可信操作端决定）。
- 实施时序：实施计划写盘（431 行，SHA-256 `928d929d9686290f4cc38c5737ba7199baa35c19507219c9e90ee4dc64c95fe8`）→ 边界批次 BD1–BD9（10 文件）→ B1 标准 → 技能规范 S1–S19 与治理 A1–A13 并行（期间多次因 API 429 中断，由续接与收尾子批次补齐）→ B2。
- 候选与验证：分支 `feat/three-role-delegation`，HEAD `bc1db48` + 工作区；冻结 47 条（41 M + 6 ??）+ B2 为第 48 条；`git diff --check` 退出码 0；无代码/测试改动；无 `references/role-delegation.md`；链接/锚点、残留扫描、5 对边界 MD/YAML 一致、不变量 13 条、选项已选/未选均已由实施者自检并在 B2 §3 记录。
- 验收结论：B2 总体结论“通过”；C1–C18 全部 `pass`（18/18）；无 `fail`/`insufficient evidence`/`not applicable`；选项 O1–O9 按客户选定推荐默认（全 A）实施、未选选项未实施。
- 非阻塞观察（B2 §4，不改变本次判断）：① 行尾：30 个已修改跟踪文件工作区为 CRLF（`core.autocrlf=true`，无 `.gitattributes`；HEAD 为 LF，提交时 Git 规范化为 LF），11 个为 LF，`git diff --check` 退出码 0，未跟踪新文件均为 LF；② 本计划 §5.2 证据接收表与 §5.3 在 B2 写盘时为“待填写/未实施”，属 B2 后统筹步骤（本次已填写，闭合）；③ 工作区无单独“交付报告”文件（实施记录为 S18 与 `governance-changelog.md` 新条目，B2 直接重读原始文件并重跑只读检查）；④ `references/acceptance-parallel-evidence.md` 第 229 行“逐次授权选装（O1）”是上一轮（2026-10-23）选项编号，与本轮派活 O1 同号不同义（既有文本、不在本轮修改范围，建议后续治理轮次区分编号）；⑤ 本轮以单上下文完成验收，未启动 `E1–E4` 只读取证子上下文（B1 §5.2 允许）；另未运行程序回归测试（未改代码，B1 §2.5 与 §4.7 明确非必需，B2 不声称程序测试结果）。
- 后续：规划者（收尾，唯一客户接口）按 §3.1 ⑤ 与 §5.1 ⑥ 记录实施结果并通知客户（客户通道 `docs/communication/`，不伪造闸门或验收确认）；commit/push 由客户或可信操作端决定。
- 记录说明：本次 §0 放行状态行、§5.2 表与 §5.3 为 B2 写出后的统筹填写，只改本计划文件；B2 冻结快照为 47 条（含本计划 431 行版，SHA-256 `928d929d…`），本计划不属于 C1–C18 产品证据（B2 §1.1），填写后本文件行数与 SHA-256 变化不影响 B2 结论与冻结候选；填写后的行数/SHA-256 见交付报告。

## 6. 缺口与残留披露（方案 G1–G16、R1–R2 与本轮新发现）

### 6.1 方案 G1–G16

| 编号 | 缺口 | 本轮处理与状态 |
| --- | --- | --- |
| G1 | `角色卡/技能规范/docs/change/2026-12-25_change_three-role-delegation.md`（S18）不在技能规范 Section 1 | O8-A 已选：BD1/BD2 新增精确单文件；S18 在 BD1/BD2 后由技能规范新建（当前不存在，已核实）。 |
| G2 | `角色卡/验收/docs/acceptance/2026-12-25_three-role-delegation-criteria.md` / `-result.md`（B1/B2）不在验收 Section 1 | O8-A 已选：BD3/BD4 新增两个精确单文件；验收者写 B1/B2（当前不存在，已核实）。 |
| G3 | `角色卡/技能规范/changelog.md` 不在技能规范 Section 1，只在治理边界 | 由治理上下文追加（A13）；技能规范不写。 |
| G4 | 四份 `references/documentation-*.md` 无 Section 1（既有） | 不修改、不宣称已更新。 |
| G5 | 本仓库无 `.ans/project.json` | 不启用任务、不建任务 ID/凭证/任务状态；工作清单不冒充任务记录。 |
| G6 | `task_ops` 字段名/默认值未改（`schedulerRoleId`/`scheduler`、`acceptanceAuthority`/`acceptance`） | 文档继续要求显式配置 `executor`/`verifier`（S10、A4）；兼容残留披露。 |
| G7 | 本沟通记录无独立闸门 0 确认段 | **部分闭合**：闸门 1 已由客户“确认全部”确认（沟通记录）；闸门 0 无独立确认段，如实披露、不补造。 |
| G8 | 本仓库自用角色仍是旧称谓（O10），自用策划边界用途文字原未提工作清单/草稿 | BD5/BD6 仅做说明同步、不改路径；实现由现有固定角色完成，不改名不合并。 |
| G9 | 子代理工具/容量在不同宿主环境不一致 | 起草子上下文按 O1-A 回退（主上下文回退完成并记录缺口）；验收证据与执行阶段工作角色沿用现行回退/待办规则；不新增程序能力、不改代码。 |
| G10 | `references/planning-proposal-review.md` 现行使用“作者上下文/规划者主上下文”两称呼 | A5 统一为作者 = 规划者主上下文；起草子上下文不是作者。 |
| G11 | `references/built-in-boundary.md/.yaml` 三份角色参考用途说明未含工作清单/派活 | A10/A11 同步说明文字（不改 Section 1 路径，O2-A）。 |
| G12 | 无工具强制工作清单字段或并行上限（只有规则与验收核对） | 由角色自查、验收 B1/B2 与交付复核承担；未来脚本化另行立项。 |
| G13 | `references/testing.md` 的 `Gate 2: Dynamic Evidence Verification` 是历史无关标题 | 不修改，残留扫描时列入允许清单。 |
| G14 | 本方案不新增客户确认点 | 工作清单是内部管理记录；不要求客户逐次确认派活或并行。 |
| G15 | 若 O2-B 新建 `references/role-delegation.md` 需 BD7 + A10/A11 + A15 | **不适用**：O2-B 未选；不新建、不新增路径。 |
| G16 | P1 尚未经独立只读复核与闸门 1 | **已闭合**：复核记录含 P2 再复核（结论“建议提交客户确认”）；沟通记录载闸门 1“确认全部”与实施授权。 |

### 6.2 复核残留 R1–R2（建议级）

P2 方案为已确认版本与历史记录，**不改写原文**；实施文本按以下修正口径处理，如触及可顺带修正：

| 编号 | 残留 | 本轮处理 |
| --- | --- | --- |
| R1 | 方案 §9.1 BD8/BD9 的操作写“修改（推荐；BD3/BD4 后 / BD5/BD6 后）”，而 §9.1 引言把 O8-B 时 BD8–BD9 列为不执行、C14 写“角色 changelog（BD8/BD9）只追加”、O8 选项写“另按 BD8/BD9 追加角色 changelog”，对 O8-A 下 BD8/BD9 必做还是可选表述不完全一致 | 本计划口径：O8-A 已选，按 §9.1 引言与 C14，BD8/BD9 按边界批次必做执行（只追加 2026-12-25 派活条目、不改旧条目）；B1 可按此注明解释口径，不把 R1 当作新增标准；实施文本如触及此表述按本口径处理。 |
| R2 | 方案 §13.1 风险表标题“选错 O1-B 与 O6/O3 交互”疑为 O6/O9 笔误（正文只涉及 O1、O6-A、验收回退与执行阶段工作角色） | 实施文本按正文口径：O1 只限起草子上下文；O1-B 优先于 O6-A（O1-B 未选，故 O6-A 生效）；O9 只影响执行者并行派发的数字默认（O9-A 不新增固定数字）；不写“O1 与 O3 交互”。B1 可按此注明解释口径。 |

### 6.3 本轮新发现（只读核对，2026-12-25）

| 编号 | 发现 | 处理 |
| --- | --- | --- |
| N1 | 写盘前实测：三个新目标路径（S18 变更记录、B1/B2 两个 2026-12-25 验收文件）在磁盘均不存在、在对应 Section 1 均未列出（与 G1/G2 一致）；BD1–BD9 涉及的 10 个边界文件均在治理边界 Section 1 内且 MD/YAML 成对存在；`references/role-delegation.md` 不存在且技能规范 Section 1 未列（与 O2-B 未选一致）；S1–S17、S19 与 A1–A13 的现有文件均存在且在各自 Section 1 内。 | 先行的边界批次 BD1–BD4 新增精确单文件后，S18 与 B1/B2 才可创建；其余写集已具备现成授权。 |
| N2 | 验收边界 Section 1 现有第 18–19 行为上一轮（2026-12-25 三角色模型）B1/B2 精确路径；`角色卡/验收/changelog.md`、`角色卡/策划/changelog.md` 最后条目均为 2026-11-05（上一轮未追加，与 BD8/BD9 的 F11 披露一致）。 | BD3/BD4 只新增两个新精确文件，保留既有条目不动；BD8/BD9 只追加本轮 2026-12-25 派活条目，不回填上一轮、不改旧条目；A12 披露该差异。 |
| N3 | 写盘前只读扫描：检索词 `工作清单`、`work-list`、`draft_` 在当前 `SKILL.md`、`SKILL.zh.md`、`README.md`、`references/`、`site/` 命中为 0；C15 旧锚点当前全部可解析；`workflow.md` 当前无 `delegation-work-lists-and-parallel-subagents` 冲突标题；`testing.md` 第 86 行 `## Gate 2: Dynamic Evidence Verification` 存在。 | 实施后残留扫描的允许清单外命中全部来自本轮改动；S/A 实施不得删除或改名旧锚点与新节标题（S4 固定 `## Delegation Work Lists and Parallel Subagents`）。 |
| N4 | `角色卡/governance-boundary.md` 第 61–63 行与同名 YAML `notes` 已有上一轮 2026-12-25 三角色模型说明与历史自用角色说明；`角色卡/技能规范/boundary.yaml`、`角色卡/验收/boundary.yaml`、`角色卡/策划/boundary.yaml` 含历史 notes。 | BD7 只追加本轮派活规则说明段，不改上一轮说明与历史 notes；BD2/BD4/BD6 同步新条目/说明时不改写既有 notes；BD8/BD9/A12/A13 只追加。 |
| N5 | 方案 A12 要求治理变更记录写“客户闸门 1 选项选择结果（由后续记录填写，不伪造）”；当前选择结果的实际记录在沟通记录第 38–43 行与本计划 §1.2。 | A12 引用沟通记录与本计划 §1.2 的实际记录（O1–O9 全 A），不自行编造或扩大选择结果；A13 登记技能规范本轮批次时同步引用。 |

## 7. 授权结论

**客户已确认 P2 三角色派活方案（SHA-256 `0b7c2ea163792ad91ab03b2e73902b3f76da03eff26fb83aaf3a1d4ab3a1349e`）及推荐默认 O1–O9 全部（全 A），并给出实施授权。本计划据此授权：边界批次 BD1–BD9（O8-A 必做 BD1–BD4、BD8–BD9；推荐/可选说明同步 BD5–BD7）由现行治理上下文（绑定内置 ANS 规划者的治理职责）最先执行；边界批次完成后验收者写 B1 标准；技能规范按 S1–S19、治理写集按 A1–A15（A14 非文件核对；A15 因 O2-B 未选不实施）并行实施；完成后验收者写 B2 结果，发现问题退回对应实施者；最后由规划者记录并通知客户。不新增第四内置角色、不新建 `references/role-delegation.md`、不实施未选选项、不改代码/测试、不改历史、不伪造任何闸门、团队方案、授权或验收通过；B2 写出前不宣称正式验收通过；不 commit/push。**
