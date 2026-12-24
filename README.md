# LeoForge Design

> 统一审美判断标准，而不是统一产品的长相。

LeoForge Design 是独立的 Agent Skill，用于产品界面设计、优化、评审及实现。它从当前产品的用户、任务、内容、平台与品牌推导视觉语言，而不是套用某个流行的配色、布局或技术框架。

## 核心

- 设计由真实任务、信息层级、内容和交互反馈驱动。
- 区分作业、阅读、说服、体验与监控等表面模式，避免把所有产品做成相同的信息看板。
- 按范围制定设计系统、状态、组件和明确的交付契约。
- 基于实际渲染、真实行为、边界数据、可访问性及响应性能进行验收。
- **品牌可选、方法通用。** 不因为使用 Skill 就默认应用某个品牌、色板或字体。

适用于支持 Agent Skills (`SKILL.md`) 的编码与设计 Agent。无需第三方运行时或模型 API。

## 安装

将此仓库中的 `SKILL.md` 和完整的 `references/` 目录，复制到所使用 Agent 的技能目录下的 `leoforge-design/` 中。Codex 默认可使用 `~/.codex/skills/leoforge-design/`，Claude Code 可使用 `~/.claude/skills/leoforge-design/`。具体路径服从各 Agent 本机配置。对已用 Magpie 管理技能的设备，在其 Library 中导入此 GitHub 仓库，或将上述技能文件同步至已有的同名库目录，再执行 `magpie library sync`。不要覆盖同名技能中的未备份本地定制。

```sh
git clone https://github.com/tokenis2017-cmyk/leoforge-design.git
cd leoforge-design
python scripts/validate.py
```

调用示例：

```text
使用 $leoforge-design 设计一个适合这个产品的界面，并按照技能规范验收。
```

需要品牌主题时明确说明，例如：“使用 LeoForge 品牌配色”。只调用技能名不会应用该品牌主题。

## 文件结构

```text
SKILL.md                 通用设计决策与参考加载规则
references/
  visual-system.md       由产品推导视觉系统
  product-patterns.md    按表面目的选择方法
  workflow.md            设计到实现的契约
  quality-gate.md        视觉、交互与质量验收
  brand-profile.md       可选的品牌示范档案（显式选择才加载）
  influences.md          方法来源与署名
scripts/validate.py      无第三方依赖的结构与隔离校验
tests/                   校验器回归测试
.github/workflows/       自动化校验
```

## 维护

本仓库是版本源。更新技能后，保持版本号、CHANGELOG 和参考文件一致，运行：

```sh
python scripts/validate.py
python -m unittest discover -s tests -v
```

使用 Git tag 标识可回滚版本；在其他设备获取新版本后再同步到各 Agent。自动检查验证结构与约束，不等于已经通过真实 Agent 行为或 UI 实机验收。参与更新见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## English

A product-agnostic design decision skill: derive the visual direction from the product and its users, preserve functional truth, and verify rendered results. A brand profile is opt-in, not a default. The core skill does not prescribe a palette, typography, layout, industry or implementation stack.

Acknowledgments and reference links: [influences.md](references/influences.md).
