# 任务工具功能导航

[角色卡](role-card.md) · [模块写集与功能点](member.json) · [职责与交接](functional-description.md) · [角色边界](boundary.md)

人事命令见[组员管理](../../references/team-formation.md)。[模块写集](../../references/module-boundary.md)在任务预检和初始化时核对。派发与独立验收分别见[任务操作](../../references/task-operations.md)和[任务工具权限与证据](docs/feature/task-authority.md)。

按 `roleId / moduleId / featureId` 定位功能。核心文件表列出关键入口和职责，依赖仅供查阅。修改范围以模块文件写集、角色边界、项目授权和本次指派的交集为准。

<a id="team"></a>

## 组员管理 `team`

`FLOW-TEAM` 核定组员职责和模块归属，维护角色资料与可修改文件范围。 · 确认分工 → 校验边界 → 更新组员资料

| 功能点 | 流程标识、说明与主要步骤 |
| --- | --- |
| [招募具名组员](../../scripts/team.py) `recruit` | `FLOW-TEAM-RECRUIT` 为新组员生成角色卡、边界、模块清单和基础目录，保留已有文件。 · 提交组员定义 → 检查重名和归属 → 创建角色目录 |
| [查看组员与模块](../../scripts/team.py) `roster` | `FLOW-TEAM-ROSTER` 列出在岗组员的模块和功能点，跳过归档卡片。 · 读取角色登记 → 筛选在岗组员 → 汇总分工 |
| [核对模块写集](../../scripts/team.py) `scope` | `FLOW-TEAM-SCOPE` 检查模块写集是否超出角色边界，核对任务选择的功能点和文件。 · 读取模块清单 → 比对边界与任务 → 放行或拒绝 |
| [更新或归档组员](../../scripts/personnel.py) `manage` | `FLOW-TEAM-MANAGE` 修改组员姓名、组别或职责，离岗时保留原始资料和归档记录。 · 选择组员 → 核对在办任务 → 更新资料或归档 |
| [维护和移交模块与功能点](../../scripts/personnel.py) `modules` | `FLOW-TEAM-MODULES` 调整模块和功能点，维护核心文件表，移交时同步双方资料与边界。 · 选择模块或功能 → 核对写集和核心文件 → 同步分工与导航 |
| [维护文档与基础配置](../../scripts/personnel.py) `documents` | `FLOW-TEAM-DOCUMENTS` 允许组长维护角色资料、文档和基础配置，拒绝写入源码和独立证据。 · 提交修改 → 核对目标与权限 → 保存或拒绝 |

<!-- ANS-CORE-FILES -->
**功能点核心文件表**

| 功能点 | 核心文件 | 函数或章节 | 职责 | 类型 |
| --- | --- | --- | --- | --- |
| 招募具名组员 | [`scripts/team.py`](../../scripts/team.py) | `recruit` | 检查组员身份和文件归属，创建角色目录 | 入口 |
| 招募具名组员 | [`scripts/team.py`](../../scripts/team.py) | `validate_member` | 校验模块、功能点和文件范围 | 校验 |
| 招募具名组员 | [`scripts/team.py`](../../scripts/team.py) | `documents` | 生成角色卡、边界、功能导航和说明 | 实现 |
| 招募具名组员 | [`scripts/tests/test_team.py`](../../scripts/tests/test_team.py) | `test_cli_leader_only_and_nonoverwrite` | 验证招募凭证和已有角色保护 | 测试 |
| 查看组员与模块 | [`scripts/team.py`](../../scripts/team.py) | `roster` | 汇总在岗组员的模块、功能与边界 | 入口 |
| 查看组员与模块 | [`scripts/team.py`](../../scripts/team.py) | `discover_cards` | 合并项目登记与标准角色目录 | 实现 |
| 查看组员与模块 | [`scripts/team.py`](../../scripts/team.py) | `archived` | 识别已归档的角色 | 校验 |
| 查看组员与模块 | [`scripts/tests/test_team.py`](../../scripts/tests/test_team.py) | `test_legacy_discovery_and_ownership` | 覆盖旧卡发现和已有文件归属 | 测试 |
| 核对模块写集 | [`scripts/team.py`](../../scripts/team.py) | `bind_node` | 将任务绑定到组员、模块和功能点，限制本次写集 | 入口 |
| 核对模块写集 | [`scripts/team.py`](../../scripts/team.py) | `validate_module_writes` | 校验精确文件路径与重复归属 | 校验 |
| 核对模块写集 | [`scripts/team.py`](../../scripts/team.py) | `validate_core_file` | 核对核心文件的类型、路径、所属模块与重复行 | 校验 |
| 核对模块写集 | [`scripts/team.py`](../../scripts/team.py) | `read_member` | 将模块写集与角色边界比对 | 校验 |
| 核对模块写集 | [`scripts/tests/test_team.py`](../../scripts/tests/test_team.py) | `test_cross_module_and_invalid_selection` | 验证跨模块写入和错误选择会被拒绝 | 测试 |
| 核对模块写集 | [`scripts/tests/test_team.py`](../../scripts/tests/test_team.py) | `test_core_dependencies_never_grant_writes_or_replace_module_scope` | 核对功能关联不会扩大写权限或取代模块范围 | 测试 |
| 更新或归档组员 | [`scripts/personnel.py`](../../scripts/personnel.py) | `staff` | 处理组员资料变更和离岗归档 | 入口 |
| 更新或归档组员 | [`scripts/personnel.py`](../../scripts/personnel.py) | `ensure_idle` | 阻止变更影响在办任务 | 校验 |
| 更新或归档组员 | [`scripts/personnel.py`](../../scripts/personnel.py) | `sync_registry` | 同步角色登记并保留已批准的授权范围 | 实现 |
| 更新或归档组员 | [`scripts/tests/test_team.py`](../../scripts/tests/test_team.py) | `test_transfer_ownership_archive_and_conflict` | 验证移交、归档和归属冲突 | 测试 |
| 维护和移交模块与功能点 | [`scripts/personnel.py`](../../scripts/personnel.py) | `change_member` | 调整模块、功能点及核心文件表，处理模块移交 | 入口 |
| 维护和移交模块与功能点 | [`scripts/personnel.py`](../../scripts/personnel.py) | `render_change` | 同步清单、边界和功能导航，保留手写说明 | 实现 |
| 维护和移交模块与功能点 | [`scripts/team.py`](../../scripts/team.py) | `sync_core_tables` | 按模块在导航中生成和更新核心文件表 | 实现 |
| 维护和移交模块与功能点 | [`scripts/tests/test_team.py`](../../scripts/tests/test_team.py) | `test_flow_metadata_survives_edits_and_transfer` | 核对编辑和移交后的流程元数据 | 测试 |
| 维护和移交模块与功能点 | [`scripts/tests/test_team.py`](../../scripts/tests/test_team.py) | `test_core_tables_stay_in_sync_across_feature_changes` | 验证新增、编辑和移除功能时表格与清单一致 | 测试 |
| 维护文档与基础配置 | [`scripts/personnel.py`](../../scripts/personnel.py) | `write_document` | 按组长权限保存项目文档和角色资料 | 入口 |
| 维护文档与基础配置 | [`scripts/personnel.py`](../../scripts/personnel.py) | `managed_path` | 检查写入目标，阻止修改源码和受保护文件 | 校验 |
| 维护文档与基础配置 | [`scripts/personnel.py`](../../scripts/personnel.py) | `update_settings` | 仅合并允许调整的基础配置 | 实现 |
| 维护文档与基础配置 | [`scripts/tests/test_team.py`](../../scripts/tests/test_team.py) | `test_leader_files_and_source_denial` | 验证文档可写、源码拒写 | 测试 |
<!-- ANS-CORE-FILES-END -->

**模块文件写集**

- [`scripts/team.py`](../../scripts/team.py)
- [`scripts/personnel.py`](../../scripts/personnel.py)
- [`scripts/tests/test_team.py`](../../scripts/tests/test_team.py)

<a id="tasks"></a>

## 任务执行 `tasks`

`FLOW-TASKS` 按组员复用长期智能体，串行处理同一组员的任务，跟踪恢复、执行版本和验收证据。 · 核对计划 → 查找组员智能体 → 排队或派发节点 → 复核结果

| 功能点 | 流程标识、说明与主要步骤 |
| --- | --- |
| [绑定与复用组员智能体](docs/feature/task-authority.md#长期智能体) `binding` | `FLOW-TASKS-BINDING` 按组员编号跨任务查找原智能体，同一实例只服务一位组员。 · 读取项目任务记录 → 核对活动指派与绑定 → 首次绑定或复用 |
| [按模块和功能点派发](../../scripts/task_ops.py) `dispatch` | `FLOW-TASKS-DISPATCH` 派发前核对客户白板讲解、授权、依赖和模块写集，限制本次可修改的文件。 · 核对讲解与授权 → 核对依赖和写集 → 签发指派或拒绝 |
| [管理组员等待队列](docs/feature/task-authority.md#组员队列) `queue` | `FLOW-TASKS-QUEUE` 忙时按请求顺序登记节点，释放后提示队首重新申请。 · 登记或查找排队位置 → 释放预约或撤销等待 → 重新校验队首 |
| [撤销失效绑定与恢复上下文](docs/feature/task-authority.md#失效恢复) `restore` | `FLOW-TASKS-RESTORE` 确认原实例停止后撤销旧授权，按交接资料恢复中断的工作。 · 确认失效与所属批次 → 撤销旧绑定并提取交接 → 绑定新实例并重新确认 |
| [核对版本和验收证据](../../scripts/task_ops.py) `acceptance` | `FLOW-TASKS-ACCEPTANCE` 检查验收身份、候选版本和执行证据是否匹配。 · 确认验收身份 → 比对候选与证据 → 记录状态或拒绝 |

<!-- ANS-CORE-FILES -->
**功能点核心文件表**

| 功能点 | 核心文件 | 函数或章节 | 职责 | 类型 |
| --- | --- | --- | --- | --- |
| 绑定与复用组员智能体 | [`scripts/agent_dispatch.py`](../../scripts/agent_dispatch.py) | `project_agents` | 汇总已校验任务中的绑定、占用和等待顺序 | 实现 |
| 绑定与复用组员智能体 | [`scripts/agent_dispatch.py`](../../scripts/agent_dispatch.py) | `agent_status` | 按节点所属组员返回绑定、活动工作与交接资料 | 实现 |
| 绑定与复用组员智能体 | [`scripts/personnel.py`](../../scripts/personnel.py) | `task_records` | 只读枚举项目内带事件校验的任务记录 | 只读依赖 |
| 绑定与复用组员智能体 | [`scripts/agent_dispatch.py`](../../scripts/agent_dispatch.py) | `record_binding` | 把实际宿主身份对应的顺序和本次角色资料固定在任务记录中 | 实现 |
| 绑定与复用组员智能体 | [`scripts/tests/test_task_ops.py`](../../scripts/tests/test_task_ops.py) | `test_project_agent_binding_and_consent` | 验证复用时的实际执行者和逐批授权 | 测试 |
| 绑定与复用组员智能体 | [`scripts/tests/test_task_ops.py`](../../scripts/tests/test_task_ops.py) | `test_agent_legacy_idle_history_never_revives_an_old_host` | 验证旧任务无关更新不会切换或恢复旧实例 | 测试 |
| 按模块和功能点派发 | [`scripts/task_ops.py`](../../scripts/task_ops.py) | `operate` | 处理派发，核对版本、依赖与授权并签发指派 | 入口 |
| 按模块和功能点派发 | [`scripts/team.py`](../../scripts/team.py) | `bind_node` | 读取选中模块的写集并限制任务文件 | 只读依赖 |
| 按模块和功能点派发 | [`scripts/whiteboard.py`](../../scripts/whiteboard.py) | `require_briefing` | 确认客户已听取当前版本的方案讲解 | 只读依赖 |
| 按模块和功能点派发 | [`scripts/coordination_store.py`](../../scripts/coordination_store.py) | `Store.commit` | 保存指派事件和更新后的任务状态 | 实现 |
| 按模块和功能点派发 | [`scripts/tests/test_task_ops.py`](../../scripts/tests/test_task_ops.py) | `test_dispatch_requires_explicit_consent_without_auto` | 验证未开启自动派发时必须提供明确授权 | 测试 |
| 管理组员等待队列 | [`scripts/agent_dispatch.py`](../../scripts/agent_dispatch.py) | `queue_dispatch` | 登记本次计划的等待位置，重复申请保留原顺序 | 实现 |
| 管理组员等待队列 | [`scripts/agent_dispatch.py`](../../scripts/agent_dispatch.py) | `cancel_queue` | 撤销等待并返回新的队首 | 实现 |
| 管理组员等待队列 | [`scripts/task_ops.py`](../../scripts/task_ops.py) | `operate` | 在停止或验收通过后返回队首，签发前重新校验 | 入口 |
| 管理组员等待队列 | [`scripts/coordination_store.py`](../../scripts/coordination_store.py) | `Store.locked` | 短暂等待项目锁，串行登记同时到达的派发请求 | 实现 |
| 管理组员等待队列 | [`scripts/tests/test_task_ops.py`](../../scripts/tests/test_task_ops.py) | `test_agent_fifo_across_tasks_and_release` | 验证跨任务顺序和释放后的派发 | 测试 |
| 管理组员等待队列 | [`scripts/tests/test_task_ops.py`](../../scripts/tests/test_task_ops.py) | `test_agent_concurrent_first_dispatch_binds_once_and_queues_the_rest` | 并发首次派发时只签发一次，其余请求入队 | 测试 |
| 撤销失效绑定与恢复上下文 | [`scripts/agent_dispatch.py`](../../scripts/agent_dispatch.py) | `expire_agent` | 核对原实例和停止确认，撤销旧指派并保留恢复顺序 | 实现 |
| 撤销失效绑定与恢复上下文 | [`scripts/agent_dispatch.py`](../../scripts/agent_dispatch.py) | `handoff` | 按允许字段提取版本、进度、返工原因与证据索引 | 实现 |
| 撤销失效绑定与恢复上下文 | [`scripts/tests/test_task_ops.py`](../../scripts/tests/test_task_ops.py) | `test_expired_agent_restores_context_and_revokes_credentials` | 核对恢复资料和旧凭证失效 | 测试 |
| 撤销失效绑定与恢复上下文 | [`scripts/tests/test_task_ops.py`](../../scripts/tests/test_task_ops.py) | `test_agent_retry_preserves_own_context_after_intervening_task` | 验证返工交接不会被中间任务的进度覆盖 | 测试 |
| 核对版本和验收证据 | [`scripts/task_ops.py`](../../scripts/task_ops.py) | `authority_valid` | 核验独立验收角色及其资料 | 校验 |
| 核对版本和验收证据 | [`scripts/task_ops.py`](../../scripts/task_ops.py) | `evidence_valid` | 比对当前候选、报告、运行环境和检查日志 | 校验 |
| 核对版本和验收证据 | [`scripts/task_ops.py`](../../scripts/task_ops.py) | `acceptance_results` | 逐项核对验收结果和证据引用 | 实现 |
| 核对版本和验收证据 | [`scripts/coordination_store.py`](../../scripts/coordination_store.py) | `read_task_page` | 核对任务原文和事件链，拒绝手改记录 | 实现 |
| 核对版本和验收证据 | [`scripts/tests/test_task_ops.py`](../../scripts/tests/test_task_ops.py) | `test_failed_or_stale_evidence_never_verifies` | 验证过期证据无法通过验收 | 测试 |
| 核对版本和验收证据 | [`scripts/validate_task_flow.py`](../../scripts/validate_task_flow.py) | `validate_flow` | 在隔离项目回放完整任务流程 | 测试 |
<!-- ANS-CORE-FILES-END -->

**模块文件写集**

- [`scripts/task_ops.py`](../../scripts/task_ops.py)
- [`scripts/agent_dispatch.py`](../../scripts/agent_dispatch.py)
- [`scripts/coordination_store.py`](../../scripts/coordination_store.py)
- [`scripts/tests/test_task_ops.py`](../../scripts/tests/test_task_ops.py)
- [`scripts/validate_task_flow.py`](../../scripts/validate_task_flow.py)
- [`角色卡/任务工具/feature-map.md`](feature-map.md)
- [`角色卡/任务工具/functional-description.md`](functional-description.md)
- [`角色卡/任务工具/memo.md`](memo.md)
- [`角色卡/任务工具/docs/feature/task-authority.md`](docs/feature/task-authority.md)

<a id="map"></a>

## 项目地图与审计 `map`

`FLOW-MAP` 从组员、模块和功能定位实现文件，反查受影响的功能并审计文件归属。 · 读取角色卡 → 汇总模块与写集 → 生成地图或报告

| 功能点 | 流程标识、说明与主要步骤 |
| --- | --- |
| [打开项目地图](docs/feature/map/open.md) `open` | `FLOW-MAP-OPEN` 组长刷新项目地图并调用默认浏览器，无法启动时返回本地链接。 · 指定项目目录 → 刷新地图 → 打开页面或返回链接 |
| [浏览角色与功能地图](docs/feature/map/explore.md) `explore` | `FLOW-MAP-EXPLORE` 按组员和模块定位功能，查看流程、核心文件表和模块写集。 · 选择组员和模块 → 查看功能流程 → 定位核心文件与入口 |
| [反查文件归属](docs/feature/map/ownership.md) `ownership` | `FLOW-MAP-OWNERSHIP` 从文件查找所属模块与组员，列出引用该文件的功能和只读依赖。 · 输入文件路径 → 核对模块归属 → 查看关联功能和流程 |
| [审计项目分工](docs/feature/map/audit.md) `audit` | `FLOW-MAP-AUDIT` 核对模块归属、流程标识和核心文件表，指出缺失、重复及越界的引用。 · 读取清单 → 核对写集与功能引用 → 输出问题和覆盖情况 |

<!-- ANS-CORE-FILES -->
**功能点核心文件表**

| 功能点 | 核心文件 | 函数或章节 | 职责 | 类型 |
| --- | --- | --- | --- | --- |
| 打开项目地图 | [`scripts/project_map.py`](../../scripts/project_map.py) | `open_project_map` | 刷新地图后请求浏览器打开本地页面 | 入口 |
| 打开项目地图 | [`scripts/project_map.py`](../../scripts/project_map.py) | `launch_page` | 构造本地地址并在打开失败时返回链接 | 实现 |
| 打开项目地图 | [`scripts/tests/test_project_map.py`](../../scripts/tests/test_project_map.py) | `test_open_refreshes_before_launch_and_encodes_only_the_local_map` | 核对生成与打开顺序和目标地址 | 测试 |
| 打开项目地图 | [`角色卡/任务工具/docs/feature/map/open.md`](docs/feature/map/open.md) | `打开项目地图` | 说明组长命令和失败处理 | 文档 |
| 浏览角色与功能地图 | [`assets/project-map/index.html`](../../assets/project-map/index.html) | `graph` | 展示从组长、组员到模块的分工关系 | 入口 |
| 浏览角色与功能地图 | [`assets/project-map/index.html`](../../assets/project-map/index.html) | `featurePanel` | 展示选中功能的说明与流程 | 实现 |
| 浏览角色与功能地图 | [`assets/project-map/index.html`](../../assets/project-map/index.html) | `coreTable` | 列出关键文件、函数或章节、职责和类型 | 实现 |
| 浏览角色与功能地图 | [`scripts/project_map.py`](../../scripts/project_map.py) | `member_row` | 读取成员清单并匹配功能说明入口 | 实现 |
| 浏览角色与功能地图 | [`角色卡/任务工具/docs/feature/map/explore.md`](docs/feature/map/explore.md) | `浏览角色与功能地图` | 说明如何定位功能、查看流程和关键文件 | 文档 |
| 反查文件归属 | [`scripts/project_map.py`](../../scripts/project_map.py) | `build_map` | 合并文件归属和功能引用，单独保留只读依赖 | 实现 |
| 反查文件归属 | [`assets/project-map/index.html`](../../assets/project-map/index.html) | `fileRows` | 列出文件和所属模块 | 入口 |
| 反查文件归属 | [`assets/project-map/index.html`](../../assets/project-map/index.html) | `fileDetails` | 按功能汇总引用同一文件的入口、职责与只读依赖 | 实现 |
| 反查文件归属 | [`scripts/tests/test_project_map.py`](../../scripts/tests/test_project_map.py) | `test_boundary_and_duplicate_claims_report_both_owners` | 检查重复认领时保留全部归属信息 | 测试 |
| 反查文件归属 | [`scripts/tests/test_project_map.py`](../../scripts/tests/test_project_map.py) | `test_reverse_index_tracks_symbols_and_features_without_changing_owners` | 验证同文件多入口和跨模块反查，确认归属不变 | 测试 |
| 反查文件归属 | [`角色卡/任务工具/docs/feature/map/ownership.md`](docs/feature/map/ownership.md) | `反查文件归属` | 说明如何复核归属和改动影响 | 文档 |
| 审计项目分工 | [`scripts/project_map.py`](../../scripts/project_map.py) | `project_map` | 执行只读检查或生成离线报告 | 入口 |
| 审计项目分工 | [`scripts/project_map.py`](../../scripts/project_map.py) | `audit_core_files` | 按功能定位缺表、无效路径和重复行，保留可用记录 | 校验 |
| 审计项目分工 | [`scripts/project_map.py`](../../scripts/project_map.py) | `build_map` | 汇总角色、写集、功能关联及问题统计 | 实现 |
| 审计项目分工 | [`scripts/team.py`](../../scripts/team.py) | `validate_core_file` | 复用组员清单的逐行校验规则 | 只读依赖 |
| 审计项目分工 | [`assets/project-map/index.html`](../../assets/project-map/index.html) | `audit` | 按问题类型展示审计结果和定位入口 | 实现 |
| 审计项目分工 | [`scripts/tests/test_project_map.py`](../../scripts/tests/test_project_map.py) | `test_errors_and_untrusted_strings_never_escape_page` | 验证问题报告与页面内容安全 | 测试 |
| 审计项目分工 | [`scripts/tests/test_project_map.py`](../../scripts/tests/test_project_map.py) | `test_errors_are_local_to_the_row_and_untrusted_metadata_is_not_published` | 验证局部错误不会隐藏其他有效功能或公开危险路径 | 测试 |
| 审计项目分工 | [`角色卡/任务工具/docs/feature/map/audit.md`](docs/feature/map/audit.md) | `审计项目分工` | 说明审计范围、提示和退出码 | 文档 |
<!-- ANS-CORE-FILES-END -->

**模块文件写集**

- [`scripts/project_map.py`](../../scripts/project_map.py)
- [`assets/project-map/index.html`](../../assets/project-map/index.html)
- [`scripts/tests/test_project_map.py`](../../scripts/tests/test_project_map.py)
- [`角色卡/任务工具/docs/feature/map/open.md`](docs/feature/map/open.md)
- [`角色卡/任务工具/docs/feature/map/explore.md`](docs/feature/map/explore.md)
- [`角色卡/任务工具/docs/feature/map/ownership.md`](docs/feature/map/ownership.md)
- [`角色卡/任务工具/docs/feature/map/audit.md`](docs/feature/map/audit.md)

<a id="whiteboard"></a>

## 需求白板 `whiteboard`

`FLOW-BOARD` 组长派人前向客户讲清问题和方案，记录当前版本的讲解依据。 · 准备白板 → 向客户讲解 → 登记讲解记录

| 功能点 | 流程标识、说明与主要步骤 |
| --- | --- |
| [准备需求白板](../../references/whiteboard.md#准备内容) `prepare` | `FLOW-BOARD-PREPARE` 整理客户遇到的问题、改动或设计方案、操作步骤和验收条件。 · 说明问题 → 写明方案 → 生成白板 |
| [向客户讲解方案](../../references/whiteboard.md#讲解当前版本) `present` | `FLOW-BOARD-PRESENT` 在白板上分步展示方案和异常情况，圈画重点并记录讨论意见。 · 展示问题 → 演示方案 → 记录反馈 |
| [核对派发前的讲解记录](../../references/whiteboard.md#登记与派发) `record` | `FLOW-BOARD-RECORD` 绑定沟通出处、任务版本与白板摘要，阻止缺失或过期的讲解记录用于派发。 · 登记讲解出处 → 对照计划和白板 → 放行或拒绝派发 |

<!-- ANS-CORE-FILES -->
**功能点核心文件表**

| 功能点 | 核心文件 | 函数或章节 | 职责 | 类型 |
| --- | --- | --- | --- | --- |
| 准备需求白板 | [`scripts/whiteboard.py`](../../scripts/whiteboard.py) | `generate` | 生成或重新打开讲解白板，保护手写文件 | 入口 |
| 准备需求白板 | [`scripts/whiteboard.py`](../../scripts/whiteboard.py) | `normalize` | 校验问题、方案和步骤，按流程标识补充内容 | 校验 |
| 准备需求白板 | [`scripts/tests/test_whiteboard.py`](../../scripts/tests/test_whiteboard.py) | `test_import_flow_from_a_member` | 验证从组员清单导入指定流程 | 测试 |
| 准备需求白板 | [`references/whiteboard.md`](../../references/whiteboard.md) | `准备内容` | 说明组长如何准备客户可读的方案 | 文档 |
| 向客户讲解方案 | [`assets/whiteboard/index.html`](../../assets/whiteboard/index.html) | `guide` | 逐步讲解问题、方案、步骤与验收条件 | 入口 |
| 向客户讲解方案 | [`assets/whiteboard/index.html`](../../assets/whiteboard/index.html) | `marks` | 绘制现场批注和标记 | 实现 |
| 向客户讲解方案 | [`assets/whiteboard/index.html`](../../assets/whiteboard/index.html) | `download` | 导出讲解材料供客户留存 | 实现 |
| 向客户讲解方案 | [`references/whiteboard.md`](../../references/whiteboard.md) | `讲解当前版本` | 说明白板展示、讲解与反馈方式 | 文档 |
| 核对派发前的讲解记录 | [`scripts/whiteboard.py`](../../scripts/whiteboard.py) | `receipt` | 核对讲解出处、计划版本和白板摘要 | 入口 |
| 核对派发前的讲解记录 | [`scripts/whiteboard.py`](../../scripts/whiteboard.py) | `require_briefing` | 派发前拒绝缺失或失效的讲解记录 | 校验 |
| 核对派发前的讲解记录 | [`scripts/task_ops.py`](../../scripts/task_ops.py) | `operate` | 把讲解记录写入任务，在派发时调用讲解校验 | 只读依赖 |
| 核对派发前的讲解记录 | [`scripts/tests/test_task_ops.py`](../../scripts/tests/test_task_ops.py) | `test_whiteboard_required_for_each_plan_and_pinned_to_presented_content` | 复核白板变更或修订后须重新讲解 | 只读依赖 |
| 核对派发前的讲解记录 | [`references/whiteboard.md`](../../references/whiteboard.md) | `登记与派发` | 说明记录讲解出处和重新讲解的时机 | 文档 |
<!-- ANS-CORE-FILES-END -->

**模块文件写集**

- [`scripts/whiteboard.py`](../../scripts/whiteboard.py)
- [`assets/whiteboard/index.html`](../../assets/whiteboard/index.html)
- [`scripts/tests/test_whiteboard.py`](../../scripts/tests/test_whiteboard.py)
- [`references/whiteboard.md`](../../references/whiteboard.md)

<a id="workspace"></a>

## 工作台管理 `workspace`

`FLOW-WORKSPACE` 构建离线工作台，汇总项目资料，校验组长对页面和菜单的变更。 · 读取项目 → 核对页面与权限 → 生成离线文件

| 功能点 | 流程标识、说明与主要步骤 |
| --- | --- |
| [构建与打开工作台](../../scripts/workspace.py) `build` | `FLOW-WORKSPACE-BUILD` 统一生成菜单、页面入口和可直接打开的工作台。 · 解析命令 → 读取页面定义 → 构建与打开 |
| [汇总五个内置页面的数据](../../scripts/workspace_data.py) `snapshot` | `FLOW-WORKSPACE-SNAPSHOT` 只读提取分工、白板、任务和审计问题，供同一工作台查看。 · 扫描角色和文件 → 核对任务与白板 → 提取展示字段 |
| [管理自定义页面与菜单](../../scripts/workspace.py) `pages` | `FLOW-WORKSPACE-PAGES` 按组长授权维护分组、排序、页面数据和 HTML，保护内置内容。 · 核验组长 → 校验变更 → 写入菜单和页面 |

<!-- ANS-CORE-FILES -->
**功能点核心文件表**

| 功能点 | 核心文件 | 函数或章节 | 职责 | 类型 |
| --- | --- | --- | --- | --- |
| 构建与打开工作台 | [`scripts/task_ops.py`](../../scripts/task_ops.py) | `operate` | 把工作台命令交给专用处理函数 | 只读依赖 |
| 构建与打开工作台 | [`scripts/workspace.py`](../../scripts/workspace.py) | `operate_workspace` | 接收工作台命令与参数 | 入口 |
| 构建与打开工作台 | [`scripts/workspace.py`](../../scripts/workspace.py) | `build_workspace` | 组织离线工作台的构建流程 | 实现 |
| 构建与打开工作台 | [`scripts/workspace.py`](../../scripts/workspace.py) | `render_index` | 在主页面嵌入样式、交互程序和项目快照 | 实现 |
| 构建与打开工作台 | [`assets/workspace/index.html`](../../assets/workspace/index.html) | `id="workspace-data"` | 工作台数据插入位置 | 只读依赖 |
| 构建与打开工作台 | [`scripts/tests/test_workspace.py`](../../scripts/tests/test_workspace.py) | `test_blank_project_and_routes` | 验证空项目构建与本地页面定位 | 测试 |
| 汇总五个内置页面的数据 | [`scripts/workspace_data.py`](../../scripts/workspace_data.py) | `collect_workspace` | 汇总五个内置页面使用的数据 | 入口 |
| 汇总五个内置页面的数据 | [`scripts/workspace_data.py`](../../scripts/workspace_data.py) | `read_tasks` | 读取任务并区分可用记录与损坏记录 | 实现 |
| 汇总五个内置页面的数据 | [`scripts/workspace_data.py`](../../scripts/workspace_data.py) | `collect_boards` | 准备讨论稿和各任务版本的白板 | 实现 |
| 汇总五个内置页面的数据 | [`scripts/project_map.py`](../../scripts/project_map.py) | `build_map` | 读取文件归属、核心文件和审计结果 | 只读依赖 |
| 汇总五个内置页面的数据 | [`scripts/agent_dispatch.py`](../../scripts/agent_dispatch.py) | `project_agents` | 查找绑定、在办节点及等待位置 | 只读依赖 |
| 汇总五个内置页面的数据 | [`scripts/whiteboard.py`](../../scripts/whiteboard.py) | `read_page` | 读取白板数据并保留原件 | 只读依赖 |
| 汇总五个内置页面的数据 | [`scripts/tests/test_workspace.py`](../../scripts/tests/test_workspace.py) | `test_verified_tasks_busy_queue_and_original_whiteboard` | 验证任务共享队列与原白板内容 | 测试 |
| 管理自定义页面与菜单 | [`scripts/workspace.py`](../../scripts/workspace.py) | `edit_pages` | 校验页面、数据和菜单变更 | 入口 |
| 管理自定义页面与菜单 | [`scripts/workspace.py`](../../scripts/workspace.py) | `publish` | 检查输出路径并写入生成文件 | 实现 |
| 管理自定义页面与菜单 | [`scripts/tests/test_workspace.py`](../../scripts/tests/test_workspace.py) | `test_custom_pages_and_menu_roundtrip` | 验证页面、菜单和数据经重建后保持一致 | 测试 |
| 管理自定义页面与菜单 | [`scripts/tests/test_workspace.py`](../../scripts/tests/test_workspace.py) | `test_malformed_role_never_masks_other_workspace_reservations` | 验证单个角色配置异常不影响其他文件的写入保护 | 测试 |
| 管理自定义页面与菜单 | [`scripts/tests/test_workspace.py`](../../scripts/tests/test_workspace.py) | `test_transaction_rolls_back_after_an_io_error` | 验证写入出错时恢复先前内容 | 测试 |
| 管理自定义页面与菜单 | [`references/workspace.md`](../../references/workspace.md) | `自定义页面` | 查看页面定义和更新方法 | 只读依赖 |
<!-- ANS-CORE-FILES-END -->

**模块文件写集**

- [`scripts/workspace.py`](../../scripts/workspace.py)
- [`scripts/workspace_data.py`](../../scripts/workspace_data.py)
- [`scripts/tests/test_workspace.py`](../../scripts/tests/test_workspace.py)

## 历史参考

开发变更和证据见[分权变更记录](docs/change/2026-10-19_change_task-authority.md)。开发单测不等于固定测试或最终验收。

2026-10-19 的[固定测试报告](../测试/docs/change/2026-10-19_change_role-authority-split-validation.md)和[独立验收通过结论](../验收/docs/acceptance/2026-10-19_role-authority-split-result.md)对应当时的标准 v2 C1–C8，仅适用于该次候选。
