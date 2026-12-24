# LeoForge Design 技能融合审计

- **审计日期**：2026-12-24（Asia/Shanghai）
- **审计对象**：`leoforge-design` @ `58544c7`（`main`，`metadata.version: 2.0.1`）
- **审计范围**：`SKILL.md`、`references/` 全部文件、`README.md`、`CHANGELOG.md`、`CONTRIBUTING.md`、`scripts/`、`tests/`；未改技能正文。
- **审计类型**：文档、结构与来源对照审计；**未运行真实模型行为测试或 UI 实机 A/B**。下文判断的是“规范是否有能力引导出这些特点”，不是“实际生成结果一定好”。

## 结论先行

**判定：部分融合。** 它**不是**把四个技能拼在一起的“换皮合集”：没有可检出的逐字照搬，产品优先、克制、按表面分级、实机验收、反模板、CJK 排印等原则确实已被重写成本地规则，其中中文排版是明显超出四源平均厚度的原创强项。

但“融合”目前主要发生在**观点层和审查清单层**，尚未发生在各源最有辨识度的**机制层**：Apple 的弹簧/速度交接/动量投影没有进入；Unslop 的「单屏一个亮点 + 安静 chrome」、五句 Direction、九轮修复和真实视觉流程没有进入；Impeccable 的命令路由、世界派生和评审 rubric 没有进入；当前 Claude 官方 frontend-design 的**写作整节**、最新默认 tell 清单和两遍计划门没有进入。

四源之间还有直接冲突（例如 Unslop 绝对禁止渐变，Claude 与 Impeccable 却坚持 brief 优先），因此“全部吸收”本来就不应成为标准。本技能对冲突做了一些合理的取舍；下面批评的重点不是“没有照搬”，而是取舍没有成文，并且几项最有辨识度的机制确实没有进入执行层。

| 来源 | 方向性读数（0–5） | 真正吸收了什么 | 未吸收 / 未进入 |
|---|---:|---|---|
| Apple Design | **2** | 即时反馈；从当前呈现值开始、可中断；拖拽保留抓取位置；指针捕获丢失、快速反向进入验收 | 没有释放后的物理：弹簧、速度交接、动量投影、橡皮筋、材质/深度、多模态；大多只有一句目标 |
| Unslop | **2** | “换一个产品是否仍成立”的反模板测试；真实渲染；反圆角卡片/彩条/套娃；中文排印 | 没有“一屏一亮点、chrome 退让”的注意力预算；没有 Direction 五句、九轮顺序、signs 清单、真实图像流程与具体 token |
| Impeccable | **3** | 按表面（Operate/Read/Persuade/Experience）分级；精修与重设计分开；真实渲染；工艺底线；反容器套路 | 没有按意图的命令路由；没有“世界可占多少层”的权限表、七候选世界派生、Nielsen/认知负荷/persona rubric；动效、文案、韧性细则只剩方向 |
| Claude 官方 frontend-design | **3** | 主题锚定；brief 主权；克制、单一记忆点（部分）；可访问性与截图复查；比源更细的可执行验收 | 当前版整节 design writing 缺席；当前版反默认清单（五类外观，含 template chrome）大多未接入；无两遍计划复审门 |

四份子审计的 0–5 分是**方向性读数**，锚点措辞不完全一致，**本报告不把它们相加、求平均，也不把均值当综合质量分**。它们只说明融合深浅的大致档位：Apple、Unslop 偏“有方向”，Impeccable 与 Claude 偏“有骨架”。阅读时应结合具体证据，而不是只看数字。评分的直觉方向是：0 未提及；1 只换词/署名；2 方向在但关键机制弱或缺；3 关键机制部分可执行；4 主要机制可执行且同构；5 完整内化并经验证。

### 为什么不是“只是署名”

- **未发现成段复用，支持独立改写**：四源主技能文档与 LeoForge 全部 Markdown 的 6 词英文 shingle 共享数为 0；扩大到四源全部参考 Markdown 后仅有少量碰撞，例如 Unslop 的署名 URL 与 Impeccable `optimize.md` 的 `@font-face` 代码片段，未发现散文段落复用。该检查只覆盖英文，受 token 化与文件集影响；中文和整体原创性不能由它证明，也不能据此下法律结论。
- **但不是完整合并**：真正同构的模块集中在中文本地化、反卡片容器、模式化排版与真实渲染验收；四源各自最“不可由通用常识替代”的部分多半未进入执行层。
- **归因要谨慎**：与 Claude 当前官方 frontend-design 的相似更像“趋同”而非可证明的引用；`influences.md:5` 只写了 Claude 产品呈现，没有点名 frontend-design。下文将其记为“方法相似”，不当作直接谱系证据。

## 1. 对照基线与证据

| 代号 | 实际对照物与版本 | 性质 |
|---|---|---|
| Apple | 本机 `apple-design`，单文件 291 行，SHA-256 `9F2BCFE6…`，无 version/commit | 社区据 WWDC（主要 *Designing Fluid Interfaces*）整理的技能；**不是 Apple 官方发布** |
| Unslop | `heydamir/unslop`，commit `7b01aa91a3f0074dadc00d6d4b3d098ab12dcbfd`（2026-12-18），CC BY 4.0；读 `SKILL.md` 与 `signs/tokens/visuals/cjk` 等 | 以 Direction→九轮工艺为核心的设计修复技能；signs 只是其中一部分 |
| Impeccable | 本机安装版 `SKILL.md` `version: 4.13.20`，Apache 2.0；`scripts/VERSION` 的 0.1.55 是 CLI 引擎版本 | 技能 + 参考 playbook + 可执行检查的完整方法系统 |
| Claude 当前官方 | Anthropic `anthropics/skills` 的 `frontend-design`，该路径最新一次修改 commit `41bbe19d1a1a7eaab5e7bb9050a417e5c6cffc8f`（2026-09-03，非 main HEAD） | **Anthropic 官方 agent skill**，是设计指导，不等于 Claude 产品专有品牌规范 |
| Claude 本地旧版 | 本机 `frontend-design`，文件 SHA-256 `B81E2FF8…` 与 commit `00756142ab04c82a447693cf373c4e0c554d1005`（2025-12-04）中的内容一致 | 旧版指导（bold、渐变/噪点、错落入场、避开系统字体）；和当前版差异很大，不能混作“官方现状” |

补充：额外对照源 App Design 已在 `influences.md:8` 有链接与署名，本次不单独评分。Claude 产品界面没有可引用的公开品牌规范；“官方设计风”以 Anthropic 官方 frontend-design 为可核验代理，并只在 `41bbe19:39` 的公开表述范围内谈其暖纸/陶土视觉线索。

来源链接：[apple-design](https://aiforui.dev/skills/apple-design)、[Unslop](https://github.com/heydamir/unslop)、[Claude 官方 frontend-design @ 41bbe19](https://github.com/anthropics/skills/blob/41bbe19d1a1a7eaab5e7bb9050a417e5c6cffc8f/skills/frontend-design/SKILL.md)。

详细逐项矩阵与行号见：[Apple](audit/parts/apple.md)、[Unslop](audit/parts/unslop.md)、[Impeccable](audit/parts/impeccable.md)、[Claude 官方 frontend-design](audit/parts/claude-frontend.md)。

## 2. 四源内化情况

### Apple Design：吸收了两个结论，没吸收“手感”的物理

**已内化**：`visual-system.md:75` 写了「输入反馈即时」「拖拽保留抓取位置」「位移动画从当前呈现状态开始、可被中断」；`quality-gate.md:24` 把快速反向、跨元素拖拽、指针捕获丢失、失焦变成验收项。这是四源对照里少数从原则走到可测试动作的例子。字号 `rem`、跟随用户字号、行高反向、系统字体优先等，也在 `typography.md` 中落地。

**缺口**：Apple 最有辨识度的部分在释放之后——`damping 1.0/0.8 + response 0.3–0.4` 的弹簧、释放速度作为初速、`current + v/1000·r/(1−r)` 的动量投影、橡皮筋、2D 分轴、pointerdown 响应延迟审计，均无对应；材质与深度只剩 `visual-system.md:63` 一句“透明材质可用”；减少运动只有开关意识，没有交叉淡入替代、`prefers-reduced-transparency`/`prefers-contrast`；多模态、Responsibility（隐私询问时机、AI 安全）无对应。

**判断**：这是一个方向性读数 2/5，而不是没读懂 Apple。它没有采用 Apple 的大字负字距，并给出更严格的中文行高规则；这可以是审美取舍，但须说明：Unslop 的 `cjk.md:15,18` 反而允许中文大标题 600–700 与 −0.01/−0.02em 字距，因此“中文一律不得负字距”不是来源共识，而是 LeoForge 更严格的 house rule。`typography.md:3` 又宣称自己是唯一来源。若目标是“融合 apple-design”，目前只覆盖了源 17 节中的交互开头与零散基础原则。

### Unslop：借了“别像模板”的态度，没借到“把丰富度用对地方”的工艺

**已内化**：`quality-gate.md:17` 的“换一个领域还能原样套用？”与 Unslop 的换名测试同构；`quality-gate.md:10–13` 的两代套路与 `visual-system.md:65–69` 的禁圆角卡片+彩条+嵌套边框，算是真实且有脚本提示的反模板规则；CJK 细则覆盖甚至更细。

**缺口**：Unslop 区分“干净模板”和“有性格作品”的机制是**一屏一个亮点、至多一个辅助 moment，chrome 用中性阶 + 一个少用 accent**。LeoForge 只有否定式“无业务价值的装饰不能夺走焦点”（`SKILL.md:16`），没有正向的注意力预算与验收；因此可能产出“每处都克制，却没有值得记住的东西”。五句 Direction（Product / Character / World / Moments / Signature）、按 signs 列点的审计、Spacing→…→Motion 九轮、真实图像判断/生成/落位、4px 与 token 细节，都未进入流程。

**边界取舍**：Unslop 对渐变/光晕/彩色影的绝对禁令，在 LeoForge 被改成“无目的”“并非一刀切禁用”（`quality-gate.md:11,13`）。这不必算扣分：Claude 当前官方 `41bbe19:45` 与 Impeccable `SKILL.md:14` 都把 brief 主权置于通用审美禁令之前，LeoForge 更接近后两者的目的/brief 优先。问题在于没有写明这是有意取舍，读者无法判断它究竟拒绝了哪些 Unslop 原则。字重方面，`product-patterns.md:12` 允许大标题 700–900，既与 Unslop `SKILL.md:118–119`（CJK 只放宽到 600–700，`cjk.md:15`）相反，也与本技能自己的 `visual-system.md:50` 冲突。

### Impeccable：骨架最像，方法引擎没搬过来

**已内化**：`product-patterns.md` 的 Operate/Read/Persuade/Experience（另加 Monitor）、`SKILL.md:19` 与 `workflow.md:5–6` 的局部保留/授权重设计、`quality-gate.md:19–26` 的实机渲染与真实状态验证，都是可执行对应；`visual-system.md:65–69` 的卡片底线有 `audit_typography.py` 的静态检测支撑。CJK 参数是在源之上的本地化，而不是照抄。

**缺口**：Impeccable 的强项是选择和执行方法：24 条命令 + 根据项目信号路由（`SKILL.md:36–65`、`routing.md:11–24`）、“世界可占用哪些层、导航和控件必须守哪些标准”的模式权限（`mode-operate.md:7–19`、`mode-read.md:7–15`）、“七候选/跨三种材质家族/指派与挑战者”的世界派生（`new-work-world.md:7–13`）、Nielsen × 认知负荷 × persona 的评审 rubric、`animate.md` 的 motion thesis/时长表/hover 稳定、`clarify.md` 与 `harden.md` 的完整规则；LeoForge 都没有相应机制，只有较简的六步流程和自有七维 0/1/2 评分。

**判断**：3/5。策略与质量底线像，真正让不同项目走向不同答案的“引擎”不像。`visual-system.md:69` 只禁装饰性眉标横线，而 Impeccable 是“默认无 kicker/eyebrow，brief 也不赎回”（`craft-floor.md:27`）；这也说明吸收时软化了最关键的不适感来源。

### Claude 官方 frontend-design：语义相近，但当前版最重要的两块没有跟上

**已内化**：主题/受众/内容优先（`visual-system.md:7–14`）；brief 与已有品牌优先（`SKILL.md:19,24`）；克制与单一记忆点有部分对应（`SKILL.md:16`、`visual-system.md:11`，不过“一两处”比官方的“一个”更松）；可访问性、真实截图/渲染验证比官方一句质量底线更可执行。

**缺口**：当前版近六分之一篇幅在 **writing as design**（`41bbe19:61–71`：用户能理解的名词、主动语态、CTA 说清结果且全流程同名、错误说清且不道歉、空状态给下一步、sentence case、每个元素只做一件事）。LeoForge 没有 design-writing 专章或逐屏文案验收；零散规则存在——`typography.md:126` 的标题标点、`:150` 的“标签短、动词开头”、`quality-gate.md:15` 与 `product-patterns.md:12` 的事实诚实、`SKILL.md:17` 的“错误解释可行动”——但缺命名、CTA/结果同名、错误结构与语气、空态指引等系统规则。当前版的具体反默认清单（单词斜/粗/异色、全大写标签、无功能眉标/编号；五类外观，含 `·`、`—`、`→` 等 template chrome，`41bbe19:25–30,38–45`）大部分未进入；`quality-gate.md:10–13` 仍是容器/装饰的两代清单。官方的**紧凑计划→对照 brief→相似 prompt 自测→写明改动→才写码**（`41bbe19:47–53`）也被 `workflow.md:9–16` 的较一般契约清单替代，缺少复审门。

**品牌档案的特别风险**：`brand-profile.md:5–19,25` 的暖纸 + 深石墨 + 铜橙 + 衬线，和当前官方 frontend-design 点名的“暖奶油/高对比衬线/陶土 `#D97757` ≈ Claude”高度接近（`41bbe19:39`）。好的一面是：它被 `SKILL.md:21–24`、`brand-profile.md:1–3` 的显式 opt-in 及校验器隔离，**不是默认品牌泄露**；问题在于：若这是独立的“LeoForge 品牌”，它正好落在当前最容易被识别为 AI 模板的色/字组合上。且 `influences.md:5` 只说 Claude 产品呈现，未提官方 skill/版本，“是否融合 Claude 官方”目前只能由文本对照推断。

## 3. 横向判断：哪些是真的，哪些还只是方向

| 能力 | 当前状态 | 主要来源 | 依据 |
|---|---|---|---|
| 从产品/用户/任务推导视觉方向 | **强，已内化** | 四源共同 | `SKILL.md:14,29`；`visual-system.md:7–14`；`quality-gate.md:17` |
| 按界面目的调整表达强度、区分精修与重设计 | **中，骨架在** | Impeccable + Unslop | `product-patterns.md:5–18`；`workflow.md:5–16`，但缺表达权限与交付门 |
| 反模板/反 AI 容器味 | **中，局部有真规则** | Unslop + Claude + Impeccable | `visual-system.md:65–69`；`quality-gate.md:10–13`；`audit_typography.py:20–135`，但清单与检测范围有限 |
| 中文/CJK 排印 | **强，本地化增补** | 自研为主，吸收 Unslop/CJK 与 Impeccable 少量原则 | `typography.md:5–204`；`check_typography.py`、`audit_typography.py`；比四源都更细 |
| 真实渲染/真实状态/可访问性 | **强，已内化** | 四源共同 | `quality-gate.md:19–32`；`typography.md:183–200`，但静态校验不等于实机 |
| 文案与微文案 | **弱，零散未成体系** | Claude 当前官方 + Impeccable + Unslop | `typography.md:126,150`、`quality-gate.md:15`、`SKILL.md:17` 等有零散规则；缺 design-writing 专章、CTA/错误/空态文案与逐屏验收 |
| 手势/动效物理 | **弱，只有原则句** | Apple + Impeccable | `visual-system.md:75`；`quality-gate.md:24–25`；无弹簧、速度、投影、缓动/时长参数 |
| 材质/深度/真实视觉 | **弱** | Apple + Unslop + Claude | `visual-system.md:63,71` 仅许可/伦理；无视觉判断与生产流程 |
| 设计系统与实现契约 | **中** | Impeccable + Unslop | `workflow.md:13–16`；`visual-system.md:59,63`，有语义 token 要求，缺落地预算、尺度、交付命令 |
| 已验证的“融合” | **未完成** | — | 自带校验器/单测在 HEAD 为红；没有模型行为测试；部分硬规则互相冲突 |

一句话：**它是一份认真重写的“设计判断与审查底座”，不是四个方法系统的完整合成。** 最能代表它自己的是 CJK 排印与反卡片套娃；最不能代表它的是 Apple 的运动物理、Unslop 的注意力分配和当前 Claude 的写作。

## 4. 四源之间本来就冲突：取舍需要登记

“把四源全部吸收”不是合理标准：它们的硬要求互相矛盾。把冲突变成有条件的取舍，是设计判断而非缺陷；把取舍藏起来、同时宣称全部内化，才是问题。

| 冲突主题 | 源的要求 | LeoForge 目前的处理 | 判断 |
|---|---|---|---|
| 装饰禁令 vs brief 主权 | Unslop `SKILL.md:89,92` 无条件移除色相渐变、渐变文字、彩光/彩影、霓虹边框；Claude `41bbe19:45` 与 Impeccable `SKILL.md:14` 说 brief 永远优先 | `quality-gate.md:11,13` 改为“无目的才禁”，以业务理由判断 | 更接近后两者的整合取舍，不是简单缺口；应写明“为何不采用 Unslop 的绝对禁令” |
| 弹性回弹 | Unslop `SKILL.md:171` 禁止 bouncy springs；Apple `SKILL.md:86` 对动量场景用 damping≈0.8 | 尚无运动物理规则 | 不能用省略回避；补 motion 时按“输入是否带动量”分条件 |
| 眉标 | Impeccable `craft-floor.md:27` 默认无 eyebrow，无 brief 可赎回；LeoForge `visual-system.md:48` 给眉标字距，`:69` 只禁装饰横线 | 选择允许眉标 | 与 Impeccable 明显不同；可作为自己的方向，但不能算该条已融合 |
| 大字字距 | Apple 建议大字号负 tracking；Unslop `cjk.md:18` 也允许中文大标题 −0.01/−0.02em；LeoForge `typography.md:9` 禁止中文负字距 | 更严格的 house rule | 可以成立，但不是源共识；与内部 `visual-system.md:46` 也冲突 |
| 大标题字重 | Unslop `SKILL.md:118–119`、`cjk.md:15` 约 600–700；LeoForge `product-patterns.md:12` 允许 700–900 | 与自身 `visual-system.md:50`、`typography.md:165` 也不一致 | 属于内部未统一，不是源间取舍 |

因此，本报告不会因“没有照抄 Unslop 的绝对禁令”而单独扣分；扣分点是这些取舍没有成为显式决策，以及几项对辨识度关键的机制确实没有可执行对应。

## 5. 发布与一致性阻断项

### P0 — 当前 HEAD 自带校验与测试是红的

```text
$ python scripts/validate.py
FAIL: CHANGELOG is missing the current skill version
FAIL: Unrouted reference: typography.md

$ python -m unittest discover -s tests -v
Ran 8 tests in 0.269s
FAILED (failures=2)
```

- `SKILL.md:5` 已是 `2.0.1`，但 `CHANGELOG.md` 只到 `2.0.0`；仓库也只有一个 `v2.0.0` 标签。
- `SKILL.md` 没有直接链接 `typography.md`。它只能经 `workflow.md:14`（以及 opt-in 的 `brand-profile.md:25`）间接到达，而 `visual-system.md` 的排版段并未链接到它；校验器要求入口直连，所以发布闸门失败。当前新增约 16KB 排版规则的入口集成不完整。
- 测试仅覆盖 `validate.py` 的 8 例，没有对 `check_typography.py` / `audit_typography.py` 的测试；本次审计没有把这些脚本的通过当成实机验证。两条失败其实同源（`tests/test_validate.py:24–33` 的两个用例都以 `validate()==[]` 为断言），并不是两个独立功能崩溃。

### P0 — 规范内有直接矛盾：负字距与标题字距上限

| 冲突 | 证据 | 影响 |
|---|---|---|
| 中文是否允许负字距 | `visual-system.md:46`：“中文标题…必要时最低 `-0.01em`”，只禁 `< -0.01em`；`typography.md:9`：“中文不用负字距：`letter-spacing` 不得为负” | 执行者得到相反结论；`audit_typography.py:16` 的阈值又放过 `-0.01em`，把冲突进一步固化 |
| 中文标题字距上限 | `visual-system.md:46` 为 `0–0.02em`；`typography.md:9` 为 `0–0.06em` | 同一属性两套上限，检查器与设计评审无法给出一致判定 |

---

### P1 — 字重、字号等配套规则没有收敛

| 漂移 | 证据 | 影响 |
|---|---|---|
| 大标题字重 | `visual-system.md:50` 写“标题 600–700”，同段只把“≤16px 中文 800–900”列为严禁；`product-patterns.md:12` 又说“大标题 >=32px 可 700–900”；`typography.md:165` 的失败模式表写“正文 400，标题最多 500/600” | 同一角色有三种口径；展示型说服页与一般标题规则冲突 |
| 阅读正文字号 | `typography.md:11` 常规 14–16、阅读型 16–18；`visual-system.md:40` 正文 14–16（长读可到 17）；`product-patterns.md:9` 阅读 15–17 | 多为重叠区间而非硬冲突，但三处数值没有统一权威源 |

P0 的两项是硬冲突；本表两项按 `typography.md:3` 的“唯一细则来源”宣言本应以它为准，但 `visual-system.md` 仍保留不同硬数字，说明融合没有收口。

### P1 — 没有许可证文件与可核验的来源登记

- 仓库无 `LICENSE` 文件；没有版权/复用许可，作为公开 GitHub 仓库而言分发与二次使用的边界不清楚。
- `influences.md:5–9` 对 Unslop 给了链接与 CC BY 4.0，做得好；但 Apple 与 Claude 只有泛称（“Apple 的直接操控”“Claude 的产品呈现”），没有链接、版本或“对应哪个技能”；Impeccable 只写“本地安装版 4.13.20”没有来源链接，也没有注明 Apache 2.0。当前官方 frontend-design 根本没被点名。
- 建议增加“来源台账”（来源、commit/version、许可、吸收项、明确拒绝项、核对日期）；这样“融合”才是可审计声明，而不是只能靠读者做文本比对。

### P2 — 可选脚本与安装说明不一致，文档未跟上新增文件

- `README.md:19` 说安装时复制 `SKILL.md` 和完整的 `references/`；`quality-gate.md:22` 则说可先运行 `scripts/audit_typography.py`。它不是硬性要求，但按 README 安装时该脚本不存在；本机安装副本虽带有脚本，却与 README 的安装契约不一致。`CONTRIBUTING.md:23` 仍重复同一分发方式。
- `README.md:39–48` 的文件结构没有 `typography.md`、`check_typography.py`、`audit_typography.py`；`CHANGELOG.md` 没有记录此前的排版/反卡片提交。`CONTRIBUTING.md:19` 要求“更新 metadata.version 与 CHANGELOG”，当前只看到版本号变化。

## 6. 若要补齐：按杠杆排序

1. **先修发布闸门，不要先加内容。** 给 `CHANGELOG.md` 加 2.0.1；从 `SKILL.md` 直接路由 `typography.md`；更新 README 的安装和文件结构（要么随装脚本，要么删掉质量门里的脚本依赖）；补 LICENSE。全绿后再打 `v2.0.1`。
2. **统一规则的单一事实源。** 把数字硬约束只留在 `typography.md`，`visual-system.md` 删除重复的负面/正面数字并链接过去；在“中文不用负字距”处明确写拉丁大字例外；统一字重、标题字距和阅读字号。修正 `audit_typography.py` 的阈值，使它与文档同源。
3. **补三个最短的独立能力模块，而不是继续扩充原则段。**
   - `references/motion.md`：只覆盖鼠标/触控/键盘可中断交互——pointerdown 即时、1:1、捕获、presentation value、release velocity、投影、弹簧默认值、橡皮筋、2D 分轴、reduced-motion 等价替代；接入 `quality-gate` 的可复现动作。这是把 Apple 从 2 分拉到可用的最快方式。
   - `references/copy.md`：把当前官方 Claude 的写作规则落成检查项（用户语言命名、主动语态、CTA/结果同名、错误=发生了啥+怎么修、空态有下一步、每个元素一职）；`quality-gate` 逐屏读文案。
   - 注意力预算（可并入 `visual-system`）：一屏最多一个主亮点/最多一个辅助 moment；chrome 用一中性阶 + 一个少用 accent；明确验收“本屏亮点是什么、哪些装饰/色块该退”。这补 Unslop 最核心的注意力分配，而不是复制其全部禁令。
4. **把过程从“可以这样做”变成“写码前必须过”。** 全新/重设计先写一页紧凑计划（4–6 个色、字体角色、布局一句 + ASCII 线框、一个记忆点）；做“换成另一个产品是否也成立”的反事实自测并写下改动，再动代码；小修豁免。这是 Claude 当前版与 Impeccable 共同指向的缺口，成本比新增 playbook 低。
5. **校准而非删除品牌档案。** `brand-profile.md` 继续 opt-in，但注明它是“暖纸主题示例，不是经外部品牌认证的 LeoForge 资产”；直接引用当前 frontend-design 对这类暖奶油/陶土/衬线组合的模板化警告。若要做真正的独立品牌方向，应更换或至少提供第二个明显不同的示例，避免“调用 LeoForge 品牌”自动掉进当前 AI 默认外观。
6. **给反默认清单补当代条目，但保持“brief 说话优先”。** 当前官方 `41bbe19:25–30,38–45` 的版式微 tell、五类外观（含 template chrome）可压缩成一张短检查表；Unslop 的 signs 可作为附加入口，而不是复制约 33KB 原文。脚本只能做提示：眉标、装饰编号、逐段 fade-up 等应标为待复核，不应伪装成语义判断。

## 7. 最终判断

**如果要对外说“融合了 Apple Design、Unslop、Claude 官方 frontend-design 与 Impeccable”，目前会说过头。** 更准确的表述是：“吸收了四源的产品优先、克制、真实渲染等原则，并自行补强了中文排版与反容器套路；在运动物理、注意力分配、写作和可执行方法引擎上仍是部分内化。”

它值得作为独立的 **LeoForge Design v2.x 设计判断底座**继续维护；但在发布闸门修复、硬规则统一、至少补上 motion / copy / 注意力预算三块之前，不应称为四源特点的完整融合。考虑当前版本本身校验失败且无许可证，建议先把状态标为 **“部分融合 / 发布候选未通过”**。

---

**复现线索**：`python scripts/validate.py`；`python -m unittest discover -s tests -v`；`git show --stat 0e0fd20`、`git show --stat 58544c7`；四份子审计见 `audit/parts/`。英文 6 词 shingle 的原文重合检查只作辅助（含参考中的代码文本、未覆盖中文；对 token 化与文件集敏感；未做语义或法律上的“非抄袭”结论）。独立复核初稿的记录见 [audit/review-draft.md](audit/review-draft.md)，其行号对应初稿，不代表现行稿。未修改被审技能。
