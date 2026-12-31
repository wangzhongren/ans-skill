---
id: role-groups-feature
type: feature
title: 两层团队与组别分类
created: "2026-10-14"
updated: "2026-12-31"
timezone: Asia/Shanghai
status: implemented-unverified
related: [role-groups-design, role-groups-change, role-groups-validation, group-leadership-design, group-leadership-change, group-leadership-validation]
events:
  - date: "2026-10-14"
    kind: created
    summary: 记录角色卡组别字段和独立权限的使用规则
  - date: "2026-10-14"
    kind: implemented
    summary: 完成组别字段、角色模板、建卡流程及调度说明
  - date: "2026-10-14"
    kind: verified
    summary: 上轮组别文档一致性与逐角色范围检查通过
  - date: "2026-10-14"
    kind: evidence-invalidated
    summary: 本轮新增组长与组内协作流程，旧验证不覆盖本轮变更
  - date: "2026-10-14"
    kind: implemented
    summary: 增加组内职责、两级调度、工作量评估与汇报规则
  - date: "2026-10-14"
    kind: verified
    summary: 文档一致性核对和三项独立只读情境判断通过
  - date: "2026-10-19"
    kind: evidence-invalidated
    summary: 用户去除组长对象，组别只分类；统筹直接逐角色调度和接收反馈，旧报告不覆盖新流程
  - date: "2026-12-31"
    kind: changed
    summary: 组长统一承担人事、策划、调度和项目管理，执行与验收分离
---

# 两层团队与组别分类

一名组长直接联系用户和所有组员。`group` 只用于归类，组员没有管理下级或派发任务的权限。通过 `roleId` 定位组员，再选择 `moduleId` 与 `featureId`。`roleName` 供用户阅读。

## 当前过程

组长用 [list-members 和人事命令](../../../../references/team-formation.md)查找、创建或调整组员，通过模块写集分配具体文件。需要换人时，先处理在办任务和冲突，再转移模块。组别变化不影响代码归属或授权。

```mermaid
flowchart LR
    A[组长] --> B[具名组员]
    B --> C[模块]
    C --> D[功能点]
    C --> E[精确文件写集]
```

## 历史

- 2026-12-31 · 现行规则见[组长职责](../../../../references/group-leadership.md)和[团队分工](../../../../docs/architecture.md)。旧报告仅覆盖原版本。

- 2026-10-14 · 组别字段、角色平级与逐角色范围规则验证通过；详见[上轮变更](../change/2026-10-14_change_role-groups.md)与[上轮测试报告](../../../测试/docs/change/2026-10-14_change_role-groups-validation.md)。
- 2026-10-14 · 本轮文档一致性核对和三项独立只读情境判断通过；依据[当时项目管理方案](../../../../docs/design/2026-10-14_design_group-leadership.md)，规则变化见[变更记录](../change/2026-10-14_change_group-leadership.md)，检查范围与限制见[测试报告](../../../测试/docs/change/2026-10-14_change_group-leadership-validation.md)。

- 2026-10-19 · 当前流程按权责拆分更新，待本轮独立验证；见[拆分功能](role-authority-split.md)与[变更记录](../change/2026-10-19_change_role-authority-split.md)。
