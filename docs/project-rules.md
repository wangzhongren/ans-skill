# ANS 项目工程法案

版本 5，由组长维护。当前组织及工具入口见[项目架构](architecture.md)，变更前的条目与原始依据见[版本 4](history/project-rules-v4.md)。

## DOC-01：角色功能和历史采用当前 Markdown 结构

适用：技能提供的文档约定与本项目新角色资料。

要求：沿用角色的 docs/。每个功能一份稳定的 docs/feature 文件，feature-map 导航；设计、修改、修复记录解释历史并双向链接。默认不恢复角色架构 JSON 或重复项目理解库。

实现：共同规则写在 references，实际角色只维护自己的当前文档。旧根目录 doc/ 历史保留并引用，不在一次新功能里批量改名迁移。

检查：检查实际文档入口、相对链接和是否出现两份当前功能说明。依据：[已确认文档结构改动](../doc/change/2026-09-30_change_role-feature-docs.md)、[当前功能指南](../references/feature-point.md)。

## TASK-01：任务记录必须保持可核对并可随 Git 保存

适用：scripts/task_ops.py、scripts/coordination_store.py 及其读取方。

要求：新任务保留一份 scheduling Markdown 记录；现有授权、版本、事件顺序、原子写入及检查证据验证继续有效。不能为减少文件而放松验证，也不能把无法核对的旧结果当作当前通过。

实现：通过 task_ops 更新任务文档。项目执行策略保留一份已审核配置；锁及完整检查输出留在本地运行目录。换机器先核对执行者和证据，同一任务 Git 冲突不能直接覆盖。

检查：实际任务和 Git 合并/冲突用例；旧任务只读展示及下游证据检查。依据：[任务改造记录](../doc/change/2026-09-30_change_git-task-records.md)、[任务操作指南](../references/task-operations.md)。

## DEPLOY-01：云端 Dashboard 的独立发布目录能够启动

适用：dashboard/ 的服务、导入关系和部署说明。

要求：仅复制 dashboard/ 的云端部署仍可启动，不让云端服务模块在启动时强制依赖未打包的 scripts/。本地新任务 Markdown 阅读可以要求完整技能目录，应在使用说明中写清。

实现：局部读取能力在实际使用时加载，云端部署入口遵守 dashboard/Dockerfile 的已有打包范围。

检查：隔离复制 dashboard/ 后的模块启动检查；本地新任务与旧记录的读取测试。依据：[部署约定及检查记录](../doc/change/2026-09-30_change_git-task-records.md)、[Dashboard 部署指南](../dashboard/README.md)。

## ROLE-01 团队管理与程序实现

组长负责需求、产品与技术方案、工程约束、角色管理、调度和交付。角色与模块变更通过[人事工具](../references/team-formation.md)办理。组长可维护根目录文档、基础配置和组员资料，源码、测试、构建及部署脚本只读。共享组件指定一名实现组员负责。

项目配置、角色边界、模块写集和任务范围共同约束执行组员。调度与独立验收凭证分开，执行者不能验收自己的工作。原始测试、验收与机器记录不得直接修改。旧版本的验证结果只适用于原候选。

## 历史

2026-12-31 将策划、统筹调度与项目管理合并到组长。此前版本的历史、证据与存档见[旧版工程法案](history/project-rules-v4.md#历史)。
