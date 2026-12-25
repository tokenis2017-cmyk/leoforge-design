# 方法来源与取舍台账

LeoForge Design 是独立的设计决策方法，不是任何厂商官方设计规范，也不代表固定主题。下面登记审计时实际核对过的来源版本、许可、吸收项与明确不采用项；台账用于追溯思路来源，不证明文本相似性或构成法律意见。核对日期：**2026-12-25**。

## 来源台账

| 来源与性质 | 核对版本 / 快照 | 许可 | 吸收进本技能的内容 | 明确拒绝、未照搬或改写的部分 |
|---|---|---|---|---|
| [Apple Design 社区技能](https://aiforui.dev/skills/apple-design)；上游思想主要来自 Apple WWDC *Designing Fluid Interfaces*（[WWDC 2018 官方视频](https://developer.apple.com/videos/play/wwdc2018/803/)）。**社区整理，非 Apple 官方 skill** | 审计时本地快照：单文件 291 行、frontmatter 无 version/commit、SHA-256 前缀 `9F2BCFE6` | 审计快照未声明 skill 自身许可证；本技能不复制其文本，仅提炼公开设计原则 | [motion.md](motion.md) 的即时反馈、1:1 与抓取偏移、当前呈现值与可中断、弹簧阻尼比/响应、释放速度交接、指数动量投影、橡皮筋、材质层级、多模态同帧、reduced-motion/transparency/contrast；拉丁展示字允许光学负字距 | 不把 Apple 的大字负 tracking 套给中文；不照搬 Apple 商标、产品外观或私有素材；不把社区整理稿称为 Apple 官方规范 |
| [Unslop by Damir Sokolovsky (@heydamir)](https://github.com/heydamir/unslop) | commit [`7b01aa91a3f0074dadc00d6d4b3d098ab12dcbfd`](https://github.com/heydamir/unslop/tree/7b01aa91a3f0074dadc00d6d4b3d098ab12dcbfd)（2026-12-18） | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | [visual-system.md](visual-system.md) 注意力预算与安静 chrome；[workflow.md](workflow.md) 五句 Direction、换名测试、去模板九轮顺序；[visuals.md](visuals.md) 图像判断与落位流程；当代 signs 作为质量门与静态提示 | 不采用无条件禁渐变/渐变文字/彩光彩影/霓虹边框（改为目的与 brief 判断）；不采用“中文至多 600–700 字重”的绝对上限（按 `typography.md` 分角色）；不采用中文大标题 `-0.01/-0.02em`（本技能更严格地禁中文负字距）；不复制约 33KB signs 原文 |
| [Impeccable](https://github.com/pbakaus/impeccable) | 审计时本地安装技能 `version: 4.13.20`，无 git commit；`scripts/VERSION` 的 `0.1.55` 是 CLI 引擎版本，不作技能版本 | Apache 2.0（其 `SKILL.md` frontmatter） | [product-patterns.md](product-patterns.md) 模式权限表；[SKILL.md](../SKILL.md) 意图路由；[workflow.md](workflow.md) 精修/重设计边界、轻量新世界派生、韧性与契约；[motion.md](motion.md) motion thesis、固定过渡时长与 hover 稳定；[copy.md](copy.md) clarify 规则；[quality-gate.md](quality-gate.md) 严重度、认知负荷与 persona 走查 | 不把其 24 条命令、CLI、`concept-seed`、外部浏览器工具或评审子代理设为必需依赖；不照搬七候选完整流程与重型决策页；眉标采用“默认无、brief 明确指定可例外”，而非其 `craft-floor` 的绝对禁令 |
| [Claude 当前官方 frontend-design skill](https://github.com/anthropics/skills/blob/41bbe19d1a1a7eaab5e7bb9050a417e5c6cffc8f/skills/frontend-design/SKILL.md)（Anthropic 官方 agent skill；**不等于 Claude 产品品牌规范**） | commit [`41bbe19d1a1a7eaab5e7bb9050a417e5c6cffc8f`](https://github.com/anthropics/skills/tree/41bbe19d1a1a7eaab5e7bb9050a417e5c6cffc8f/skills/frontend-design)（2026-09-03，该路径最近修改提交，非仓库 main HEAD） | Apache-2.0（该目录 [LICENSE.txt](https://github.com/anthropics/skills/blob/41bbe19d1a1a7eaab5e7bb9050a417e5c6cffc8f/skills/frontend-design/LICENSE.txt)） | [copy.md](copy.md) 的 design writing、动作/结果同名、错误结构与空态邀请、sentence case 与每元素一职；[quality-gate.md](quality-gate.md) 的当代版式 tell、五类默认外观（含 template chrome）、单一记忆点与删一件；[workflow.md](workflow.md) 紧凑计划→brief 复审→相似 prompt 自测→写明改动→写码 | 不把暖奶油/陶土/衬线或任何官方示例色板设为 LeoForge 默认；旧版 [`00756142ab04c82a447693cf373c4e0c554d1005`](https://github.com/anthropics/skills/blob/00756142ab04c82a447693cf373c4e0c554d1005/skills/frontend-design/SKILL.md)（2025-12-04）的“一律 bold + 渐变/噪点 + 逐段错落入场 + 避开系统字体”仅作历史对照，不作为当前规则来源；它与当前版差异很大，不能混称官方现状 |
| Claude 产品界面呈现 | 无可公开引用的 Claude 产品品牌规范 | 不适用 | 内容优先、阅读节奏、自然交互氛围作为产品观察线索 | 不虚构“Claude 官方品牌规范”；不把暖纸、铜色或衬线当作产品默认；谱系判断以官方 `frontend-design` skill 文本对照为准 |
| [UI/UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)（社区设计智能检索与规范技能） | 核对本地快照：`SKILL.md` 245 行、SHA-256 前缀 `DA9076AF`；`data/catalog-summary.json` `verifiedAt: 2026-12-21` | MIT（上游仓库声明） | [workflow.md](workflow.md) 与 [quality-gate.md](quality-gate.md) 的 WCAG 2.2 AA/AAA 分层边界（焦点不被遮挡、拖拽单指针替代、平台分流目标尺寸、可访问认证不阻粘贴）、高韧性表单与弹窗焦点闭环、CJK/IME 合成态安全、紧凑控件与长 token 防爆、Master+Page 非破坏持久化；[data-viz.md](data-viz.md) 的图表选型/量级降级/无障碍回退与 Web 地图归属/归一化/感知色带/防 XSS；[visual-system.md](visual-system.md) 的图标语境语义三分法与 W3C DTCG Token 契约；[motion.md](motion.md) 的离屏/隐藏页暂停与轮播/常驻开关；[preview-workflow.md](preview-workflow.md) 的三轴调性冲突护栏与零依赖 HTML 预览沙箱思路 | 不采用按行业查表生成默认色板与风格套路；不搬入其 1,355 条技术栈/样式 CSV 数据库；不采用其默认 `preview.html` 的模板化结构（实机测试发现其 `code` 缺等宽栈回退宋体、缺少暗色媒体查询且带全大写眉标与全员圆角卡）；不采用其 `--lang zh-Hans` 仅列单一字体且缺少西文前置与跨平台 CJK 回退的字体栈；不绑定 GSAP 滚动逐块揭示 |
| [App Design by takasurazeem](https://github.com/takasurazeem/app-design-skill) | 仓库公开版本（本次未单独核对 commit） | 以原仓库声明为准；仅作原则参考 | 结构与体验优先，设计系统、关键状态、交互原型和实现契约按规模采用 | 不复制其固定视觉样式、代码或安装流程 |
| 主流公开视觉语言语法观察（Apple HIG、Google Material 3、Microsoft Fluent 2、Linear/Vercel、Stripe、Notion、Swiss/Braun、Teenage Engineering） | 公开设计系统文档与交互形态的独立同题实机研究（2026-12-25） | 不适用（非官方套件；不复制任何商标、专有图标、字体文件或品牌色板） | [micro-craft.md](micro-craft.md) 中抽离的通用组件微物理（同心圆角、光学内边距、0px 锁宽 Loading、暗色三阶明度与顶光、Switch 按压拉伸、Tooltip 组预热、Toast 景深堆叠、Popover 来源锚定）及四大无品牌绑定的材质语法坐标系 | 不复刻任何厂商商标或专有视觉皮肤；不把单一厂商语法设为默认外观；材质语法仅作物理机制参考，由具体产品任务与 brief 推导 |
| Linear 产品界面的高密度组织（观察参考） | 产品公开表现，非规范仓库 | 不适用（不复制私有资产） | 高密度信息组织、键盘优先与稳定空间记忆作为按任务借鉴的交互思路 | 不要求复刻 Linear 外观，不把高密度强加给阅读、说服或儿童产品 |

## 源间冲突与本技能的显式取舍

源之间本身存在矛盾，“完整融合所有硬规则”在逻辑上不可同时满足。以下是本技能选择的条件规则：

1. **装饰绝对禁令 vs brief 主权**：Unslop 无条件禁色相渐变、渐变文字与彩色光晕；Claude 当前官方 `frontend-design` 与 Impeccable 均把 brief 置于通用审美禁令之前。**本技能选 brief 与已声明内容时刻优先**：未声明用途的装饰默认删除；brief 明确指定或方向卡中论证过的表现时刻可以使用，并仍须通过可读性、性能与真实渲染验收。
2. **回弹与弹簧**：Unslop 禁止 bouncy springs，Apple 对带动量手势建议约 `0.8` 阻尼比。**按输入是否带动量分流**：默认临界阻尼 `1.0` 不回弹；只有甩动、拖拽释放等带速度手势用约 `0.8`。
3. **眉标（eyebrow/kicker）**：Impeccable `craft-floor` 绝对禁止（brief 也不赎回），LeoForge 旧版只禁眉标旁装饰横线而保留眉标字距。**本技能取中但偏严**：默认不使用无功能眉标；只有 brief 明确指定或内容确有“栏目/分类元信息”结构作用时才允许，禁止配无功能装饰横线或装饰编号。这一点不宣称与 Impeccable 绝对禁令同构。
4. **中文大字负字距**：Apple 与 Unslop CJK 细则允许中文展示标题轻微负 tracking；LeoForge 采用更严格的自有 house rule——**中文一律非负，标题 `0–0.06em`**；拉丁展示文字才可按光学尺寸使用负值。这是本地化保守选择，不是四源共识。具体数值只在 [typography.md](typography.md) 维护。
5. **大标题字重**：Unslop 对 CJK 多建议 `600–700`，而说服型展示标题有时需要 `700–900`。**以 [typography.md](typography.md) 为唯一数值源**：常规标题 `600–700`，仅 `>=32px` 且字体真实提供对应字重、实测不糊团时用 `700–900`。
6. **行业查表色板与预览页 vs 产品推导**：UI/UX Pro Max 擅长基于行业 CSV 快速检索色板、样式与技术栈提示，并输出通用色卡 `preview.html`。**本技能坚持产品推导与真实首屏优先**：不以行业查表替代五句 Direction 与反事实自测；预览沙箱必须渲染本产品真实首屏、遵守 [typography.md](typography.md) 字体栈与亮暗独立对比，仅在环境同时装有 UI/UX Pro Max 时将其作为可选只读索引（如技术栈陷阱与 RTL 兼容等级参考）。
7. **目标尺寸与 WCAG 2.2 分层**：原生 App 指南（Apple HIG `44pt`、Material `48dp`）常被混用到 Web 端。**本技能采用 UI/UX Pro Max 核对后的平台分流与 AA/AAA 边界**：Web 指针目标按 WCAG 2.2 AA `24×24 CSS px`（含合规例外），移动端触控按 `44pt / 48dp` 与 `8px/8dp` 间距，不把 AAA 增强条款（如焦点完整不被遮挡）误写成 AA 硬阻断。
8. **精工简约 vs 单一极简风格**：追求“简约并不简单”容易滑向把所有产品做成同一种冷灰极简 SaaS。**本技能把 L3 拆成两层**：底层通用微工艺物理（同心圆角、光学对齐、0px 锁宽 Loading、亮暗独立层级、浏览器表面接管）跨风格生效；表层材质语法拆为四大无品牌绑定的物理坐标系，仍服从 brief 主权与表面模式权限。

## 许可与归因说明

- 本仓库自身代码与文档采用根目录 `LICENSE`（Apache-2.0）。上述第三方商标、产品名与链接归各自权利人所有。
- 本技能为机制层面的独立改写，不捆绑第三方安装脚本、字体文件或私有图像，也不应复制第三方大段原文。Unslop 的作者与 CC BY 4.0 署名在本文件及 `README.md` 保留；若未来直接改编其受许可约束的文字或代码，须按 CC BY 4.0 标明修改并保留许可链接。
- 参考不是执行外部程序的要求，不限制用户选择自己的品牌、色彩、风格和平台。审计时的英文 shingle 比对只支持“未发现成段英文散文照搬”，不覆盖中文，也不代替法律判断。
