# 任务工具角色边界

## Section 1: 可修改文件与目录

| 类型 | 可操作路径 | 用途 |
| --- | --- | --- |
| 单文件 | `scripts/team.py` | 组长招募工具和模块写集校验 |
| 单文件 | `scripts/personnel.py` | 组长人事操作、冲突检查和文档写入边界 |
| 单文件 | `scripts/tests/test_team.py` | 组员招募、模块与任务集成测试 |
| 单文件 | `scripts/project_map.py` | 汇总角色、模块、功能点和文件归属，检查登记异常 |
| 单文件 | `assets/project-map/index.html` | 本地交互式项目地图模板 |
| 单文件 | `scripts/tests/test_project_map.py` | 项目地图与只读审计命令回归测试 |
| 单文件 | `角色卡/任务工具/docs/feature/map/open.md` | 组长打开项目地图说明 |
| 单文件 | `角色卡/任务工具/docs/feature/map/explore.md` | 浏览角色与功能地图说明 |
| 单文件 | `角色卡/任务工具/docs/feature/map/ownership.md` | 反查文件归属说明 |
| 单文件 | `角色卡/任务工具/docs/feature/map/audit.md` | 审计项目分工说明 |
| 单文件 | `scripts/whiteboard.py` | 生成版本白板和核对讲解记录 |
| 单文件 | `assets/whiteboard/index.html` | 离线讲解、标注与导出页面 |
| 单文件 | `scripts/tests/test_whiteboard.py` | 白板生成与内容校验测试 |
| 单文件 | `references/whiteboard.md` | 客户白板讲解与派发操作说明 |
| 单文件 | `scripts/task_ops.py` | 任务操作 CLI、认证和状态门禁 |
| 单文件 | `scripts/agent_dispatch.py` | 组员智能体绑定、跨任务排队和失效交接 |
| 单文件 | `scripts/coordination_store.py` | 任务记录原子读写、渲染与事件校验 |
| 单文件 | `scripts/tests/test_task_ops.py` | 任务操作 CLI 的开发单元测试 |
| 单文件 | `scripts/validate_task_flow.py` | 实际任务 CLI 的隔离流程回放 |
| 单文件 | `角色卡/任务工具/feature-map.md` | 本组员模块、功能点与写集导航 |
| 单文件 | `角色卡/任务工具/functional-description.md` | 组员职责、输入输出与交接说明 |
| 单文件 | `角色卡/任务工具/memo.md` | 本角色私有工作备忘录 |
| 单文件 | `角色卡/任务工具/docs/feature/task-authority.md` | 任务工具当前行为与状态流程说明 |
| 单文件 | `角色卡/任务工具/docs/change/2026-10-19_change_task-authority.md` | 本轮任务工具职责与实现变更记录 |
| 单文件 | `角色卡/任务工具/docs/fix/2026-10-20_fix_workflow-gaps.md` | 工作流缺口的任务工具修复记录 |
| 单文件 | `scripts/workspace.py` | 工作台构建与组长页面管理命令 |
| 单文件 | `scripts/workspace_data.py` | 只读聚合五个内置页面的数据 |
| 单文件 | `scripts/tests/test_workspace.py` | 工作台生成、更新与安全边界的开发测试 |

未列路径默认只读。实际可写文件取本表、`member.json` 所选模块写集、项目配置与当次指派的交集。带日期的历史记录仅供追溯。

本边界不授权其他测试文件、技能规范、调度记录、验收文档、Dashboard 或业务模块。任务与工作台的独立 CLI 测试归测试组员独占。工具单元测试不能代替独立测试或验收。
