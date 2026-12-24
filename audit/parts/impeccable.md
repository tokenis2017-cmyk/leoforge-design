# Impeccable 原则内化审计（LeoForge Design v2.0.1）

**一句话结论：3 / 5，中度融合。** LeoForge 最像「Impeccable 的工艺地板与实机验收 + 中文排版硬约束」的重组：反模板、真实渲染、精修/重设计、按模式排版都有可执行对应；但 Impeccable 真正的方法引擎——按意图的命令路由、分模式的世界覆盖权限、双轨评审 rubric、七候选世界派生——大多只剩方向或缺失。最大缺口是**“何时只精修、该调用哪套工艺细则、表达到哪一层”没有变成可执行的路由与权限表**。

评分标准：0=只引名字；1=零散词句；2=有方向缺机制；3=骨架与部分机制在、关键限定与工具缺；4=主要机制可执行且同构；5=完整内化并有可验证的本地化增补。给 3 分：骨架真实，但多项区别于通用设计常识的机制缺席或失真。判定只问方法是否同构存在，不证明谱系；`references/influences.md:7` 仅作线索，不作证据。

## 对照源基线

- **Impeccable**：本地安装副本 `C:\Users\Administrator\.dsh\skills\impeccable`，`SKILL.md` frontmatter `version: 4.13.20`、`license: Apache 2.0`。无 git 元数据，无 commit 可核；文件时间戳 2026-12-24。`scripts/VERSION` 记为 0.1.55（非技能版本，不混用）。
- **实读 Impeccable**：`SKILL.md`；`reference/` 下 craft-floor、routing、polish、mode-operate、mode-persuade、mode-read、new-work-world、critique-rubric、animate、typeset、clarify、harden 全文；`new-work.md:1-70`、`critique.md:1-147` 部分。
- **LeoForge**：HEAD `58544c7`（2026-12-24 22:02 +0800），`SKILL.md` `metadata.version: 2.0.1`。实读 SKILL.md 与 references 下 7 个 md 全部；另抽查 `scripts/check_typography.py`、`scripts/audit_typography.py` 的检查逻辑。

## 证据矩阵

| 维度 | 对照源可执行要求（源:行） | LeoForge 对应证据（文件:行） | 判定 | 说明 |
|---|---|---|---|---|
| 表面模式分级 | `SKILL.md:12,27-34`；`mode-operate.md:7-19`：世界只借 type、palette、density 与一个 signature move，导航和控件守标准；`mode-read.md:7-15`：世界管 frame，不管阅读栏 | `product-patterns.md:5-18`；`visual-system.md:59` | 部分 | 有五模式，排版与密度分化清楚；缺“表达能走多远”的权限边界与 signature move，分级只剩字体和版式。 |
| 精修保留 vs 重设计 | `SKILL.md:15`；`polish.md:3`；`new-work.md:9-16`：重设计保留 content、function、native affordance，旧 look 只作 anti-reference | `SKILL.md:19`；`workflow.md:5-6,8-16` | 部分 | 最小变更、授权才重设计、“保留现有品牌/行为”在；未说重设计必须保留什么，也未说“缺 DESIGN.md 不等于绿地”。 |
| 按意图的命令路由 | `SKILL.md:36-65`：24 条命令各挂 playbook；`routing.md:11-24`：用项目 signals 选 2–3 个命令，且从不自动执行 | `SKILL.md:26-33` 六步；`workflow.md:1-6` 仅按范围分流 | 缺失 | 无命令表，无“意图→专属细则→完成判据”映射；typeset、animate、clarify、harden 等方法要在长参考里自助翻找。 |
| 新世界派生程序 | `new-work-world.md:7-13`：7 个文化候选、跨 ≥3 材质家族、排除 category rut；指派后以挑战者与决策页对垒；`new-work.md:55-67` 的 QUALITY BAR 与工艺校准 | `SKILL.md:29`；`workflow.md:12`；`visual-system.md:14` | 部分 | 只到“可对比两种真实方向”与反模板；无候选数量与多样性硬约束，无决策页、category standard、标杆校准。 |
| 中文排版硬底线 | `typeset.md:44-55,63-73`；`craft-floor.md:12`：45–75ch 行宽、display ≤6rem、tracking floor、balance/pretty、optical trim | `typography.md:5-18,88-110,127-130`；`scripts/check_typography.py:3-5` | 内化 | 12 条硬约束 + CJK 数值（13px、1.5 行高、28–40 字）比源更具体且可脚本验证，属本地化增值；缺 text-box trim、45–75ch 西文、浅字深底补偿。 |
| 反模板容器 | `craft-floor.md:25,35-36`：嵌套卡片恒错、单侧彩条、硬偏移阴影；`SKILL.md:14` brief wins | `visual-system.md:65-69`；`quality-gate.md:10-13`；`scripts/audit_typography.py:21-30,117-125` | 内化 | 卡片、彩条、套娃禁令有例外条款也有静态检测，闭环最完整，已超出宣言级。 |
| 眉标禁令 | `craft-floor.md:27`：kicker/eyebrow 无 brief 可赎回，直接删 | `visual-system.md:48,69`：给眉标规定字距，只禁装饰横线 | 冲突 | 绝对 ban 被软化为“别配横线”，等于仍为被禁元素颁发合法用法。 |
| 真实渲染验证 | `SKILL.md:13,19`；`typeset.md:24-30,84`；`critique.md:5-13,56-75`：设计评估与机械扫描隔离；`animate.md:85-96` 帧证据 | `quality-gate.md:19-26`；`SKILL.md:33`；`scripts/check_typography.py:3-5` | 内化 | 实机渲染、字体验证、回退与“静态不等于实机”齐；缺独立双评估与动效帧级取证。 |
| 动效 | `animate.md:25-34,50-65,81,92`：motion thesis、时长/缓动表、hover 不移动自身、reduced-motion 替代、帧验证 | `visual-system.md:75`；`quality-gate.md:25` | 部分 | 有因果、可中断、减少运动、帧验证；无 thesis、时长与缓动、hover 稳定、降运动等价反馈。 |
| 文案 clarify | `clarify.md:20-29,33-61,80-92`：消息层级、动词+宾语、破坏性动作点名后果、持久 label 非 placeholder、空态四分类、可译完整句 | `SKILL.md:17`；`product-patterns.md:6,9`；`quality-gate.md:15` | 部分 | 只到“错误可行动、不伪造、可撤销”；无按控件功能的重写规则、空态分类与本地化句法。 |
| 韧性 harden | `harden.md:7-29,85-166,237-240`：极端输入、RTL、locale casing、日期数字、中断手势、权限与并发 | `visual-system.md:75`；`quality-gate.md:21,24`；`typography.md:132-135` | 部分 | 指针取消、失焦、多语言字体吸收得具体；RTL、locale casing、复数、日期数字、并发与权限几乎无。 |
| 评审 rubric | `critique.md:40-54`；`critique-rubric.md:43-56,116-317,318-496`：Nielsen 10 项各 0–4、认知负荷 ≤4、5 个 persona、P0–P3 | `quality-gate.md:28-32`：7 维 0/1/2 + 阻断示例 | 缺失 | 自有简版评分不等于内化源 rubric；无启发式评分、认知负荷、persona 走查与严重度分级。 |

## 最有价值的发现

1. **强项：工艺地板已落成可跑检查。** `visual-system.md:65-69` 的“默认无框、禁 accent stripe、禁套娃”与 `craft-floor.md:25,35` 同构，且 `audit_typography.py:21-30,117-125` 真能扫 `border-left` 粗条+圆角、dashed 套娃；`typography.md:5-18` 的硬约束由 `check_typography.py` 落成 error/warn，并自述 evidence not proof（`check_typography.py:3-5`）。
2. **强项：CJK 不是照抄而是改参数。** `typeset.md:44-47` 的 45–75ch、16px 正文底线被改为 `typography.md:11,13` 的 13px 下限、28–40 汉字/行，并补上 `lang`、全角标点、`font-synthesis: none` 等源没有的中文项（`typography.md:14-18,36-56,127-130`），属判断后本地化。
3. **最大缺口：选方法的引擎没搬。** `SKILL.md:36-65` + `routing.md:11-24` 用命令表与项目信号把意图接到专属 playbook；LeoForge 只有 `SKILL.md:26-33` 六步与 `workflow.md:1-6` 的范围分流。同时 `mode-operate.md:7-19`、`mode-read.md:7-15` 的“世界 vs 任务界面”权限表缺位，`product-patterns.md:5-18` 的模式差异停在字号与密度，撑不起“表达强度随表面分级”。
4. **冲突/失真：眉标。** `craft-floor.md:27` 是绝对 ban（no brief earns it back）；LeoForge 只在 `visual-system.md:69` 禁“装饰性眉标横线”，又在 `visual-system.md:48` 给眉标 0.08–0.12em 字距，等于留下了合法用法。另 `craft-floor.md:12,15` 的 display ≤6rem 与 browser surfaces（selection、caret、scrollbar、focus ring）在 LeoForge 无对应。
5. **部分：验证与评审只剩半程。** `quality-gate.md:19-26` 的真实渲染要求扎实；但 `critique.md:5-13,40-54` 的设计判断先于机械扫描、两评估互不锚定，以及 `critique-rubric.md:43-56` 的认知负荷 ≤4、persona 走查，都没进入 `quality-gate.md:28-32` 的 7 维 0/1/2 表。

## 补齐建议（按优先级）

1. **加一张“模式权限表”（改动最小、杠杆最大）。** 在 `references/product-patterns.md` 每个模式补三栏：世界可占用层；必须保持平台惯例的层；渲染自检问句。直接移植 `mode-operate.md:7-19` 的“type、palette、density、一个 signature move”，`mode-read.md:7-15` 的 frame/column 分工，`mode-persuade.md:9-19` 的“世界可承载页面但页面必须仍能工作”。
2. **把已有参考接成命令路由。** 在 `SKILL.md` 加 8–10 行表：intent → reference 小节 → 完成判据，覆盖 critique、typeset、animate、clarify、harden、polish；六步流程保留为总纲。不用新写长文，先让现有方法可被调用。
3. **把“新方向”从可选变为最小程序。** 在 `workflow.md:12` 与 `SKILL.md:29` 写死：重大视觉变化至少 5 个候选、跨 3 种材质家族、排除类别惯例及其反面；至少展示 2 个真实方向 + 1 个 category standard（`new-work-world.md:8-13` 的轻量版）。同时补“重设计保留 product truth/content/function，旧 look 仅作 anti-reference”（`SKILL.md:15`、`new-work.md:9`）。
4. **修眉标，补动效与文案细则。** `visual-system.md:69` 改为“默认无眉标，brief 明确要求才可依 `48` 的字距范围使用”；`visual-system.md:75` 增 motion thesis 四段、时长表（100–150 / 150–300 / 300–500 / 500–800ms）与 hover 稳定、降运动等价反馈；`quality-gate.md:28-32` 增 P0–P3、5 条认知负荷检查、3 个 persona 走查。
