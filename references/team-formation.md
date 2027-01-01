# 组长人事与文档工具

从技能仓库执行。`--root` 指向要治理的项目，所有文件路径都相对这个根目录。使用 Python 3.10+，命令和请求文件用 UTF-8。以下命令不传 `--task`。

## 项目地图与审计

用户要求打开地图时，组长执行第一条命令。仅生成页面或进行只读检查时，分别使用后两条命令。

```sh
python scripts/task_ops.py --root . open-project-map
python scripts/task_ops.py --root . project-map
python scripts/task_ops.py --root . project-map --check
```

`open-project-map` 复用 `project-map` 的生成逻辑，随后将目标项目的 `docs/project-map.html` 交给系统默认浏览器。返回的 `url` 是本地文件链接，`opened` 表示浏览器是否接受打开请求。命令只接受可选的 `sourceRoots` 参数，不能指定网址、浏览器命令或其他文件。若浏览器不可用，地图仍可通过返回的链接打开。

点击模块行，按功能查看流程、[核心文件表](#功能点核心文件表)和所属模块的写集。在「文件归属」按路径反查负责组员、所属模块与所有关联功能。可从同一文件的不同入口回到对应流程。「模块写集」可按组员筛选，「审计结果」列出待处理问题。页面可离线打开并导出 JSON。内容未变时保留原文件，同名手写文件不会被覆盖。

只读结果的 `members[].modules[].writeSet` 逐模块列出文件。写集缺失、为空或包含无效路径时，审计报告 `invalid-write-set` 并标明组员和模块编号。该模块的写集在报告中显示为空，其他有效模块仍可核对。多个模块认领同一路径时，`duplicate-owner` 列出各自的组员和模块编号。存在上述问题的清单不能用于执行。

`project-map --check` 只在标准输出返回结构化数据。三种模式均无需凭证，不创建任务、不修改角色卡或源码。报告含名称、相对路径与分工信息，对外分享前请核对内容。

| 结果字段 | 含义 |
| --- | --- |
| `members[].modules[].features[].coreFiles` | 每个功能点通过校验的关键位置。含错误行时保留合法行，标记 `coreFilesInvalid` |
| `files[].owners` | 从模块写集取得的文件归属 |
| `files[].features` | 反向列出关联的组员、模块、功能、流程标识及各条职责。同一功能可有多个入口 |
| `summary.coveredFeatures` / `summary.features` | 核心文件表完整且格式有效的功能数 / 全部功能数，文件存在性另查 `files[].exists` |
| `summary.coreFiles` / `summary.coreRefs` | 去重后的核心文件路径数 / 有效关联行数。`summary.files` 仍按模块写集统计 |
| `issues` | 缺表的旧功能得到 `missing-core-files` 提醒。空表或格式错误报 `invalid-core-files`，无效行、危险路径、越界和重复分别报 `invalid-core-file`、`unsafe-core-file`、`outside-core-write-set`、`duplicate-core-file`。`coreRow` 从 1 开始 |

审计按登记表核对路径、存在性和归属。缺失文件和无归属的只读依赖会产生提醒。地图不会解析源代码推断调用关系或判断函数是否存在，改动前仍需核对实际入口。

- 在岗组员来自 `角色卡/`、`role-cards/` 和 `.ans/project.json` 中登记的本地卡片。内置组长单列，归档卡不参与分工。旧卡缺少模块时展示原有边界。单张卡损坏时保留其他可读数据。
- 以 `member.json` 为模块和功能点来源，使用 `boundary.md` 第 1 节检查写集。功能入口取自 `feature-map.md`，未找到链接时尝试该组员的 `docs/feature/<moduleId>/<featureId>.md`。入口链接不代表功能点独占该文件。
- 所有模块写集均纳入索引。另扫描存在的 `src/`、`scripts/`、`tests/` 及项目配置的 `sourceRoots`，用于识别尚未登记到模块的文件。通过 `--request -` 输入 `{"sourceRoots":["app","backend"]}` 可临时追加项目内目录。只收集文件名，跳过隐藏项、链接、`node_modules`、`__pycache__`、`vendor`、`venv`、`dist`、`build`、`target` 和 Python 字节码。没有纳入扫描的目录不作覆盖率判断。
- 返回 0 表示操作成功，可能仍有提醒。返回 1 表示审计发现重复归属、越界或失效清单等错误，仍会提供报告。`open-project-map` 此时也会尝试打开页面，查看 `opened` 可确认请求结果。返回 2 表示请求或写入被拒绝，或审计通过但无法启动浏览器（`open-failed`）。
- 地图是静态快照。变更后重新运行命令。跨任务占用另查 `check-conflicts`，执行权限另查 `preflight-role`，验收状态另查 `status`。

## 列出与初始化

```sh
python scripts/task_ops.py --root <项目目录> list-members
python scripts/task_ops.py --root <项目目录> init-team
```

先查已有分工。首次启用招募时由可信操作端执行一次 `init-team`，将返回的 `leaderToken` 私下交给组长，保存到安全的本地凭证存储。项目 `.ans/leader.json` 只保存摘要，重复初始化会被拒绝。不要将明文放到项目、对话、提交或共享日志。它独立于任务调度、组员指派和验收凭证。现有项目若只使用旧任务命令，无需初始化团队。

## 创建组员

由组长通过私密标准输入传入 JSON，`leaderToken` 使用上一步的实际值。静态示例中的占位符无法通过认证。

```sh
python scripts/task_ops.py --root <项目目录> create-member --request -
```

```json
{
  "leaderToken": "<组长凭证>",
  "member": {
    "roleId": "tickets",
    "roleName": "工单开发",
    "group": "客服组",
    "description": "维护工单草稿和发布流程。",
    "modules": [
      {
        "moduleId": "draft",
        "moduleName": "草稿",
        "description": "在提交之前保存和恢复工单内容。",
        "flowId": "FLOW-DRAFT",
        "flow": ["编辑工单", "保存草稿", "恢复编辑"],
        "writeSet": ["src/save.py", "src/load.py"],
        "features": [
          {
            "featureId": "save", "featureName": "保存草稿",
            "description": "保存当前输入，供下次打开时继续编辑。",
            "flowId": "FLOW-DRAFT-SAVE", "flow": ["读取输入", "写入草稿", "提示结果"],
            "coreFiles": [
              {"path":"src/save.py","type":"entry","symbol":"save_draft","purpose":"接收当前工单内容并保存草稿"},
              {"path":"src/save.py","type":"validation","symbol":"validate_draft","purpose":"校验草稿内容和工单编号"}
            ]
          },
          {
            "featureId": "load", "featureName": "打开草稿",
            "description": "把已保存的草稿恢复到编辑页。",
            "flowId": "FLOW-DRAFT-LOAD", "flow": ["选择草稿", "读取内容", "恢复编辑"],
            "coreFiles": [
              {"path":"src/load.py","type":"implementation","symbol":"load_draft","purpose":"按工单编号读取草稿"}
            ]
          }
        ]
      },
      {
        "moduleId": "publish",
        "moduleName": "发布",
        "description": "核对工单内容并提交工单。",
        "flowId": "FLOW-PUBLISH",
        "flow": ["确认内容", "提交工单", "查看结果"],
        "writeSet": ["src/post.py"],
        "features": [{
          "featureId": "post", "featureName": "提交工单",
          "description": "校验必填信息，提交后显示工单编号或失败原因。",
          "flowId": "FLOW-PUBLISH-POST", "flow": ["校验输入", "发送请求", "显示结果"],
          "coreFiles": [
            {"path":"src/post.py","type":"entry","symbol":"post_ticket","purpose":"提交工单并返回编号"},
            {"path":"src/load.py","type":"dependency","symbol":"load_draft","purpose":"读取草稿模块保存的内容"}
          ]
        }]
      }
    ]
  }
}
```

- `roleId` 是项目内稳定编号，`roleName` 必填。组员层的 `group` 与 `description` 可省略。模块编号在组员内唯一，功能点编号在模块内唯一。编号由字母、数字、汉字、下划线或短横线组成。
- 给模块和功能点分别写 `description`、`flowId` 和 `flow`。描述交代用途和结果，流程标识在项目内唯一，比较时忽略大小写。步骤按实际顺序排列，提供时至少两步。兼容旧清单，三项都未填写时仍可读取。补录时 `description` 与 `flowId` 须成对提供。
- 改名和移交时沿用流程标识。在项目地图中搜索 `FLOW-DRAFT-SAVE` 可直接定位到保存草稿。`check-conflicts` 与 `project-map --check` 会列出重复标识的所有归属。流程标识用于查找说明，不参与权限判断。
- 每个新组员至少一个模块，每个模块至少一个功能点和一个精确文件。文件可以尚未创建。禁止目录、通配符、越界路径和治理状态文件。一个文件只有一个所属模块。跨模块共享能力由指定模块维护，其他模块使用公开入口。
- 组长核对现有项目的自定义角色目录和配置。工具读取 `.ans/project.json` 的已登记路径，并扫描 `角色卡/`、`role-cards/` 中的卡片和第 1 节，拒绝重复编号、已有目标目录和文件归属冲突。
- 工具默认创建 `角色卡/tickets/`，只有英文角色目录时使用 `role-cards/tickets/`。生成卡片、清单、边界及 YAML、功能导航、功能说明、职责说明和备忘录。功能说明初始标为“计划中”。不创建业务源码，不改已有角色和执行配置，不启动代理。

## 功能点核心文件表

组长在 `member.json` 的每个功能点下维护 `coreFiles`。旧清单可缺省，工具仍可读写，地图会提醒补录。创建或变更功能时应给出非空数组。每一行记录一个对理解、修改或验证该功能有用的位置。

| 字段 | 如何填写 |
| --- | --- |
| `path` | 项目内的精确相对路径，使用 `/`。不能填写目录、通配符、符号链接、私有路径或治理状态文件。允许登记计划中新建的文件 |
| `type` | `entry` 入口、`implementation` 实现、`validation` 校验、`test` 测试、`doc` 文档、`config` 配置或 `dependency` 只读依赖 |
| `purpose` | 这个文件或函数在本功能内负责的具体工作 |
| `symbol` | 可选。填实际函数、类方法、页面元素或文档章节。整个文件都相关时可省略 |

同一功能可以引用一个文件中的不同函数，不能重复登记相同的路径和入口。文件路径比较时忽略大小写。多个功能共用一个文件时各自填写职责。除 `dependency` 外，路径必须精确出现在当前模块的 `writeSet` 中。`dependency` 只用于定位，不会增加写权限、改变归属或自动成为任务读集。

例如改动 `load_draft` 前，先从 `src/load.py` 反查“打开草稿”和“提交工单”。前者由草稿模块维护，后者只读依赖这个文件。要给“打开草稿”补表，可用 `update-feature --request -` 传入以下对象。

```json
{
  "leaderToken": "<组长凭证>",
  "roleId": "tickets", "moduleId": "draft", "featureId": "load",
  "coreFiles": [
    {"path":"src/load.py","type":"implementation","symbol":"load_draft","purpose":"读取指定工单的最新草稿"}
  ]
}
```

传入 `coreFiles` 会替换该功能的整张表，省略则保留。工具从清单生成 `feature-map.md` 中的核心文件表，手写说明请放在表格标记区域之外。新增实现文件时先核定模块写集，再登记到功能。移除写集文件前先修改相应功能引用。操作后重新执行 `project-map --check` 核对，再运行 `project-map` 刷新页面。

旧功能未填写 `coreFiles` 时，可以直接补表。如果已保存的表为空数组、含非法行或出现越界，严格校验会阻止人事变更。先用只读审计定位原始清单和行号，由组长按已核准的边界修复清单或恢复有效版本，再重新核对并同步导航。

## 人员与模块变更

使用 `python scripts/task_ops.py --root <项目目录> <命令> --request -`。下表列出业务字段。所有写命令都要在同一个 JSON 对象中带上 `leaderToken`。`list-members` 和 `check-conflicts` 只读，无需凭证。`init-team` 是一次性初始化入口。

| 命令 | 请求字段 | 结果 |
| --- | --- | --- |
| `update-member` | `roleId` 及需修改的 `roleName`、`description`、`group` | 稳定编号和目录不变，同步卡片与清单 |
| `remove-member` | `roleId` | 原地归档，退出名单和执行登记，保留所有材料 |
| `add-module` | `roleId`、完整 `module` | 增加模块及初始功能点 |
| `update-module` | `roleId`、`moduleId` 及要更新的 `moduleName`、`description`、`flowId`、`flow` 或完整 `writeSet` | 修改模块资料，只有传入写集时才替换文件列表 |
| `transfer-module` | `roleId`、`moduleId`、`toRoleId` | 同时更新双方清单、边界与导航，保留原文档 |
| `remove-module` | `roleId`、`moduleId` | 释放原写集，保留历史功能说明 |
| `add-feature` | `roleId`、`moduleId`、`feature` | 增加功能点，提供编号、名称、描述、流程标识、步骤和核心文件表 |
| `update-feature` | `roleId`、`moduleId`、`featureId` 及要更新的 `featureName`、`description`、`flowId`、`flow`、`coreFiles` | 保留未修改的字段，同步更新功能导航 |
| `remove-feature` | `roleId`、`moduleId`、`featureId` | 移出导航，保留原说明 |
| `check-conflicts` | 空对象，或完整候选 `member` | 比较现有边界、文件归属和在办写集，返回 `conflicts` |
| `write-leader-file` | `path`、`content` | 写入项目文档、组员工作说明或根目录基础文件 |
| `update-config` | `settings` | 合并允许的基础配置，保留其他设置 |

示例中每行分别交给对应命令，依次为调整写集、增加功能点、移交模块、更新并发上限和记录方案。移交前须已有接收组员 `orders`。

```jsonl
{"leaderToken":"<组长凭证>","roleId":"tickets","moduleId":"draft","writeSet":["src/save.py","src/load.py","src/discard.py"]}
{"leaderToken":"<组长凭证>","roleId":"tickets","moduleId":"draft","feature":{"featureId":"discard","featureName":"丢弃草稿","description":"确认后删除选中的草稿。","flowId":"FLOW-DRAFT-DISCARD","flow":["选择草稿","确认丢弃","删除草稿"],"coreFiles":[{"path":"src/discard.py","type":"entry","symbol":"discard_draft","purpose":"删除用户确认丢弃的草稿"}]}}
{"leaderToken":"<组长凭证>","roleId":"tickets","moduleId":"draft","toRoleId":"orders"}
{"leaderToken":"<组长凭证>","settings":{"maxConcurrentWorkers":3,"sourceRoots":["backend","frontend"]}}
{"leaderToken":"<组长凭证>","path":"docs/planning/draft.md","content":"# 草稿方案\n\n保存后可继续编辑。\n"}
```

新建组员同时生成 `changelog.md` 及 `docs/feature/`、`docs/design/`、`docs/change/`、`docs/fix/`。人事命令面向标准目录中有清单的组员。自定义目录和未迁移卡仍可查询、预检和按原配置执行。旧卡先按[兼容说明](role-card.md)迁移。归档卡保留 `archived.json`，不能重用旧目录接单。

每次变更前检查在办指派。需要转交时先停止相关指派，再检查并移交。组员至少保留一个模块，模块至少保留一个功能点。转移最后一个模块时先为原组员分配下一项工作，或先归档离岗组员再分配模块。组员公用说明和独立证据留在原目录，不随模块迁走。手写卡片首次转为工具管理时保留原始说明，已有功能正文、备忘录和报告不重置。

配置中已登记的姓名同步更新，旧授权只会收窄。新文件和转入模块不会自动加入执行者的 `writeFiles`。更改后重新审核并预检配置，使用新版本初始化任务。不能修改在办任务绑定的配置。修改独立验收卡后必须由可信端重新核准卡片与边界摘要。归档前须先由可信端解除验收登记。

## 组长可写范围

- 使用人事命令变更角色定义、边界、模块、功能导航和变更记录。附加角色说明可写到 `role-card.md` 末尾，身份和定义由 `update-member` 同步。
- `write-leader-file` 支持 `docs/`、标准角色目录中的 Markdown、纯文本、reStructuredText 和 AsciiDoc 文档，以及根目录 `README.md`、`.gitignore`。排期草案可放在 `docs/scheduling/plans/`，正式调度记录由任务工具生成。原始证据、验收记录、已归档资料和已有日期记录受保护。
- `update-config` 限定 `.ans/project.json` 中的 `maxConcurrentWorkers`、`designFiles` 和附加保护目录 `sourceRoots`。不接收执行命令、凭证、自动派发策略或自授权。新增保护目录不能撤销内置限制。基础配置不构成执行授权。
- 组长只能读取实现文件。`src/`、`scripts/`、`test/`、`tests/`、共享源码和构建脚本均禁止由组长写入。源码路径可以作为模块归属登记，实际文件只能由执行组员修改。工具只约束经它提交的请求，宿主需限制组长上下文的直接文件和命令权限。

## 进入任务

成功结果中的 `roleId` 是配置键。`role` 为 `roles.tickets` 的候选片段，按实际工作缩小 `writeFiles` 并补充 `operations`、`checks` 和派发策略。使用完整登记时把 `roleDefinition` 放入 `roleDefinitions.tickets`，补充 `apiSpec` 与 `apiSpecReason`。若需维护对外接口，在指定模块写集中列出组员根目录下的 `api-spec.md`，工具会同时生成初始文件。需要写功能说明时，将相应文档精确路径同时写进模块、角色边界、配置与本次任务，勿把整个角色目录交给执行者。

组长核对并按[任务工具规则](task-operations.md)取得配置审核、预检、验收标准和实施授权。`init` 计划中的一个节点示例如下。

```json
{
  "nodeId": "save-draft",
  "roleId": "tickets",
  "moduleId": "draft",
  "featureId": "save",
  "operation": "edit",
  "writeSet": ["src/save.py"],
  "checks": ["unit"],
  "dependsOn": []
}
```

成功的指派携带角色、模块、功能点的名称和编号以及本次文件写集。按 `roleId` [复用组员智能体](group-leadership.md#复用组员智能体)，同一组员的不同模块共用一条队列。旧卡接入与清单修订见[兼容说明](role-card.md#已有角色)。
