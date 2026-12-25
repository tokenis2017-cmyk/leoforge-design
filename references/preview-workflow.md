# 先预览再实施（Preview-Before-Implementation）与 Playwright 实机协议

写生产框架代码前，先用零依赖单文件预览沙箱把真实首屏、语义 Token 与关键交互态渲染到真实浏览器中验收；确认视觉与实机探针全部通过后，再锁定契约并按项目既有技术栈实施。目标是在“改动成本最低、返工最快”的阶段暴露字体回退、暗色对比失效、窄屏溢出与模板化外观，而不是在业务工程里反复折腾样式。

本协议对工具做**优雅降级**：若当前环境没有 Playwright MCP 或无法启动本地回环服务，不擅自安装浏览器或第三方 CLI，直接走常规实机渲染检查并在报告中标明“未执行 Playwright 预检”。

## 1. 适用范围与豁免

- **推荐走完整预览门**：全新界面、大规模重设计、多方向视觉比选、复杂监控/数据看板、需要亮暗双主题或高强度动效/排版改造的任务。
- **豁免条件**：局部缺陷修复、文案微调、已有设计系统下的小范围样式精修，直接修改并在真实应用页面做前后对照，不强制先搭独立预览页。

## 2. 五步闭环

### 步骤 1 · 方向、调性与 Token 草案（Plan Gate）

先完成 [workflow.md](workflow.md) 的五句 Direction 卡、紧凑计划与相似 prompt 反事实自测，同时确定：

- **三轴调性（Design Dials，1–10 连续参考）**：
  - **结构变化度（Variance）**：1–3 对称收敛 / 4–7 现代平衡 / 8–10 大胆非对称（须受 [product-patterns.md](product-patterns.md) 模式权限约束）。
  - **动效强度（Motion）**：1–3 微交互因果反馈 / 4–7 标准状态连续性 / 8–10 含明确焦点时刻的编排（仍遵守 [motion.md](motion.md) 一屏至多一个非触发编排时刻）。
  - **信息密度（Density）**：1–3 宽松叙事 / 4–7 标准 / 8–10 高密作业与监控。
  - **自动冲突护栏**：当 Density `>=7` 或任务属于后台、运维、调度、ERP、监控等内部工作台时，默认采用应用壳层（导航 + 筛选/状态 + 主数据/工作区 + 详情）而非营销着陆页骨架，并默认排斥大面积高模糊毛玻璃材质，优先清晰实色层级与锐利边界。
- **语义 Token 草案**：按 `primitive → semantic → component` 规划亮/暗成对角色（画布、面板、主/次文字、边框、聚焦环、强调/主操作及对应 `on-*` 前景色、危急/警告/成功状态），可输出为标准 W3C DTCG JSON（`$schema` / `$value` / `$type`）与 `:root` CSS 自定义属性，方便后续直接导入生产工程。

### 步骤 2 · 生成零依赖预览沙箱（Preview Sandbox）

不改动生产源码，不安装额外依赖；在隔离目录（如对话临时工作区或项目内 `.design-preview/`，确认后清理或忽略）写入单文件自包含 HTML（多方向比选时可建 2–3 个文件或同页切换）：

1. **真实业务首屏原型（必选）**：承载本产品真实的任务结构、真实文案（示例数据明确标注）、选定世界与 signature 动作；**不要只画“色卡 + 通用按钮”的空壳展示页**。
2. **Token 与关键状态标本（推荐作为第二标签页或下半区）**：同页展示语义色块与实时对比度、目标语言字阶标本、按钮/输入/表单校验错误/加载/空态/弹窗焦点标本，便于一眼核对设计契约。
3. **沙箱工程卫生**：
   - 显式声明正确的 `<html lang="...">` 与 `dir`（中文默认 `zh-CN` / `zh-Hans` / `zh-TW`），含完整拉丁前置 + 跨平台 CJK 字体栈与独立等宽字体栈（遵循 [typography.md](typography.md)）。
   - 加入 `<link rel="icon" href="data:,">`，消除本地静态服务默认的 `favicon.ico` 404 噪音，使 `0 console errors` 成为可信门禁。
   - 同时实现 `@media (prefers-color-scheme: dark)`、`@media (prefers-contrast: more)` 与 `@media (prefers-reduced-motion: reduce)`（若产品支持对应模式），暗色模式单独校准前景色与边框，不直接复用亮色数值。

可选辅助脚本：若本机保留了仓库 `scripts/`，可用 `python scripts/preview_kit.py scaffold --title "<标题>" --out <目录>` 生成遵守 CJK 字体栈、无 404 favicon、含亮暗/高对比/减少运动骨架与 W3C DTCG Token 模板的起始沙箱；没有脚本时直接手写同等结构的 HTML 即可。

### 步骤 3 · Playwright 实机预检与视觉自审（Pre-Flight Gate）

环境具备 Playwright MCP（`browser_navigate`、`browser_resize`、`browser_emulate_media`、`browser_evaluate`、`browser_snapshot`、`browser_take_screenshot`、`browser_console_messages`、`browser_close`）时按以下协议执行：

1. **短生命周期本机回环托管（规避 `file://` 拦截）**：
   - 多数 Playwright MCP 安全策略会阻断直接访问 `file:///` 路径；统一使用系统自带 Python 在本机回环地址启动临时静态服务：`python -m http.server <空闲端口> --bind 127.0.0.1 --directory <预览目录>`，打开 `http://127.0.0.1:<端口>/<文件名>.html`。
   - 预检结束后必须调用 `browser_close` 并立即终止临时 HTTP 服务，不遗留常驻端口。
2. **工作区与截图路径隔离**：
   - 部分 Playwright MCP 会将截图路径收敛为相对路径并写入主工作区，同时生成 `.playwright-mcp/` 日志目录。若当前会话绑定了独立临时目录，优先将预览与截图放在临时区；若仅绑定业务代码仓库，将预览文件收口到 `.design-preview/`，确认后清理未入库的截图与 `.playwright-mcp/` 缓存，不污染 Git 状态。
3. **运行自动化 DOM 探针（`browser_evaluate`）**：
   - 一次探测至少返回以下实机指标（可用 `python scripts/preview_kit.py probe` 直接输出标准探针函数，或手写等价脚本）：
     - `lang` / `dir` 声明与可见性；
     - `document.fonts` 加载态与关键节点计算 `fontFamily`（核对是否命中预期字体、排查 Windows 回退点阵宋体）；
     - 中文硬约束实时扫描（含内联 SVG `<text>`）：可见中文节点字号不得低于 `13px`（次要元信息 `>=12px`）、零负 `letter-spacing`、零 `italic/oblique`、正文行高 `>=1.5`；
     - 布局溢出：`document.documentElement.scrollWidth <= window.innerWidth`；
     - WCAG 2.2 交互与可访问基线：Web 指针目标 `>=24×24 CSS px`（移动端窄屏核对触控目标 `>=44px`）、无空白可访问名按钮、表单输入框均有关联 `label`、非装饰图均有 `alt`、`scroll-padding-top` 与可见 `:focus-visible`；
     - 关键元素实测计算色对比度（正文/按钮 `>=4.5:1`，大文本/关键边界 `>=3:1`）；
     - **L3 组件微工艺诊断（非阻断提示，配合 [micro-craft.md](micro-craft.md)）**：嵌套圆角同心误差（`R_in` vs `R_out - padding`）、区块标题呼吸比（`margin-top > margin-bottom`）、按钮 Loading / 状态切换零位移（`0px`）、浏览器默认表面接管（`::selection` / 链接 `text-underline-offset` / 表格 `tabular-nums`）；
     - 控制台错误与警告：`browser_console_messages(level="warning")` 目标 `0 errors`。
4. **多视口、多媒体与 200% 微距仿真矩阵截图**：
   - **桌面主屏**（如 `1440×900`）：亮色 + 暗色（`browser_emulate_media(colorScheme="dark")`），分别跑探针验证暗色对比与表面明度阶梯不掉线；
   - **移动窄屏**（如 `375×812`）：核对无横向滚动、关键操作首屏可达、触控目标足够；
   - **辅助偏好仿真**：`browser_emulate_media(reducedMotion="reduce", contrast="more")` 验证动效降级与高对比边界；
   - **关键交互与 175%–200% 组件微距特写**：实际点击主按钮 Loading、切换分段器、触发表单校验错误、悬停/聚焦 Tooltip 与 Toast 栈、按 `Esc` 核对弹窗还焦；并用 `browser_take_screenshot(target=..., scale="device")` 对核心组件区做高清微距特写，检查同心圆角、光学内边距、暗色顶光细线与中文锐度。
5. **Agent 先看图自修再交付**：读取截出的真实 PNG，对照 [quality-gate.md](quality-gate.md) 的注意力预算、反默认清单与中文排版观感；把探针或肉眼发现的问题在沙箱内直接改完并复拍，**不要把未自审的半成品截图直接抛给用户**。

### 步骤 4 · 用户预览确认与契约锁定（Approval & Lock）

- 向用户呈现关键实机截图（在支持内联可视化的聊天环境中可直接呈现多态对比图）、探针体检结果与关键取舍（如备选方向差异）。
- 获得用户确认（或按反馈在沙箱中快速二轮迭代）后，将批准后的视觉、交互与 Token 锁定进项目设计源：
  - 单页/小型项目写入 `DESIGN.md` 或团队既有规范文件；
  - 多页/持续演进项目推荐 **Master + Page Override** 结构：`design-system/<project-slug>/MASTER.md`（全局唯一事实源）、`tokens.json`（W3C DTCG） / `tokens.css`（可选），以及 `design-system/<project-slug>/pages/<page>.md`（仅记录该页相对 Master 的差异覆盖）。
  - **既有决策保护**：若 `MASTER.md` 或已有设计源已存在，**先读取、默认不覆盖**，不得静默抹掉团队先前确认的视觉或业务决定；只有在用户明确授权重写时才更新。

### 步骤 5 · 生产实施与回归对照（Implementation & Diff Gate）

- 基于已批准的预览契约与项目既有技术栈、组件库及业务数据接口编写生产代码；严格保留批准后的色彩角色、字阶、布局结构、注意力焦点与交互语法，不擅自回退为通用模板样式。
- 生产页面构建完成后，复用步骤 3 的同一套 Playwright 视口矩阵、媒体仿真与 DOM 探针验收生产构建，核对：
  - 与已批准预览之间无意外视觉漂移、字体回退或对比度退化；
  - 真实接口状态（加载、五类空态、表单错误与 IME 提交、权限、断网恢复）与控制台 0 报错全部通过；
  - 仍未验证的真机手势、读屏或弱网项如实列为“未验证”。

## 3. 与 `ui-ux-pro-max` 等外部检索技能的可选协同

`leoforge-design` 无需任何外部技能即可完整运行。如果当前环境同时安装了 `ui-ux-pro-max`，可按需把它当作**只读参考索引**，但保持明确主从边界：

- **可借用**：23 种具体技术栈的框架陷阱检索（`--stack`）、补充图表/图标/RTL 兼容参考（`--domain chart|icons|style --rtl`）。
- **必须由 LeoForge 裁决与覆写**：
  - 不直接采用行业查表色板（须过五句 Direction 与相似 prompt 反事实自测，并检查亮暗对比度）；
  - 不照搬其默认 `preview.html`（须改用本产品真实布局、真实中文文案与 [typography.md](typography.md) 字体栈，清除无功能眉标与全员圆角卡片套路）；
  - 不盲目引入 GSAP 滚动逐块揭示（动效决策以 [motion.md](motion.md) 为准）。
