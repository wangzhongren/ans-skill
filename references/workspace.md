# ANS 项目工作台

在同一窗口里，从项目地图查负责人，切到白板讲方案，再检查团队占用、工作进展和审计问题。工作台直接从本地磁盘打开。页面显示最近一次构建的快照，刷新数据时由组长重新构建。

## 打开工作台

从技能仓库运行以下命令。`--root` 指向要查看的项目，示例中的 `.` 表示当前目录。

```sh
python scripts/task_ops.py --root . open-workspace
```

| 命令 | 用途 |
| --- | --- |
| `init-workspace` | 在项目内准备工作台和五个内置页面 |
| `build-workspace` | 刷新快照与菜单，不启动浏览器 |
| `open-workspace` | 构建后请求默认浏览器打开工作台 |
| `list-pages` | 查询菜单项和页面编号 |
| `open-page` | 用 `pageId` 定位页面，可附加页面参数 |

以上操作无需组长凭证，不用先初始化团队。若浏览器没有打开，使用命令返回的本地 `url`。已有文件也可以直接打开 [docs/workspace/index.html](../docs/workspace/index.html)。离线入口内含脚本、样式和展示数据，无需启动服务。

| 内置页面 | `pageId` | 页面内容 |
| --- | --- | --- |
| 项目地图 | `project-map` | 按组员展开模块和功能点，查看写集，按文件反查影响 |
| 需求白板 | `whiteboard` | 选择项目讨论稿或已保存的任务版本，讲解、批注和导出 |
| 团队成员 | `members` | 查看职责和模块，核对长期智能体的绑定、占用与队列 |
| 任务看板 | `tasks` | 按任务和状态查看节点、依赖、处理人和进度 |
| 审计报告 | `audit` | 筛选文件归属、功能点登记与任务记录问题 |

`open-page` 使用 `--request -` 从标准输入读取 UTF-8 JSON。工作台命令不带 `--task`，任务编号通过请求字段 `taskId` 传递。以下命令在本仓库定位工作台管理模块。

```sh
echo '{"pageId":"project-map","roleId":"task-tools","moduleId":"workspace"}' | python scripts/task_ops.py --root . open-page --request -
```

也可使用 `{"pageId":"whiteboard","taskId":"repair","planRevision":2}` 查看已有任务白板，或使用 `{"pageId":"project-map","path":"scripts/workspace.py"}` 查文件。地址片段形如 `#pageId=members&roleId=task-tools`。链接跟随本地快照，其他人需要有相应的项目资料。

## 数据来源与讲解

- 工作台复用[项目地图审计](team-formation.md#项目地图与审计)。`project-map --check` 仍提供机器可读的独立审计。
- 组长通过[白板命令](whiteboard.md)维护项目讨论稿和正式版本。构建工作台只读取已有白板。正式讲解仍需用原任务的 `whiteboardSha256`、`planRevision` 和真实沟通出处执行 `record-briefing`。浏览、标注、导出及修改菜单不会登记讲解。
- 团队与任务视图读取项目分工和经过校验的任务记录。占用反映最近一次构建时的指派情况。实际派工前仍应查询 [`agent-status`](task-operations.md#长期智能体与队列) 并核实宿主。项目没有任务时保留空看板，普通交接文档不会变成任务。
- 工作台可显示文件路径、宿主编号、任务状态、白板和自定义内容。对外分享前核对范围。请勿将凭证或不适合展示的内容写进自定义数据、HTML 或白板正文。

## 自定义页面

组长沿用 [`init-team`](team-formation.md) 建立的 `leaderToken`。仅在一个新团队首次初始化时生成该凭证。后续管理命令都由可信端将它和请求一起写入私密标准输入。示例中的占位符不是真实凭证，不要把实际值放进聊天、命令行、页面或版本库。

```sh
python scripts/task_ops.py --root . create-page --request -
```

示例请求在「设计方案」分组下创建一张订单架构图。

```json
{
  "leaderToken": "<组长凭证>",
  "pageId": "order-architecture",
  "title": "订单系统架构",
  "group": "设计方案",
  "order": 25,
  "template": "architecture",
  "data": {
    "nodes": [
      {"id": "entry", "title": "订单入口"},
      {"id": "service", "title": "订单服务"},
      {"id": "store", "title": "订单仓储"}
    ],
    "edges": [
      {"from": "entry", "to": "service", "label": "提交订单"},
      {"from": "service", "to": "store", "label": "保存"}
    ]
  }
}
```

使用固定的 `pageId` 作为页面标识，不使用文件路径。`title` 为显示名称，`group` 为菜单分组，`order` 为整数排序值。`data` 接受 JSON 对象或数组。`template` 可选 `data`、`architecture`、`html`。简单清单只需传入数据，架构图使用 `nodes` 和 `edges`，需要自定义布局时传入 `html`。

| 管理命令 | 除 `leaderToken` 外的请求字段 |
| --- | --- |
| `create-page` | `pageId`、`title`，可带 `group`、`order`、`template`、`data`、`html` |
| `update-page` | `pageId` 与要改的字段，保留未指定内容 |
| `update-page-data` | `pageId`、`data`，整体替换该页数据，保留 HTML 和菜单 |
| `update-menu` | `items` 数组，逐项指定 `pageId` 和新的分组、顺序或自定义页标题 |
| `remove-page` | `pageId`，移除该自定义页面及其菜单项 |

例如要让架构图排在需求白板之后，可用 `update-menu` 调整分组和顺序。相同 `group` 的页面会归到同一组。内置页允许调整分组和顺序，其内容、名称和身份由工具维护。

```json
{
  "leaderToken": "<组长凭证>",
  "items": [
    {"pageId": "whiteboard", "group": "设计方案", "order": 20},
    {"pageId": "order-architecture", "group": "设计方案", "order": 21}
  ]
}
```

## 页面接口

下面是一份可用的 `create-page` 请求。页面把标题写入文本节点，按钮跳转到团队成员。后续可以单独调用 `update-page-data` 更新标题。

```json
{
  "leaderToken": "<组长凭证>",
  "pageId": "delivery",
  "title": "交付说明",
  "group": "设计方案",
  "order": 22,
  "template": "html",
  "data": {"headline": "本次交付范围"},
  "html": "<h1 id='title'></h1><button id='team'>查看团队成员</button><script>document.getElementById('title').textContent = ANS.getData().headline; document.getElementById('team').onclick = () => ANS.openPage('members')</script>"
}
```

| 接口 | 用途 |
| --- | --- |
| `ANS.getData()` | 获取当前自定义页的 JSON 数据 |
| `ANS.getProject()` | 获取项目名称 |
| `ANS.getMembers()` | 获取可展示的成员目录 |
| `ANS.getModules(roleId)` | 查看模块目录，省略参数时列出所有组员的模块 |
| `ANS.getFeatures(roleId, moduleId)` | 按组员和模块筛选功能目录，可省略筛选参数 |
| `ANS.openPage(pageId, options)` | 请求切换到已登记页面，可附带定位参数 |

自定义 HTML 在隔离框架中运行。只通过 `ANS` 获取展示数据和发起页面跳转。不要依赖父页面 DOM、外部脚本、网络服务或直接文件写入。将动态内容写入 `textContent`，避免把未信任的数据拼接成 HTML。

## 文件与恢复

```text
docs/workspace/
├── index.html
├── menu.json
└── pages/<pageId>/
    ├── page.json
    ├── data.json
    └── index.html
```

`menu.json` 记录菜单和托管文件清单。`page.json` 保留页面定义及自定义 HTML 源，`data.json` 保存页面数据。各页的 `index.html` 是通往统一工作台的本地链接，避免重复存储整套项目快照，也让自定义 HTML 始终经工作台隔离后展示。

使用管理命令维护页面。若工具提示同名文件未受管理或内容被外部修改，先保留并核对现有文件，再恢复已知版本或通过管理命令重新录入。不要删除整份工作台来排错，自定义页面定义和数据也保存在其中。
