# 测试角色边界

## Section 1: 可修改文件与目录

| 类型 | 可操作路径 | 用途 |
| --- | --- | --- |
| 单文件 | `角色卡/测试/memo.md` | 测试角色的工作备忘录 |
| 单文件 | `角色卡/测试/feature-map.md` | 本组员模块、功能点与写集导航 |
| 单文件 | `角色卡/测试/functional-description.md` | 组员职责、输入输出与交接说明 |
| 单文件 | `角色卡/测试/docs/validation/regression.md` | 回归场景、原始结果与未测范围 |
| 单文件 | `角色卡/测试/docs/design/2026-10-10_design_project-rules-memo-validation.md` | 项目法案与 memo 方案的验证设计 |
| 单文件 | `角色卡/测试/docs/change/2026-10-10_change_project-rules-memo-validation.md` | 本次验证工作记录 |
| 单文件 | `角色卡/测试/docs/change/2026-10-14_change_role-groups-validation.md` | 本轮角色组别的独立验证记录 |
| 单文件 | `角色卡/测试/docs/change/2026-10-14_change_group-leadership-validation.md` | 本轮组长与工作量评估的独立验证记录 |
| 单文件 | `角色卡/测试/docs/change/2026-10-16_change_boundary-yaml-validation.md` | 本轮边界 YAML 一致性验证报告 |
| 单文件 | `角色卡/测试/docs/change/2026-10-19_change_role-authority-split-validation.md` | 本轮角色权责拆分的文档验收准备记录 |
| 单文件 | `scripts/tests/test_role_authority_flow.py` | 本轮角色职责拆分的独立 CLI 端到端测试 |
| 单文件 | `角色卡/测试/docs/design/2026-10-20_design_workflow-fixes-validation.md` | 工作流缺口修复验证设计 |
| 单文件 | `角色卡/测试/docs/change/2026-10-20_change_workflow-fixes-validation.md` | 工作流缺口修复验证记录 |
| 单文件 | `scripts/tests/test_workspace_cli.py` | 工作台与页面管理的独立 CLI 端到端测试 |

未列路径默认只读。实际可写文件取本表、`member.json` 所选模块写集、项目配置与当次指派的交集。带日期的历史记录仅供追溯。

仅可维护本表所列任务和工作台独立 CLI 测试及本组员的工作文档。开发单测归任务工具组员。不得修改被测实现、他人报告或验收结论。

以下为已结束任务的历史说明，不适用于当前任务。本次项目外复制准备例外（2026-10-20，客户已确认 D1-final-1 第7节）：固定测试角色可在唯一独立验证根 `../ans-full-trial-2026-10-19-bqf0vjof/validation/workflow-fixes-2026-10-20/`，按该方案第7.1节的完整有限清单，仅逐字节复制原20个交付文件、9个角色各7份既有输入、旧P1/D1/R1/C1/T1、4份API、最终候选清单；将原配置复制为 `baseline-inputs/original-project.json`，将当前获准源工具复制为 `validation-tools/task_ops.py` 和 `validation-tools/coordination_store.py`，并维护 `baseline-inputs/copy-manifest.md` 的复制与接受后执行基线。该路径相对源仓库根定位独立验证项目，不是源仓库 task_ops 的可执行 writeFiles 条目，不放宽 safe 或跨根 readSet。此例外只授权材料准备与清单记录，不取得业务维护权、治理内容编辑权、角色新工作文档权或凭证；原库存文件和已安装技能只读。副本治理调整由团队组建（现人事）执行，后续节点由各自独立角色执行。任务完成后不得沿用此例外准备其他项目。
