---
name: leoforge-design
description: Design, critique, refine, and implement distinctive, usable interfaces by deriving a coherent visual language from the actual product, audience, content, platform, and task. Use for UI/UX, interaction, responsive layout, visual systems, app and website design, or eliminating generic AI-generated patterns. No default palette, brand, industry, typography, layout, or technology stack. Not for backend-only tasks.
metadata:
  version: "2.0.1"
---

# LeoForge Design · 设计决策方法

**设计不是一种固定的长相，而是一组有依据的选择。** 本技能的名称代表方法，不代表视觉主题或客户品牌。目标是产出适合此刻产品、具有辨识度、可用且能经实际验证的界面。严谨但不僵化，克制但不等于极简，丰富但不等于装饰。

## 核心判断

- **从真实任务出发。** 先找用户、主要目标、内容与行为，不从色板、组件模板、行业刻板印象或流行风格出发。
- **层次与节奏。** 以阅读顺序、任务优先级、空间分组、比例、字形与对比建立秩序。信息密度必须适应任务，而非统一高密或宽松。
- **有理由的视觉。** 色彩、字形、形状、材质、图像和动效应共同表达本次方向。无业务价值的装饰不能夺走焦点；表现型网页、艺术产品、游戏可以有意丰富，不能以“克制”为由磨平身份。
- **直接而可信的体验。** 行为可预测，反馈及时，状态准确，关键控制可发现，错误解释可行动。允许取消、恢复、键盘和辅助技术；不为了漂亮而牺牲真实功能。
- **原创性不是换一种流行模板。** 让产品自己的内容、数据、行为或文化成为视觉识别。移除 logo 后，界面仍应有充分的产品理由。
- **明确的需求与现有设计优先。** 局部修改保留品牌、行为、真实内容与空间记忆。只有授权重设计才重塑体系；遵守平台与可访问性约束。

## 不可混淆的两层

1. **通用方法（默认）**：只加载此方法与与当前任务有关的参考文件。不得把过去的项目、示例、用户历史、某个框架、特定品牌颜色或字体当作新项目默认值。从当前项目读取可信设计资产；无资产时建立定制方向。
2. **可选品牌档案（显式 opt-in）**：仅当用户明确说“使用 LeoForge 品牌配色/视觉主题”或目标产品已有该品牌规范，才加载 [brand-profile.md](references/brand-profile.md)。仅调用本技能、说“使用我们的设计语言”或“优化 UI”，不构成品牌主题授权。其他品牌文件优先采用其实际规范。不要用档案推断用户业务。

## 工作流程

1. **观察与定界**：当前屏幕、使用者、关键任务、内容量与极值、平台、现有设计源，区分局部精修、全新设计、重设计与仅评审。不要求每次小修都走完整流程。
2. **定义方向**：用任务、人物、情境、气质、视觉载体、目标语言排版策略（含 CJK 字体栈序与字阶跨度）和可记忆的业务细节来描述方向。重大视觉变化可对比两种真实方向；用户已给定或授权自由创作时直接推进。参考 [visual-system.md](references/visual-system.md)。
3. **选择表面模式**：操作、阅读、说服、体验等可并存；参考 [product-patterns.md](references/product-patterns.md)，不套固定布局。
4. **确定结构与状态**：以实际使用流程安排导航、内容、控件、反馈和异常。根据范围使用 [workflow.md](references/workflow.md) 的设计先行契约。
5. **实现与打磨**：复用现有组件或平台原生能力，必要时构建产品专用组件。先确立结构、尺寸、字体栈与字阶、任务动作和状态，再打磨颜色、材质与动态。生产实现采用项目已存在的技术栈，而不是本技能指定框架。
6. **真实验证**：使用 [quality-gate.md](references/quality-gate.md) 进行审美与功能验证，查看实际渲染、字体命中与回退、反模板容器边界、操作、边界与性能；明确未验证项，避免把静态检查当成实机通过。

设计方法不自动授权修改生产源码、引入依赖、推送、发布或修改真实数据。视觉设计与交付范围保持一致。

来源与取舍见 [influences.md](references/influences.md)（仅供理解方法来源，无需默认加载）。本技能是独立整合，不是对任何厂商或社区技能视觉风格的复刻。
