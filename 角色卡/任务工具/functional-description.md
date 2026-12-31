# 任务工具职责与交接

命令入口为 [task_ops.py](../../scripts/task_ops.py)。团队命令在 [team.py](../../scripts/team.py) 核对角色资料、模块写集和功能点，[personnel.py](../../scripts/personnel.py)处理人员变更、在办任务冲突、文档和配置写入。任务命令继续校验配置、依赖及凭证。

[coordination_store.py](../../scripts/coordination_store.py) 对任务记录加锁并写入事件与状态。更新模块清单后应重新核对版本，不能沿用已失效的证据。

[项目地图](../../scripts/project_map.py)从角色登记、边界和功能导航构建快照。组长可通过 [`open-project-map`](docs/feature/map/open.md) 刷新并打开地图。`project-map --check` 返回相同数据供自动核对，发现问题交组长判断。

[需求白板](../../references/whiteboard.md)供组长准备、展示并登记客户讲解。派发前任务工具校验当前版本的记录和白板摘要，拒绝缺失、被替换或过期的记录。

维护开发单测与隔离回放，把命令、候选和输出交给独立测试组员。最终验收由验收组员负责。

[功能点与文件](feature-map.md) · [模块清单](member.json) · [角色边界](boundary.md)
