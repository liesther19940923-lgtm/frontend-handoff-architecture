---
name: frontend-handoff-architecture
description: >-
  Guides authoring and refactoring static HTML/CSS/JS design prototypes (LED dashboards,
  PC Web apps, and mobile H5/App pages) into clean, React/Vue-ready componentized
  source code. Use when building new high-fidelity HTML prototypes intended for frontend
  engineering handoff, or when refactoring existing prototypes so DOM grouping, panel
  backgrounds, modular CSS files, modal layers, and component documentation map 1:1 to
  modern frontend component trees without visual drift.
---

# 前端可直译的组件化静态源码规范（大屏 / PC / 移动端通用）

本 Skill 用于让静态 HTML/CSS/JS 设计稿源码与 React / Vue 等现代组件化框架保持 **1:1 的结构映射**，消除“画布全局绝对定位拼图”“背景图与内容分家”“单文件数千行内联 CSS”等交接痛点，同时确保视觉像素与交互逻辑零偏差。

---

## 核心铁律（全端通用）

1. **所见即所组（背景与装饰内聚）**
   - 任何列容器、卡片、楼层的背景切图、边框、角标、底纹、发光层，都**必须放在该容器内部**（作为首节点如 `<img class="panel-col__bg">` 或 `::before / ::after`），使用相对于本容器的定位。
   - **严禁**把背景图丢在地图层或页面根节点，再靠另一套全局 `position: absolute` 坐标与内容强行对齐。
2. **顶层分区 + 三层业务成组**
   - 页面根节点下只允许清晰的顶层区域（标注 `data-region`），例如 `header`、`main / panels-layer`、`modal-layer`。
   - 业务内容区严格遵循 **容器 → 一级模块 → 二级子区块** 三层嵌套：
     - 一级模块：`<section class="panel-module" data-module="<name>">`（内部固定拆为 `.module-head` 与 `.module-body`）
     - 二级子区块：`<section class="module-sub" data-sub="<name>">`（标题、操作控件、图表/列表闭环在同一节点内）
   - 弹窗、抽屉、底部 Sheet、Toast 等浮层**统一收归 `ModalLayer / PopupLayer`**，不散落在业务模块内部。
3. **样式模块化（零大段内联 `<style>`）**
   - HTML 文件只保留语义化结构，**禁止**出现超过 50 行的内联 `<style>`。
   - CSS 严格分层：
     - 全局层：`tokens.css`（设计变量）→ `base.css` → `components.css`（原子字阶/语义色/公共控件）
     - 页面模块层：`assets/css/<page>/layout.css`（壳层与分区布局）+ 按列或按功能拆分的独立样式文件（如 `col-*.css` / `mod-*.css`），方便前端直接改造成 CSS Modules 或 Scoped CSS。
   - 抽离样式到子目录时，必须同步修正 CSS 内的相对资源路径 `url(...)`。
4. **严格按端选壳，不混用布局范式**
   - 根据项目端类型，加载并遵循 [platform-shells.md](./references/platform-shells.md) 中对应的壳层模板：
     - **大屏（LED）**：`DashboardShell`（等比缩放舞台 + 地图层 + 多列内置底图 + 弹窗层）
     - **PC Web**：`AppShell`（顶栏 + 侧栏 + 流式 `Flex/Grid` 主工作区 + 抽屉/弹窗层，**禁止全页绝对定位**）
     - **移动端（H5 / App）**：`MobileShell`（顶部导航 + 安全区单列流式楼层 + 底部 TabBar + 底部弹窗层）
5. **改造旧稿时保交互、去冗余**
   - 重构已有原型时，先盘点全部 JS 使用的选择器（`id`、`class`、`data-*`）和动态拼接的资源路径（如地图瓦片、弹窗切图、视频），保留或同步更新钩子，确保零交互回归。
   - 独立输出单页/模块源码包时，清理已废弃的死 CSS 与其他页面无关的资源文件。
6. **随包交付组件映射说明（`README.md`）**
   - 每个交付包根目录必须附带 `README.md`，写明：目录结构、本地预览命令、顶层区域与三层模块的 **HTML → React/Vue 组件对照表**，以及特殊视觉参数（如底图 `opacity`、镜像规则、Token 文件位置）。

---

## 标准执行步骤

### 第 1 步：盘点结构与依赖（新建可跳过旧稿排查）
- 梳理页面所有业务模块、二级子区块、交互弹窗、外链 CSS/JS 与静态资源（含 JS 内动态拼接的图片/字体/瓦片/视频路径）。
- 若为改造已有 HTML：记录所有被 JS 查询的 `id / class / data-*`，避免重命名破坏交互。

### 第 2 步：按端搭建壳层与三层分组 DOM
- 阅读 [platform-shells.md](./references/platform-shells.md)，选择大屏 / PC / 移动端对应壳层。
- 按语义锚点组织 HTML（改造旧稿时用明确标签锚点切分，**不要依赖脆弱的硬编码行号**）。
- 确保所有背景切图与装饰已迁入所属容器，弹窗全部归口 `modal-layer`。

### 第 3 步：拆分模块化 CSS 与精简资源
- 将页面样式拆入 `assets/css/<page>/layout.css` 与各模块 CSS 文件，所有颜色/字号/圆角优先走 `tokens.css` 变量。
- 若导出独立源码包，仅保留当前页面实际依赖的样式、脚本、图片、字体与媒体文件，并生成 `README.md`。

### 第 4 步：执行结构与资源自动校验
运行自带校验脚本 [validate_structure.py](./scripts/validate_structure.py)（位于本 Skill 目录的 `scripts/` 下），确保 HTML 标签闭合 0 错误、CSS 括号 0 失衡、无大段内联 `<style>`、本地相对资源 0 缺失：

```bash
python3 ~/.gemini/config/skills/frontend-handoff-architecture/scripts/validate_structure.py <项目根目录或HTML路径>
```

### 第 5 步：浏览器视觉与交互核验
- 启动本地静态服务在浏览器打开目标页（改造旧稿时与原版同分辨率截屏对比像素一致性）。
- 确认控制台 `0` 报错、网络请求 `0` 失败（含动态打开的弹窗图片），并实测核心交互（Tab 切换、下拉/图层、弹窗开合）。
