# LeoForge Design

> 统一审美判断标准，而不是统一产品的长相。

LeoForge Design 是独立的 Agent Skill，用于产品界面设计、优化、评审及实现。它从当前产品的用户、任务、内容、平台与品牌推导视觉语言，而不是套用某个流行的配色、布局或技术框架。

当前状态：v2.5.0。融合了产品优先、表面分级、注意力预算、设计写作、手势与弹簧物理（含纯 CSS `linear()` 离散弹簧与 View Transitions 原点主题切换）、组件微观工艺与点击后半秒因果微交互、四大材质语法轴、图表与 Web 地图、WCAG 2.2/表单/IME 韧性、Playwright 先预览再实施闭环、真实渲染验收、中文/CJK 排印方法，并在 Web 任务中协同 [GoogleChrome/modern-web-guidance](https://github.com/GoogleChrome/modern-web-guidance)；仍是独立方法，不是 Apple、Anthropic、Unslop、Impeccable、UI/UX Pro Max 或任何硬件/软件厂商的官方规范。

## 核心

- 设计由真实任务、信息层级、内容和交互反馈驱动。
- 区分作业、阅读、说服、体验与监控等表面模式及“世界可占用层”，避免把所有产品做成相同的信息看板。
- 全新或大改先写五句 Direction 与紧凑计划，做相似 prompt 反事实复审；环境具备 Playwright 时优先在隔离沙箱完成“先预览再实施”实机预检与确认后再写生产码；局部小修豁免重型流程。
- 文案先于容器定稿；动效从当前呈现值、速度交接、可中断物理与离屏暂停出发；图表与地图遵循选型、量级降级、无障碍回退与防 XSS 底线；图像先判断是否必要再生产。
- 基于实际渲染、真实行为、边界数据、WCAG 2.2 可访问性、亮暗双主题独立对比及响应性能进行验收。
- **品牌可选、方法通用。** 不因为使用 Skill 就默认应用某个品牌、色板或字体；暖纸主题档案必须显式选择。

适用于支持 Agent Skills (`SKILL.md`) 的编码与设计 Agent。技能本身运行无需第三方运行时、模型 API 或外部 CLI；Python 静态脚本只是可选辅助工具。处理 **Web 前端（HTML / CSS / 客户端 JS）** 任务时，会按 [references/modern-web.md](references/modern-web.md) 检查协同技能 `modern-web-guidance` 是否已安装（未装则代为安装，CLI 需 Node.js 22+）并遵守其检索与回退约定。

## 安装

将此仓库中的 `SKILL.md` 和完整的 `references/` 目录，复制到所使用 Agent 的技能目录下的 `leoforge-design/` 中。Codex 默认可使用 `~/.codex/skills/leoforge-design/`，Claude Code 可使用 `~/.claude/skills/leoforge-design/`。具体路径服从各 Agent 本机配置。对已用 Magpie 管理技能的设备，在其 Library 中导入此 GitHub 仓库，或将上述技能文件同步至已有的同名库目录，再执行 `magpie library sync`。不要覆盖同名技能中的未备份本地定制。

技能运行**只需要** `SKILL.md` 与 `references/`。`quality-gate.md` 提到的静态排雷脚本是可选项：可以直接在仓库 checkout 中运行，或把 `scripts/` 一并复制到技能目录后调用；没有 `scripts/` 时按质量门做实机检查即可，不影响技能执行。

```sh
git clone https://github.com/tokenis2017-cmyk/leoforge-design.git
cd leoforge-design
python scripts/validate.py
python -m unittest discover -s tests -v
```

调用示例：

```text
使用 $leoforge-design 设计一个适合这个产品的界面，并按照技能规范验收。
```

只有明确选择暖纸主题时才加载品牌档案，例如：“使用 LeoForge 暖纸配色”。只调用技能名或说“LeoForge 风格”不会应用该主题。

## 文件结构

```text
SKILL.md                       通用设计决策、意图路由与参考加载规则
LICENSE                        Apache-2.0 许可证
CHANGELOG.md                   版本记录
CONTRIBUTING.md                维护、评审与分发约定
references/
  visual-system.md             由产品推导视觉系统、注意力预算与图标语境语义
  typography.md                排版唯一细则来源（含 CJK 硬约束）
  copy.md                      设计写作与微文案、逐屏文案验收
  motion.md                    手势、弹簧、动量、材质、离屏暂停与减少运动
  visuals.md                   真实图像判断、生成/获取与落位验收
  data-viz.md                  图表选型、量级降级、无障碍回退与 Web 地图硬规
  product-patterns.md          表面模式与“世界可占用层”权限
  workflow.md                  范围分流、计划复审门、表单/IME 韧性与交付契约
  preview-workflow.md          先预览再实施五步闭环与 Playwright 实机协议
  micro-craft.md               精工简约、组件微观工艺与四大材质语法坐标系
  modern-web.md                Modern Web Guidance 检查安装、检索与 Baseline 回退协同约定
  quality-gate.md              反默认清单、WCAG 2.2/双主题与 200% 微距实机验收
  brand-profile.md             可选暖纸主题示范（显式选择才加载，非默认品牌）
  influences.md                来源台账、许可与冲突取舍
scripts/
  validate.py                  无第三方依赖的结构与隔离校验
  check_typography.py          可选：中文字体栈/字号/行高/字距静态检查
  audit_typography.py          可选：CJK 与 AI 样板痕迹静态提示
  preview_kit.py               可选：Playwright DOM 探针与 W3C DTCG 预览沙箱脚手架
tests/                         校验器与静态脚本回归测试
.github/workflows/             自动化校验
AUDIT.md、audit/               2026-12-24 对照审计记录（不属于技能安装内容）
```

## 维护

本仓库是版本源。更新技能后，保持 `SKILL.md` 的 `metadata.version`、`CHANGELOG.md` 与参考文件一致，运行：

```sh
python scripts/validate.py
python -m unittest discover -s tests -v
```

使用 Git tag 标识可回滚版本；在其他设备获取新版本后再同步到各 Agent。自动检查验证结构与约束，不等于已经通过真实 Agent 行为或 UI 实机验收。参与更新见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 许可与来源

本项目以 [Apache-2.0](LICENSE) 发布。方法参考了多个公开与社区技能的思路并独立改写；来源版本、许可、吸收项与明确取舍见 [influences.md](references/influences.md)。其中 Unslop 为 CC BY 4.0，作者 Damir Sokolovsky（@heydamir）；UI/UX Pro Max 为 MIT；Apple Design 对照物为社区整理的 WWDC 笔记而非 Apple 官方规范；frontend-design 对照物为 Anthropic 官方 agent skill 而非 Claude 产品品牌规范。

## English

A product-agnostic design decision skill: derive the visual direction from the product and its users, allocate attention to one meaningful focal point, write interface copy as design material, use interruptible physics for motion, preserve functional truth, and verify rendered results. A warm-paper theme profile is opt-in, not a default. The core skill does not prescribe a palette, typography, layout, industry or implementation stack.

Licensed under Apache-2.0. Acknowledgments, source versions and explicit trade-offs: [influences.md](references/influences.md).
