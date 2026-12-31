# 三端组件化壳层参考模板（大屏 / PC Web / 移动端）

按项目端类型选用以下壳层与布局规则，保持统一的 `data-region` / `data-module` / `data-sub` 语义锚点。

---

## 一、大屏端（LED Dashboard）

适用场景：超宽/16:9 数据可视化驾驶舱（固定设计稿尺寸等比缩放）。

### 顶层壳层结构（`DashboardShell`）

```html
<div class="stage-wrap">
  <main class="stage" id="stage">
    <div class="dashboard-shell screen-root">

      <!-- 1. 顶部全局导航栏：时钟天气 + 专题切换 + 标题 + 操作按钮全归顶栏 -->
      <header class="screen-header" data-region="header">
        <div class="screen-clock">...</div>
        <nav class="topic-nav">...</nav>
        <div class="brand-block">...</div>
        <div class="screen-meta">...</div>
      </header>

      <!-- 2. 地图与地图控件层：只含底图/遮罩/打点/图层控件，不含业务面板底图 -->
      <section class="map-layer" data-region="map-layer">
        <div class="map-stage" id="map-stage">...</div>
        <div class="map-controls">...</div>
      </section>

      <!-- 3. 中央顶部总体指标区（按需） -->
      <section class="screen-kpis" data-region="top-overview">...</section>

      <!-- 4. 多列业务面板层：每列自带背景切图，内部按 一级模块 → 二级子区块 嵌套 -->
      <div class="panels-layer" data-region="panels-layer">
        <aside class="panel-col panel-col--l1" data-col="l1">
          <img class="panel-col__bg" src="../assets/images/panel-bg.webp" alt="" aria-hidden="true">
          <section class="panel-module panel-module--fill" data-module="module-a">
            <header class="module-head level1-title">
              <h2 class="type-h1 text-primary">一级模块标题</h2>
              <button class="module-detail" type="button">详情</button>
            </header>
            <div class="module-body">
              <section class="module-sub" data-sub="sub-a1">
                <h3 class="level2-title">二级子标题</h3>
                <!-- 卡片 / 图表 / 列表 -->
              </section>
            </div>
          </section>
        </aside>
        <!-- l2 / r2 / r1 同构 -->
      </div>

      <!-- 5. 全局弹窗层 -->
      <div class="modal-layer" data-region="modal-layer">...</div>

    </div>
  </main>
</div>
```

### 大屏专属规则
- `.map-layer` / `.panels-layer` / `.modal-layer` 使用 `display: contents` 作为逻辑分组，不破坏既有 `z-index` 堆叠。
- `.panel-col` 设 `isolation: isolate;`，其内部 `.panel-col__bg` 设 `position: absolute; z-index: -1; pointer-events: none;`，右侧镜像列使用 `transform: scaleX(-1)` 复用同一张底图。
- CSS 文件按 `assets/css/<page>/layout.css` + `col-l1-*.css` / `col-l2-*.css` / `col-r2-*.css` / `col-r1-*.css` 拆分。

---

## 二、PC Web 端（中后台 / 业务工作台）

适用场景：SaaS 管理系统、运营中台、数据报表与表单工作台（桌面浏览器自适应）。

### 顶层壳层结构（`AppShell`）

```html
<div class="app-shell">

  <!-- 1. 顶部全局栏 -->
  <header class="app-header" data-region="header">
    <div class="app-brand">...</div>
    <div class="app-header__actions">...</div>
  </header>

  <div class="app-workspace">
    <!-- 2. 左侧导航栏 -->
    <aside class="app-sidebar" data-region="sidebar">
      <nav class="side-menu">...</nav>
    </aside>

    <!-- 3. 主内容工作区：纯 Flex / Grid 流式布局，禁止画布级绝对定位 -->
    <main class="app-main" data-region="main">
      <header class="page-head" data-module="page-header">...</header>

      <section class="panel-module filter-bar" data-module="filter-bar">...</section>

      <section class="panel-module kpi-grid" data-module="kpi-overview">
        <div class="module-body">...</div>
      </section>

      <section class="panel-module data-card" data-module="data-table">
        <header class="module-head">
          <h2 class="module-title">列表标题</h2>
          <div class="module-actions">...</div>
        </header>
        <div class="module-body">
          <section class="module-sub" data-sub="table-toolbar">...</section>
          <section class="module-sub" data-sub="table-content">...</section>
          <section class="module-sub" data-sub="table-pagination">...</section>
        </div>
      </section>
    </main>
  </div>

  <!-- 4. 抽屉与弹窗层 -->
  <div class="modal-layer" data-region="modal-layer">...</div>

</div>
```

### PC Web 专属规则
- 全程采用 `Flex / CSS Grid` + `gap` 控制间距，禁止用固定像素 `top / left` 堆叠业务区块。
- 卡片背景、边框、阴影统一定义在 `.panel-module` 自身，内部子区块仅负责自身内容排布。
- CSS 按 `assets/css/<page>/layout.css` + `mod-filter.css` / `mod-kpi.css` / `mod-table.css` / `mod-modal.css` 拆分。

---

## 三、移动端（H5 / App 高保真原型）

适用场景：375px / 390px 移动端页面、小程序、App 交互稿。

### 顶层壳层结构（`MobileShell`）

```html
<div class="mobile-shell">

  <!-- 1. 顶部导航栏（含安全区占位） -->
  <header class="mobile-header" data-region="header">
    <div class="nav-bar">...</div>
  </header>

  <!-- 2. 可滚动主体楼层流 -->
  <main class="mobile-body" data-region="main">
    <section class="panel-module floor-hero" data-module="hero-banner">
      <!-- 背景图/渐变内聚在 floor-hero 内 -->
      <div class="module-body">...</div>
    </section>

    <section class="panel-module floor-card" data-module="quick-entry">
      <header class="module-head">...</header>
      <div class="module-body">...</div>
    </section>

    <section class="panel-module floor-card" data-module="feed-list">
      <header class="module-head">...</header>
      <div class="module-body">
        <section class="module-sub" data-sub="list-tabs">...</section>
        <section class="module-sub" data-sub="list-items">...</section>
      </div>
    </section>
  </main>

  <!-- 3. 底部固定导航栏（按需） -->
  <footer class="mobile-tabbar" data-region="tabbar">...</footer>

  <!-- 4. 底部抽屉 / 弹层 / Toast 统一挂载区 -->
  <div class="popup-layer" data-region="modal-layer">...</div>

</div>
```

### 移动端专属规则
- 使用 `flex-direction: column; height: 100dvh;` 外壳，`.mobile-body` 设 `flex: 1; overflow-y: auto;`，头部与底部导航不遮挡内容。
- 每个楼层卡片（`.panel-module`）自带圆角、背景、内边距，禁止背景装饰跨楼层定位；吸底操作条与底部 Sheet 统一放进 `.popup-layer`。
- CSS 按 `assets/css/<page>/layout.css` + `floor-*.css` + `popup.css` 拆分。
