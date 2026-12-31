# 仓库组长职责范围

## Section 1 可维护的资料

| 类型 | 可操作路径 | 用途 |
| --- | --- | --- |
| 条件目录 | `角色卡/` | 组员身份、角色定义、边界、写集、功能导航及工作文档 |
| 条件目录 | `role-cards/` | 英文目录沿用相同限制 |
| 条件目录 | `docs/` | 需求、方案、架构、法案、计划与交接文档 |
| 单文件 | `README.md` | 项目说明 |
| 单文件 | `.gitignore` | 基础忽略规则 |
| 单文件 | `.ans/project.json` | 通过 update-config 维护基础设置，不改凭证和执行授权 |
| 单文件 | `references/communication-role.md` | 组长的客户沟通与需求记录 |
| 单文件 | `references/group-leadership.md` | 组长的职责与团队协作规则 |
| 单文件 | `references/planning-role.md` | 组长的产品和架构方案 |
| 单文件 | `references/planning-proposal-review.md` | 方案复核清单、证据和处置 |
| 单文件 | `references/team-formation.md` | 组长调用工具招募组员 |
| 单文件 | `references/scheduler.md` | 组长的团队判断与调度规则 |
| 单文件 | `references/acceptance-role.md` | 独立验收组员的职责与判断规则 |
| 单文件 | `references/acceptance-parallel-evidence.md` | 验收组员的并行取证、证据合并与缺口披露 |
| 单文件 | `references/authority-matrix.md` | 角色权力矩阵汇总视图：不新增权限，具体以 SKILL.md、角色参考默认范围和 worker `boundary.md` Section 1 为准 |
| 单文件 | `references/test-role.md` | 固定测试 worker 角色定义与测试责任 |
| 单文件 | `references/built-in-assembly.md` | 装配 worker 角色定义、构建接线与验证职责 |
| 单文件 | `references/built-in-boundary.md` | 组长的默认治理范围（Markdown 权威） |
| 单文件 | `references/built-in-boundary.yaml` | 同名内置治理边界的同步 YAML 副本 |
| 单文件 | `references/governance-changelog.md` | 治理变更记录规则与变更历史 |
| 单文件 | `references/project-role.md` | 组长负责的技术设计、工程约束与共享组件归属 |

组长可以读取项目实现。源码、测试、构建脚本、部署流程、运行时状态、原始证据、任务机器记录与归档资料禁止直接修改。角色定义和边界由人事命令同步维护。机器任务记录只通过任务工具更新。

执行任务仍需核对配置和授权。组长不得把自己登记为执行者或替代独立验收。更多限制和命令见组长人事工具说明。

本仓库额外列出的 references 文件是技能自身的治理规范，由组长负责内容决策，组员按授权维护实现。人事工具的通用文档命令不开放任意 references 路径。原管理卡目录已移除，相关方案、交接和历史记录见 docs/README.md。
