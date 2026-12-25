# 2026-12-25 三角色模型（规划者 / 执行者 / 验收者）实施：独立验收结果（B2）

- 文件：B2（独立验收结果）
- 版本：R1
- 日期：2026-12-25
- 作者：验收角色（固定绑定 `角色卡/验收` 上下文；按 B1 逐行判断并作唯一总体结论。本轮以单上下文完成只读核对，未启动 E1–E4 只读取证子上下文；B1 §5.2 允许单上下文，不构成证据缺口）
- **总体结论：通过**（C1–C21 全部适用条目均为 `pass`；无 `fail`、无 `insufficient evidence`、无 `not applicable`）
- 验收基线：客户在闸门 1 确认的 P2 三角色模型方案 [2026-12-25_design_three-role-model.md](../../../策划/docs/design/2026-12-25_design_three-role-model.md)（999 行，写 B2 时重算 SHA-256 `2aa5210a2aa4b6a8fcf0f2121615575f8f5076136e313c2879a578c11fb336b5`，与 B1 记录一致）；确认记录 [2026-12-25_communication_three-role-model.md](../../../../docs/communication/2026-12-25_communication_three-role-model.md)（63 行，SHA-256 `9158caf80ba6cfe2f9100714b61abf46efdc01f0394ea0fdfda93168ad7cd898`：闸门 1“确认全部”、推荐默认 O1–O14 全部、实施授权）。
- 验收标准：[2026-12-25_three-role-model-criteria.md](2026-12-25_three-role-model-criteria.md)（B1；253 行；SHA-256 `96df0a6865e3d60f874b2c8ecadfaca0d15338096e891ab6b5977fd6c868ae14`，B2 未修改 B1）。
- 验收候选（冻结）：分支 `feat/three-role-model`，HEAD `7467186aa90aa04c035c64c2fe1baf754144ded2`；工作区冻结快照 60 条（51 个已修改跟踪文件 + 9 个未跟踪文件）；排序后的 `git -c core.quotepath=false status --porcelain -uall` SHA-256 `6d21c5054260bb4bf810ed271e1b2c3d9854d1ced2130eb1691e06cf817e9bab`；`git -c core.quotepath=false diff HEAD` SHA-256 `477122c878b1823184c906fc58a37280c8430f0645ff7d830d2bdaaaec2031de`。本 B2 文件是验收角色在冻结后新增的唯一文件，不计入冻结快照。
- 本报告只对上述冻结候选和闸门 1 确认的 P2 版本有效。B1 不是客户确认；本报告不修改 B1、方案、复核记录、沟通记录、实施计划、边界、角色定义、代码或测试；不 commit、不 push；不代替客户对需求、实施或发布的批准。
- 本轮无 `.ans/project.json`，不启用任务工具、不建任务 ID、全局调度状态或验收凭证（方案 G5）；本报告不自动改写任务状态。

## 1. 候选、基线与证据快照

### 1.1 确认链（与 B1 §1.1 一致）

| 事项 | 记录 | 核对结果 |
| --- | --- | --- |
| 客户指令与四次补充 | 沟通记录“客户原话”“沟通理解”“客户补充”至“客户补充四”（第 7–56 行） | 沟通记录 SHA-256 `9158caf8…7cd898` 与 B1 写盘时一致、未被修改；记录**没有独立闸门 0 确认段**，本报告不补造、不包装成闸门 0 确认（方案 G7 已如实披露）。 |
| 闸门 1 方案确认与实施授权 | 沟通记录“闸门 1 确认与实施授权（2026-12-25）”（第 58–63 行） | 客户原话“确认全部”；确认对象为 P2 方案（SHA-256 `2aa5210a…b336b5`）及推荐默认 O1–O14 全部；通过闸门 1，同时给出实施授权。P2 重算哈希一致。 |
| 方案复核记录 | [2026-12-25_review_three-role-model.md](../../../策划/docs/design/2026-12-25_review_three-role-model.md)（126 行，SHA-256 `c2cce509af1129bf71b3acb9950abb4f390d55707ef2c4d6e6ff6d172055fcb8`） | 与 B1 记录一致、未被修改；P1 首轮“建议修订后提交”、P2 再复核“建议提交客户确认”，残留 R1–R3 建议级；只作建议，不是验收基线。 |
| 实施计划 | [2026-12-25_three-role-model-implementation.md](../../../../docs/scheduling/2026-12-25_three-role-model-implementation.md)（442 行，SHA-256 `f7d1ec2b31628935bd36be8341ffbb8c990e87c99857cb2dbd0b41b0678c7c48`） | 与 B1 记录一致、未被修改；第 2.3–2.6 节写集与 B1/B2 安排、第 4 节验证要求、第 6 节缺口 G1–G18/R1–R3/N1–N4 是本轮 C18/C20/C21 的对照依据；实施计划本身不计入 C1–C21 产品证据。 |
| P2 方案状态 | P2 frontmatter 第 8 行仍为 `status: draft`，正文仍写“尚未经闸门 1 客户确认” | 这是 P2 写盘时的草稿状态描述（方案 §15）；不改变客户已在闸门 1 确认 P2 的事实（与 B1 §1.1 同口径）。P2 未被修改（哈希一致）。 |

### 1.2 候选快照核对

| 检查 | 实际结果 |
| --- | --- |
| 分支 / HEAD | `feat/three-role-model` / `7467186aa90aa04c035c64c2fe1baf754144ded2` |
| `git -c core.quotepath=false status --porcelain -uall \| sort` | 60 条：` M` 51 + `??` 9；排序后内容 SHA-256 `6d21c505…e9bab`（见 1.3 快照记录） |
| `git -c core.quotepath=false diff HEAD` | 941,310 字节，SHA-256 `477122c878b1823184c906fc58a37280c8430f0645ff7d830d2bdaaaec2031de`；`git diff --stat HEAD`：51 files changed, 869 insertions(+), 1223 deletions(-)（其中 1,185 行删除来自旧五份参考改写为存根，属 O3 预期） |
| 已修改跟踪文件（51） | 边界批次 8：`角色卡/governance-boundary.md`、`.yaml`、`角色卡/技能规范/boundary.md`、`.yaml`、`角色卡/验收/boundary.md`、`.yaml`、`角色卡/策划/boundary.md`、`.yaml`；技能规范 S1–S27 + S29（28）：`SKILL.md`、`SKILL.zh.md`、`README.md`、`site/index.html`、`site/en/index.html` 与 23 个共享流程参考（`references/workflow.md`、`action-policy.md`、`proposal-review.md`、`documentation.md`、`meeting.md`、`coordination.md`、`evidence.md`、`task-operations.md`、`bootstrap-workflow.md`、`role-card.md`、`module-boundary.md`、`shared-directories.md`、`architecture.md`、`api-spec.md`、`feature-point.md`、`project-rules.md`、`role-memo.md`、`testing.md`、`group-leadership.md`、`project-context.md`、`role-architecture-viewer.md`、`dashboard.md`）及 `角色卡/技能规范/memo.md`；治理写集 A4–A17、A21（15）：`references/communication-role.md`、`planning-role.md`、`team-formation.md`、`scheduler.md`、`acceptance-role.md`、`planning-proposal-review.md`、`acceptance-parallel-evidence.md`、`authority-matrix.md`、`project-role.md`、`test-role.md`、`built-in-assembly.md`、`built-in-boundary.md`、`built-in-boundary.yaml`、`governance-changelog.md`、`角色卡/技能规范/changelog.md` |
| 未跟踪文件（9） | 治理 A1–A3：`references/planner-role.md`、`executor-role.md`、`verifier-role.md`；技能规范 S28：`角色卡/技能规范/docs/change/2026-12-25_change_three-role-model.md`；既有三项（计划写盘前已存在、未改）：`docs/communication/2026-12-25_communication_three-role-model.md`、`角色卡/策划/docs/design/2026-12-25_design_three-role-model.md`、`角色卡/策划/docs/design/2026-12-25_review_three-role-model.md`；统筹实施计划：`docs/scheduling/2026-12-25_three-role-model-implementation.md`；验收 B1：`角色卡/验收/docs/acceptance/2026-12-25_three-role-model-criteria.md` |
| B2 本文件 | `角色卡/验收/docs/acceptance/2026-12-25_three-role-model-result.md`（冻结后由验收角色新增，不计入 60 条快照；写出后候选共 61 个变更/新增文件） |
| 受保护路径 | `scripts/`、`test/`、`dashboard/`、`assets/`、`.github/`、`doc/` 无 diff、无未跟踪文件（`git diff --name-status HEAD -- scripts test dashboard assets .github doc` 为空）；无构建/安装副本改动 |

### 1.3 关键文件 SHA-256（冻结候选）

| 文件 | SHA-256 | 行数 |
| --- | --- | --- |
| 方案 P2 `角色卡/策划/docs/design/2026-12-25_design_three-role-model.md` | `2aa5210a2aa4b6a8fcf0f2121615575f8f5076136e313c2879a578c11fb336b5` | 999 |
| 沟通记录 `docs/communication/2026-12-25_communication_three-role-model.md` | `9158caf80ba6cfe2f9100714b61abf46efdc01f0394ea0fdfda93168ad7cd898` | 63 |
| 复核记录 `角色卡/策划/docs/design/2026-12-25_review_three-role-model.md` | `c2cce509af1129bf71b3acb9950abb4f390d55707ef2c4d6e6ff6d172055fcb8` | 126 |
| 实施计划 `docs/scheduling/2026-12-25_three-role-model-implementation.md` | `f7d1ec2b31628935bd36be8341ffbb8c990e87c99857cb2dbd0b41b0678c7c48` | 442 |
| B1 标准 `角色卡/验收/docs/acceptance/2026-12-25_three-role-model-criteria.md` | `96df0a6865e3d60f874b2c8ecadfaca0d15338096e891ab6b5977fd6c868ae14` | 253 |
| `references/planner-role.md`（A1） | `80df9ea9e2dd0cccbb4b4ba046b30761e2bce4bf1ed47197f9e20f7c79f32a33` | 369 |
| `references/executor-role.md`（A2） | `652cdcaaef4b7e4f14c7d68a23bf0df3b962e3446f782d542909d9418573f140` | 238 |
| `references/verifier-role.md`（A3） | `56b6a09f8aba9bfcc0a0d3f5a5bc85c20c3ab938309eeee56ceceb921234d7ad` | 204 |
| 旧五份存根 `communication-role.md` / `planning-role.md` / `team-formation.md` / `scheduler.md` / `acceptance-role.md` | `20ceca07…6bb4c2` / `2a7d4495…3699b3` / `8460b9c1…5aa9f` / `cd34bf53…26adb7` / `027827ef…061a6c` | 5 / 5 / 9 / 9 / 5 |
| `references/authority-matrix.md`（A11） | `28231bf1e598ea22e1c52dae93cb6223a65ed75ce99b45ac09deec3ab8bb894a` | 99 |
| `references/built-in-boundary.md` / `.yaml`（A15/A16） | `46f30d548d189afde82948ac6f5df81c7e90ac9687cb5707beec7718dbb3adc7` / `073b91245500194dee66430fc502843b0f090daf79d9810635286eec8eb1fff2` | 48 / 48 |
| `references/governance-changelog.md`（A17） | `2208b99c5318c4d4806b47bd2b2e6e64579b4709475d29c69ac82ce8ed9cb6be` | 185 |
| `角色卡/governance-boundary.md` / `.yaml`（B1/B2） | `3f30ad561f1afc776ad5b1fa1fbd4b398a6689a49efc813c80ce3ced0a76e155` / `37697bbd220a09d069d5549604711aa47e2718e7f845d98c7c0728e049357e33` | 77 / 158 |
| `角色卡/技能规范/boundary.md` / `.yaml`（B3/B4） | `939314a378ee9749a3499bc02ee09f9e2f8f3d41492688860849973bf24c7679` / `c3566a438aba22f66335aa73845bcd055b00a644de46d2fc1bea6571dca4d2d3` | 64 / 155 |
| `角色卡/技能规范/changelog.md`（A21） / `memo.md`（S29） | `c2cca8109e4236022188cd45874bddd8529415b3d7ced4e52996b76949e45243` / `331cafd8dc867bafb70d2a9ee0fe816d30572f1cc3dbf85b8936cbc5f54bbfb1` | 74 / 56 |
| `角色卡/验收/boundary.md` / `.yaml`（B5/B6） | `c9a46af9d5fbc24a5107509ce4a9d22ac6c34df598ebf85c3350022a2b4c2146` / `7e46a121b5dce38ed131c9113836bda9ccacb98c5a8a3b0fcef20d5cb4c84021` | 23 / 46 |
| `角色卡/策划/boundary.md` / `.yaml`（B7） | `7a0128151b94d131a7a941256076f9f7c3ba0c4f57320b974a89b774082eb4c7` / `aaefd7ad5544534149281b45c35aa17cfdf8a8925a275ccf8a5b927bbca4fb11` | 15 / 16 |
| `SKILL.md` / `SKILL.zh.md` / `README.md` | `ca26ba5a…594dcbf3` / `a9eb95ac…130004c3` / `460e9eef…9a619d238` | 296 / 134 / 326 |
| `references/workflow.md` / `role-card.md` / `module-boundary.md` | `9c77303a…c7aeefc7` / `bbd305c9…99a03d0` / `0c62fbfa…462cc55f` | 454 / 193 / 84 |
| `references/acceptance-parallel-evidence.md` / `planning-proposal-review.md` | `7deb6ceb…d24ae54` / `a9112194…ffdff982e9` | 256 / 221 |
| `references/task-operations.md` / `testing.md` | `07851749…9c17bb61` / `dd920f8b…d6c6528e` | 265 / 102 |
| `角色卡/技能规范/docs/change/2026-12-25_change_three-role-model.md`（S28） | `92c67eae59d0b7e0bf9751e547399548a5c31f31244d847b6e5dd8df61ea2987` | 90 |
| `site/index.html` / `site/en/index.html` | `60a3fe9a…f34ad9` / `0f755711…577135e0` | 93 / 93 |

快照哈希口径：`git -c core.quotepath=false status --porcelain -uall` 输出按行排序后以 UTF-8 编码、末尾补换行求 SHA-256；`git -c core.quotepath=false diff HEAD` 原始输出字节求 SHA-256。冻结快照 60 条已在上表与 §1.2 全部列出；本 B2 写出后新增 `角色卡/验收/docs/acceptance/2026-12-25_three-role-model-result.md` 一条，不在冻结快照内。

### 1.4 检查方式与限制

- 只读命令与一次性内联 Python 检查完成（不把检查脚本写进仓库，符合 B1 §2.5 与实施计划 §4）；检查结果记录在本报告 §2–§3。
- 未运行程序回归测试：本轮不改代码与测试，B1 §2.5 与实施计划 §4.7 明确程序测试不是必需；未运行不记 `fail` 或 `insufficient evidence`，也不宣称测试通过（见 §3.7）。
- 未核对已安装技能副本、`ans-studio` 等其他仓库；未启用任务工具；未启动并行取证子上下文（单上下文满足本轮文档/治理核对，见 B1 §5.2）。
- 未修改 B1、方案、复核记录、沟通记录、实施计划、边界、角色定义、代码或测试；只写本 B2 文件。

## 2. B1 C1–C21 验收结果

| ID | 方案条目/标准 | 需要的证据 | 实际证据路径/哈希 | 候选版本 | 产出角色 | 结果 | 验收判断 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| C1 | §10 C1；O8：现行规则只有规划者（`planner`）、执行者（`executor`）、验收者（`verifier`）三个内置管理角色，无第四个 | `SKILL.md`、`SKILL.zh.md`、`README.md`、三份新参考的检索与人工核对 | 三份新参考存在且完整：[planner-role.md](../../../../references/planner-role.md)（369 行，`80df9ea9…`）、[executor-role.md](../../../../references/executor-role.md)（238 行，`652cdcaa…`）、[verifier-role.md](../../../../references/verifier-role.md)（204 行，`56b6a09f…`）；[SKILL.md](../../../../SKILL.md) 第 124–162 行三角色表与角色 ID `planner`/`executor`/`verifier`；[SKILL.zh.md](../../../../SKILL.zh.md) 第 33–42 行；[README.md](../../../../README.md) 第 86–99 行。全量检索（§3.4）现行规则无“五个内置/五角色/五内置/five built-in/five-role”作为现行定义；三份新参考均写明“内置管理角色只有规划者、执行者、验收者三个，没有第四个”；无旧 ID 作为现行角色 ID（`task_ops` 字段名按 G6 披露）。 | 工作区冻结 @ `6d21c505…`（HEAD `7467186`） | 规划者治理职责上下文（A1–A3）、技能规范（S1–S4 等） | 三份新参考齐全（身份、角色 ID、默认写范围、职责、必读资料、执行原则、memo、参见）；现行入口与参考只定义三角色；无第四个内置管理角色。 | `pass` |
| C2 | §10 C2：默认写范围与单一来源参考按 §3.1–3.4 落盘；互不重叠；不授予业务代码写权 | 三份新参考默认写范围表；`authority-matrix.md` | [planner-role.md](../../../../references/planner-role.md) 第 56–70 行（`docs/communication/`、`docs/planning/`、`owner: planner` 下属角色治理文件、技能级治理另按治理边界）；[executor-role.md](../../../../references/executor-role.md) 第 50–63 行（`docs/scheduling/`、`owner: executor` 下属角色、条件装配范围、条件 `docs/` bootstrap 脚手架）；[verifier-role.md](../../../../references/verifier-role.md) 第 48–60 行（`docs/acceptance/`、`owner: verifier` 下属角色、其余只读）；[authority-matrix.md](../../../../references/authority-matrix.md) 第 15–20、74–80 行。逐项对照 P2 §3.1–3.4 一致；三者默认范围无交集；均写明不授予业务代码、测试、方案或任务状态写权。 | 同上 | 规划者治理职责上下文（A1–A3、A11） | 默认写范围与参考文件与 P2 §3.1–3.4 一致；无重叠；无业务代码写权。 | `pass` |
| C3 | §10 C3：规划者唯一客户接口；客户窗口只绑定规划者；执行者/验收者不直接联系客户；`docs/communication/` 只由规划者写 | 三份参考、入口、README、`workflow.md` 检索 | [planner-role.md](../../../../references/planner-role.md) 第 3、33、45 行；[executor-role.md](../../../../references/executor-role.md) 第 31、48、104 行；[verifier-role.md](../../../../references/verifier-role.md) 第 30、44、60、138 行；[SKILL.md](../../../../SKILL.md) 第 18、182 行；[SKILL.zh.md](../../../../SKILL.zh.md) 第 10、48 行；[README.md](../../../../README.md) 第 61 行；[workflow.md](../../../../references/workflow.md) 第 11 行；[authority-matrix.md](../../../../references/authority-matrix.md) 第 7、17–20、85 行。检索“沟通角色/ANS 沟通/Communication role/ANS Communication”仅命中存根、历史说明段与 changelog（§3.4）；无“执行者/验收者直接联系客户”现行表述（唯一“直接联系客户”命中是禁止事项列表）。 | 同上 | 规则定义类参考（A1–A3、A11）、技能规范（S1–S4 等） | 规划者唯一客户通道；客户窗口只绑定规划者；执行者、验收者不直接联系客户；`docs/communication/` 属规划者默认写范围且执行者/验收者不写。 | `pass` |
| C4 | §10 C4：客户闸门只有闸门 0（意图）与闸门 1（方案），均由规划者准备/提交；闸门 2 不再存在；客户实施授权仍是派发前提；团队方案不是客户确认点 | 新参考与入口文本；残留术语扫描与分类 | [planner-role.md](../../../../references/planner-role.md) 第 115–130 行（两道闸门表与规则；闸门 1≠实施授权；实施授权是执行者派发前提；团队方案不是客户确认点）；[authority-matrix.md](../../../../references/authority-matrix.md) 第 22–32 行；[workflow.md](../../../../references/workflow.md) 第 88、204 行；[SKILL.md](../../../../SKILL.md) 第 18–27、152 行；[SKILL.zh.md](../../../../SKILL.zh.md) 第 10 行；[README.md](../../../../README.md) 第 61 行；[executor-role.md](../../../../references/executor-role.md) 第 40、79 行。残留扫描（§3.4）：“闸门 2/Gate 2”仅命中 `testing.md` 第 86 行标题、`governance-changelog.md` 历史条目与新条目说明、S28 的否定式核对记录；现行规则只以否定式说明“角色指派确认已于 2026-11-05 取消、不再有客户确认点、no customer role-assignment confirmation card”。 | 同上 | 规划者治理职责上下文（A1–A3）、技能规范（S1–S5 等） | 两道客户闸门、实施授权前提与团队方案非确认点均与 P2 一致；无现行闸门 2/三道闸门/角色指派确认。 | `pass` |
| C5 | §10 C5（按 2.6 R1、R3）：闭环：规划→执行→验收→验收结论返回规划者决策；写明触发条件、发起者、记录位置、决策表、终止条件（交付/停止）与谁向客户报告 | `planner-role.md`、`verifier-role.md`、`executor-role.md`、`workflow.md`、入口文本相关段落；按 §4.6/§4.7（R1）与 §4.7（R3）核对 | [planner-role.md](../../../../references/planner-role.md) 第 235–292 行：触发条件（239–244）、谁发起/如何记录表（246–256）、变更包交接口径按 §4.6/§4.7（258，R1）、闭环决策表 10 行（260–273，含“重构按层确认”270，R3）、返工与放行（277–282）、终止条件交付/停止/非终止（284–290）、谁向客户报告（292）；[verifier-role.md](../../../../references/verifier-role.md) 第 33、44、136–140 行；[executor-role.md](../../../../references/executor-role.md) 第 104 行；[workflow.md](../../../../references/workflow.md) 第 14 行；[SKILL.md](../../../../SKILL.md) 第 144、152 行；[SKILL.zh.md](../../../../SKILL.zh.md) 第 10、40 行。全量检索未见“验收结论只回执行者/沟通”现行表述；`governance-changelog.md` 同类措辞仅出现在 2026-10-23 及更早的旧条目（历史）。 | 同上 | 规划者治理职责上下文（A1–A3）、技能规范（S1、S4 等） | §4.7 与 §4.9 要点逐项可核对；R1 交接口径与 R3 按层确认已写入；无旧回传口径。 | `pass` |
| C6 | §10 C6；O7：团队方案由规划者写，含五维判断与决策表（单一来源 `planner-role.md#五维判断与决策表`）与团队方案字段；写入 `docs/planning/`；仍总揽全局 | `planner-role.md` 五维与决策表；`workflow.md`、入口文本的团队方案路径与角色 | [planner-role.md](../../../../references/planner-role.md) 第 149 行 `### 五维判断与决策表`（五个维度 151–157、决策表 159–172、单一来源声明 174）；团队方案字段与总揽全局（147、176–180）；写入 `docs/planning/`（49、147，本仓库覆盖 `角色卡/策划/docs/design/`）。其他现行文件只链接：`workflow.md` 第 88、204、289、305 行，`SKILL.md` 第 23、130、148、152、229 行，`SKILL.zh.md` 第 10、40、57 行，`README.md` 第 61、129 行，`authority-matrix.md` 第 34、58 行，`documentation.md` 第 51 行，`bootstrap-workflow.md` 第 3 行，`proposal-review.md` 第 3 行，`module-boundary.md` 第 68 行，`group-leadership.md` 第 5 行，`project-rules.md` 第 9 行，`feature-point.md` 第 9 行等；无第二套完整定义。`references/scheduler.md` 存根第 7 行保留 `### 五维判断与决策表` 锚点转发。检索无现行“团队计划写入 `docs/scheduling/`”（`docs/scheduling/` 现行用法均为执行者任务记录/配置/放行）。 | 同上 | 规划者治理职责上下文（A1、A2、A11）、技能规范（S1、S4、S7 等） | 五维与决策表只在 `planner-role.md` 完整定义；其他文件只链接；团队方案归规划者、写 `docs/planning/` 并总揽全局（含写集上限）；旧锚点经存根可解析。 | `pass` |
| C7 | §10 C7；O13、O1、F1：各阶段自招与 `归属 (owner)` 字段（取值 `planner`/`executor`/`verifier`）；新建/修改卡必填；既有卡迁移前有效（4.4）；阶段上级只为本阶段下属落卡；团队方案给写集上限；跨阶段需规划者修订；工作角色不写自己的卡/边界 | `role-card.md` 模板；三份新参考阶段自招段落；`module-boundary.md`；4.4 迁移规则；全库检索旧表述 | [role-card.md](../../../../references/role-card.md) 第 21–29 行（owner 字段、取值、新建/修改必填、既有卡有效、迁移步骤与责任、R2 澄清）、第 37–43 行模板（`归属 (owner): <planner \| executor \| verifier>`）、第 17、19、25 行（各阶段上级只为本阶段落卡；团队方案写集上限；跨阶段报规划者；工作角色不写自己的卡/边界）、第 175 行（执行者核对字段，`preflight-role` 不解析角色卡文本/`owner`）；[module-boundary.md](../../../../references/module-boundary.md) 第 55–63 行；[planner-role.md](../../../../references/planner-role.md) 第 182–229 行；[executor-role.md](../../../../references/executor-role.md) 第 65–75 行；[verifier-role.md](../../../../references/verifier-role.md) 第 126–134 行；[authority-matrix.md](../../../../references/authority-matrix.md) 第 56–70 行；[documentation.md](../../../../references/documentation.md) 第 99 行；[bootstrap-workflow.md](../../../../references/bootstrap-workflow.md) 第 3、41、57 行。检索无现行“人事按计划写卡”（仅历史说明/changelog/存根）。 | 同上 | 技能规范（S13、S4、S12、S14）、规划者治理职责上下文（A1–A3） | 模板含归属字段与三个合法取值；新建/修改必填；既有卡迁移规则（步骤与责任）可核对；各阶段自招与硬约束保留；R2 口径已写入。 | `pass` |
| C8 | §10 C8：角色卡与写集机制保留：内置三角色有角色卡（即参考文件）；工作角色卡 + boundary Section 1 + YAML + changelog；角色卡不是写权；Section 1 唯一白名单；YAML 仅同步副本；未列路径只读；任务范围是交集只能缩小 | `role-card.md`、`module-boundary.md`、三份新参考、`SKILL.md` | [role-card.md](../../../../references/role-card.md) 第 3、177–187 行（角色卡授予上下文不是写权；Section 1 唯一来源；YAML 同步副本；格式只在 role-card/module-boundary 定义）、第 37–43 行模板；[module-boundary.md](../../../../references/module-boundary.md) 第 4–8、52–55、60–63 行；[SKILL.md](../../../../SKILL.md) 第 78–120、174–225 行；三份新参考（参考文件即角色卡 + 默认写范围 + 写集硬约束：planner-role 第 7、68 行；executor-role 第 7、62–63 行；verifier-role 第 7、59–60 行）；[authority-matrix.md](../../../../references/authority-matrix.md) 第 70 行（Section 1 ∩ 已批准 writeFiles ∩ 节点 writeSet，只能缩小）。未发现“角色卡直接授权写入”现行表述。 | 同上 | 技能规范（S13、S14、S1）、规划者治理职责上下文（A1–A3、A11） | 旧机制完整保留；内置三角色的参考文件即角色卡；无“角色卡直接授权写入”或第二授权源表述。 | `pass` |
| C9 | §10 C9；O5：客户窗口只绑定规划者、不切换；规划者启动执行者与验收者主上下文；执行者是执行阶段工作角色唯一调度口；验收者主上下文启动 0–4 个只读取证子上下文；一个上下文一个角色 | `workflow.md` 运行架构硬规则；`SKILL.md`；`acceptance-parallel-evidence.md` | [workflow.md](../../../../references/workflow.md) 第 7–14 行（硬规则 1–4：客户窗口只绑定规划者且整会话不切换；规划者启动执行者上下文与验收者主上下文；执行阶段工作角色只由执行者调度；验收者主上下文启动 0–4 个只读证据子上下文 E1–E4；一上下文一角色）；[SKILL.md](../../../../SKILL.md) 第 178–187、219–225 行；[SKILL.zh.md](../../../../SKILL.zh.md) 第 46–51 行；[authority-matrix.md](../../../../references/authority-matrix.md) 第 7–11 行；[acceptance-parallel-evidence.md](../../../../references/acceptance-parallel-evidence.md) 第 5–13、20–21、119 行（启动者固定为验收者主上下文；已选 O5）；[verifier-role.md](../../../../references/verifier-role.md) 第 28–35 行；[executor-role.md](../../../../references/executor-role.md) 第 29–35 行；[planner-role.md](../../../../references/planner-role.md) 第 29–41 行。 | 同上 | 技能规范（S1、S2、S4）、规划者治理职责上下文（A1–A3、A10） | 与 P2 §4.1、§4.5、§4.6 一致；启动者与 O5 已选口径一致（验收者主上下文）；无同上下文换角色。 | `pass` |
| C10 | §10 C10；O5：验收标准由规划者出；验收者从确认版本派生 B1（不增删/放宽/收紧）；B2 三种结论；验收表；T0–T3 链接唯一来源；并行取证 0–4 个 E1–E4、唯一主上下文判断、唯一 B2、只读、无 token、无写路径 | `verifier-role.md`、`acceptance-parallel-evidence.md`、`testing.md`、三份新参考 | [verifier-role.md](../../../../references/verifier-role.md) 第 39–46 行（按确认版本验收、B1 派生不增删/放宽/收紧、B2 唯一结论、并行取证）、第 48–60 行（默认写范围与只读子上下文）、第 62–99 行（按确认版本验收、B1 表、验收表、T0–T3 唯一定义链接）、第 101–112 行（验收者主上下文启动 0–4 个 E1–E4；子上下文只读、无 Section 1 写路径、无 `acceptanceToken`、不给 pass/fail、不派发、不写 B2）、第 114–124 行（三种结论：通过/返工/证据不足）；[acceptance-parallel-evidence.md](../../../../references/acceptance-parallel-evidence.md) 第 5–13、20–21、43–46、53、73–74、113、119、163、180 行（0–4 上限、E1–E4 为同一角色上下文编号、唯一主上下文判断、唯一 B2、不并行判决、无写路径、无 token、回退与缺口披露）；[testing.md](../../../../references/testing.md) 第 9–26 行（T0–T3 唯一定义；第 86 行 Gate 2 标题保留）；[planner-role.md](../../../../references/planner-role.md) 第 47、102–113 行（验收标准由规划者写；验收者只派生 B1）；[SKILL.md](../../../../SKILL.md) 第 158–160 行。 | 同上 | 规划者治理职责上下文（A3、A10）、技能规范（S21 等） | 与 P2 §4.6 一致；无第二套风险定义；并行取证上限、只读、无 token、无写路径、唯一主上下文判断与唯一 B2 齐全；无并行判决。 | `pass` |
| C11 | §10 C11：四类工作、五条转换、F1–F9 规则内容不改，只更新角色映射；单一来源仍是 `workflow.md`；修复窄通道仍只跳过闸门 1、不产生新的角色指派确认对象 | `workflow.md` 相关章节（三锚点保留）；`SKILL.md` 摘要；三份新参考四类工作段落 | [workflow.md](../../../../references/workflow.md) 锚点均在：第 109 行 `## Work Types: New, Fix, Change, and Refactor`（→ `#work-types-new-fix-change-and-refactor`）、第 341 行 `## The Five Required Conversions`、第 215 行 `### Fix: the Narrow Fast Path Inside Confirmed Behavior`；与 HEAD 版本按角色名归一化后逐节比对：类型定义（相似度 0.989）、Fix 段（0.959）、五条转换（0.959）、停止条件（1.000），差异均为角色映射与阶段落卡措辞（如 Scheduler/People Operations → Executor/归属阶段上级；比对方法：取 HEAD 与工作区同名章节，归一化旧角色名/路径名后比较词序列相似度，type-defs 0.989、fix 0.959、conversions 0.959、stop 1.000）；F1–F9 表（第 221–231 行）条件内容不变、仅检查者角色映射；第 264–268、319 行：修复窄通道只跳过闸门 1、不产生新的方案对象或角色指派确认对象；[planner-role.md](../../../../references/planner-role.md) 第 294–319 行、[executor-role.md](../../../../references/executor-role.md) 第 136–160 行、[verifier-role.md](../../../../references/verifier-role.md) 第 142–155 行只写摘要并链接 `workflow.md`；[SKILL.md](../../../../SKILL.md) 第 29–57 行摘要与角色映射一致；[authority-matrix.md](../../../../references/authority-matrix.md) 第 40–54 行只作摘要。 | 同上 | 技能规范（S4、S1）、规划者治理职责上下文（A1–A3） | 四类工作/五条转换/F1–F9 内容不变、仅改角色映射；单一来源仍为 `workflow.md`；修复窄通道边界未变。 | `pass` |
| C12 | §10 C12：实现提案审核与策划方案复核保留；前者审核者为项目管理角色或执行者、摘要经规划者；后者由规划者主上下文启动同角色只读上下文；均为建议、不替代闸门、不授予实施权限 | `proposal-review.md`、`planning-proposal-review.md`、三份新参考 | [proposal-review.md](../../../../references/proposal-review.md) 第 3 行（审核者为按团队方案建立的项目管理角色，未建立时执行者在派发前核对；审批摘要经规划者；不替代任何客户闸门）、第 5–11 行（修复窄通道、提案审核范围不变）、第 47–51 行（与策划方案复核的区分表：审核者=项目管理角色或执行者；策划方案复核=同一规划者角色只读上下文、由规划者主上下文启动；两者均为建议）；[planning-proposal-review.md](../../../../references/planning-proposal-review.md) 第 8、17–21、99、177、184、213 行（复核由同一规划者角色独立只读上下文、规划者主上下文启动、只作建议、不替代闸门 1、不授予实施权限；单一来源与 OD/MK/L 清单保留）；[planner-role.md](../../../../references/planner-role.md) 第 132–143 行；[authority-matrix.md](../../../../references/authority-matrix.md) 第 36 行；[SKILL.zh.md](../../../../SKILL.zh.md) 第 55–59 行。 | 同上 | 技能规范（S6）、规划者治理职责上下文（A1–A3、A9） | 与 P2 §6.6、§6.7 一致：两项审核均保留、角色与启动者正确、均为建议且不替代闸门/不授予实施权限。 | `pass` |
| C13 | §10 C13：`task-operations.md` 更新角色称谓、内置登记示例（新参考路径）与配置映射（`schedulerRoleId`→执行者、`acceptanceAuthority.roleId`→`verifier`）；更正第 26 行陈旧表述并说明 `preflight-role` 不解析角色卡文本/`owner`；代码与测试未改；说明字段名/默认值残留 | `task-operations.md`；`git status`/`git diff` 仅文档改动；与 `scripts/task_ops.py` 现有字段只读核对 | [task-operations.md](../../../../references/task-operations.md) 第 1 行标题改“执行者与验收者分权”；第 8–16 行权限表改三角色与归属阶段上级；第 24–28 行登记规则：第 26 行原陈旧表述已更正为“`preflight-role` 已支持 `kind: "built-in"` 多内置角色共用 `references/`”，并写明“不解析角色卡文本、不读取 `归属 (owner)` 字段”；第 31–61 行内置登记示例 `planner`→`references/planner-role.md`、`executor`→`references/executor-role.md`、`verifier`→`references/verifier-role.md`；第 105–120 行配置示例 `"schedulerRoleId": "executor"`、`acceptanceAuthority.roleId` 为 `verifier`，并披露 G6 兼容残留（`schedulerRoleId` 省略时默认仍为 `"scheduler"`，字段名不改）；第 133–144 行命令表。只读核对 `scripts/task_ops.py`（未改）：第 92、141–146、198–207 行支持 `kind: built-in`（不参与角色根重叠）；第 162、212、214、369 行使用 `schedulerRoleId`（省略默认 `'scheduler'`）与 `acceptanceAuthority`；第 187–240 行 `preflight_role` 不解析角色卡文本、不读 `owner`。`git diff HEAD -- scripts test` 为空，无未跟踪文件。 | 同上 | 技能规范（S11） | 文档已按新角色称谓、内置登记示例、配置映射与第 26 行更正；`preflight-role` 能力说明与代码一致；`scripts/task_ops.py` 字段名/默认值未改；代码与测试无改动；兼容残留已披露。 | `pass` |
| C14 | §10 C14；O3：三份新参考创建；旧五份为历史指针存根且不含现行规则；`authority-matrix.md`、`built-in-boundary.md/.yaml` 重写并 MD/YAML 一致（含新增 `planning-proposal-review.md` 路径记录与 `docs/` 脚手架转移）；`governance-changelog.md` 顶部追加 2026-12-25 条目；`角色卡/技能规范/changelog.md` 由治理上下文追加（A21；O12 已选，按 A21“按需登记”）；旧条目未改 | 逐文件 diff；MD/YAML 一致性检查；changelog 追加检查 | 三份新参考创建并内容完整（哈希见 1.3）。旧五份存根：[communication-role.md](../../../../references/communication-role.md)（5 行）、[planning-role.md](../../../../references/planning-role.md)（5 行）、[team-formation.md](../../../../references/team-formation.md)（9 行，保留 `## 交接与旧项目迁移`）、[scheduler.md](../../../../references/scheduler.md)（9 行，保留 `### 五维判断与决策表`）、[acceptance-role.md](../../../../references/acceptance-role.md)（5 行）；均只有停用横幅、去向与锚点转发，不含规则正文。[authority-matrix.md](../../../../references/authority-matrix.md) 重写为三角色矩阵（99 行，`28231bf1…`，第 3、99 行声明只作摘要不新增权限）。[built-in-boundary.md](../../../../references/built-in-boundary.md)/[.yaml](../../../../references/built-in-boundary.yaml) 重写为内置规划者治理职责边界（48/48 行；第 12 行 MD / 第 15 行 YAML 记录新增 `planning-proposal-review.md` 路径并标注 G12；第 22 行 MD / 第 37 行 YAML 记录 `docs/` 脚手架转移 G13；条目规范化后逐项一致，见 §3.2）。[governance-changelog.md](../../../../references/governance-changelog.md) 顶部插入 2026-12-25 条目（第 3–25 行；numstat 24 插入/0 删除；旧正文 `# Governance Rule Changes` 之后的全部内容为新文件后缀，逐字保留）。[角色卡/技能规范/changelog.md](../../../技能规范/changelog.md) 末尾追加 2026-12-25 条目（第 71–74 行；numstat 4 插入/0 删除；旧内容为新文件前缀）。`角色卡/governance-boundary.md`/`.yaml` 第 3 行绑定句、Section 1 与说明段同步更新（47/47 条目一致）。历史附录段（governance-boundary 第 65–77 行、技能规范 boundary 第 58–64 行）原样保留。 | 同上 | 规划者治理职责上下文（A1–A17、A21）、验收（核对） | 三份新参考、五份存根、权力矩阵与内置边界重写、两处 changelog 追加均已完成且只追加；MD/YAML 一致；新增路径与 `docs/` 转移已记录；无历史改写。 | `pass` |
| C15 | §10 C15（O3：历史链接经存根解析）：所有修改文件中新增/保留相对链接解析成功；旧锚点经存根或更新后可解析；被现行文件引用的锚点存在 | 只读链接/锚点检查输出与退出码；方案 §5.5 锚点清单 | 只读检查覆盖 104 个 Markdown + 2 个 HTML 文件（全部修改/新增文件、`references/` 全部现行参考与存根、`SKILL.md`、`SKILL.zh.md`、`README.md`、两个宣传页）：**1218 条 Markdown 相对链接，0 条未解析路径、0 条缺失锚点；20 条 HTML 链接中 10 条为既有根绝对路径 `/ans-skill/...`（GitHub Pages 路径，计数与 HEAD 相同，未变、非相对链接），其余 10 条均解析，0 条缺失锚点**。旧锚点：`references/scheduler.md#五维判断与决策表`（存根第 7 行 `### 五维判断与决策表`）、`references/team-formation.md#交接与旧项目迁移`（存根第 7 行 `## 交接与旧项目迁移`）、`references/executor-role.md#交接与旧项目迁移`（第 195 行）、`references/planner-role.md#五维判断与决策表`（第 149 行）；仓库中仍有 8 个文件引用旧锚点（`docs/scheduling/2026-11-05_cancel-gate-2.md`、实施计划、P2、复核记录、自用 `角色卡/统筹调度/role-card.md`、既有验收文档两份、B1），均经存根/新参考可解析。重点锚点逐一核对存在：`workflow.md#work-types-new-fix-change-and-refactor`、`#the-five-required-conversions`、`#fix-the-narrow-fast-path-inside-confirmed-behavior`、`SKILL.md#work-types-and-the-fix-fast-path`、`#role-binding-and-handoff`、`#built-in-management-roles`、`#built-in-role-ans-team-formation`、`testing.md#risk-based-verification-and-change-packages`、`role-card.md#owner-field-and-stage-ownership`、`#group-field-and-flat-roles`、`#stage-supervisors-and-planner-governance-duty`、`#working-stance-for-every-role`、`module-boundary.md#same-name-yaml-copy`、`bootstrap-workflow.md#dependency-aware-scheduling`。`references/feature-point.md` 第 61–63 行 3 条链接位于第 26–64 行 ````markdown 示例代码块内，是既有虚构示例（HEAD 即如此），非真实链接、不计入缺失；P2 第 552 行示例同样在代码块内。 | 同上 | 技能规范（S1–S27）、规划者治理职责上下文（A1–A17）、验收（只读检查） | 现行与历史相对链接/锚点全部可解析；旧锚点经存根可解析；被现行文件引用的锚点存在；无未解析现行链接。 | `pass` |
| C16 | §10 C16：残留术语扫描：现行规则文件不再以“沟通/人事/统筹调度/独立验收/五个内置/五角色/Communication/Scheduler/People Operations/Independent Acceptance”指代现行角色或现行模型；只允许历史记录、存根、本方案、changelog 旧条目、`testing.md` 的 Gate 2、`task_ops` 字段名与路径名、自用角色功能导航与当前功能文档等 | 检索命令、检索词、命中文件与逐条分类记录（检索词见 B1 §2.5、方案 §11 第 2 项、实施计划 §4.2；允许清单 1–7） | 对现行规则文件（`SKILL.md`、`SKILL.zh.md`、`README.md`、`site/index.html`、`site/en/index.html`、`references/` 全部 52 个 `.md` 与 1 个 `.yaml`、4 对边界 MD/YAML、S28 变更记录）用 7 组检索词（大小写不敏感）扫描，命中全部逐条分类，详见 §3.4： 1）`task_ops` 字段名与路径名（`schedulerRoleId`、`schedulerToken`、`"scheduler"` 默认字符串、`docs/scheduling/`）：`SKILL.md` 106/217/276、`SKILL.zh.md` 42/67/111、`README.md` 130/295、`authority-matrix.md` 78、`bootstrap-workflow.md` 68、`executor-role.md` 189/199、`planner-role.md` 233、`verifier-role.md` 166、`task-operations.md` 24/93/95/105/120/134/136/141/144/257； 2）自用角色 O10 残留（实施计划 §4.2 第 7 项）：`README.md` 189（`角色卡/统筹调度`）；`角色卡/governance-boundary.md` 23–30、63 与 `.yaml` 42–64、151；`角色卡/技能规范/boundary.md` 17/19/20/30–32 及 `.yaml` 37/43/46/76/79/82、44/117–118 与 62/64（历史变更记录文件名与历史段落）； 3）旧五份存根本身：5 个存根文件第 1/3/5 行； 4）历史记录与历史说明段：`governance-boundary.md` 3/61/65–77 与 `.yaml` 147/150/152–158、`技能规范/boundary.md` 62/64 与 `.yaml` 154–155、`验收/boundary.md` 9–17 与 `.yaml` 13–37（历史验收文档用途）、`governance-changelog.md` 旧条目（第 27–185 行）与 2026-12-25 新条目（第 3–25 行，变更记录）、`built-in-boundary.md` 3/36 与 `.yaml` 35/45（“former ANS People Operations …”历史承接说明）、`site/en/index.html` 85（“As of 2026-10-20 … These are historical checks”历史陈述）； 5）`testing.md` 第 86 行 `## Gate 2: Dynamic Evidence Verification`； 6）变更/实施记录中的旧名对照：S28 `角色卡/技能规范/docs/change/2026-12-25_change_three-role-model.md` 13/20/42/43/55/70/72/80（描述改动、否定式闸门 2 核对与检索词记录）； 7）概念/文档名“独立验收”：`governance-boundary.md` 41 与 `.yaml` 97（“独立验收规则（三角色模型）”）、`验收/boundary.md` 18–19 与 `.yaml` 40/43（B1/B2 文档名，B1 自身标题即“独立验收标准（B1）”，与 P2 §3.1“独立验收唯一判断者”概念口径一致，非旧角色名）； 8）legacy 工具程序术语：`references/role-atlas.md` 62 “scheduler state”（legacy 可选工具说明，不在任何 Section 1、不在本轮写集，指 task_ops 程序状态）。允许清单外且以旧角色名/旧模型名指代现行角色或模型的命中：**无**。 | 同上 | 技能规范（S1–S28）、规划者治理职责上下文（A1–A17）、验收（扫描与分类） | 全部命中已逐条分类，均落入允许清单（历史/存根/自用角色/字段名与路径名/变更记录/概念名/程序术语），无现行规则以旧角色名或旧模型名指代现行角色/模型。 | `pass` |
| C17 | §10 C17；O10：自用角色不改名、不合并；既有卡缺 `owner` 按 4.4 继续有效；治理边界绑定更新为规划者治理职责（过渡身份见 8.1）；残留按 §7.4 披露 | `governance-boundary.md`/`.yaml` diff；交付报告披露段；7 张自用角色卡与目录未改名的 diff 核对 | [governance-boundary.md](../../../governance-boundary.md) 第 3 行绑定句“内置 ANS 规划者的治理职责（承接原 ANS 人事）”，保留固定上下文独立句；第 61 行过渡身份说明（B1/B2 由现行绑定“内置 ANS 人事…”的同一固定治理上下文执行，生效后同一上下文承接；不切换、不新增上下文）；第 63 行 O10 披露（自用角色不改名不合并；既有卡缺 owner 有效；残留披露）。`.yaml` 第 147、150、151 行同步。7 张自用 `角色卡/*/role-card.md`（策划、统筹调度、验收、技能规范、项目管理、测试、任务工具）`git status` 无修改（工作区与 HEAD 仅 CRLF/LF 行尾差异，内容一致），目录名与 `roleId` 未动，均无 `owner` 字段（被明确宣布继续有效而非失效：role-card.md 27、authority-matrix.md 66、planner-role.md 202、executor-role.md 72、verifier-role.md 128、governance-boundary.md 63）。披露另见 `README.md` 189、S28 第 80 行、`governance-changelog.md` G9/G17；`governance-changelog.md` 第 9 行记录过渡身份。 | 同上 | 规划者治理职责上下文（B1/B2 diff 与交付披露）、统筹（交付/证据） | 自用角色未改名、未合并、未迁移；既有卡缺 owner 继续有效；治理边界绑定与过渡身份已更新；披露完整。 | `pass` |
| C18 | §10 C18（O12 已选）：边界批次先于内容批次；所有写入文件均在对应角色 Section 1 内；新文件已由边界批次授权；无未授权路径写入；“若 O12 未选”条件句不触发 | 边界 diff 与实际写集对照；`git status`、`git diff --name-status HEAD` 路径清单；时序记录/证据 | 时序：B1 标准文件（写入时点 13:05，mtime 佐证）§1.4 记载“写盘时工作区已含边界批次 B1–B7 的 8 个文件修改…内容批次尚未开始”；文件修改时间顺序为实施计划 12:55 → 边界批次 8 文件 12:58–13:00 → B1 13:05 → 内容批次 13:08–13:32（时序佐证）；`governance-changelog.md` 第 9 行与 S28 第 18、24 行记录边界批次先行、S28 在 B3/B4 授权后新建。授权与归属：`governance-boundary.md` 第 39–41 行已列三份新参考精确单文件、第 42–47 行保留旧五份、第 18 行有 `角色卡/技能规范/changelog.md`；`技能规范/boundary.md` 第 45 行新增 S28 路径；`验收/boundary.md` 第 18–19 行新增 B1/B2 路径；`策划/boundary.md` 第 15 行仅说明、未新增路径。逐文件核对：60 个变更/新增文件中 59 个恰好归属一个 Section 1（见 §3.2），唯一未归属的是实施前已存在的沟通记录 `docs/communication/2026-12-25_communication_three-role-model.md`（由当时的沟通角色按内置默认范围写入，非本轮实施角色写入；B7 说明规划者默认范围已含 `docs/communication/`）；6 个新路径（`references/planner-role.md`、`executor-role.md`、`verifier-role.md`、`角色卡/技能规范/docs/change/2026-12-25_change_three-role-model.md`、`角色卡/验收/docs/acceptance/2026-12-25_three-role-model-criteria.md`、`...-result.md`）各恰好在一个 Section 1 内；`角色卡/招募/memo.md` 已按 O14 移出且未建。O12 已选，G2/G3 条件句不触发，记录见 `governance-changelog.md` 第 23 行 G2/G3 已闭合说明。 | 同上 | 规划者治理职责上下文（B1–B7 diff）、统筹（写集核对）、验收（核对） | 边界批次先于内容批次；全部实施写入均在对应 Section 1 与授权路径内；无越界文件；O12 已选、G2/G3 无缺口。 | `pass` |
| C19 | §10 C19：不伪造确认：无虚假闸门 0/1、团队方案、实施授权、B1/B2、验收通过；方案状态为 draft；历史不追溯改写；仅追加 | 交付报告与 changelog；候选文件内容核对（P2 未改、哈希仍为 `2aa5210a…`；无虚假确认记录） | P2 哈希 `2aa5210a…` 未变、`status: draft`（第 8 行）；沟通记录哈希 `9158caf8…` 未变（无闸门 0 段；闸门 1“确认全部”+实施授权）；复核记录 `c2cce509…`、实施计划 `f7d1ec2b…`、B1 `96df0a68…` 均未变。`governance-changelog.md` 第 7、25 行如实记录 G7（无独立闸门 0 段）并声明本条不伪造任何闸门/团队方案/授权/B1/B2/验收通过；第 9 行声明实施计划是实施/授权/证据接收记录、不是方案/闸门/验收结论，未将其写成团队方案；S28 第 20、72 行、技能规范 changelog 新条目、`角色卡/技能规范/memo.md` 均写明未宣称验收通过；全量检索“验收通过”等 affirmative 声明为 0（命中均为规则描述或否定式）。历史未改写：`git status` 无 `doc/`、`docs/` 历史、既有 2026-10-19..23 验收文档、`角色卡/*/role-card.md`、既有设计改动；`governance-changelog.md` 旧正文保持为后缀、`角色卡/技能规范/changelog.md` 旧内容保持为前缀（仅追加）。 | 同上 | 全体实施角色（治理上下文、技能规范、统筹）、验收（核对） | 无伪造确认或验收通过；P2 保持 draft 且未改；历史未追溯改写；changelog 仅追加。 | `pass` |
| C20 | §10 C20（T3 验证行）：`git diff --check` 退出码 0；只改文档（无代码/测试/构建/安装副本）；现有测试如运行记录结果；本次治理变更按 T3 记录验证与缺口 | `git diff --check` 输出与退出码；`git diff --name-status HEAD`、`git status`、`git diff --stat`；T3 验证与缺口记录；如运行测试则记录命令/环境/退出码/结果 | `git diff --check`（含 `HEAD`）：退出码 **0**（输出仅为 Git 的 LF/CRLF 提示，无空白错误）；`git diff --name-status HEAD` 51 个修改全部为文档（`.md`/`.yaml`/`.html`），无 `scripts/`、`test/`、`dashboard/`、`assets/`、`.github/`、`doc/` 改动，无未跟踪文件位于这些目录；9 个未跟踪新文件另行检查：0 尾随空白、0 制表符、均有结尾换行（§3.1）；T3 记录：P2 §6.5 定性 T3，实施计划 §4.7 与 B1 §1.6/§2.5 按 T3 安排治理检查，S28 第 64–72 行记录自检与缺口，`governance-changelog.md` 记录 G1–G18/R1–R3 与未改代码/测试，本报告 §3 记录 T3 治理检查；未运行程序回归测试（B1 §2.5 明确因代码未改非必需，未运行不记 fail/insufficient，也未记通过）。 | 同上 | 技能规范、规划者治理职责上下文（实施与自检）、验收（核对） | `git diff --check` 为 0；仅文档改动、无代码/测试/构建/安装副本改动；未运行程序测试且已如实记录；T3 验证与缺口记录齐全。 | `pass` |
| C21 | §10 C21（G14：本轮取 B3–B6 新增路径 ⊆ 本计划授权口径）：团队方案写集上限核对：每个角色 `boundary.md` Section 1 不超过团队方案写集上限、无跨阶段重叠 | 团队方案（本轮为实施计划第 2.3–2.5 节写集表，§2.6、§4.5 ⑩、§6.1 G14）、各角色 `boundary.md`/`.yaml`、执行者落卡后书面核对记录（`docs/scheduling/`）、验收者 B1/B2 核对记录 | 见 §3.1–§3.2：60 个变更/新增文件全部在实施计划第 2.3–2.7 节写集内（B1–B7 8、S1–S27 27、S28 1、S29 可选 1、A1–A21 18、B1 1、B2 本文件（冻结后）、实施计划 1、既有未跟踪记录 3）；B3–B6 新增路径（技能规范 S28、验收 B1 与 B2 路径）⊆ 实施计划 §2.3/§2.6 授权（验收 B1/B2 路径授权由边界批次 B5/B6 完成）；边界文件 Section 1 的改动均限于实施计划 B1–B7 与 A15/A16 允许项，未新增其他路径或放宽既有路径；8 个 `角色卡/*/boundary.md`（含 governance-boundary.md）解析比对 **0 处跨边界重叠**（精确路径与目录包含两种口径）；6 个新路径各唯一归属一个 Section 1。核对责任人：实施计划 §2.2（统筹核对写集/接收证据、验收写 B2）、§2.6、§4.5 ⑩、§6.1 G14、§2.7；本报告 §3.1/§3.2 为验收者 B1/B2 核对记录。过渡说明：新模型本轮未生效、无执行者上下文（实施计划 §2.2 为现行五角色），故“执行者落卡后的书面核对记录（`docs/scheduling/`）”在本轮不适用；本轮 C21 按实施计划 §4.5 ⑩/§6.1 G14 由统筹写集核对 + 验收者 B1/B2 核对承担。 | 同上 | 规划者治理职责上下文（各 boundary diff）、统筹（写集表与书面核对记录）、验收（B1/B2 核对） | 无 Section 1 超出写集上限；无跨阶段重叠；新路径均在授权内；核对责任人与记录可查（实施计划条款 + 本 B2 §3.1/§3.2）。 | `pass` |

**逐项汇总：** C1–C21 全部 `pass`（21/21）；`fail` 0；`insufficient evidence` 0；`not applicable` 0。

## 3. T3 治理检查与逐项核对

### 3.1 写集与差异核对（对应 C13、C14、C18、C20、C21）

| 检查项 | 结果 |
| --- | --- |
| `git diff --check` | 退出码 **0**；输出只有 `core.autocrlf` 的 LF/CRLF 提示（若干已跟踪文件），无空白错误 |
| `git -c core.quotepath=false status --porcelain -uall` | 60 条：51 ` M` + 9 `??`；与实施计划写集逐项一致：B1–B7 8/8、S1–S27 27/27、S28 1/1、S29 1/1（可选）、A1–A21 18/18（A18 即 B1/B2 不重复计；A19/A20 非文件）、验收 B1 1/1、实施计划 1/1、既有三项未跟踪记录 3/3（未改）；B2 本文件在冻结后新增 |
| 越界文件 | 无。写集外路径 0 个；`scripts/`、`test/`、`dashboard/`、`assets/`、`.github/`、`doc/` 无 diff、无未跟踪（`git diff --name-status HEAD -- ...` 为空，`git ls-files --others --exclude-standard -- ...` 为空） |
| 未跟踪新文件空白/格式（`git diff --check` 不覆盖） | 9 个文件逐一检查：0 个尾随空白行、0 个制表符、均以换行结尾、UTF-8 无 BOM；无 CRLF 混入 |
| 已跟踪差异删除量 | 51 文件共 +869/−1223；其中旧五份存根 A4–A8 占 −120/−143/−72/−75/−90 行（旧规则正文替换为 5–9 行存根，O3 预期），其余均为平衡改写（`git diff --numstat HEAD` 逐文件核对） |
| changelog 仅追加 | `references/governance-changelog.md` +24/−0：新条目插在标题 `# Governance Rule Changes` 之后；旧正文（标题之后的全部内容）为新文件逐字后缀。`角色卡/技能规范/changelog.md` +4/−0：追加在文件末尾；旧内容为新文件逐字前缀 |
| 历史与既有文件未改 | `doc/`、`docs/communication/`（既有）、`docs/scheduling/`（既有）、`角色卡/策划/docs/design/`（既有设计、P2、复核）、`角色卡/验收/docs/acceptance/`（既有 2026-10-19 至 2026-10-23 结论）、7 张自用 `role-card.md`、四份 `references/documentation-*.md`、`site/style.css`、`site/main.js`、`site/sitemap.xml`、`.github/workflows/pages.yml` 均无修改（`git status` 对照；worktree 对 HEAD 的自用角色卡只有 CRLF/LF 行尾差异，`git diff` 为空） |

### 3.2 Section 1 覆盖、边界与写集上限（对应 C14、C17、C18、C21）

**覆盖：** 解析 `角色卡/*/boundary.md` 与 `角色卡/governance-boundary.md` 共 8 个边界文件、合计 149 个 Section 1 条目（47 + 48 + 13 + 3 + 9 + 11 + 5 + 13），对 60 个变更/新增文件逐个匹配（精确路径与目录包含）：

- 59/60 恰好归属一个 Section 1；无多重归属。
- 唯一未匹配：`docs/communication/2026-12-25_communication_three-role-model.md`。它是本轮实施前已存在的沟通记录（实施计划写盘前已存在；当时由内置沟通角色按默认范围 `docs/communication/` 写入），不是本轮实施角色的写入；B7 已说明规划者默认写范围含 `docs/communication/`，本仓库不改其 Section 1（`角色卡/策划/boundary.md` 第 15 行）。
- 6 个新路径各恰好在一个 Section 1 内：`references/planner-role.md`、`executor-role.md`、`verifier-role.md` → `角色卡/governance-boundary.md` 第 39–41 行；`角色卡/技能规范/docs/change/2026-12-25_change_three-role-model.md` → `角色卡/技能规范/boundary.md` 第 45 行；`角色卡/验收/docs/acceptance/2026-12-25_three-role-model-criteria.md`、`...-result.md` → `角色卡/验收/boundary.md` 第 18–19 行。`角色卡/招募/memo.md` 已移出全部 Section 1 且未创建。

**跨边界重叠：** 8 个边界文件两两比对（精确路径相同、目录包含文件两种口径），**0 处重叠**。

**边界批次与授权对照（实施计划 §2.3 B1–B7、§2.5 A15/A16）：**

| 边界对 | 实际 diff | 与授权对照 |
| --- | --- | --- |
| `角色卡/governance-boundary.md` / `.yaml`（B1/B2） | 绑定句（第 3 行）；Section 1 新增三份新参考（第 39–41 行）、旧五份用途改存根（第 42–47 行）、更新 `planning-proposal-review`/`acceptance-parallel-evidence`/`authority-matrix`/`built-in-boundary` 用途、移出 `角色卡/招募/memo.md`；追加说明段（第 61–63 行） | 与 B1/B2 授权逐项一致；历史附录（第 65–77 行）原样保留；未移出旧五份（N2） |
| `角色卡/技能规范/boundary.md` / `.yaml`（B3/B4） | 新增 S28 精确单文件（第 45 行 / YAML 第 119–121 行）；第 56 行（原第 55 行）现行性句子按 N1 更新 | 与 B3/B4 授权一致；未新增其他 Section 1 路径；历史段落原样保留 |
| `角色卡/验收/boundary.md` / `.yaml`（B5/B6） | 新增 B1/B2 两个精确单文件（第 18–19 行 / YAML 第 38–43 行） | 与 B5/B6 授权一致 |
| `角色卡/策划/boundary.md` / `.yaml`（B7） | 仅追加说明段（说明规划者默认范围含 `docs/communication/`、`docs/planning/` 由本边界覆盖、归属 `planner` 下属按团队方案、O10）；Section 1 未变 | 与 B7 授权一致；未新增/放宽路径 |
| `references/built-in-boundary.md` / `.yaml`（A15/A16） | 重写为内置规划者治理职责边界（14 个 MD 条目 / 13 个 YAML 条目，见下） | 与 §5.2/A15 一致；含 G12/G13 记录 |

**MD/YAML 一致性（5 对，方案 §11 第 3 项、实施计划 §4.3）：**

| 边界对 | 条目数 | 比较结果 |
| --- | --- | --- |
| `角色卡/governance-boundary.md` / `.yaml` | 47 / 47 | `type`/`path`/`purpose` 逐项、按序完全一致；notes 语义一致（MD 第 3、5 行段落 ↔ YAML notes 第 147–148 行；两处 2026-12-25 新说明 MD 第 61、63 行 ↔ YAML 第 150–151 行逐字一致；2026-10-22 memo 说明只在反引号格式上为既有差异） |
| `角色卡/技能规范/boundary.md` / `.yaml` | 48 / 48 | 逐项、按序完全一致；notes 首条更新后与 YAML 首条逐字一致，历史 notes 原样保留 |
| `角色卡/验收/boundary.md` / `.yaml` | 13 / 13 | 逐项、按序完全一致；notes 一致 |
| `角色卡/策划/boundary.md` / `.yaml` | 3 / 3 | 逐项、按序完全一致；notes 3 条一致 |
| `references/built-in-boundary.md` / `.yaml` | 14 / 13 | 规范化后一致：MD 用反引号与 “`references/project-role.md`, `references/test-role.md`, `references/built-in-assembly.md`” 合并行、条件条目 “`SKILL.md` or `SKILL.zh.md`”，YAML 对应为无复引号文本与逗号合并行（现状与 HEAD 的既有格式约定一致）；3 条新/改 purpose（含第 12 行 G12）与 notes 语义一致 |

**C21 过渡口径：** 本轮新模型未生效，实施团队为现行五角色（实施计划 §2.2），不存在新模型“执行者”上下文，因此“执行者落卡后的书面核对记录（`docs/scheduling/`）”本轮不适用；实施计划 §4.5 ⑩/§6.1 G14 明确本轮 C21 核对为“B3–B6 新增路径 ⊆ 本计划授权”并承担于统筹写集核对 + 验收者 B1/B2 核对；核对结果记录于本节与 §3.1。实施计划 §5.2 证据接收表表头写明“待实施与 B2 后由统筹填写”，属 B2 之后的统筹步骤，不构成本报告的证据缺口。

### 3.3 链接与锚点检查结果（对应 C15）

- 检查方法：一次性内联只读 Python（不写脚本进仓库）：解析 Markdown 相对链接（排除 fenced code）、HTML `href`/`src`，按文件目录解析目标路径；收集目标文件的 GitHub 风格标题 slug 与 `<a id/name>` 显式锚点；检查每个 `#anchor`。
- 结果：104 个 Markdown 文件、2 个 HTML 文件；1218 条 Markdown 相对链接（0 未解析路径、0 缺失锚点）；20 条 HTML 链接（10 条 `/ans-skill/...` 根绝对路径与 HEAD 计数一致，5 条在 `site/index.html`、5 条在 `site/en/index.html`，属既定 GitHub Pages 路径、非相对链接；其余 10 条解析，0 缺失锚点）。
- 代码块内示例（不计为链接）：`references/feature-point.md` 第 61–63 行 3 条（位于第 26–64 行 ````markdown 示例块，HEAD 既有）；P2 第 552 行 1 条（位于第 546–553 行示例块）。
- 旧锚点解析：`references/scheduler.md` 存根第 7 行 `### 五维判断与决策表`、`references/team-formation.md` 存根第 7 行 `## 交接与旧项目迁移`、`references/executor-role.md` 第 195 行 `## 交接与旧项目迁移`、`references/planner-role.md` 第 149 行 `### 五维判断与决策表`；仓库中引用旧锚点的 8 个文件（历史记录、自用角色卡、B1 等）均可解析。
- 现行入口锚点：`SKILL.md` 第 29 行 `## Work Types and the Fix Fast Path`、第 174 行 `## Role Binding and Handoff`、第 121–122 行 `<a id="built-in-management-roles">`、`<a id="built-in-role-ans-team-formation">`；`workflow.md` 第 109/215/341 行、`testing.md` 第 9 行 Risk-Based 标题、`role-card.md` 各锚点、`module-boundary.md#same-name-yaml-copy`、`bootstrap-workflow.md#dependency-aware-scheduling` 等均存在。

### 3.4 残留术语扫描与逐条分类（对应 C16）

**检索范围：** 现行规则文件——`SKILL.md`、`SKILL.zh.md`、`README.md`、`site/index.html`、`site/en/index.html`、`references/` 全部 52 个 `.md` 与 `references/built-in-boundary.yaml`、4 对修改的边界 MD/YAML（governance-boundary、技能规范、验收、策划）、S28 变更记录。

**检索词（7 组，大小写不敏感）：** `五个内置|五角色|五内置|five built-in|five-role`；`沟通角色|ANS 沟通|Communication role|ANS Communication`；`统筹调度|Scheduler`；`ANS 人事|People Operations|Team Formation`；`独立验收|Independent Acceptance`；`communication-role\.md|planning-role\.md|team-formation\.md|scheduler\.md|acceptance-role\.md`；`闸门 ?2|三道闸门|三个客户闸门|三道客户闸门|gate ?2`。另核对 `role-assignment` / 角色指派确认 / `owner` 等关联词。

**逐条分类：**

| 分类 | 命中位置（文件与行） | 依据 |
| --- | --- | --- |
| `task_ops` 程序字段名与路径名（允许清单 5） | `SKILL.md` 106/217/276；`SKILL.zh.md` 42/67/111；`README.md` 130/295；`references/authority-matrix.md` 78；`references/bootstrap-workflow.md` 68；`references/executor-role.md` 189/199；`references/planner-role.md` 233；`references/verifier-role.md` 166；`references/task-operations.md` 24/93/95/105/120/134/136/141/144/257 — 均为 `schedulerRoleId`、`schedulerToken`、`"scheduler"` 省略默认值、`docs/scheduling/` | task_ops 字段名与路径名保持兼容不变（G6）；非角色称谓 |
| 本仓库自用角色 O10 残留（允许清单 7） | `README.md` 189（`角色卡/统筹调度` 等自用目录）；`角色卡/governance-boundary.md` 23–30、63 与 `.yaml` 42–64、151；`角色卡/技能规范/boundary.md` 17/19/20/30–32 及 `.yaml` 37/43/46/76/79/82（Section 1 用途列旧称谓）、44/117–118（历史变更记录文件名）、62/64 与 `.yaml` 154–155（历史段落）；`角色卡/验收/boundary.md` 9–19 与 `.yaml` 13–43（既有与新增验收文档用途中的“独立验收标准/结果”、历史 `five-role-model` 文件名） | O10 自用角色不改名、不合并；实施计划 §4.2 允许清单第 7 项“7 张自用 role-card.md 与自用角色边界/卡片正文的旧称谓” |
| 旧五份存根（允许清单 2） | `references/communication-role.md` 1/3/5；`planning-role.md` 1/3/5；`team-formation.md` 1/3/5；`scheduler.md` 1/3/5；`acceptance-role.md` 1/3/5 | 旧五份已为冻结历史指针存根，仅横幅、去向与锚点转发，不含规则 |
| 历史记录与历史说明段（允许清单 1） | `governance-boundary.md` 3/61（承接原 ANS 人事）、65–77 与 `.yaml` 147/150/152–158（历史附录）；`技能规范/boundary.md` 62/64 与 `.yaml` 154–155；`验收/boundary.md` 9–17 与 `.yaml` 13–37（历史验收文档）；`governance-changelog.md` 旧条目第 27–185 行；`built-in-boundary.md` 3/36 与 `.yaml` 35/45（“former ANS People Operations …”承接说明）；`site/en/index.html` 85（“As of 2026-10-20 … These are historical checks”历史陈述） | 历史记录/历史说明段/历史承接说明原样保留（N4 口径） |
| changelog 与变更记录（允许清单 1/3） | `governance-changelog.md` 新条目第 3–25 行（描述五角色→三角色的变更、过渡身份、G1–G18/R1–R3、Gate 2 已取消）；`角色卡/技能规范/changelog.md` 新条目（三角色批次登记，无旧角色称谓滥用） | changelog 记录变更本身；旧条目逐字未改 |
| 实施/变更记录的旧名对照（允许清单 3） | S28 `角色卡/技能规范/docs/change/2026-12-25_change_three-role-model.md` 13/20/42/43（“把五个内置管理角色改为三个”等改动描述）、55（“未出现‘闸门 2/三道闸门’”否定式核对）、70（检索词与命中记录）、72/80（未做事项与自用角色披露） | 变更记录描述改动与自检，非现行规则 |
| `testing.md` 的 Gate 2（允许清单 4） | `references/testing.md` 86 `## Gate 2: Dynamic Evidence Verification` | 标题按 S21 保留未改（与闸门 2 无关的测试档位/动态证据章节） |
| 概念/文档名“独立验收” | `governance-boundary.md` 41 与 `.yaml` 97（“验收者…独立验收规则（三角色模型）”）；`验收/boundary.md` 18–19 与 `.yaml` 40/43（“独立验收标准（B1）/（B2）”，与 B1 文件标题一致） | 指“独立判断的验收活动/文档类型”，不指旧角色；与 P2 §3.1“独立验收唯一判断者”概念口径一致；旧角色称谓已不用于命名现行角色 |
| legacy 工具程序术语 | `references/role-atlas.md` 62（“updates scheduler state”） | legacy 可选工具说明（`SKILL.md` 标为 Legacy），不在任何 Section 1、不在本轮写集；指 task_ops 程序内部状态（对应 `schedulerToken`/`schedulerRoleId` 程序概念），非角色称谓 |
| `role-assignment` / 角色指派确认 | `SKILL.md` 27、88、229；`SKILL.zh.md` 21；`README.md` 61；`workflow.md` 88/264/267/274；`authority-matrix.md` 90；`planner-role.md` 129/271；`executor-role.md` 160；`verifier-role.md` 153；`task-operations.md` 257 等 | 全部是否定式（“no new role-assignment confirmation object”“角色指派确认已于 2026-11-05 取消”“no customer role-assignment confirmation card”）；任务说明允许否定式/已取消说明 |

**结论：** 允许清单外、且以旧角色名或旧模型名指代现行角色或模型的命中为 **0**。非阻塞观察：`角色卡/技能规范/boundary.md` 用途列第 17/19/20/30–32 行仍用“统筹”“策划方案”等旧简称（按允许清单第 7 项属自用角色边界旧称谓，建议后续治理轮次顺带统一，不构成本轮 `fail`）；`governance-boundary.md` 第 41 行“独立验收规则”属概念名（见上表）。

### 3.5 不变量核对（实施计划 §4.5 ①–⑪）

| 不变量 | 核对证据 | 结果 |
| --- | --- | --- |
| ① 内置管理角色只有规划者（`planner`）、执行者（`executor`）、验收者（`verifier`）；无第四个 | 三份新参考；`SKILL.md` 124–162；`SKILL.zh.md` 33–42；`README.md` 86–99；全量检索无旧模型现行定义 | 通过 |
| ② 客户窗口只绑定规划者，不切换到执行者/验收者/工作角色；一上下文一角色 | `workflow.md` 11/14；`SKILL.md` 182/185；`SKILL.zh.md` 48/51；`planner-role.md` 33；`authority-matrix.md` 7/11 | 通过 |
| ③ 规划者唯一客户通道；执行者执行阶段唯一调度口；客户实施授权仍是派发前提；闸门 0/1 顺序与显式同意规则不变；团队方案不是客户确认点；无闸门 2 | `planner-role.md` 115–130；`executor-role.md` 32/40/79；`workflow.md` 13；`authority-matrix.md` 22–38；`SKILL.md` 18–27/152 | 通过 |
| ④ 独立验收判断、唯一 B2、不并行判决、并行取证 0–4 个只读子上下文（唯一主上下文判断）、验收标准由规划者出、验收者只派生 B1 | `verifier-role.md` 39–46/101–124/178–186；`acceptance-parallel-evidence.md` 5–13/103/180；`planner-role.md` 47/104–113 | 通过 |
| ⑤ 四类工作、五条转换、F1–F9 规则内容不改、单一来源仍为 `workflow.md`；T0–T3 唯一定义仍为 `testing.md`；`Gate 2: Dynamic Evidence Verification` 标题不变 | §2 C11 的归一化比对；`testing.md` 第 86 行未改（diff 未触及）；`authority-matrix.md` 40–54 只作摘要 | 通过 |
| ⑥ 权力矩阵只作摘要、不新增权限；不新增角色、CLI 命令或程序权限；`scripts/task_ops.py` 字段名与默认值不变 | `authority-matrix.md` 3/99；`git diff -- scripts` 为空；`scripts/task_ops.py` 仅只读核对（字段与默认值未动） | 通过 |
| ⑦ “不写自己的角色定义”按 P2 §3.5 重述：工作角色不写自己的卡/边界；角色卡/边界由归属阶段上级在团队方案范围内维护；内置角色定义类参考、权力矩阵、内置边界、治理变更记录只由规划者治理职责在客户同意的治理变更下维护 | `planner-role.md` 54/333–340；`executor-role.md` 48/216；`verifier-role.md` 161/180；`role-card.md` 17/185–186；`module-boundary.md` 60–63；`built-in-boundary.md` 26–32 | 通过 |
| ⑧ 硬约束不变：Section 1 唯一写入白名单；`boundary.yaml` 仅同步副本；未列路径只读；任务范围是交集、只能缩小；受保护文件仍受保护 | `role-card.md` 179–187；`module-boundary.md` 6/52–63；`planner-role.md` 68；`executor-role.md` 62–63；`verifier-role.md` 59–60；`authority-matrix.md` 70 | 通过 |
| ⑨ 既有工作角色卡缺 `owner` 按 P2 §4.4 迁移规则保持有效；新建/修改卡必填；本仓库自用角色按 O10 不迁移并披露 | `role-card.md` 23–29；`authority-matrix.md` 66；`planner-role.md` 200–203；`executor-role.md` 71–72；`verifier-role.md` 128；`governance-boundary.md` 63；7 张自用卡未改、无 `owner` 字段 | 通过 |
| ⑩ 团队方案写集上限由执行者书面核对（写入 `docs/scheduling/`）与验收者 B1/B2 核对承担；本轮 C21 核对：B3–B6 新增路径 ⊆ 本计划授权，未新增其他路径或权限（G14） | 实施计划 §4.5 ⑩/§6.1 G14；本报告 §3.1/§3.2（过渡口径见 §3.2 末段） | 通过 |
| ⑪ 未改代码/测试；历史未改写；未伪造任何闸门、团队方案、授权、B1/B2 或验收通过；未 commit/push | §3.1；§2 C19；`git rev-parse HEAD` 仍为 `7467186`；无 commit/push 痕迹 | 通过 |

### 3.6 选项已选/未选核对（实施计划 §4.6）

| 编号 | 已选推荐默认 | 实际核对 | 结果 |
| --- | --- | --- | --- |
| O1 | A：各阶段自招 + 团队方案总揽全局 | `planner-role.md` 182–229；`executor-role.md` 65–75；`verifier-role.md` 126–134；`authority-matrix.md` 56–70 | 已按 A 实施；O1-B/O1-C（集中写卡）未实施 |
| O2 | 规划者治理职责（独立固定上下文，承接原人事） | `planner-role.md` 333–340；`built-in-boundary.md` 1–39；`governance-boundary.md` 3/61；`governance-changelog.md` 第 7 行 | 已实施 |
| O3 | 旧五份改写为历史指针存根（冻结）+ 新建三份规范参考 | 三份新参考 + 五份存根（§2 C14、§3.1） | 已实施；删除/原地重写未实施 |
| O4 | 内置三角色不建项目卡；参考文件即角色卡 + 默认写范围 | 三份新参考第 7 行；`role-card.md` 7/29/33；`SKILL.md` 126/134 | 已实施 |
| O5 | 验收者主上下文启动 0–4 个只读取证子上下文 | `verifier-role.md` 31/101–112；`acceptance-parallel-evidence.md` 9/119 | 已实施；规划者启动取证备选未实施 |
| O6 | 规划者主上下文启动同角色只读复核上下文 | `planner-role.md` 48/132–143；`planning-proposal-review.md` 8/17/99 | 已实施；备选启动者未实施 |
| O7 | 团队方案存 `docs/planning/`（本仓库 `角色卡/策划/docs/design/` 覆盖） | `planner-role.md` 49/147；`workflow.md` 88/204；`authority-matrix.md` 34/58；`策划/boundary.md` 15 | 已实施 |
| O8 | 角色 ID `planner`、`executor`、`verifier` | 三份新参考第 7 行；`SKILL.md` 130–132；`task-operations.md` 31–61 | 已实施；保留旧 ID 未实施 |
| O9 | 保留 `planning-proposal-review.md`、`acceptance-parallel-evidence.md` 文件名 | 两文件存在并保留文件名 | 已实施 |
| O10 | 自用角色不改名、不合并，仅更新治理边界绑定与必要披露；O10-B 未选 | `governance-boundary.md` 3/63；7 张自用角色卡未改（§2 C17） | 已实施；O10-B 未实施 |
| O11 | 规划者出验收标准；验收者派生 B1（不得增删/放宽/收紧） | `planner-role.md` 47/104–113；`verifier-role.md` 39–41/68–76；`authority-matrix.md` 77 | 已实施 |
| O12 | 新增精确记录路径（B3–B6：S28、验收 B1/B2） | `技能规范/boundary.md` 45；`验收/boundary.md` 18–19；S28、B1 已创建 | 已实施；O12 不选分支未触发 |
| O13 | 卡片头字段 `归属 (owner): planner\|executor\|verifier`；O13-B 未选 | `role-card.md` 23/43；`planner-role.md` 197；无 YAML front matter `owner` 字段 | 已实施；O13-B 未实施 |
| O14 | 退休 `角色卡/招募/memo.md` 与旧 memo 路径；三内存角色 memo 为 `docs/planning/memo.md`、`docs/scheduling/memo.md`、`docs/acceptance/memo.md` | `role-card.md` 33/138；`role-memo.md` 6/8；`governance-boundary.md` 61（移出，不补建）；`authority-matrix.md` 80 | 已实施；保留招募 memo 未实施 |

### 3.7 T3 与程序回归

- 风险档位：治理/权限变更，按 `references/testing.md` 唯一定义为 **T3**（P2 §6.5、B1 §1.6/§2.5 同口径），不降档。
- T3 治理检查（§3.1–§3.6）：链接/锚点、残留术语扫描与分类、5 对边界 MD/YAML 一致、`git diff --check` 退出码 0、写集与受保护路径核对、不变量逐项核对、选项已选/未选核对——均已完成并在本报告记录。
- 程序回归测试：**未运行**。依据 B1 §2.5 与实施计划 §4.7：本轮不改代码/测试（`git diff --name-status HEAD -- scripts test dashboard assets .github doc` 为空，无未跟踪文件），程序测试“不是必需（因代码未改；如运行，记录命令、环境、退出码与结果）”；未运行不记 `fail` 或 `insufficient evidence`，运行通过也不等于验收通过。本报告不声称任何程序测试结果。
- 缺口与披露记录：S28 第 74–81 行、`governance-changelog.md`（G1–G18、R1–R3）、实施计划 §6（G1–G18、R1–R3、N1–N4）、B1 §1.3/§1.5；关键缺口状态：G1/G2/G3 已由边界批次与 S28 闭合；G4 四份 `documentation-*.md` 未改未宣称；G5 未启用任务；G6 字段名残留披露；G7 无独立闸门 0 段如实披露；G12/G13 在 built-in-boundary 与 governance-changelog 披露；G14 见 §3.2；G15 A21 由治理上下文追加；G16 第 26 行已更正；G17 既有卡有效披露；G18 复核与闸门 1 已闭合。

### 3.8 时序与授权核对（对应 C18、C19）

- 实施计划写盘 12:55 → 边界批次 8 文件 12:58–13:00 → B1 标准 13:05 → 内容批次（治理 A、技能规范 S）13:08–13:32（文件系统 mtime 佐证，仅作辅助）。
- B1 文件 §1.4 记载“B1 写盘时：…工作区已含边界批次 B1–B7 的 8 个文件修改与未跟踪的沟通记录、方案 P2、复核记录、实施计划；内容批次尚未开始”，B1 自身哈希 `96df0a68…` 自写盘未变。
- `governance-changelog.md` 第 9 行记录边界批次先行、内容批次并行、B2 待写；S28 第 18/24 行记录 B3/B4 先行授权 S28 路径；实现产物（三份新参考、存根、边界）与授权清单逐项对应（§3.2）。
- 未发现任何角色在本轮宣称验收通过或伪造闸门/团队方案/授权/B1/B2/验收通过（§2 C19）。

## 4. 非阻塞观察（不改变本次判断）

1. `角色卡/技能规范/boundary.md` 第 17/19/20/30–32 行（及 YAML 对应条）Section 1 用途列仍保留旧简称（“现行统筹”“统筹逐角色授权与独立验收”“向统筹反馈”“以策划方案为准”）。按实施计划 §4.2 允许清单第 7 项（自用角色边界旧称谓，O10 不改名）属允许残留；建议后续治理轮次顺带统一为三角色口径，不构成本轮 `fail`。
2. `角色卡/governance-boundary.md`/`.yaml` 第 42–47 行（及说明段第 61 行）仍写“待 A4–A8 转存根”“待治理写集 A1–A3 创建”，这是 B1 阶段边界的原话；A1–A3/A4–A8 现已完成、五份确为存根，文字时态略旧但符合实施计划 B1/B2 的授权文本，无规则歧义，供后续治理轮次顺带更新。
3. S28 `2026-12-25_change_three-role-model.md` 第 24、36、76–77 行把自身范围写为“本轮技能规范实际修改的 7 个文件（S1–S3、S26–S29）”，并说明 S4–S25 属其他技能规范写集；其余 20 个 `references/` 文件（S4–S25）已实际修改且由 `角色卡/技能规范/changelog.md` 批次登记与真实 diff 覆盖，S28 的表述是子批次口径、无伪造或否认；建议后续记录口径统一。
4. `角色卡/governance-boundary.md` 第 41 行“独立验收规则（三角色模型）”与 `角色卡/验收/boundary.md` 第 18–19 行“独立验收标准（B1）/（B2）”使用“独立验收”概念/文档名，与 B1 文件标题及 P2 §3.1 概念口径一致，不指代旧角色，已按概念名分类（§3.4）。
5. 实施计划 §5.2“证据接收表”目前为“待填写”；该表表头写明“待实施与 B2 后由统筹填写”，属 B2 写出后统筹的步骤，不构成本报告的证据缺口。
6. 本轮以单上下文完成验收，未启动 E1–E4 只读取证子上下文（B1 §5.2 允许）；若后续候选或 P2 实质变化，只复核受影响部分并重新判断。

## 5. 总体结论与后续

- **总体结论：通过。** 依据：按同一份 B1 对冻结候选（分支 `feat/three-role-model`、HEAD `7467186`、快照 `6d21c505…`）逐行判断，C1–C21 全部 21 条为 `pass`（无 `fail`、无 `insufficient evidence`、无 `not applicable`）；证据覆盖 C1–C21 并已在 §1–§3 记录路径与哈希；选项 O1–O14 按已选推荐默认实施、未选选项未实施；T3 治理检查通过；无代码/测试改动；无伪造确认；历史未改写。
- 有效性：本结论只对上述冻结候选与闸门 1 确认的 P2 版本（SHA-256 `2aa5210a…b336b5`）有效；候选、P2 或相关规则实质变化时，按 B1 只复核受影响部分。
- 后续（不属本报告授权）：统筹按实施计划 §5.2 填写证据接收表；规划者（收尾，新模型唯一客户接口）按实施计划 §3.1 ⑤ 与 §5.1 ⑥ 记录实施结果并通知客户（记录在客户通道 `docs/communication/`，不伪造闸门或验收确认）。本报告不授权 commit、push、部署、合并或对外操作；不替代客户对需求、实施或发布的批准。
- 边界：本文件是本次验收唯一结果文件；验收角色只写本文件，未修改 B1、方案、复核记录、沟通记录、实施计划、边界、角色定义、代码或测试；未 commit、未 push。
