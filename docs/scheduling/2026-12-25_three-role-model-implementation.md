# 2026-12-25 三角色模型（规划者 / 执行者 / 验收者）实施计划与授权记录

- 计划标识：`three-role-model-2026-12-25`（调度计划标识，不是 `task_ops` 任务 ID；本仓库没有 `.ans/project.json`，本轮不创建任务 ID、不写全局调度状态或验收凭证）
- 计划角色：统筹调度（`scheduler`，固定上下文）
- 计划日期：2026-12-25
- 性质：实施计划、团队分工、授权与证据接收记录。本文件不是策划方案、不是闸门确认记录、不是验收标准或验收结论；只写在统筹 `docs/scheduling/` 条件目录内（`角色卡/统筹调度/boundary.md` Section 1 条件目录）。本文件不修改 `SKILL.md`、`SKILL.zh.md`、`README.md`、`references/`、角色卡、边界、代码或测试。新模型生效后，同类团队方案归规划者写 `docs/planning/`（本仓库为 `角色卡/策划/docs/design/` 覆盖）；本文件按现行模型由统筹写入。
- 授权依据：`docs/communication/2026-12-25_communication_three-role-model.md`（客户原话 + 四次补充 + 闸门 1 “确认全部” + 实施授权）
- 已确认方案：`角色卡/策划/docs/design/2026-12-25_design_three-role-model.md`（P2，999 行，SHA-256 `2aa5210a2aa4b6a8fcf0f2121615575f8f5076136e313c2879a578c11fb336b5`，本计划写盘前实测一致）
- 复核记录：`角色卡/策划/docs/design/2026-12-25_review_three-role-model.md`（P1 首轮完整复核“建议修订后提交”；P2 再复核“建议提交客户确认”；R1–R3 建议级、非阻塞）
- 基线：分支 `feat/three-role-model`，HEAD `7467186`；本计划写盘前工作区只有未跟踪的沟通记录、方案 P2、复核记录；写盘后新增本文件。
- 计划结论：客户已确认方案 P2 与推荐默认 O1–O14 全部并给出实施授权。按方案第 8、13 节分四步：① 边界批次 B1–B7（现行治理上下文，绑定内置 ANS 人事）→ ② 验收者写 B1 标准 → ③ 技能规范写集 S1–S29 与治理写集 A1–A21 并行 → ④ 验收者写 B2 结果；返工退回对应实施者；最后由规划者记录并通知客户。统筹只写本文件、核对写集并接收证据。

## 0. 结论摘要

| 项目 | 结论 |
| --- | --- |
| 客户确认 | 闸门 1 确认 P2 方案及推荐默认 O1–O14 全部（客户原话“确认全部”），同时给出实施授权（“直接开干”）；记录在沟通记录“闸门 1 确认与实施授权（2026-12-25）”节。 |
| 方案版本 | P2，999 行，SHA-256 `2aa5210a2aa4b6a8fcf0f2121615575f8f5076136e313c2879a578c11fb336b5`（与沟通记录、复核记录一致）。 |
| 团队判断 | 不新增、不合并、不改名角色名册；本轮由现行固定角色按现有边界承接（边界批次 + 两个内容批次 + 验收 + 统筹计划）。 |
| 边界批次 | B1–B7（8 个文件）：现行治理上下文（`角色卡/governance-boundary.md` 现绑定“内置 ANS 人事”）执行；B1/B2 生效后同一固定上下文承接“规划者的治理职责”继续执行治理写集。必须最先执行。 |
| 内容批次 | 技能规范 S1–S29（28 个必需文件：S1–S27 修改 + S28 新建；S29 可选）与治理写集 A1–A21（18 个文件：A1–A3 新建、A4–A8 改存根、其余修改/重写/追加；A18 即 B1/B2 不重复；A19/A20 非文件）写集不相交，可并行。 |
| 验收 | O12 已选：验收者在边界批次完成后先写 B1 标准（`角色卡/验收/docs/acceptance/2026-12-25_three-role-model-criteria.md`），内容批次完成后写 B2 结果（`...-result.md`）；B2 前不宣称正式验收通过。 |
| 验证 | 按方案第 11 节：链接/锚点检查、残留术语扫描与分类、边界 MD/YAML 一致、`git diff --check` 退出码 0、`git status` 写集核对、不变量逐项核对、选项已选/未选、T3 说明；不改代码/测试。 |
| 缺口 | G1–G18 与 R1–R3 逐项记录（第 6 节）；另报告新发现 N1–N4；G11、G18 已闭合，G7 部分闭合（闸门 1 已确认，闸门 0 无独立确认段如实披露）。 |
| 放行状态 | **已放行（B2 通过，2026-12-25）**：边界批次 B1–B7、B1 标准、技能规范 S1–S29、治理 A1–A21、B2 结果均已完成；B2 总体结论“通过”（C1–C21 全部 `pass`）；未 commit/push。详见 §5.2/§5.3。 |

## 1. 授权依据与边界

### 1.1 客户原话与确认记录

以下原话均引自 `docs/communication/2026-12-25_communication_three-role-model.md` 当前内容；本计划不新增、不改写客户原话。

| 序号 | 客户原话 | 本计划的理解 |
| --- | --- | --- |
| 1（原始指令） | “这个感觉现在这个拆分的太细了，应该只有三个角色，简化为3个角色，规划者，执行者，验收者，规划者负责出项目方案，团队方案，验收标准。执行者负责调度角色执行，验收者负责验收规划者负责和客户沟通，然后可以让执行者去执行，让验收者验收。验收可以并行验收。” | 五内置管理角色简化为规划者、执行者、验收者；规划者出项目方案/团队方案/验收标准并与客户沟通；执行者调度执行；验收者验收，可并行验收。 |
| 2（补充一） | “规划可以自行给自己的下属子代理设定写集范围” | 各阶段上级为自己下属设定写集范围（O1 推荐默认 A）。 |
| 3（补充二） | “当然也要有角色卡了。” | 保留角色卡机制（内置参考即角色卡；工作角色有角色卡）。 |
| 4（补充三） | “下属角色卡，要有个配置知道哪个角色归属与 规划，还是执行，还是验收。如果每个阶段都自己负责招人，是不是更好呢。” | 角色卡 `归属 (owner)` 字段 + 各阶段自招（O1、O13 推荐默认）。 |
| 5（补充四） | “规划，执行，验收，返回规划决策，然后这样形成了闭环了。” | 验收结论返回规划者作闭环决策。 |
| 6（闸门 1 确认） | “确认全部” | 确认对象：P2 方案及推荐默认 O1–O14 全部；通过闸门 1；同时给出实施授权。 |

### 1.2 已确认方案版本、哈希与选项

- 确认对象：`角色卡/策划/docs/design/2026-12-25_design_three-role-model.md`（P2，999 行），SHA-256 `2aa5210a2aa4b6a8fcf0f2121615575f8f5076136e313c2879a578c11fb336b5`。
- 复核记录：P1 首轮完整复核结论“建议修订后提交”；作者处置 F1–F16 形成 P2；P2 再复核结论“建议提交客户确认”；残留 R1–R3 为建议级、非阻塞。复核结论只是建议，不替代闸门 1；闸门 1 已由客户“确认全部”完成（见 1.1 第 6 行）。
- 客户已选选项（O1–O14 推荐默认全部）：

| 编号 | 客户选定的推荐默认 |
| --- | --- |
| O1 | A：各阶段自招 + 团队方案总揽全局 |
| O2 | 技能级角色定义类参考、权力矩阵、内置边界、治理变更记录由规划者的治理职责（独立固定上下文，承接原人事）维护 |
| O3 | 旧五份角色参考改写为历史指针存根（冻结）+ 新建三份规范参考 |
| O4 | 内置三角色不建项目角色卡；内置参考文件即角色卡 + 默认写范围 |
| O5 | 并行取证子上下文由验收者主上下文启动（0–4 个只读证据子上下文） |
| O6 | 规划方案复核上下文由规划者主上下文启动（同角色独立只读） |
| O7 | 团队方案存放在 `docs/planning/`（本仓库以 `角色卡/策划/docs/design/` 覆盖） |
| O8 | 角色 ID：`planner`、`executor`、`verifier` |
| O9 | 保留 `planning-proposal-review.md`、`acceptance-parallel-evidence.md` 文件名 |
| O10 | 本仓库自用角色不改名、不合并，仅更新治理边界绑定与必要披露（**O10-B 可选同步未选，不实施**） |
| O11 | 规划者出验收标准；验收者据此派生 B1（不得增删/放宽/收紧） |
| O12 | 新增精确记录路径（B3–B6：技能规范变更记录 S28、验收 B1/B2 文件路径） |
| O13 | 归属字段为卡片头字段 `归属 (owner): planner|executor|verifier`（O13-B YAML front matter 未选） |
| O14 | 退休 `角色卡/招募/memo.md` 与旧 memo 路径；三内存角色 memo 为 `docs/planning/memo.md`、`docs/scheduling/memo.md`、`docs/acceptance/memo.md` |

- **未选选项不实施**：O1-B/O1-C、O3 删除或原地重写旧文件、O5 备选（规划者启动取证）、O6 备选、O8 保留旧 ID、O10-B（7 张自用角色卡最小同步）、O12 不选、O13-B、O14 保留招募 memo。若实施中需要启用任一未选项，停止并报告（第 3.5 节）。

### 1.3 授权性质与不替代关系

1. **闸门 1 已确认。** 客户原话“确认全部”确认了 P2 方案及推荐默认 O1–O14 全部；记录在沟通记录的“闸门 1 确认与实施授权（2026-12-25）”节。本计划引用该记录，不新增、不改写、**不伪造任何闸门记录**。
2. **实施授权已给出。** 沟通记录载明确认问题包含“（及推荐默认 O1–O14）实施授权，直接开干”，记录为客户实施授权。该授权覆盖本计划第 2 节全部写集（边界批次 B1–B7、技能规范 S1–S29、治理写集 A1–A21、验收 B1/B2）与验证工作。
3. **闸门 0 如实披露。** 沟通记录没有独立的闸门 0 确认段（客户直接指令 + 四次补充）；不把客户原话包装成闸门 0 确认、不补造（方案 G7，见第 6 节）。
4. **本计划不是方案、不是闸门记录、不是验收标准或结论。** 它是现行统筹调度角色在现行边界内写的实施计划、团队分工与授权记录；不是新模型下的团队方案（新模型尚未生效）。
5. **实施授权不等于验收通过。** 正式验收结论只有验收者 B2 一个来源；B2 写出前，任何角色不得宣称正式验收通过。
6. **历史不改。** 沟通记录、P2 方案、复核记录与全部既有历史记录（见 1.4）原样保留；只在本轮允许的现行文件上修改，changelog 与治理变更记录只追加。
7. **越界即停。** 需要扩大写集、改变 Section 1 路径（超出 B1–B7 已授权范围）、改代码或测试、改写历史或需要客户重新决策时，立即停止并报告（第 3.5 节）。

### 1.4 实施边界（明确不改）

| 范围 | 处理 |
| --- | --- |
| `scripts/`、`test/`、`dashboard/`、`assets/`、`.github/`（除已列） | 不改；`scripts/task_ops.py` 字段名与省略默认值不改（G6）。 |
| `doc/` 全部历史 | 不改写、不追溯。 |
| `docs/communication/` 与 `docs/scheduling/` 历史记录 | 不改；本计划是 `docs/scheduling/` 本轮唯一新增文件。 |
| `角色卡/策划/docs/design/` 既有设计（含本方案 P2 与复核记录） | 不改写、不加注；R1–R3 不在方案原文上改，在实施文本中按修正口径处理（第 6 节）。 |
| `角色卡/验收/docs/acceptance/` 既有结论（2026-10-19 至 2026-10-23） | 不改；只新增 2026-12-25 的 criteria/result 两个文件（B5/B6 后）。 |
| 所有 `changelog.md` 与 `references/governance-changelog.md` 旧条目 | 只追加 2026-12-25 条目，不修改旧条目。 |
| 四份 `references/documentation-design.md`、`documentation-feature.md`、`documentation-change.md`、`documentation-fix.md` | 不改、不宣称已更新（G4）。 |
| `references/testing.md` 的 `Gate 2: Dynamic Evidence Verification` 标题 | 不改名、不删除（S21 明确保留）。 |
| `site/style.css`、`site/main.js`、`site/sitemap.xml`、`.github/workflows/pages.yml` | 不改。 |
| `角色卡/*/role-card.md`（7 张自用卡）与自用角色功能导航/当前功能文档（如 `角色卡/技能规范/feature-map.md`、`角色卡/技能规范/docs/feature/role-authority-split.md` 等） | 不改（O10；O10-B 未选），属第 7.4 节披露／允许清单的残留。 |
| 已安装技能副本、`ans-studio` 等其他仓库 | 不改；不在本轮授权范围，同步由客户或可信操作端另行决定。 |
| `.ans/` 任务与凭证 | 不创建、不启用（G5）。 |
| commit / push | 不做；由客户或可信操作端决定。 |

## 2. 团队与写集

### 2.1 团队判断（按方案第 8、13 节）

- 判断依据：P2 方案 §3–§4 的角色定义、§8 的精确写集、§13 的阶段划分；复用现行固定角色与现有主办上下文，不新增角色、不合并、不改名（O10；新模型尚未生效，本轮由现行五角色模型下已接受的角色按各自 Section 1 承接）。
- 需要“改边界”的只有边界批次 B1–B7（治理上下文改写四个角色的 boundary 双格式与治理边界本身）；不改其他角色名册，不建立项目管理角色，不启用任务工具。
- 五维判断与决策表映射见方案 §9 O1/O2（推荐默认已选）；本轮自上而下是“治理上下文（边界）→ 验收（B1）→ 技能规范 ∥ 治理写集 → 验收（B2）”。

### 2.2 固定角色分工

| 角色（现行） | 本轮职责 | 本轮写集 | 明确不写 |
| --- | --- | --- | --- |
| 现行治理上下文（固定绑定内置 ANS 人事，按 `角色卡/governance-boundary.md`） | 先执行边界批次 B1–B7；B1/B2 生效后同一固定上下文承接“规划者的治理职责”（方案 §8.1 F16 过渡身份），执行治理写集 A1–A21。 | 第 2.3 节 B1–B7（8 文件）；第 2.5 节 A1–A21（18 文件）。 | 技能规范写集 S1–S29；代码、测试；历史记录；验收 B1/B2；本计划。 |
| 技能规范（固定绑定 `角色卡/技能规范`） | 执行技能规范写集 S1–S29（S28 在 B3/B4 后；S29 可选）。 | 第 2.4 节 28 个必需文件（+可选 S29）。 | 角色定义类参考、角色卡、边界、`角色卡/技能规范/changelog.md`（归治理 A21）、代码、测试、验收文件。 |
| 验收（固定绑定 `角色卡/验收`，O10 不改名） | 边界批次完成且 B5/B6 生效后先写 B1 标准；技能规范与治理写集完成后写 B2 结果；发现返工退回对应实施者。 | 第 2.6 节 2 个文件（criteria、result）。 | 实施者文件、角色定义、边界、代码、测试、本计划；不改标准、不代改。 |
| 统筹调度（本上下文） | 写本实施计划；核对写集、接收证据、披露缺口（G1–G18、R1–R3、N1–N4）。 | 仅本文件。 | 技能文件、角色定义、角色卡、边界、代码、测试、验收结论。 |
| 规划者（收尾；新模型唯一客户接口） | 实施与 B2 完成后记录实施结果并通知客户（记录在客户通道 `docs/communication/`；不用作闸门或验收确认）。 | 收尾记录。 | 不修改实施文件；不伪造闸门/验收通过。 |

过渡身份说明（方案 §8.1 F16，必须照做）：B1/B2 由现行绑定“内置 ANS 人事（原团队组建/招募，原 ANS Governance）”的同一固定治理上下文执行；B1/B2 生效后，同一固定上下文承接“规划者的治理职责”继续执行 A 批次，不切换为其他项目角色、不新增上下文身份。不得写成两个治理上下文或第四个角色。

### 2.3 边界批次 B1–B7（先行；共 8 个文件；执行者：现行治理上下文）

| 序号 | 文件 | 操作 | 内容要点 |
| --- | --- | --- | --- |
| B1 | `角色卡/governance-boundary.md` | 修改 | 绑定句：内置 ANS 人事 → 内置 ANS 规划者的治理职责（承接原 ANS 人事），保留“治理上下文固定绑定…必须保持独立，不在同一上下文切换为项目角色”的固定上下文要求（N3）。Section 1：新增 `references/planner-role.md`、`references/executor-role.md`、`references/verifier-role.md` 三个精确单文件；旧五份（`communication-role.md`、`planning-role.md`、`team-formation.md`、`scheduler.md`、`acceptance-role.md`）**保留在 Section 1 内**、用途描述改为“历史指针存根（冻结；待 A4–A8 转存根；不再作为现行角色定义）”（N2，本轮不移出）；更新 `references/built-in-boundary.md`/`.yaml`、`authority-matrix.md`、`planning-proposal-review.md`、`acceptance-parallel-evidence.md` 的用途描述为三角色口径；`角色卡/招募/memo.md` 按 O14 退休/移出；在 Section 1 后追加说明段（过渡身份、历史自用角色不改名不合并、残留披露）。历史附录段（现第 59–71 行）原样保留，不改写。 |
| B2 | `角色卡/governance-boundary.yaml` | 修改 | 与 B1 同步（条目 `type`/`path`/`purpose` 与 `notes` 逐项一致）。 |
| B3 | `角色卡/技能规范/boundary.md` | 修改（O12 已选） | 新增精确单文件 `角色卡/技能规范/docs/change/2026-12-25_change_three-role-model.md`（本轮技能规范变更记录）；并按 N1 同步更新第 55 行现行性句子“角色定义类参考由 ANS 人事…唯一维护 / 任何角色都不写自己的角色定义”为三角色口径（角色定义类参考由规划者治理职责在客户同意的治理变更下维护；角色卡/边界由归属阶段上级按团队方案维护），不新增其他 Section 1 路径。历史段落（第 57–63 行）原样保留。 |
| B4 | `角色卡/技能规范/boundary.yaml` | 修改（O12 已选） | 与 B3 同步（新增条目 + `notes` 首条同口径）。 |
| B5 | `角色卡/验收/boundary.md` | 修改（O12 已选） | 新增两个精确单文件：`角色卡/验收/docs/acceptance/2026-12-25_three-role-model-criteria.md`（B1 标准）、`角色卡/验收/docs/acceptance/2026-12-25_three-role-model-result.md`（B2 结果）。 |
| B6 | `角色卡/验收/boundary.yaml` | 修改（O12 已选） | 与 B5 同步。 |
| B7 | `角色卡/策划/boundary.md` / `角色卡/策划/boundary.yaml`（2 文件） | 修改（推荐） | 说明：规划者默认写范围已含 `docs/communication/`；本仓库 `docs/planning/` 由 `角色卡/策划/docs/design/` 覆盖；归属 `planner` 的下属角色治理文件（如未来使用）按团队方案；不新增或放宽本仓库现有 Section 1 路径（保持 `角色卡/策划/docs/design/` 覆盖）。MD 与 YAML 同步。 |

边界批次必须最先执行：`references/planner-role.md`、`executor-role.md`、`verifier-role.md` 当前不在任何 Section 1 内（G1），未授权前任何人不能创建；`角色卡/技能规范/docs/change/2026-12-25_change_three-role-model.md` 与验收两个 2026-12-25 文件同样当前无 Section 1（G2、G3）。B3–B6 均为“新增精确单文件”，不得顺带新增其他路径或放宽既有路径。

### 2.4 技能规范写集 S1–S29（执行者：技能规范；S1–S27、S29 均在技能规范 Section 1 内；S28 需 B3/B4 先完成）

| 序号 | 文件 | 操作 | 必须完成的修改（要点；完整口径见方案 §8.2 同行） |
| --- | --- | --- | --- |
| S1 | `SKILL.md` | 修改 | 五个内置管理角色改为三个（Planner/Executor/Verifier）；客户对话主上下文（客户窗口）只绑定规划者，不切换到执行者/验收者/工作角色；客户接口与闸门 0/1 归规划者；团队方案归规划者，执行者派发/收证据/放行；各阶段自招与归属字段；验收标准由规划者出、验收者 B1/B2；并行取证启动者；闭环；四类工作/F1–F9 角色映射；更新运行架构硬规则、激活、交接表、任务路由、会议、可选 Atlas；保留锚点 `#work-types-and-the-fix-fast-path`、`#role-binding-and-handoff`；`#built-in-role-ans-team-formation` 改为三角色入口锚点并同步 SKILL.md 内引用（如保留旧锚点仅作指向新章节的锚点，不保留旧规则正文）。 |
| S2 | `SKILL.zh.md` | 修改 | 与 S1 同口径中文修改。 |
| S3 | `README.md` | 修改 | 角色分工表、工作流程、新项目步骤、日常开发、按需审核、meeting、本仓库实际分工说明改为三角色与阶段自招；保留历史段落说明。 |
| S4 | `references/workflow.md` | 修改 | 运行架构硬规则（客户窗口只绑定规划者、不切换；规划者启动执行者/验收者；执行者执行阶段唯一调度口；一上下文一角色）；新建/修复/变更/重构、五条转换、F1–F9、判断权、记录表的角色称谓；`docs/scheduling/` 团队计划 → 团队方案（`docs/planning/`）；只读调研归 `planner`；保留锚点 `#work-types-new-fix-change-and-refactor`、`#the-five-required-conversions`、`#fix-the-narrow-fast-path-inside-confirmed-behavior`；不引入第二套定义。 |
| S5 | `references/action-policy.md` | 修改 | 角色称谓、启动者、闸门、团队方案、闭环决策说明。 |
| S6 | `references/proposal-review.md` | 修改 | 审核者（按团队方案建立的项目管理角色；未建立时执行者）；审批摘要经规划者；角色称谓。 |
| S7 | `references/documentation.md` | 修改 | 角色称谓；团队方案/团队计划路径；文档类型表来源；阶段自招与归属字段说明（指向 `role-card.md`）。 |
| S8 | `references/meeting.md` | 修改 | 主持人：规划者（客户/端到端）或执行者（任务级）；参与角色称谓；启动者。 |
| S9 | `references/coordination.md` | 修改 | 执行者任务表与向规划者汇报；角色称谓与链接。 |
| S10 | `references/evidence.md` | 修改 | 角色称谓；并行取证启动者改为验收者主上下文摘要；链接。 |
| S11 | `references/task-operations.md` | 修改 | 角色称谓；`roleDefinitions` 内置示例 `planner`→`references/planner-role.md`，并补 `executor`/`verifier`；`schedulerRoleId`→执行者 roleId、`acceptanceAuthority.roleId`→`verifier`；保留字段名与默认值兼容说明；顺带更正第 26 行陈旧表述（`preflight-role` 已支持 `kind: "built-in"` 多内置角色共用 `references/`）；说明 `preflight-role` 不解析角色卡文本、不读取 `owner` 字段。 |
| S12 | `references/bootstrap-workflow.md` | 修改 | 内置角色改为三个；执行者（执行阶段）/规划者/验收者按团队方案招募本阶段角色；不再由人事创建；执行阶段 bootstrap 承接原内置边界条件目录 `docs/` 脚手架（`design/`、`feature/`、`change/`、`fix/`）；规划阶段只读调研归规划者。 |
| S13 | `references/role-card.md` | 修改 | 内置三角色说明；新建或修改的工作角色卡必填 `归属 (owner)`（取值 `planner`、`executor`、`verifier`），既有卡在显式迁移或项目治理另行规定前保持有效（迁移步骤见方案 4.4）；归属上级、写集关系、模板/格式不出现第二套；更新旧链接；按 R2 顺带澄清“仅称谓/链接同步而不改职责/边界的修改不视为触发 owner 必填的修改”。 |
| S14 | `references/module-boundary.md` | 修改 | 角色称谓（People Operations→归属阶段上级/规划者治理）；保留 Section 1 + YAML 机制与硬约束；链接更新。 |
| S15 | `references/shared-directories.md` | 修改 | 角色称谓与归属；`common/shared/` 归项目管理（如建立）；链接。 |
| S16 | `references/architecture.md` | 修改 | 角色称谓与链接（规划者、执行者、项目管理角色条件建立）。 |
| S17 | `references/api-spec.md` | 修改 | 角色称谓（scheduler/People Operations→执行者/规划者治理）；链接。 |
| S18 | `references/feature-point.md` | 修改 | 职责归属与权限变更的角色称谓；链接。 |
| S19 | `references/project-rules.md` | 修改 | 团队方案/项目管理角色/人事角色称谓；链接。 |
| S20 | `references/role-memo.md` | 修改 | 五角色 memo 改为三角色 memo（`docs/planning/memo.md`、`docs/scheduling/memo.md`、`docs/acceptance/memo.md`）；退休 `docs/communication/memo.md`、`角色卡/招募/memo.md` 说明。 |
| S21 | `references/testing.md` | 修改 | 角色称谓（调度→执行者，独立验收→验收者）与变更包标注者；**不改** `Gate 2: Dynamic Evidence Verification` 标题；不改 T0–T3 定义。 |
| S22 | `references/group-leadership.md` | 修改 | 历史保留说明中的角色称谓与链接改为新参考（或标注已过时）。 |
| S23 | `references/project-context.md` | 修改 | 现行流程句改为三角色、团队方案路径与五维判断新锚点。 |
| S24 | `references/role-architecture-viewer.md` | 修改 | 同 S23。 |
| S25 | `references/dashboard.md` | 修改 | 角色称谓（scheduler→executor，团队变更新锚点）。 |
| S26 | `site/index.html` | 修改 | 宣传页三角色介绍、两道闸门、阶段自招、闭环与并行验收。 |
| S27 | `site/en/index.html` | 修改 | 与 S26 同口径英文修改。 |
| S28 | `角色卡/技能规范/docs/change/2026-12-25_change_three-role-model.md` | 新建（O12 已选；仅 B3/B4 完成后） | 技能规范本轮实际变更记录（按技能规范 `docs/change/` 既有记录格式，记录文件清单、口径、验证、缺口）。 |
| S29 | `角色卡/技能规范/memo.md` | 修改（可选） | 私有续接线索；非规则；不改亦可。 |

**明确不修改（技能规范）**：`references/documentation-design.md`、`documentation-feature.md`、`documentation-change.md`、`documentation-fix.md`（G4）；`site/style.css`、`site/main.js`、`site/sitemap.xml`、`.github/workflows/pages.yml`；`scripts/`、`test/`、`dashboard/`、`assets/`。技能规范不写 `角色卡/技能规范/changelog.md`（归治理 A21）、不写角色定义类参考、不写任何边界。

### 2.5 治理写集 A1–A21（执行者：规划者治理职责上下文 = B1/B2 后的同一固定治理上下文；共 18 个文件）

| 序号 | 文件 | 操作 | 必须完成的修改（要点；完整口径见方案 §8.3 同行） |
| --- | --- | --- | --- |
| A1 | `references/planner-role.md` | 新建（需 B1/B2 先授权） | 规划者角色卡/定义：身份、默认写范围、职责（客户接口、闸门 0/1、项目方案、验收标准、复核、团队方案、五维判断与决策表、阶段自招、闭环决策、治理职责）、实施方案/调研方案、架构设计、共有契约、四类工作、复核摘要与链接、运行架构与上下文、不做什么、memo、参见；“`### 五维判断与决策表`”标题为 `scheduler.md#五维判断与决策表` 的新锚点；含 A20 旧项目迁移说明；变更包交接按方案 §4.6/§4.7 口径（R1）；闭环决策表含“重构按层确认”（R3）。 |
| A2 | `references/executor-role.md` | 新建（需 B1/B2 先授权） | 执行者角色卡/定义：身份、默认写范围（含条件目录 `docs/` 脚手架承接，G13）、执行阶段自招与落卡、唯一执行阶段调度口、工作流阶段表、调度循环、变更包、失败恢复完成、四类工作与修复快通道、路由判断、预检、任务级会议、不做什么、memo、参见；“`## 交接与旧项目迁移`”标题为 `team-formation.md#交接与旧项目迁移` 的新锚点；含 A20。 |
| A3 | `references/verifier-role.md` | 新建（需 B1/B2 先授权） | 验收者角色卡/定义：身份、默认写范围、按确认版本验收、B1 派生、三种结论、验收表、风险定向、并行验收（主上下文启动、0–4 只读子上下文、唯一判断）、四类工作验收、测试与验收分开、不做什么、memo、参见。 |
| A4 | `references/communication-role.md` | 重写为历史指针存根（冻结） | 停用横幅 + 指向 `planner-role.md`；不含规则。 |
| A5 | `references/planning-role.md` | 重写为历史指针存根（冻结） | 同上。 |
| A6 | `references/team-formation.md` | 重写为历史指针存根（冻结） | 停用横幅 + 指向 `executor-role.md`（阶段自招/治理说明）与 `planner-role.md`（治理职责）；保留 `## 交接与旧项目迁移` 锚点转发。 |
| A7 | `references/scheduler.md` | 重写为历史指针存根（冻结） | 停用横幅 + 指向 `planner-role.md#五维判断与决策表` 与 `executor-role.md`；保留 `### 五维判断与决策表` 锚点转发（与原文标题级别一致，第 21 行为 `###`）。 |
| A8 | `references/acceptance-role.md` | 重写为历史指针存根（冻结） | 停用横幅 + 指向 `verifier-role.md`。 |
| A9 | `references/planning-proposal-review.md` | 修改 | 启动者改为规划者主上下文；职责表改三角色；维护者改规划者治理职责；单一来源与建议性质不变。 |
| A10 | `references/acceptance-parallel-evidence.md` | 修改 | 启动者改为验收者主上下文；删除沟通中继流程；保留 0–4、E1–E4、唯一主上下文、唯一 B2、回退与披露；维护者改规划者治理职责。 |
| A11 | `references/authority-matrix.md` | 重写 | 三角色权力矩阵、两道闸门、四类工作摘要、各阶段自招与归属、禁止事项、变更规则、优先级声明；只作摘要，不新增权限。 |
| A12 | `references/project-role.md` | 修改 | worker 角色参考：架构设计归规划者；项目管理角色由执行者按团队方案招募/调度；角色称谓与链接。 |
| A13 | `references/test-role.md` | 修改 | 测试角色由执行者招募/调度；验收结论由验收者出；角色称谓与链接。 |
| A14 | `references/built-in-assembly.md` | 修改 | 角色称谓；执行者调度装配；链接改新参考。 |
| A15 | `references/built-in-boundary.md` | 重写 | 内置规划者治理职责边界：Section 1 精确单文件 = 新三份角色参考 + `acceptance-parallel-evidence.md` + `planning-proposal-review.md`（**本次新增进默认内置边界**，G12，须披露）+ `authority-matrix.md` + worker 角色参考（`project-role.md`、`test-role.md`、`built-in-assembly.md`）+ 内置边界对（`built-in-boundary.md`/`.yaml`）+ `governance-changelog.md` + 条件性 `SKILL.md`/`SKILL.zh.md`；不再列条件目录 `docs/`（转由执行者默认写范围承接，G13）；不再把旧五份存根列为现行角色定义；不再包含集中写工作角色卡；MD 与 YAML 同步。 |
| A16 | `references/built-in-boundary.yaml` | 重写 | 与 A15 同步。 |
| A17 | `references/governance-changelog.md` | 顶部追加 2026-12-25 条目 | 客户指令与补充、写集、边界批次、未伪造确认、选项与缺口、未改代码/测试；明确记录默认内置边界新增 `planning-proposal-review.md`（G12）与 `docs/` 脚手架改由执行者默认范围承接（G13）；不修改旧条目。 |
| A18 | `角色卡/governance-boundary.md` / `.yaml` | 见 B1/B2 | 属边界批次（由现行治理上下文执行，过渡身份见 §2.2）；不重复计入内容批次。 |
| A19 | （非独立文件）链接目标校验 | 校验 | 由 A1–A3 与 S1–S27 共同保证可解析；按第 4.1 节核对。 |
| A20 | （非独立文件）旧项目迁移说明 | 写入 A1/A2 | 在 `planner-role.md` / `executor-role.md` 保留“旧项目先显式迁移、不默默改绑”规则与新角色称谓；`bootstrap-workflow.md` 由技能规范同步（S12）。 |
| A21 | `角色卡/技能规范/changelog.md` | 追加（治理上下文） | 追加 2026-12-25 条目：O12 已选，按需登记技能规范本轮批次与 S28 变更记录；只追加、不改旧条目；该文件不在技能规范 Section 1，技能规范不写（G15）。 |

**明确不修改（治理写集之外）**：见 1.4；另 7 张自用角色卡与 `角色卡/*/changelog.md` 本轮不追加（O10-B 未选）。

### 2.6 验收 B1/B2（执行者：验收者 = 固定绑定 `角色卡/验收` 上下文；O10 不改名）

| 序号 | 文件 | 时机 | 要求 |
| --- | --- | --- | --- |
| B1 | `角色卡/验收/docs/acceptance/2026-12-25_three-role-model-criteria.md` | 边界批次 B1–B7 完成后、内容批次开始前 | 从客户确认的 P2 方案 §10 完成标准 C1–C21 派生（按推荐默认选项：C1↔O8、C6↔O7、C7↔O13、C9/C10↔O5、C14↔O3、C17↔O10）；不改写、不新增、不加严、不放宽；逐条写 ID、方案条目、需要的证据、判断口径。可注明按复核记录 R1–R3 的解释口径：变更包交接按 §4.6/§4.7（R1）、重构按层确认按 §4.7（R3）、O10-B 未选不触发 owner 必填张力（R2）；不把 R1–R3 当作新增标准。 |
| B2 | `角色卡/验收/docs/acceptance/2026-12-25_three-role-model-result.md` | 技能规范与治理写集都完成后 | 按同一 B1、当前候选与原始证据逐行判 `pass` / `fail` / `insufficient evidence` / `not applicable`（须写依据），给出唯一总体结论（通过 / 返工 / 证据不足）。发现 `fail` 退回对应实施者（技能规范或治理上下文）；修正后按同一 B1 重判。B2 前不宣称正式验收通过。 |

### 2.7 写集不相交与 Section 1 现状核对（只读核对，2026-12-25）

**不相交/归属约定：**

- `references/role-card.md` 归技能规范（S13）；`references/planner-role.md`、`executor-role.md`、`verifier-role.md` 归治理（A1–A3）。
- `角色卡/技能规范/changelog.md` 归治理 A21（技能规范 Section 1 不含它，只在治理边界第 18 行）；技能规范不写。
- `角色卡/技能规范/memo.md` 归技能规范 S29（可选）；`角色卡/技能规范/docs/change/2026-12-25_change_three-role-model.md` 归技能规范 S28（B3/B4 后）。
- `角色卡/技能规范/boundary.md` / `.yaml` 与 `角色卡/验收/boundary.md` / `.yaml`、`角色卡/策划/boundary.md` / `.yaml`、`角色卡/governance-boundary.md` / `.yaml` 均归边界批次 B1–B7（治理上下文），技能规范与验收不写自己的边界。
- 两个内容批次必须口径一致（第 3.3 节）。

**当前 Section 1 状态核对结果：**

| 目标 | 当前是否在对应 Section 1 | 依据与结论 |
| --- | --- | --- |
| B1/B2 `角色卡/governance-boundary.md` / `.yaml` | 是 | 治理边界 Section 1 自身（MD 第 54–55 行，YAML 第 135–139 行）；治理上下文可写。 |
| B3/B4 `角色卡/技能规范/boundary.md` / `.yaml` | 是 | 治理边界第 16–17 行；治理上下文可写。 |
| B5/B6 `角色卡/验收/boundary.md` / `.yaml` | 是 | 治理边界第 28–29 行。 |
| B7 `角色卡/策划/boundary.md` / `.yaml` | 是 | 治理边界第 36–37 行。 |
| S1–S27、S29 | 是 | 均在 `角色卡/技能规范/boundary.md` Section 1（第 7–48 行）；YAML 镜像存在。 |
| S28 `角色卡/技能规范/docs/change/2026-12-25_change_three-role-model.md` | 否（当前不存在） | G2；B3/B4 新增精确单文件后由技能规范新建。 |
| A1–A3 `references/planner-role.md`、`executor-role.md`、`verifier-role.md` | 否（当前不存在，且不在治理边界） | G1；B1/B2 新增三份精确单文件后由治理上下文新建。 |
| A4–A17 所列文件 | 是 | 治理边界第 40–53 行（含 `built-in-boundary.md`/`.yaml` 第 51–52 行、`governance-changelog.md` 第 53 行）。 |
| A21 `角色卡/技能规范/changelog.md` | 是（治理边界第 18 行）；不在技能规范 Section 1 | G15；由治理上下文追加。 |
| B1 标准/B2 结果两个 2026-12-25 验收文件 | 否（当前不存在） | G3；B5/B6 新增后由验收者写。 |
| 本计划 `docs/scheduling/2026-12-25_three-role-model-implementation.md` | 是 | 统筹边界 Section 1 条件目录 `docs/scheduling/`（第 11 行）。 |

**结论：** B1–B7 要改的 8 个边界文件全部在治理上下文自己的 Section 1 内，无“不能写的位置”；S、A 两批除 S28、A1–A3 外均在各自 Section 1 内，而 S28、A1–A3 正是由先行的边界批次授权（见 N1–N4 的新发现列于第 6 节）。

### 2.8 明确不修改（总表，方案 §8.5）

`scripts/`、`test/`、`dashboard/`、`assets/`、`.github/`（除已列）；`doc/` 全部历史；`docs/communication/` 与 `docs/scheduling/` 历史记录（本计划除外）；`角色卡/策划/docs/design/` 既有设计（含本方案 P2、复核记录、既有方案）；`角色卡/验收/docs/acceptance/` 既有结论；所有 changelog 与 `governance-changelog.md` 旧条目；四份 `documentation-*.md`；`references/testing.md` 的 `Gate 2: Dynamic Evidence Verification`；7 张自用角色卡（O10；O10-B 未选）；已安装技能副本；`ans-studio` 等其他仓库。

## 3. 依赖与顺序

### 3.1 顺序

```text
① 边界批次 B1–B7（现行治理上下文，固定绑定内置 ANS 人事；8 文件）
   ├── B1/B2 生效后：同一固定上下文承接“规划者的治理职责”
   ├── B3/B4 → 授权 S28 路径
   └── B5/B6 → 授权本轮验收 B1/B2 两个路径
② 验收者写 B1 标准（角色卡/验收/docs/acceptance/2026-12-25_three-role-model-criteria.md）
③ 内容批次（可并行，写集不相交）：
     技能规范 S1–S29（S28 仅 B3/B4 后；S29 可选）
     治理写集 A1–A21（A1–A3 仅 B1/B2 后；A21 只追加）
④ 验收者写 B2 结果（角色卡/验收/docs/acceptance/2026-12-25_three-role-model-result.md）
   └── fail / 证据不足 → 退回对应实施者修正 → 按同一 B1 重判
⑤ 规划者记录实施结果并通知客户（客户通道 docs/communication/；不伪造闸门或验收确认）
```

### 3.2 各阶段进入/退出条件

| 阶段 | 进入条件 | 退出条件 |
| --- | --- | --- |
| ① 边界批次 B1–B7 | 本计划写盘（含客户实施授权，1.1–1.3） | 8 个边界文件按 B1–B7 完成且 MD/YAML 一致；B1–B7 各自的目标 Section 1 状态与 2.7 表一致；提交证据给统筹。 |
| ② B1 标准 | 边界批次完成（B5/B6 已授权验收文件路径） | criteria 文件落盘，覆盖 C1–C21 且未增删标准；提交给统筹。 |
| ③ 技能规范 ∥ 治理写集 | 边界批次完成 + B1 标准落盘 | S1–S27 修改、S28 新建（B3/B4 后）、S29（可选）；A1–A17、A21 完成（A1–A3 在 B1/B2 后）；各自验证证据齐全。 |
| ④ B2 结果 | 技能规范与治理写集均完成 | result 文件落盘：逐行判断 + 唯一总体结论；无未处置 fail。 |
| ⑤ 收尾 | B2 写出且结论为通过 | 规划者在客户通道记录实施结果并通知客户；本计划 5.2 证据接收表由统筹填写。 |

### 3.3 两批并行时的口径一致点

技能规范与治理写集并行期间，必须共享同一口径（以客户确认的 P2 方案为准）：

1. 三角色名称与 roleId：规划者 `planner`、执行者 `executor`、验收者 `verifier`；不出现第二套角色名或旧 ID 作为现行 ID。
2. 客户对话主上下文（客户窗口）只绑定规划者，不切换到执行者/验收者/工作角色；规划者唯一客户通道；执行者执行阶段唯一调度口；一个上下文一个角色。
3. 闸门只有 0（意图）与 1（方案）；团队方案不是客户确认点；客户实施授权仍是派发前提。
4. 团队方案写 `docs/planning/`（本仓库 `角色卡/策划/docs/design/` 覆盖）；五维判断与决策表单一来源 `references/planner-role.md#五维判断与决策表`。
5. 各阶段自招；`归属 (owner)` 卡片头字段（取值 `planner`/`executor`/`verifier`）；新建/修改卡必填；既有卡迁移前有效；工作角色不写自己的卡/边界；写集硬约束（Section 1 唯一白名单、YAML 同步副本、未列只读、交集只能缩小）。
6. 验收标准由规划者出；验收者派生 B1（不得增删/放宽/收紧）；三种结论；唯一 B2；并行取证由验收者主上下文启动（0–4 个 E1–E4 只读、无 token、无写路径）。
7. 闭环：验收结论返回规划者决策；变更包交接按方案 §4.6/§4.7（执行者直接交验收者主上下文并告知规划者；验收者未启动时交规划者转交）——不以方案 §1.3 摘要旧措辞为准（R1）。
8. 四类工作/五条转换/F1–F9 规则内容不变，只改角色映射；T0–T3 唯一定义在 `references/testing.md`；`Gate 2: Dynamic Evidence Verification` 标题不改。
9. 任务工具字段名/默认值不改；文档要求显式配置 `schedulerRoleId: executor`、`acceptanceAuthority.roleId: verifier`；披露兼容残留（G6）。
10. 旧五份存根不含规则正文，只含横幅、去向与锚点转发；当前规则不再链接旧存根（除历史记录）。

### 3.4 返工与证据

- 实施者各自向统筹回报：实际改动文件清单（与写集逐项对应）、检索与链接检查结果、`git diff --check` 退出码、未完成项与越界风险、声明未改代码/测试/边界外文件、未 commit/push、未宣称验收通过。
- B2 发现 `fail`：验收者只报告事实（哪条标准未满足、证据是什么），退回对应实施者；实施者修正后按同一 B1 重判；不重新分类、不扩大需求、不改标准。
- 同一问题两次修正仍 `fail`：停止，交规划者/统筹判断。

### 3.5 停止条件（任一出现即停止并报告）

1. 需要修改的文件不在实施者当前 Section 1 内（含边界批次未完成前要创建 `references/planner-role.md` 等、S28、验收 2026-12-25 文件）。
2. 需要新增、合并、改名角色，或改变角色名册、边界路径（超出 B1–B7 授权）、程序权限。
3. 需要修改代码、测试、`scripts/`、`dashboard/`、`assets/`，或进入 `ans-studio` 等其他仓库、同步已安装副本。
4. 需要改写历史记录、历史 changelog 条目、既有设计/验收文档、方案 P2/复核记录/沟通记录原文。
5. 需要启用未选选项（O1-B/O1-C、O3 删除或原地重写、O5/O6/O8 备选、O10-B、O12 不选、O13-B、O14 保留）。
6. 发现客户确认与实际文件状态存在歧义、需要客户重新决策，或需要客户新增治理同意（新增或扩大任何角色权力）。
7. 需要修改本计划写集、顺序或验证标准。

停止时保留已完成且未越界的改动，记录事实与缺口，交统筹；统筹报告规划者/沟通按客户渠道处理，不自行扩权或补造确认。

## 4. 验证要求（按方案第 11 节）

由各实施者自检、验收者 B2 核对；可运行一次性只读检查命令，**不把检查脚本写进仓库、不改代码**。

### 4.1 链接与锚点检查（只读）

1. 对修改后的现行 Markdown 与 HTML 解析相对链接，确认目标文件存在；带 `#anchor` 的链接确认目标标题存在（或存根保留的锚点存在）。
2. 重点核对方案 §5.5 锚点清单：
   - 新目标：`references/planner-role.md`、`executor-role.md`、`verifier-role.md`、`references/planner-role.md#五维判断与决策表`、`references/executor-role.md#交接与旧项目迁移`；
   - 历史兼容：`references/scheduler.md#五维判断与决策表`（存根保留 `### 五维判断与决策表` 标题转发）、`references/team-formation.md#交接与旧项目迁移`（存根保留 `## 交接与旧项目迁移` 标题转发）；
   - 不变锚点：`references/workflow.md#work-types-new-fix-change-and-refactor`、`#the-five-required-conversions`、`#fix-the-narrow-fast-path-inside-confirmed-behavior`、`SKILL.md#work-types-and-the-fix-fast-path`、`SKILL.md#role-binding-and-handoff`、`references/testing.md#risk-based-verification-and-change-packages`；
   - `SKILL.md` 内 `#built-in-role-ans-team-formation` 改为三角色入口锚点并同步所有引用（如保留旧锚点仅作指向新章节的锚点，不保留旧规则正文）。
3. 判断口径：0 个未解析的现行链接；历史链接经存根可解析。

### 4.2 残留术语扫描与分类

对**当前生效规则文件**（`SKILL.md`、`SKILL.zh.md`、`README.md`、`references/` 中现行参考（含改后的边界、流程与角色参考）、`site/index.html`、`site/en/index.html`、本轮修改的边界文件）检索至少覆盖：

`五个内置|五角色|五内置|five built-in|five-role`、`沟通角色|ANS 沟通|Communication role|ANS Communication`、`统筹调度|Scheduler`、`ANS 人事|People Operations|Team Formation`、`独立验收|Independent Acceptance`、`communication-role\.md|planning-role\.md|team-formation\.md|scheduler\.md|acceptance-role\.md`、`闸门 ?2|三道闸门|三个客户闸门|三道客户闸门|gate 2`（大小写按实际）。

逐条分类为 **已修改 / 允许残留 / 待处理**；允许清单（方案 §10 C16、§11 第 2 项）：

1. 历史记录：`doc/` 全部、`docs/communication/` 与 `docs/scheduling/` 既有记录（含沟通记录、本计划）、`角色卡/策划/docs/design/` 既有方案与复核记录、`角色卡/验收/docs/acceptance/` 既有结论、各 changelog 与 `governance-changelog.md` 旧条目、边界文件中的历史说明段（如 `角色卡/governance-boundary.md` 第 59–71 行、`角色卡/技能规范/boundary.md` 第 57–63 行及其 YAML notes 对应条）。
2. 旧五份存根本身（A4–A8）：停用横幅与去向说明可以出现旧角色名称。
3. 本方案 P2、复核记录、沟通记录、本计划及实施文本中的旧名对照。
4. `references/testing.md` 的 `Gate 2: Dynamic Evidence Verification`。
5. `task_ops` 代码字段名与路径名：`schedulerRoleId`、`schedulerToken`、`acceptanceAuthority`、`acceptanceToken`、`docs/scheduling/`、`docs/acceptance/`。
6. 本仓库自用角色的功能导航与当前功能文档的旧称谓（O10 历史自用残留，方案 §7.4 #7，如 `角色卡/技能规范/feature-map.md`、`角色卡/技能规范/docs/feature/role-authority-split.md`、`角色卡/策划/feature-map.md` 等）。
7. 7 张自用 `role-card.md` 与自用角色边界/卡片正文的旧称谓（O10 不改名）。

允许清单外不得有命中；交付报告给出检索命令、命中文件与逐条分类。

### 4.3 边界 MD/YAML 一致性

对以下边界对解析条目，比较 `type`/`path`/`purpose` 逐项一致（含 `notes` 语义同步）：

- `角色卡/governance-boundary.md` / `.yaml`（B1/B2）
- `角色卡/技能规范/boundary.md` / `.yaml`（B3/B4）
- `角色卡/验收/boundary.md` / `.yaml`（B5/B6）
- `角色卡/策划/boundary.md` / `.yaml`（B7）
- `references/built-in-boundary.md` / `.yaml`（A15/A16）

### 4.4 差异与空白检查（`git status` / `git diff`）

1. `git diff --check` 退出码为 0。
2. `git status --porcelain` 与 `git diff --name-only` 对照第 2 节写集逐项核对：改动只应出现在 B1–B7（8 文件）、S1–S27（+S28，可选 S29）、A1–A21 所列文件（18 文件）、B1 标准/B2 结果（2 文件）、本计划（1 文件）与计划写盘前已存在的三项未跟踪记录（沟通记录、方案 P2、复核记录，不改）。总计约 57 个文件（不含可选 S29）。
3. 确认无 `scripts/`、`test/`、`dashboard/`、`assets/`、`.github/` 改动；无已安装副本、`ans-studio` 等其他仓库改动。
4. changelog 与治理变更记录仅追加：`git diff` 中旧条目逐字不变，只有顶部/末尾新增。
5. 新增的 `references/planner-role.md`、`executor-role.md`、`verifier-role.md` 与存根改写只能发生在 B1/B2 之后；`角色卡/技能规范/docs/change/2026-12-25_change_three-role-model.md` 只能发生在 B3/B4 之后；验收两个文件只能发生在 B5/B6 之后。

### 4.5 不变量核对（逐项书面核对）

- ① 内置管理角色只有三个：规划者（`planner`）、执行者（`executor`）、验收者（`verifier`）；无第四个内置管理角色。
- ② 客户对话主上下文（客户窗口）只绑定规划者，不切换到执行者/验收者/工作角色；一个上下文一个角色。
- ③ 规划者唯一客户通道；执行者执行阶段唯一调度口；客户实施授权仍是派发前提；闸门 0/1 顺序与显式同意规则不变；团队方案不是客户确认点；无闸门 2。
- ④ 验收：独立验收判断、唯一 B2、不并行判决、并行取证 0–4 个只读子上下文（唯一主上下文判断）、验收标准由规划者出、验收者只派生 B1。
- ⑤ 四类工作、五条转换、F1–F9 规则内容不改、单一来源仍是 `references/workflow.md`；T0–T3 唯一定义仍为 `references/testing.md`；`Gate 2: Dynamic Evidence Verification` 标题不变。
- ⑥ 权力矩阵只作摘要、不新增权限；不新增角色、CLI 命令或程序权限；`scripts/task_ops.py` 字段名与默认值不变。
- ⑦ “不写自己的角色定义”按方案 §3.5 重述：工作角色不写自己的卡/边界；角色卡/边界由归属阶段上级在团队方案范围内维护；内置角色定义类参考、权力矩阵、内置边界、治理变更记录只由规划者治理职责在客户同意的治理变更下维护（O2）。
- ⑧ 硬约束不变：Section 1 唯一写入白名单；`boundary.yaml` 仅同步副本；未列路径只读；任务范围是交集、只能缩小；受保护文件仍受保护。
- ⑨ 既有工作角色卡缺 `owner` 按方案 §4.4 迁移规则保持有效；新建/修改卡必填；本仓库自用角色按 O10 不迁移并披露。
- ⑩ 团队方案写集上限由执行者书面核对（写入 `docs/scheduling/`）与验收者 B1/B2 核对承担；本轮 C21 核对：B3–B6 新增路径 ⊆ 本计划授权，未新增其他路径或权限（G14）。
- ⑪ 未改代码/测试；历史未改写；未伪造任何闸门、团队方案、授权、B1/B2 或验收通过；未 commit/push。

### 4.6 选项已选 / 未选核对

- 已选：O1（A）、O2、O3、O4、O5、O6、O7、O8、O9、O10（推荐默认，不含 O10-B）、O11、O12、O13、O14。
- 未选（不实施）：O1-B/O1-C；O3 删除或原地重写；O5/O6 备选启动者；O8 保留旧 ID；**O10-B（7 张自用角色卡最小同步）**；O12 不选；O13-B（YAML front matter）；O14 保留招募 memo。
- 交付报告列明已选/未选；未选选项出现即视为越界。

### 4.7 风险档位与验收方式（T3）

- 本变更为治理/权限变更，按 `references/testing.md` 属 **T3**；按方案 §6.5：执行者在变更包中标注风险档位，验收者按唯一口径核对；全量回归只在 T3 或证据不足时使用。
- 除第 4.1–4.6 节治理检查外，如环境可用可运行既有程序测试作为回归记录（不是必需，因代码未改；如运行，记录命令、环境、退出码与结果）。
- O12 已选：验收者按方案 §10 完成标准派生 B1、写 B2；B2 前不宣称正式验收通过。
- 不改代码/测试：`scripts/`、`test/`、`dashboard/`、`assets/` 无 diff。

## 5. 完成定义与证据接收

### 5.1 本轮完成的最低条件

1. 边界批次 B1–B7（8 文件）完成，边界 MD/YAML 一致，`references/planner-role.md` 等三份新参考已由 B1/B2 授权。
2. 验收 B1 标准在边界批次后、内容批次前落盘。
3. 技能规范 S1–S27 + S28 与治理写集 A1–A17 + A21 完成（S29 可选）；A18 即 B1/B2；A19/A20 由 A1–A3 与 S1–S27 满足。
4. 第 4 节验证通过：链接/锚点 0 未解析现行链接；残留扫描允许清单外无命中；`git diff --check` 退出码 0；写集核对无越界；不变量逐项书面核对通过；未改代码/测试。
5. 验收者写出 B2 结果，逐行判断与唯一总体结论齐全；无未处置 `fail`。
6. 规划者记录实施结果并通知客户；G1–G18、R1–R3、N1–N4 在交付/证据中如实披露。

### 5.2 证据接收表（2026-12-25 B2 后由统筹填写）

| 批次 | 实施角色 | 完成状态 | 证据摘要 | 越界/缺口 | 接收结论 |
| --- | --- | --- | --- | --- | --- |
| 边界批次 B1–B7 | 现行治理上下文（B1/B2 后同一上下文承接规划者治理职责） | 完成 | 8 文件按 B1–B7 完成：`角色卡/governance-boundary.md`/`.yaml`（绑定改“规划者治理职责（承接原 ANS 人事）”、新增三份新参考路径、旧五份改“历史指针存根（待 A4–A8 转存根）”、`角色卡/招募/memo.md` 移出）、`角色卡/技能规范/boundary.md`/`.yaml`（新增 S28 路径并同步 N1 句子）、`角色卡/验收/boundary.md`/`.yaml`（新增本轮 B1/B2 两路径）、`角色卡/策划/boundary.md`/`.yaml`（规划者范围说明）；5 对边界 MD/YAML 一致（B2 §2 C14、§3.2）。 | 无越界；N1–N4 已按计划处理；非阻塞观察见 §5.3 | 接收：完成；放行进入 B1 标准与内容批次 |
| B1 标准 | 验收 | 完成 | `角色卡/验收/docs/acceptance/2026-12-25_three-role-model-criteria.md`（253 行，SHA-256 `96df0a6865e3d60f874b2c8ecadfaca0d15338096e891ab6b5977fd6c868ae14`）；从 P2 §10 C1–C21 派生、未增删标准；写盘晚于边界批次、早于内容批次（B2 §3.8）。 | 无 | 接收：B1 落盘；放行进入内容批次 |
| 技能规范 S1–S29 | 技能规范 | 完成 | 28 个必需文件完成（S1–S27 修改 + S28 新建 90 行 + S29 修改 56 行）；中途子代理被中断后由后续子批次补齐（S4–S12、S14–S25 重启；S13 由首个子代理完成）；`角色卡/技能规范/changelog.md` 由治理 A21 追加登记（G15）。 | 无越界；残留均在 §4.2 允许清单；S28 仅列 7 文件子批次口径（非阻塞观察） | 接收：完成 |
| 治理写集 A1–A21 | 规划者治理职责上下文（同一固定治理上下文） | 完成 | 18 文件完成：A1–A3 新建（369/238/204 行）、A4–A8 五份存根（5/5/9/9/5 行）、A9–A17 与 A21 修改/重写/追加；A10 补完、A11–A14 补齐（子代理中断后由后续子批次补齐）；A18 即 B1/B2；A19/A20 由对应文件满足。 | 无越界；治理边界“待 A4–A8 转存根”时态略旧（非阻塞观察） | 接收：完成 |
| B2 结果 | 验收 | 完成 | `角色卡/验收/docs/acceptance/2026-12-25_three-role-model-result.md`（243 行，SHA-256 `7c3e817fc67e2a4ddfd3ce1baaddd6609a6a448ea914a1d4452d099916819e1c`）；总体结论“通过”；C1–C21 全部 `pass`；无 `fail`/`insufficient evidence`/`not applicable`；单上下文完成，未启动 E1–E4（B1 §5.2 允许）。 | 非阻塞观察 6 项见 §5.3 | 接收：通过（冻结候选 60 项 + B2 文件第 61 项） |
| 统筹核对 | 统筹调度 | 完成 | 候选：分支 `feat/three-role-model`，HEAD `7467186` + 工作区；60 个变更/新增文件（51 修改 + 9 新文件），B2 文件为第 61 项；`git diff --check` 退出码 0；无 `scripts/`、`test/`、`dashboard/`、`assets/`、`.github/` 改动；本次只填写本文件 §0/§5.2/§5.3。 | — | 放行：按 B2“通过”记录；未 commit/push |

### 5.3 放行/完成状态（2026-12-25 B2 后填写）

- 当前状态：**已放行（B2 通过）**。实施与独立验收均已完成；未 commit/push（由客户或可信操作端决定）。
- 实施时序：实施计划写盘（442 行，SHA-256 `f7d1ec2b31628935bd36be8341ffbb8c990e87c99857cb2dbd0b41b0678c7c48`）→ 边界批次 B1–B7（8 文件）→ B1 标准 → 技能规范 S1–S29 与治理 A1–A21 并行（期间一次子代理被中断，由后续子批次补齐：A10 补完、A11–A14 补齐、S4–S12 重启、S14–S25 重启；`references/role-card.md` S13 由首个子代理完成）→ B2。
- 候选与验证：分支 `feat/three-role-model`，HEAD `7467186` + 工作区；60 个变更/新增文件（51 修改 + 9 新文件，另 B2 文件为第 61 项）；`git diff --check` 退出码 0；无代码/测试改动。
- 验收结论：B2 总体结论“通过”；C1–C21 全部 `pass`；无 `fail`/`insufficient evidence`/`not applicable`。
- 非阻塞观察（B2 §4，不改变本次判断）：① `角色卡/技能规范/boundary.md` 用途列旧简称（O10 自用角色允许残留）；② `角色卡/governance-boundary.md`/`.yaml`“待 A4–A8 转存根”/“待 A1–A3 创建”时态略旧；③ S28 仅列 7 文件子批次口径；④ B1/B2 边界用途含“独立验收”概念/文档名；⑤ 本计划 §5.2 证据接收表填写前为“待填写”（本次已填写，闭合）；⑥ 本轮单上下文完成验收，未启动 E1–E4（B1 允许）。
- 后续：规划者（收尾，新模型唯一客户接口）按 §3.1 ⑤ 与 §5.1 ⑥ 记录实施结果并通知客户（客户通道 `docs/communication/`，不伪造闸门或验收确认）；commit/push 由客户或可信操作端决定。
- 记录说明：本次 §0 放行状态行、§5.2 表与 §5.3 为 B2 写出后的统筹填写，只改本计划文件；B2 冻结快照为 60 项（含本计划 442 行版，SHA-256 `f7d1ec2b…`），本计划不属于 C1–C21 产品证据（B2 §1.1），填写后本文件行数与 SHA-256 变化不影响 B2 结论与冻结候选；填写后的行数/SHA-256 见交付报告。

## 6. 缺口与残留披露（方案 G1–G18、R1–R3 与本轮新发现）

### 6.1 方案 G1–G18

| 编号 | 缺口 | 本轮处理与状态 |
| --- | --- | --- |
| G1 | `references/planner-role.md`、`executor-role.md`、`verifier-role.md` 当前不在任何 Section 1 | 本轮由 B1/B2 先新增三份精确单文件；A1–A3 只能在 B1/B2 完成后创建；未授权前无人可写。 |
| G2 | 技能规范 Section 1 没有 `docs/change/2026-12-25_change_three-role-model.md` 精确路径 | O12 已选：B3/B4 新增；S28 新建。 |
| G3 | 验收 Section 1 没有本轮 B1/B2 精确路径 | O12 已选：B5/B6 新增两个精确单文件；验收写 B1/B2。 |
| G4 | 四份 `references/documentation-*.md` 无 Section 1（既有） | 不修改、不宣称已更新。 |
| G5 | 本仓库无 `.ans/project.json` | 不启用任务、不建任务 ID/凭证/任务状态。 |
| G6 | `task_ops` 程序字段名与默认值仍为 `schedulerRoleId`/`scheduler`/`acceptanceAuthority`/`acceptance`（代码不改） | S11 写明显式配置执行者/验收者 roleId；披露为兼容残留。 |
| G7 | 本变更无独立闸门 0 确认段；无闸门 1 确认（方案 P2 原状） | **部分闭合**：闸门 1 已由客户“确认全部”确认（沟通记录）；闸门 0 无独立确认段，如实披露、不补造。 |
| G8 | `角色卡/招募/memo.md` 被治理边界列出但目录不存在 | O14：B1 退休/移出该路径；不补建。 |
| G9 | 本仓库自用角色仍按旧五角色术语（O10 不改名） | 残留披露（方案 §7.4；第 4.2 节允许清单）。 |
| G10 | 本仓库规划者工作文档路径是项目本地覆盖 `角色卡/策划/docs/design/`，非默认 `docs/planning/` | B7 说明；按已接受覆盖执行；其他项目用 `docs/planning/`。 |
| G11 | 内置三角色是否要项目角色卡、治理归属是否归规划者等待客户确认 | **已闭合**：闸门 1“确认全部”选定 O2（规划者治理职责）与 O4（不建项目卡）推荐默认。 |
| G12 | 技能默认内置边界 `references/built-in-boundary.md`/`.yaml` 现缺 `references/planning-proposal-review.md`（只在 `角色卡/governance-boundary.md` 第 42 行） | A15/A16 新增进默认内置边界 Section 1；A17 治理变更记录与交付中披露记录。 |
| G13 | 原内置边界条件目录 `docs/`（bootstrap 脚手架）在 A15 重写后去向 | 由执行者默认写范围承接（A2）；A15/A16 不再列；S12 同步。 |
| G14 | 团队方案写集上限无工具核对（`preflight-role` 不比较团队方案 Markdown） | 执行者书面核对（写入 `docs/scheduling/`）+ 验收者 B1/B2 核对；本轮验收核对 B3–B6 新增路径 ⊆ 本计划授权。 |
| G15 | `角色卡/技能规范/changelog.md` 不在技能规范 Section 1，只在治理边界 | A21 由规划者治理上下文追加；技能规范不写。 |
| G16 | `references/task-operations.md` 第 26 行与第 28 行/代码矛盾（既有陈旧表述） | S11 顺带更正并说明 `preflight-role` 能力边界。 |
| G17 | 既有工作角色卡（含本仓库 7 张自用角色卡）缺 `owner` 字段 | 按方案 §4.4 迁移规则在显式迁移或项目治理另行规定前保持有效；新建/修改卡必填；本仓库自用角色按 O10 不迁移并披露。 |
| G18 | P1 复核 F1–F16 已处置为 P2，但尚未经复核者再复核受影响部分、未经闸门 1 | **已闭合**：复核记录含 P2 再复核（结论“建议提交客户确认”）；沟通记录载闸门 1 确认“确认全部”。 |

### 6.2 复核残留 R1–R3（建议级）

P2 方案为已确认版本与历史记录，**不改写原文**；实施文本按以下修正口径处理，如触及即顺带修正：

| 编号 | 残留 | 本轮处理 |
| --- | --- | --- |
| R1 | 方案 §1.3 摘要仍写“组成变更包交规划者”，与 §4.6/§4.7 修订后的“执行者直接交验收者并告知规划者”不一致 | 实施文本（A1–A3、S1–S27、S11 等摘要）一律按 §4.6/§4.7 口径：执行者把变更包直接交验收者主上下文并告知规划者；验收者尚未启动时交规划者转交。验收 B1 的 C5 判断口径按 §4.6/§4.7 核对，不以 §1.3 摘要为准。 |
| R2 | O10-B 可选同步会修改 7 张自用卡，与“修改的卡必填 owner”的字面张力 | O10-B 未选，本轮不修改 7 张自用卡，不触发该张力；S13（`references/role-card.md`）与 A1/A2 写迁移规则时顺带注明“仅称谓/链接同步而不改职责/边界的修改不视为触发 owner 必填的修改”。 |
| R3 | 方案 §4.1 图“变更（意图未变）/重构 → plan1”把重构都指向闸门 1 | 实施文本（A1 闭环决策表/闭环说明）写明“重构按层确认：改变架构/契约/验收标准走闸门 1；纯实现结构按文档级确认”（方案 §4.7 表口径）；验收 B1 的 C5 按 §4.7 核对。 |

### 6.3 本轮新发现（只读核对，需在实施中注意）

| 编号 | 发现 | 处理 |
| --- | --- | --- |
| N1 | `角色卡/技能规范/boundary.md` 第 55 行现行性句子仍写“角色卡、边界与角色定义类参考由 ANS 人事（原团队组建/招募，原 ANS Governance）唯一维护。任何角色都不写自己的角色定义”；`角色卡/技能规范/boundary.yaml` `notes` 首条同句。若不更新，改动后该边界正文仍以旧角色名指代现行维护者，残留扫描会命中。 | B3/B4 同步更新该现行性句子为三角色口径（角色定义类参考由规划者治理职责在客户同意的治理变更下维护；角色卡/边界由归属阶段上级按团队方案维护；工作角色不写自己的卡/边界），不新增/改变 Section 1 路径；历史段落（第 57–63 行及其 YAML notes）原样保留。 |
| N2 | 方案 §8.1 B1 允许“旧五份…改为历史指针存根（或在角色定义批次转存根后移出 Section 1）”。若 B1 在转存根前就把旧五份移出治理边界 Section 1，治理上下文在 A4–A8 将失去写它们的授权（时序陷阱）。 | B1 **保留**旧五份路径在 Section 1 内，仅把用途描述改为“历史指针存根（冻结；待 A4–A8 转存根；不再作为现行角色定义）”；本轮不移出；如需移出，须在 A4–A8 完成后的后续治理轮次单独授权。 |
| N3 | B1 改写绑定句时，治理边界第 3 行的固定上下文要求（“治理上下文固定绑定…必须保持独立，不在同一上下文切换为项目角色”）与过渡身份说明（方案 §8.1 F16）必须同时保留，避免实施后身份歧义或误写成两个上下文/第四个角色。 | B1 明确：绑定句改为“内置 ANS 规划者的治理职责（承接原 ANS 人事）”，保留固定上下文独立性句子，并在追加说明段记录过渡身份（B1/B2 由现行绑定内置 ANS 人事的同一固定治理上下文执行；生效后同一上下文承接规划者治理职责，不切换、不新增）。 |
| N4 | 治理边界历史附录段（现第 59–71 行）与 `角色卡/技能规范/boundary.md` 历史段落（第 57–63 行）含旧五角色/人事表述；它们是历史说明，不是现行规则。 | 原样保留、不改写；列入第 4.2 节允许清单第 1 类（历史说明段）。B1 追加的新说明段不得用旧角色名指称现行角色（“承接原 ANS 人事”等历史承接说明除外）。 |

## 7. 授权结论

**客户已确认 P2 三角色模型方案（SHA-256 `2aa5210a2aa4b6a8fcf0f2121615575f8f5076136e313c2879a578c11fb336b5`）及推荐默认 O1–O14 全部，并给出实施授权。本计划据此授权：边界批次 B1–B7 由现行治理上下文（绑定内置 ANS 人事，B1/B2 生效后同一固定上下文承接规划者治理职责）最先执行；边界批次完成后验收者写 B1 标准；技能规范按 S1–S29、治理写集按 A1–A21 并行实施；完成后验收者写 B2 结果，发现问题退回对应实施者；最后由规划者记录并通知客户。不新增第四内置角色、不改 O10-B、不改代码/测试、不改历史、不伪造任何闸门、团队方案、授权或验收通过；B2 写出前不宣称正式验收通过。**
