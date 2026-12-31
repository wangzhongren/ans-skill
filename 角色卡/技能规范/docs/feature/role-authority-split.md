---
id: role-authority-split-feature
type: feature
title: 组长管理与组员独立执行
created: "2026-10-19"
updated: "2026-12-31"
timezone: Asia/Shanghai
status: implemented-unverified
related: [role-authority-split-design, role-authority-split-change, skill-spec-workflow-gaps-fix]
events:
  - date: "2026-10-19"
    kind: implemented
    summary: 规范分开招聘与边界、调度、架构、真实测试及独立验收；取消组长对象；按实际工具字段补充接口说明，独立验证待交付
  - date: "2026-10-19"
    kind: changed
    summary: 按用户追加决定增加独立策划产品方案路由，不重写本轮技术历史或改变CLI
  - date: "2026-10-20"
    kind: implemented
    summary: 按已确认D1同步文档预检、精确任务工作文件与环境v2规范；独立测试和验收待交付
  - date: "2026-10-22"
    kind: changed
    summary: 按五内置管理角色模型更新流程：策划负责产品方案、实施方案、调研方案、架构设计与完成标准；统筹判断团队，必要时招募（现人事）按计划建卡；客户确认/授权后派发；项目管理只在按计划建立时承接实现设计
  - date: "2026-12-31"
    kind: changed
    summary: 组长统一承担人事、策划、调度和项目管理，执行与验收分离
---

# 组长管理与组员独立执行

组长直接接收用户请求，负责策划、架构、人事、调度和项目管理。测试组员负责独立验证，验收组员依据当前候选及证据判断是否达到标准。详见[职责矩阵](../../../../references/authority-matrix.md)。

## 使用时怎样交接

```mermaid
flowchart TD
    A[组长确认目标与方案] --> B[核对成员、模块和在办任务]
    B --> C[按需建卡或移交模块]
    C --> D[组长按授权派发]
    D --> E[实现和测试组员分别交付]
    E --> F[验收组员核对候选与证据]
    F -->|缺口| D
    F -->|通过| G[组长交付]
```

## 文档权限先检查，再按任务精确选文件

[人事工具](../../../../references/team-formation.md)只处理角色资料、文档和基础设置。组长可以选择源码路径作为组员模块写集，不能修改源码或将自己登记为执行者。组员执行范围取边界、模块、项目授权与当次任务的交集。

## 查询时核对原检查环境

按[任务操作指南](../../../../references/task-operations.md)核对执行者、任务版本、候选、检查环境与独立验收凭证。过期结论不能批准新版本。

## 可照做的请求

在技能根目录运行 `python scripts/task_ops.py --root . list-members` 和 `python scripts/task_ops.py --root . check-conflicts` 核对团队和文件归属。

## 验证与历史

- 2026-12-31 · 现行规则见[组长职责](../../../../references/group-leadership.md)和[团队分工](../../../../docs/architecture.md)。旧报告仅覆盖原版本。

本轮规范、策划路由及实际 API 说明已交付。文档检查和接口核对事实见[本轮变更](../change/2026-10-19_change_role-authority-split.md)；skill-creator 快速验证因当时环境缺少 PyYAML 未运行。

[开发者原报告](../../../任务工具/docs/change/2026-10-19_change_task-authority.md)与[固定测试原报告](../../../测试/docs/change/2026-10-19_change_role-authority-split-validation.md)分别记录实际命令、受测候选、结果和限制。最终是否通过，以独立验收自己报告中的候选、标准和原证据判断为准；本页不代作结论。开发自测与文档检查不代替独立 QA，timer 回放不代表浏览器或 TypeScript 编译验证。

- 2026-10-19 · 规范、实际接口与独立策划路由已落文档；实际执行和最终结论由各原报告负责 · [本轮变更](../change/2026-10-19_change_role-authority-split.md)、[平级角色当前说明](role-groups.md)。

- 2026-10-20 · 按客户已确认D1-final-1同步工作文档适用性、只读交接预检、精确任务范围、治理保护和环境v2/legacy语义；规范轻量核对由[修复记录](../fix/2026-10-20_fix_workflow-gaps.md)记录，程序与独立验收结果待原owner交付。

- 2026-10-22 · 按五内置管理角色模型更新流程与分工：策划负责产品方案、架构设计与完成标准，统筹判断团队，招募（现人事）只按计划建卡，客户确认/授权后派发，项目管理只在按计划建立时承接实现设计；共享文档的实际修改见[五角色变更记录](../change/2026-10-22_change_five-role-model.md)。
