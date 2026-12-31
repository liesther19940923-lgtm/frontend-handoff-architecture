# 前端交付架构 Skill

**frontend-handoff-architecture** 帮助 AI 在新建或重构静态 HTML 原型时，按前端组件边界组织 HTML、CSS 和资源，让开发者接手后更容易拆成 React 或 Vue 组件。

[下载完整 ZIP](https://github.com/liesther19940923-lgtm/frontend-handoff-architecture/archive/refs/heads/main.zip) · [阅读 Skill](SKILL.md) · [查看三端模板](references/platform-shells.md) · [查看校验脚本](scripts/validate_structure.py)

## 适合哪些项目

| 场景 | 布局模板 | 交付重点 |
| --- | --- | --- |
| LED 大屏、数据驾驶舱 | `DashboardShell` | 等比缩放，地图与业务面板分层，每列管理自己的底图 |
| PC 后台、业务工作台 | `AppShell` | 顶栏、侧栏和自适应工作区，表格、筛选区与抽屉分别组织 |
| 移动端 H5、App 原型 | `MobileShell` | 安全区、滚动内容、底部导航与弹层，卡片按功能分组 |

例如，一张带底图、标题和折线图的指标卡，可以把三者放在同一个模块里。开发者移动这张卡时，底图跟着内容走。交付时再用一张对照表写清各个 HTML 区块对应的组件、样式文件和资源。

## 安装与使用

1. 下载并解压 ZIP，把解压出的 `frontend-handoff-architecture-main` 文件夹改名为 `frontend-handoff-architecture`。
2. 使用支持 `SKILL.md` 的工具时，把整个文件夹放进该工具的技能目录。保留 `references/` 和 `scripts/`，确保 `SKILL.md` 直接位于技能文件夹内。
3. 也可以直接把整个文件夹放进项目，告诉 AI 读取其中的 `SKILL.md`，再提供原型源码、目标平台和需要保留的交互。

### 示例一 · 重构已有大屏

> 使用 frontend-handoff-architecture 检查这份大屏源码。先列出哪些背景图与内容分离，再按列和模块拆分 DOM 与 CSS。保留地图、图层切换和弹窗交互，在副本上修改，输出改造前后截图及组件对照表。

### 示例二 · 新建移动端原型

> 使用 frontend-handoff-architecture 的移动端模板搭建任务列表、详情和提交表单。请分开组织公共样式与页面样式，检查吸底按钮是否遮挡内容，并交付源码、预览说明和 Vue 组件映射表。

## 单独运行校验脚本

需要 Python 3，无需安装第三方库。在解压后的 Skill 目录打开终端，把下方路径换成待检查项目的实际路径。

```sh
# 递归检查项目中的 HTML 和 CSS
python3 scripts/validate_structure.py "../my-project"

# 只检查一个 HTML 文件
python3 scripts/validate_structure.py "../my-project/index.html"
```

- **错误**包括标签不匹配、CSS 花括号数量不一致，以及部分本地资源引用缺失。发现错误时退出码为 `1`。
- **告警**包括超过 50 行的内联样式、缺少 `data-region` 或 `data-module`。仅有告警时退出码为 `0`。
- 检查单个 HTML 时，脚本不会继续解析外链 CSS。要检查样式表里的图片和字体路径，请传入项目目录。

脚本只做静态检查。请确认输出列出了目标文件，再用浏览器核对视觉效果、动态资源和交互流程。Skill 指导生成组件化静态源码及映射文档，脚本本身不会生成 React 或 Vue 工程。
