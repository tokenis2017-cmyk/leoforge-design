---
name: leoforge-design
description: Design, critique, refine, and implement distinctive, usable interfaces by deriving a coherent visual language from the actual product, audience, content, platform, and task. Use for UI/UX, interaction, responsive layout, visual systems, app and website design, or eliminating generic AI-generated patterns. No default palette, brand, industry, typography, layout, or technology stack. Not for backend-only tasks.
metadata:
  version: "2.5.0"
---

# LeoForge Design · 设计决策方法

**设计不是一种固定的长相，而是一组有依据的选择。** 本技能的名称代表方法，不代表视觉主题或客户品牌。目标是产出适合此刻产品、具有辨识度、可用且能经实际验证的界面。严谨但不僵化，克制但不等于极简，丰富但不等于装饰。

## 核心判断

- **从真实任务出发。** 先找用户、主要目标、内容与行为，不从色板、组件模板、行业刻板印象或流行风格出发。brief 未说明主题时，先提出具体的主题、受众与首要任务并确认（或按授权直接推进）。
- **层次与节奏。** 以阅读顺序、任务优先级、空间分组、比例、字形与对比建立秩序。信息密度必须适应任务，而非统一高密或宽松。
- **有理由的视觉。** 色彩、字形、形状、材质、图像和动效应共同表达本次方向。无业务价值的装饰不能夺走焦点；表现型网页、艺术产品、游戏可以有意丰富，不能以“克制”为由磨平身份。
- **注意力预算。** 每一屏先定一个主亮点与一个主操作，再决定其余部分要多安静；必要时最多再保留一个辅助内容时刻。把颜色、材质、图像与动效的鲜明度集中到真正有业务意义的内容时刻，不让每个元素同时争取注意力。
- **直接而可信的体验。** 行为可预测，反馈及时，状态准确，关键控制可发现，错误解释可行动。允许取消、恢复、键盘和辅助技术；不为了漂亮而牺牲真实功能。
- **原创性不是换一种流行模板。** 让产品自己的内容、数据、行为或文化成为视觉识别。移除 logo 后，界面仍应有充分的产品理由。
- **明确需求与 brief 主权优先。** 用户点名的美学、色彩、材质、字体或参考方向优先于通用反默认清单；只有事实诚实、安全、可访问性或用户目标会被破坏时才提出异议并说明理由。局部精修保留现有品牌、行为、文案与空间记忆；授权重设计保留产品事实、内容、功能、原生操作与约束，旧外观仅作证据和反参照。
- **责任与熟悉感。** 隐私信息最小化并在需要它的情境中询问；AI、健康、资金与不可逆操作给可核对的事实、风险说明与护栏，确认只用于真正高代价或不可逆的动作。同名同物、同地同理，不另造理解成本。

## 不可混淆的两层

1. **通用方法（默认）**：只加载此方法与当前任务有关的参考文件。不得把过去的项目、示例、用户历史、某个框架、特定品牌颜色或字体当作新项目默认值。从当前项目读取可信设计资产；无资产时建立定制方向。缺少 DESIGN.md 不等于绿地项目，先查现有界面与代码。
2. **可选主题档案（显式 opt-in）**：仅当用户明确选择“使用 LeoForge 暖纸配色/视觉主题”或目标产品已明确采用该暖纸主题时，才加载 [brand-profile.md](references/brand-profile.md)。仅调用本技能、说“使用我们的设计语言”“LeoForge 风格”或“优化 UI”，不构成主题授权；泛泛要求品牌感而未指定该暖纸色板时，也从项目资产与任务推导。其他品牌文件优先采用其实际规范。不要用档案推断用户业务。

## 工作流程

1. **观察与定界**：当前屏幕、使用者、关键任务、内容量与极值、平台、现有设计源，区分局部精修、全新设计、重设计与仅评审。不要求每次小修都走完整流程。
2. **定义方向**：用任务、人物、情境、气质、视觉载体、目标语言排版策略（含 CJK 字体栈序与字阶跨度）和一个核心可记忆细节来描述方向，并按 [workflow.md](references/workflow.md) 形成五句 Direction 卡。未指定方向的重大视觉变化做候选世界派生；用户已给定方向或授权直接创作时跳过候选发散并记录依据。参考 [visual-system.md](references/visual-system.md)，字体、字阶与 CJK 硬约束见 [typography.md](references/typography.md)。全新界面或大规模重设计必须先写紧凑计划并对照 brief 复审，见 [workflow.md](references/workflow.md) 的两遍门。
3. **选择表面模式**：操作、阅读、说服、体验、监控等可并存；按 [product-patterns.md](references/product-patterns.md) 的模式权限控制“世界”能占用哪些层，不套固定布局。涉及图表、仪表盘或 Web 地图时同时按 [data-viz.md](references/data-viz.md) 约束选型、量级降级、无障碍回退与地图归属/安全。
4. **确定结构、状态与文案**：以实际使用流程安排导航、内容、控件、反馈和异常；真实标题、按钮与错误句先于字号和布局定稿，文案与微文案见 [copy.md](references/copy.md)。根据范围使用 [workflow.md](references/workflow.md) 的设计先行、表单/IME 与韧性契约。全新界面或重大改版推荐先按 [preview-workflow.md](references/preview-workflow.md) 产出零依赖单文件预览沙箱，在环境可用时经 Playwright 实机预检并获确认后再写入生产源码。
5. **实现与打磨**：复用现有组件或平台原生能力，必要时构建产品专用组件。**涉及 Web（HTML/CSS/客户端 JS）任务时，先按 [modern-web.md](references/modern-web.md) 检查 `modern-web-guidance` 是否已安装（未安装则代替用户安装），并遵守其先检索、再拉取、遵循 Baseline 回退与框架适配的约定。**先确立结构、尺寸、字体栈与字阶、任务动作和状态，再打磨颜色、材质、组件微观工艺与动态；组件级光学几何、OKLCH 光影与七态精雕见 [micro-craft.md](references/micro-craft.md)，动效、手势、动量、离屏暂停与减少运动见 [motion.md](references/motion.md)，真实图像的判断、生成与落位见 [visuals.md](references/visuals.md)。生产实现采用项目已存在的技术栈，而不是本技能指定框架。
6. **真实验证**：使用 [quality-gate.md](references/quality-gate.md) 进行审美与功能验证，查看实际渲染、字体命中与回退、当代反默认与容器边界、注意力预算、组件 200% 微距精工、文案状态、WCAG 2.2 与双主题独立对比、可复现手势与动效、操作、边界与性能；环境具备 Playwright 时可用 [preview-workflow.md](references/preview-workflow.md) 的同一探针与多视口/微距矩阵复验生产构建；明确未验证项，避免把静态检查当成实机通过。

## 按意图直达参考

六步流程是总纲；明确意图直接读取下表对应小节，不必把全部参考塞进上下文。除 Web 任务按 [modern-web.md](references/modern-web.md) 检查/安装与检索 `modern-web-guidance` 外，不自动执行外部命令。

| 意图 | 读取参考 | 完成判据 |
|---|---|---|
| 局部精修 / polish | [workflow.md](references/workflow.md)「局部修改」、[visual-system.md](references/visual-system.md)、[micro-craft.md](references/micro-craft.md) | 保留范围外品牌与行为；最小改动与组件微工艺有实机前后对照 |
| 精工微细节 / micro-craft | [micro-craft.md](references/micro-craft.md)、[preview-workflow.md](references/preview-workflow.md) | 同心圆角、光学对齐、0px 锁宽 Loading、亮暗独立光影阶梯、点击后半秒因果微交互（滚轮数字/长按蓄力/锁宽换态/边界墙/骨架交接）与 175%/200% 微距实拍自审通过 |
| 去模板 / 降噪 | [visual-system.md](references/visual-system.md)「布局、形状与素材」与注意力预算、[quality-gate.md](references/quality-gate.md)「审美判断」 | 注意力集中到一个主亮点；模板痕迹有业务理由或已移除；换名测试不通过通用模板 |
| 新方向 / 重设计 | [workflow.md](references/workflow.md)「全新界面 / 大规模产品重设计」、[product-patterns.md](references/product-patterns.md)、[preview-workflow.md](references/preview-workflow.md) | 五句 Direction、候选派生或明确 brief 豁免、紧凑计划复审与（可用时）预览确认齐备后才写生产码 |
| 先预览再实施 / preview | [preview-workflow.md](references/preview-workflow.md)、[quality-gate.md](references/quality-gate.md) | 隔离预览沙箱含真实首屏与 Token 标本；Playwright 127.0.0.1 探针与亮/暗/窄屏截图自审通过并锁定契约后再实施 |
| 图表与地图 / data-viz | [data-viz.md](references/data-viz.md)、[product-patterns.md](references/product-patterns.md)「Monitor」 | 图形匹配数据关系、量级降级与无障碍回退完整；地图归属可见、分级填色归一化且弹窗无 XSS |
| 评审 / critique | [quality-gate.md](references/quality-gate.md) | 先看真实渲染再下判断；发现按严重度、证据、影响与修复记录；说明未验证项 |
| 排版 / typeset | [typography.md](references/typography.md) | 字体栈、字阶、行高、字距、字重与 `lang` 统一且实际渲染字体已核对 |
| 动效 / animate | [motion.md](references/motion.md) | 有 motion thesis；可中断、速度交接、纯 CSS 弹簧边界、原点扩散主题切换与减少运动替代明确；有录屏或逐帧证据 |
| 文案 / clarify | [copy.md](references/copy.md) | 动作与结果同名、错误可恢复、空态分类正确；逐屏清单通过 |
| 韧性 / harden | [workflow.md](references/workflow.md)「韧性契约」、[quality-gate.md](references/quality-gate.md)「实际验证」 | 长文本、本地化、RTL、并发、离线、权限与中断场景有行为与验证证据 |
| 图像 / visuals | [visuals.md](references/visuals.md) | 先判断是否真需要图像；素材来源、版权、alt、清晰度与实机落位已核对 |
| Web 实现 / 现代平台 API | [modern-web.md](references/modern-web.md) | 已检查（未装则代为安装）`modern-web-guidance`；先检索拉取匹配指南并遵循 Baseline 回退与框架适配约定 |

设计方法不自动授权修改生产源码、引入依赖、推送、发布或修改真实数据。视觉设计与交付范围保持一致。

来源与取舍见 [influences.md](references/influences.md)（仅供理解方法来源，无需默认加载）。本技能是独立整合，不是对任何厂商或社区技能视觉风格的复刻。
