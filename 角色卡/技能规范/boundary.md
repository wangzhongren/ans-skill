# 技能规范边界

## Section 1: 可修改文件与目录

| 类型 | 可操作路径 | 用途 |
| --- | --- | --- |
| 单文件 | `SKILL.md` | 英文技能入口规范 |
| 单文件 | `SKILL.zh.md` | 中文技能入口规范 |
| 单文件 | `README.md` | 项目说明与导航 |
| 单文件 | `references/role-card.md` | 角色卡格式与使用规则 |
| 单文件 | `references/bootstrap-workflow.md` | 初始化与角色建立流程 |
| 单文件 | `references/module-boundary.md` | 模块边界格式与授权规则 |
| 单文件 | `references/architecture.md` | 共享五层架构与模块组织参考（非角色定义） |
| 单文件 | `references/documentation.md` | 文档通用规则 |
| 单文件 | `references/proposal-review.md` | 提案评审流程 |
| 单文件 | `references/testing.md` | 测试通用规则 |
| 单文件 | `references/meeting.md` | 组长组织协作与技术评审会议的规则 |
| 单文件 | `references/task-operations.md` | 组长派发、组员执行与独立验收的任务工具说明 |
| 单文件 | `references/coordination.md` | 组员向组长反馈及原始证据记录规则 |
| 单文件 | `references/evidence.md` | 角色协作证据规则 |
| 单文件 | `references/workflow.md` | 角色协作工作流规则 |
| 单文件 | `references/shared-directories.md` | 共享目录与角色所有权规则 |
| 单文件 | `references/api-spec.md` | 角色工具接口规范 |
| 单文件 | `references/entrypoint.md` | 角色工具入口规范 |
| 单文件 | `references/feature-point.md` | 角色功能说明规范 |
| 单文件 | `references/action-policy.md` | 行动选择与客户沟通规则 |
| 单文件 | `references/project-rules.md` | 项目工程法案指南（文件已实际存在；指导工程法案的编写、检查与使用） |
| 单文件 | `references/role-memo.md` | 组员工作备忘录指南 |
| 单文件 | `references/project-context.md` | 旧项目理解工具说明（legacy，仅客户明确要求时使用；默认阅读路径以组长确认的方案为准） |
| 单文件 | `references/role-architecture-viewer.md` | 旧 JSON 架构视图工具说明（legacy，仅客户明确要求时使用；默认阅读路径以组长确认的方案为准） |
| 单文件 | `references/dashboard.md` | 可选旧 Dashboard 工具说明（legacy，仅客户明确要求时使用；默认阅读路径以组长确认的方案为准） |
| 单文件 | `角色卡/技能规范/memo.md` | 技能规范角色的工作备忘录 |
| 单文件 | `角色卡/技能规范/feature-map.md` | 本组员模块、功能点与写集导航 |
| 单文件 | `角色卡/技能规范/functional-description.md` | 组员职责、输入输出与交接说明 |
| 单文件 | `角色卡/技能规范/docs/feature/project-rules-memo.md` | 法案与 memo 规范的当前功能说明 |
| 单文件 | `角色卡/技能规范/docs/change/2026-10-10_change_project-rules-memo.md` | 本次技能规范变更记录 |
| 单文件 | `角色卡/技能规范/docs/feature/role-groups.md` | 平级角色组别的当前功能说明 |
| 单文件 | `角色卡/技能规范/docs/change/2026-10-14_change_role-groups.md` | 本轮组别规则修改记录 |
| 单文件 | `角色卡/技能规范/docs/change/2026-10-14_change_group-leadership.md` | 组长与工作量评估机制修改记录 |
| 单文件 | `角色卡/技能规范/docs/feature/boundary-yaml.md` | 边界文档双格式的当前功能说明 |
| 单文件 | `角色卡/技能规范/docs/change/2026-10-16_change_boundary-yaml.md` | 本轮边界 YAML 支持修改记录 |
| 单文件 | `角色卡/技能规范/docs/feature/role-authority-split.md` | 角色权责拆分功能说明 |
| 单文件 | `角色卡/技能规范/docs/change/2026-10-19_change_role-authority-split.md` | 本轮角色权责拆分技能规范变更记录 |
| 单文件 | `角色卡/技能规范/docs/change/2026-10-22_change_five-role-model.md` | 五内置管理角色模型的技能规范实际变更记录（由技能规范写出） |
| 条件目录 | `角色卡/技能规范/docs/meetings/` | 已获准的技能维护组会议纪要，不包含其他角色文档 |
| 单文件 | `角色卡/技能规范/docs/fix/2026-10-20_fix_workflow-gaps.md` | 工作流缺口的技能规范修复记录 |
| 单文件 | `site/index.html` | 中文宣传页正文、安装命令、搜索元数据与来源链接 |
| 单文件 | `site/en/index.html` | 已确认 OPT-EN 的完整英文宣传页 |
| 单文件 | `site/style.css` | 两语言页共用的响应式布局与可访问样式 |
| 单文件 | `site/main.js` | 两语言页共用的复制按钮渐进增强及成功/失败反馈 |
| 单文件 | `site/sitemap.xml` | 实际公开页面的站点地图 |
| 单文件 | `.github/workflows/pages.yml` | 仅将 site 静态文件发布到 GitHub Pages 的声明 |
| 单文件 | `角色卡/技能规范/docs/feature/public-landing-page.md` | 宣传页用途、页面与复制流程、发布办法及设计历史链接 |
| 单文件 | `assets/workspace/index.html` | 本地工作台页面结构与数据入口 |
| 单文件 | `assets/workspace/style.css` | 分组菜单、页面布局和响应式样式 |
| 单文件 | `assets/workspace/runtime.js` | 页面路由、内置视图与自定义页面隔离 |
| 单文件 | `references/workspace.md` | 工作台与自定义页面使用指南 |

未列路径默认只读。实际可写文件取本表、`member.json` 所选模块写集、项目配置与当次指派的交集。带日期的历史记录仅供追溯。

只维护清单中的技能说明、规范、工作台页面、介绍页及发布声明。组长维护角色定义和权限。未经单独授权不得操作账户、推送、部署、修改工具或测试。
