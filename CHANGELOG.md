# Changelog

## 2.5.0 — 2026-12-28

- 新增 [references/modern-web.md](references/modern-web.md)：关联 [GoogleChrome/modern-web-guidance](https://github.com/GoogleChrome/modern-web-guidance) 作为 Web 前端任务（HTML / CSS / 客户端 JS）的协同技能。调用本技能处理 Web 任务时，先检查 `modern-web-guidance` 是否已安装（未安装则优先按当前 Agent 对应方式代替用户安装），并遵守其 `search → retrieve` 主工作流、Baseline 兼容回退、框架适配规范、`legacy-scan` 使用边界及一句式归因约定；同时明确与 LeoForge Design 在审美、品牌与 CJK 排印硬约束上的权责边界。
- 更新 [SKILL.md](SKILL.md) 至 `2.5.0`，直连路由 `references/modern-web.md` 并新增“Web 实现 / 现代平台 API”按意图直达入口。
- 同步更新 [references/workflow.md](references/workflow.md)、[references/quality-gate.md](references/quality-gate.md)、[references/influences.md](references/influences.md)（登记 `GoogleChrome/modern-web-guidance` 来源与 Apache-2.0 / CC-BY-4.0 许可）、[README.md](README.md)、`scripts/validate.py` 与 `tests/test_validate.py`。

## 2.4.0 — 2026-12-25

- 扩展 [references/micro-craft.md](references/micro-craft.md)：新增“高频‘点击后半秒’因果特效与异步交接”（第 4.2 节）并强化原子组件微状态，纳入跨技术栈的**逐位滚轮数字（Digit-by-Digit Number Roll）**、**数据变更瞬时闪回（Value Flash）**、**长按蓄力防误触（Hold-to-Confirm，含漂移取消/失焦复位/吞点击/键盘等价）**、**原地锁宽换态标签与状态驱动 SVG 图标（Status Tag / Copy / Icon Morph）**、**步进器边界墙与刻度磁吸（Limit Wall & Detents）**、**Switch 拖拽速度甩动**以及**骨架屏/低清模糊渐进/恒速流式微光无跳动交接**。
- 扩展 [references/motion.md](references/motion.md)：在第 5 节补充**纯 CSS `linear()` 弹簧近似曲线**（面向零依赖预览沙箱与无 JS 库离散过渡，明确禁止替代可中断拖拽手势并强制显式 `prefers-reduced-motion` 覆写）；在第 8 节补充**View Transitions 触发点圆形扩散主题切换**及视口百分比坐标规范（规避 Windows 150% 等分数 DPI 缩放屏定位偏移）。
- 更新 [SKILL.md](SKILL.md) 至 `2.4.0`，同步更新 [references/quality-gate.md](references/quality-gate.md) 微工艺与动效验收清单、[references/influences.md](references/influences.md) 来源台账与取舍（登记 `interior`、`NumberFlow`、`lucide-animated`、`tailwindcss-motion`、`Magic UI` 五项 MIT 源及明确拒绝项）及 [README.md](README.md)。

## 2.3.0 — 2026-12-25

- 新增 [references/micro-craft.md](references/micro-craft.md)：建立 L3 精工简约与组件微观工艺体系（“100% 平静、200% 精工”），覆盖同心圆角定律（`R_in = max(0, R_out - padding)`）、光学内边距与缩放无关共享滑块定位、标题呼吸比、OKLCH 有色中性灰与暗色三阶明度+顶光折射、七类原子组件微状态与四大经 Playwright 实证的高阶微交互（Switch 按压轴向拉伸、Tooltip 组内预热机制、Toast 景深堆叠与展开、Popover 来源锚定与退出快于入场），以及无品牌绑定的四大前沿材质语法坐标系（光学透射 / 色调纸面 / 精密数字光影 / 建筑与硬件触觉）。
- 更新 [SKILL.md](SKILL.md) 至 `2.3.0`，显式直连路由 `micro-craft.md` 并新增“精工微细节”按意图直达入口；同步更新 [references/motion.md](references/motion.md)、[references/preview-workflow.md](references/preview-workflow.md)、[references/quality-gate.md](references/quality-gate.md) 与 [references/influences.md](references/influences.md)，纳入 175%–200% 组件微距实拍自审与无品牌绑定的材质语法取舍。
- 扩展可选辅助脚本 `scripts/preview_kit.py`：在 Playwright DOM 探针中增加 `microCraft` 非阻断诊断（自动检测嵌套同心圆角误差、区块标题呼吸比、链接下划线偏移与表格 `tabular-nums`）；脚手架生成页同步补齐 `::selection`、`caret-color`、柔和下划线偏移、同心圆角与 0px Grid 锁宽 Loading 按钮标本；更新 `scripts/validate.py`、`README.md` 及回归测试。

## 2.2.0 — 2026-12-25

- 新增 [references/preview-workflow.md](references/preview-workflow.md)：建立“先预览再实施（Preview-Before-Implementation）”五步闭环与 Playwright MCP 实机预检协议（含短生命周期 `127.0.0.1` 回环托管以规避 `file://` 拦截、路径隔离与清理、0 Console Error 门禁、标准化 DOM/CJK/WCAG 2.2 探针、多视口与亮/暗/高对比/减少运动仿真矩阵、优雅降级及与外部检索技能的主从协同边界）。
- 新增 [references/data-viz.md](references/data-viz.md)：覆盖图表按数据关系选型与反例、SVG/Canvas/聚合量级降级阈值、实时流式暂停、图表无障碍回退，以及 Web 地图硬约束（瓦片归属首屏可见、分级填色归一化比率、感知均匀色带、防 XSS 弹窗文本、点聚合/矢量瓦片、键盘非拖拽导航与相机减少运动）。
- 融合并改写 `ui-ux-pro-max`（MIT）的高价值交互与无障碍机制：在 [references/workflow.md](references/workflow.md) 与 [references/quality-gate.md](references/quality-gate.md) 补齐 WCAG 2.2 AA/AAA 分层边界（焦点不被遮挡、拖拽单指针替代、Web 24px vs iOS 44pt / Android 48dp 目标尺寸分流、可访问认证不阻粘贴）、CJK/IME 合成输入安全（`isComposing` / `keyCode 229`）、高韧性表单与弹窗焦点闭环、紧凑控件与长 token 防爆、W3C DTCG Token 导出、三轴调性与冲突护栏及 Master + Page Override 非破坏持久化；在 [references/visual-system.md](references/visual-system.md) 补充图标语境语义三分法与亮暗双主题独立校验；在 [references/motion.md](references/motion.md) 补充常驻/加载/轮播动效的离屏与隐藏页暂停护栏。
- 更新 [SKILL.md](SKILL.md) 至 `2.2.0`，显式直连路由 `data-viz.md` 与 `preview-workflow.md` 并补充按意图直达入口；更新 [references/influences.md](references/influences.md) 来源台账与源间取舍，明确拒绝行业刻板色板查表与弱 CJK 模板预览页。
- 新增可选零依赖辅助脚本 `scripts/preview_kit.py`（提供 `probe`、`compile-tokens` 与 `scaffold` 三个子命令）及对应回归测试 `tests/test_preview_kit.py`，同时保持仅安装 `SKILL.md` 与 `references/` 即可零依赖独立运行。

## 2.1.0 — 2026-12-24

- 新增 [references/motion.md](references/motion.md)：motion thesis、即时响应、1:1 拖拽与抓取偏移、指针捕获、可中断与速度交接、弹簧参数、固定过渡时长与 hover 稳定、动量投影与吸附、橡皮筋、空间一致性、材质深度、多模态反馈与减少运动等价替代。
- 新增 [references/copy.md](references/copy.md)：按状态的消息层级、操作与命名、CTA 与结果全流程同名、表单、错误/权限/恢复、加载/空态/成功、帮助与链接、语气术语本地化与逐屏文案验收。
- 新增 [references/visuals.md](references/visuals.md)：是否需要图像的判断、场景句、提示词结构、真实/生成素材来源、2x 与 alt、遮罩与静态回退及实机落位验收。
- 在 [SKILL.md](SKILL.md) 中显式直连路由全部参考文件（含 `typography.md`），补充按意图直达表、注意力预算、brief 主权、责任与熟悉感原则，并收紧暖纸主题档案的显式选择条件。
- 统一排版单一事实源：[references/typography.md](references/typography.md) 独占字号、行高、字距、行宽与字重硬数字；[references/visual-system.md](references/visual-system.md) 与 [references/product-patterns.md](references/product-patterns.md) 改为引用而不重复漂移数字。中文一律禁止负字距（纯拉丁展示文字可经确认后局部豁免），明确拉丁展示例外与光学尺寸。
- [references/workflow.md](references/workflow.md) 增加五句 Direction 卡、写码前紧凑计划与两遍复审门（含相似 prompt 自测与修订留痕）、轻量新世界派生程序、去模板九轮顺序、重设计保留项与韧性契约。
- [references/product-patterns.md](references/product-patterns.md) 增加五种模式的“世界可占用层 / 平台惯例层 / 渲染自检”权限表。
- [references/quality-gate.md](references/quality-gate.md) 接入注意力预算验收、当代版式/动效/五类外观反默认清单（保留 brief 优先）、逐屏文案验收、可复现手势与动效动作、计划门核查、P0–P3 严重度、认知负荷与 persona 走查；明确静态脚本可选。
- [references/influences.md](references/influences.md) 重建为可核验来源台账：点名 Apple 社区技能属性、Impeccable 4.13.20、Anthropic 官方 `frontend-design` 41bbe19 与历史版 007561、Unslop commit 与许可，并登记源间冲突取舍。
- [references/brand-profile.md](references/brand-profile.md) 校准为“暖纸主题示范，非外部认证品牌资产”，注明其接近当前官方 `frontend-design` 的暖奶油/衬线/陶土默认 tell。
- 修正静态脚本与规则的负字距阈值一致性；修复 `check_typography.py` 的 `_mask()` 将已编译正则与 `flags` 同传 `re.sub` 导致检查崩溃的原生 bug；`audit_typography.py` 增加眉标/全大写宽字距、装饰编号与重复淡入上滑的非阻断提示；补齐 `LICENSE`（Apache-2.0）以及校验器、排版检查脚本测试和 README/维护文档。

## 2.0.1 — 2026-12-24

- 增加 [references/typography.md](references/typography.md) 与 CJK 字体栈、字号、字距、行高硬约束及 `lang`、全角标点、Web 字体授权规则。
- 增加 `scripts/check_typography.py`、`scripts/audit_typography.py` 与反 AI 卡片套娃（圆角+左粗彩条、圆角虚线套娃）的静态检查。
- `metadata.version` 升至 2.0.1，但当时漏补 `CHANGELOG` 与 `SKILL.md` 对 `typography.md` 的直接路由，导致发布校验失败；本版本一并补齐历史记录与入口路由。

## 2.0.0 — 2026-12-24

- 首次公开仓库版本。
- 将核心改为行业、项目、品牌与技术栈无关的设计决策方法。
- 将原先的品牌视觉值迁移至独立、显式选择的品牌档案；默认不加载。
- 按任务表面区分设计策略，补充产品推导方向和反过拟合验收。
- 添加无外部依赖的结构校验、回归测试、GitHub Actions 与维护说明。

## 1.0.0 — 本地原型阶段

完成初版设计方法与品牌视觉实验。此版本没有作为公开 Git 版本发布，2.0.0 为首个仓库版本。
