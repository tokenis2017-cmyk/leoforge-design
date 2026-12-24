# Claude 官方 frontend-design 内化审计

**结论：部分内化，3/5。** LeoForge 2.0.1 真正吸收的是「主题锚定 → 克制 → 实机验收」，与 current 41bbe19 的方向相近，但当前版最鲜明的**写作**、**具体反默认 tell** 与**写码前计划复审门**没有进入；最大缺口是前两者。评分：0 无对应；1 只换词；2 有方向无机制；3 部分内化（有可执行机制，但当代关键规则缺失）；4 基本内化；5 完整同构且可验证、有超出。

## 1. 对照源基线

- **当前官方**：Anthropic `anthropics/skills` 的 frontend-design，main commit `41bbe19`（2026-09-03，"avoid generic design defaults"）；实读 `official-frontend-design-main.md` 1–72 行（下文 `41bbe19:L`）。
- **本地旧版**：`C:\Users\Administrator\.dsh\skills\frontend-design\SKILL.md`，commit `007561`（2025-12-04）；实读 1–42 行（`007561:L`）。它主张 bold 风格、逐段 staggered、渐变噪点等（007561:13–19,32,34,36），与当前版差别大，单列。
- **谱系旁证**：也读过 2026-06-09 的中间版 `2235be`；它已含 writing 与两阶段计划，不能简单把 LeoForge 归为“更像中间版”。
- **Claude 产品界面**：不作为规范。唯一可用线索是 `41bbe19:39` 把「暖奶油 + 高对比衬线 + 陶土 ≈ #D97757（Anthropic 自家 Claude-interaction accent）」列为 tell；无官方 Claude 品牌规范可引。`influences.md` 自述不作内化证据。
- **LeoForge**：`E:\build-code\leoforge-design` HEAD `58544c7`、metadata.version 2.0.1；实读 SKILL.md、visual-system.md、product-patterns.md、workflow.md、quality-gate.md、typography.md、brand-profile.md、influences.md，及 `scripts/audit_typography.py`、`scripts/validate.py`。

## 2. 证据矩阵

| 维度 | 对照源可执行要求（源:行） | LeoForge 证据（仓库:行） | 判定 | 说明 |
|---|---|---|---|---|
| 1 主题锚定 | 未指明就先自定具体 subject/受众/primary job 并确认；从行业、材料、vernacular 取材（41bbe19:13） | SKILL.md:14,29；visual-system.md:7–14 | 内化 | 任务/环境/气质/内容主视觉/识别细节/方向句+弃选理由，更可操作；缺「brief 未说清时自提并确认」。 |
| 2 brief 主权 | 「brief 自己的话永远优先」；自由轴不花在默认上（41bbe19:45） | SKILL.md:19,24；visual-system.md:12 | 内化 | 明确需求/现有设计/品牌优先；未写明「用户点名要某个 tell 也照做」。 |
| 3 首屏 hero | 开篇须是主题世界最有特征之物；「大数字+小标签+辅助数据+渐变」是默认（41bbe19:17） | visual-system.md:10；quality-gate.md:10–13 | 部分 | 有「主视觉由内容决定，别默认同款 hero」；缺大数字这一具体默认。 |
| 4 字体个性 | 字体承载个性；1–2 族且两族须明显不同；不默认家族，字形可当主视觉（41bbe19:19–23） | visual-system.md:24；typography.md:25 | 部分 | 字体被 CJK 正确性/授权/回退主导；缺「选字要有辨识度、字形可主动设计」。 |
| 5 版式结构 tell | 反「单词斜/粗/异色」「全大写标签」「无功能眉标」（41bbe19:25–28）；编号仅用于真序列（:30） | typography.md:103；visual-system.md:69；quality-gate.md:12 | 缺失 | 仅覆盖「中文标签勿套大写+宽字距」「眉标勿加装饰横线」；单词强调、眉标本体、装饰编号均无。 |
| 6 当前默认外观 | 暖奶油+高对比衬线+陶土 ~#D97757；近黑+酸绿/朱红；broadsheet；等权圆角卡+同阴影+渐变；template chrome（·、—、#0B0B0B、等宽小标签、→）（41bbe19:38–45） | quality-gate.md:10–13；audit_typography.py:20–32,98–135 | 部分 | 两代套路只覆盖装饰与卡/彩条/套娃；未列其余簇；脚本只查 border-left 彩条、圆角虚线框。 |
| 7 动效 | 非触发动效少而有意，单次编排；逐段 fade-up、每卡 hover 是默认；响应动作的动效欢迎（41bbe19:32） | visual-system.md:75；quality-gate.md:25 | 部分 | 有因果/可中断/减动效；未点出上述两个默认，也无「单次编排」。 |
| 8 两遍计划 | 先出紧凑计划（4–6 hex、字体角色、一句式布局+ASCII 线框、原则）；对照 brief 复审、相似 prompt 自测、写明改了什么，之后才写码（41bbe19:47–53） | workflow.md:9–16；visual-system.md:12；SKILL.md:29 | 部分 | 有契约清单与候选方向；无写码前强制复审/修订留痕，无紧凑计划格式。 |
| 9 单一记忆点 | 把大胆花在一处、一个元素被记住、周围安静、删一件（Chanel）、截图自评、记录尝试（41bbe19:57–59） | SKILL.md:16；visual-system.md:11；quality-gate.md:3 | 部分 | 有「一两处识别细节」「装饰不夺焦点」「先看真实画面」；「一个」被放宽成「一两处」，缺删一件与尝试记录。 |
| 10 文案 | 文案即设计内容；用户视角命名、主动语态、CTA 说清发生什么且全流程同名；错误说清+怎么修不道歉；空状态是邀请；sentence case、无填充词、每元素一职（41bbe19:61–71） | SKILL.md:17；quality-gate.md:15,21；typography.md:126,150；product-patterns.md:12 | 缺失（无专章） | 有零散规则（错误可行动、不伪造、标题不加句号、标签短/动词开头）；无 design-writing 章节与逐屏验收，CTA 命名、全流程同名、错误结构、空态引导、sentence case 均无。 |
| 11 可访问性 | 响应到手机、可见键盘焦点、尊重 reduced motion、视觉可访问、和谐色板（41bbe19:59） | visual-system.md:20,75；quality-gate.md:22–25；typography.md:183–200 | 内化 | 4.5:1/3:1、键盘序、辅助技术、减少运动、真实字体渲染、200% 缩放，更细且可验收。 |
| 12 品牌隔离 | tell #1 可用于合适 brief 但不应默认；brief 优先（41bbe19:39,45） | SKILL.md:21–24；brand-profile.md:1–5,7–19；validate.py:51–67；influences.md:5 | 内化（带风险） | 暖纸+石墨+铜橙+衬线 ≈ tell #1，但被 opt-in/校验器隔离，不构成默认复刻；风险见发现 5。 |

**旧版对照**：`007561` 的「bold 审美 + 渐变/噪点 + 逐段 staggered + 避开系统字体」（007561:13–19,32,34,36）在 LeoForge 被有意反转：`typography.md:23` 把平台原生字体列为无规范工具界面的首选，`quality-gate.md:10–13` 反装饰，`SKILL.md:16` 说表现型才可有意丰富。这合理：它不是照抄旧版，而在向当前版「主题锚定/克制」靠拢；但当前版新增的 tell 与写作未同步，形成「只更新一半」。

## 3. 关键发现

1. **强项：可执行性反超对照源。** `visual-system.md:7–14` 把方向拆成可回答的六问；`quality-gate.md:21–25` 要求实机看实际缩放、字体回退、焦点与减少运动；`typography.md:183–200` 另有 200% 缩放与 60 秒自检。它把 `41bbe19:59` 的「质量底线」细化为可验收条目，属真实内化。
2. **最大缺口：没有 design-writing 体系。** `41bbe19:61–71` 用近六分之一篇幅讲 design writing；LeoForge 只有零散规则（`SKILL.md:17` 错误可行动、`quality-gate.md:15` 不伪造、`typography.md:126,150` 标题标点与标签动词开头），没有命名、主动语态、CTA 全流程同名（Publish→Published）、错误结构、空态引导、sentence case 的专章或逐屏验收。「文字即设计材料」整条未进入流程。
3. **当前 tell 未接入。** `quality-gate.md:10–13` 的两代清单是容器/装饰（渐变、卡片、彩条、套娃、眉标横线）；`41bbe19:25–30,38–45` 的字体微 tell 与五类外观大多不在；`audit_typography.py:98–135` 只能机检 border-left 彩条和圆角虚线框。反默认能力来自上一轮自研经验，不是 41bbe19。
4. **过程被换成文档。** 官方 `41bbe19:47–53` 是「紧凑计划→对照 brief→相似 prompt 反事实自测→写明改动→才写码」；LeoForge 对应的是 `workflow.md:9–16` 的设计契约清单、`workflow.md:12` 的偶尔双方向比较。没有强制修订说明与 ASCII 线框，易产长文档而非设计审稿。
5. **归属不可核，且品牌档案踩在 tell 上。** `influences.md:5` 只写「Claude 的产品呈现启发…」，未提 Anthropic frontend-design skill 与版本；相似是文本对照得出的，不能证明直接取用。`brand-profile.md:5–19,25` 的暖纸/石墨/铜橙/衬线 ≈ `41bbe19:39` 的 tell #1；但它被 `SKILL.md:21–24`、`brand-profile.md:1–3`、`validate.py:51–67` 硬隔离，故**不是默认复刻**。风险是「LeoForge 品牌」这个 opt-in 口令给了当前最模板化外观之一现成入口。

## 4. 补齐优先级

1. **P0 补文案方法与验收**：新增 `references/copy.md` 并把 `41bbe19:63–71` 逐条落地（用户能懂的名词、主动语态、CTA 说结果且全流程同名、错误=发生了什么+怎么修且不道歉、空状态给动作、sentence case、每元素一职）；quality-gate 逐屏读按钮/标题/错误/空态。
2. **P0 更新反默认清单**：把 `41bbe19:25–30,38–45` 的单词强调、全大写标签、眉标、编号、五类外观（含 template chrome）写入 quality-gate，并保留「brief 明确要求就照做」；脚本可加眉标、01/02 编号、逐段 fade-up 的提示，但声明只作提示。
3. **P1 加两遍门**：在 workflow 全新界面流程最前加「一页紧凑计划（4–6 命名 hex、字体角色、一句式布局+ASCII 线框、原则、单一 signature）→ 相似 prompt 自测 → 写修订项与理由 → 才写码」；局部小修豁免。
4. **P1 收紧克制**：把「一两处识别细节」改为「一个可记忆元素」，补「删一件」与「记录尝试」的 quality-gate 自评动作；同时补 hero 的反「大数字+小标签+数据+渐变」判别。
5. **P2 修归属与档案**：influences 点名 Anthropic `frontend-design` 41bbe19 与 007561，并区分 Claude 产品界面；brand-profile 改标「示例主题，非官方 LeoForge 品牌」，注明即当前 tell #1，只在客户品牌确实是暖纸/陶土方向时启用。
