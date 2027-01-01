# 任务工具职责与交接

命令入口为 [task_ops.py](../../scripts/task_ops.py)。团队命令在 [team.py](../../scripts/team.py) 核对角色资料、模块写集和功能点，[personnel.py](../../scripts/personnel.py)处理人员变更、在办任务冲突、文档和配置写入。任务命令继续校验配置、依赖及凭证。

[coordination_store.py](../../scripts/coordination_store.py) 对任务记录加锁并写入事件与状态。更新模块清单后应重新核对版本，不能沿用已失效的证据。

[agent_dispatch.py](../../scripts/agent_dispatch.py) 在项目锁内汇总已校验的任务记录，定位组员原有智能体、活动指派和等待顺序。派发、返工及失效重建见[任务执行流程](docs/feature/task-authority.md#长期智能体)。实际唤醒和新建由组长通过宿主执行。

[项目地图](../../scripts/project_map.py)按模块写集确认归属，按功能点核心文件表建立反向索引。组长可通过 [`open-project-map`](docs/feature/map/open.md) 刷新并打开地图，从文件找到关联功能和只读依赖。`project-map --check` 返回同一份数据，逐功能检查缺表、重复、越界和路径问题。

[需求白板](../../references/whiteboard.md)供组长准备、展示并登记客户讲解。派发前任务工具校验当前版本的记录和白板摘要，拒绝缺失、被替换或过期的记录。

[工作台管理](../../scripts/workspace.py)校验组长的页面操作并生成可离线打开的页面。[数据汇总](../../scripts/workspace_data.py)只读提取项目地图、白板、成员、任务与审计资料。命令和页面接口见[工作台指南](../../references/workspace.md)。

维护开发单测与隔离回放，把命令、候选和输出交给独立测试组员。最终验收由验收组员负责。

[功能点与文件](feature-map.md) · [模块清单](member.json) · [角色边界](boundary.md)
