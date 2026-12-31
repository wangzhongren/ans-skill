# 打开项目地图

`FLOW-MAP-OPEN` 组长在用户要求查看项目地图时刷新本地快照，并请求系统默认浏览器打开。以当前项目为例，在技能目录执行

```sh
python scripts/task_ops.py --root . open-project-map
```

```mermaid
flowchart TD
    A[指定项目目录] --> B[审计分工并刷新地图]
    B --> C{能安全生成页面吗}
    C -->|否| D[返回拒绝原因并停止]
    C -->|是| E[将本地链接交给默认浏览器]
    E --> F{浏览器接受请求吗}
    F -->|是| G[返回打开状态和审计摘要]
    F -->|否| H[保留页面并返回本地链接]
```

工具只打开项目内的 `docs/project-map.html`。同名手写文件不会被打开或覆盖。`opened` 记录浏览器是否接受请求，`summary` 单独记录审计结果。即使审计发现问题，也可以打开页面定位原因。

详见[组长命令与返回值](../../../../../references/team-formation.md#项目地图与审计)、[浏览地图](explore.md)、[实现](../../../../../scripts/project_map.py)和[回归测试](../../../../../scripts/tests/test_project_map.py)。
