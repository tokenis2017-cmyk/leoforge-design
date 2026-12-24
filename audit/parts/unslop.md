# Unslop 原则内化审计

**结论：2/5（部分内化）——借了态度，没借到工艺。** LeoForge 更像一份「产品推导 + 真实渲染 + 中文排印」的通用设计评审规范，而不是 Unslop 这种「五句 Direction → 单一亮点 → 九轮红笔」的工艺。最大缺口：没有「单一亮点 / 安静 chrome」的注意力分配，也没有真实图像从判断、生成到落位的执行流程；若干绝对禁令又被改写成带例外的软规则。

评分口径：0 未提及；1 仅口号/署名；2 有方向但缺机制或关键限定被削弱；3 多数可执行、局部缺细节；4 基本同构可验证；5 完整同构且有检查点。给 2 分。

## 一、对照源基线

- **Unslop**（Damir Sokolovsky，CC BY 4.0），commit `7b01aa91`（2026-12-18，+0300）；无 version 字段，以 commit 为准。实读：`SKILL.md`、`references/signs.md`、`tokens.md`、`visuals.md`、`cjk.md`；`effects.md`、`rtl.md`、`refs.md` 未逐行读，不入矩阵。它是「方向→九轮→验证」的工艺，signs 只是其审计清单。
- 被审：LeoForge Design v2.0.1，HEAD `58544c7`（2026-12-24）。实读 `SKILL.md`、`references/{visual-system,product-patterns,workflow,quality-gate,typography,influences,brand-profile}.md`、`README.md`、`CHANGELOG.md`，抽查 `scripts/audit_typography.py`、`scripts/validate.py`；`SKILL.md` 哈希与已安装副本一致。`influences.md:9` 的署名只作线索（其中自述「独立综合」），不当证据。

## 二、证据矩阵

| 维度 | 对照源可执行要求（源文件:行） | LeoForge 证据（文件:行） | 判定 | 说明 |
|---|---|---|---|---|
| ① Direction 五句 | 源 `SKILL.md:56-62`：Product/Character/World/Moments/Signature；Character 禁 clean/modern/sleek/minimal/premium（59）；写完先停确认（44） | `visual-system.md:7-12` 任务/环境/气质/主视觉/识别细节 + 方向句与弃选理由；`SKILL.md:29` | 部分 | 气质、主视觉、签名有近似物；无 World（材料→色与图）与 Moments（1–2 个丰富点）字段；五项变一段散文；确认只在已授权时省 |
| ② 单一亮点 / 安静 chrome | 源 `SKILL.md:19,25-26`：丰富度集中于 1–2 个内容时刻，chrome 安静；`tokens.md:62`：accent 仅占屏幕百分之几 | `SKILL.md:16`「无业务价值的装饰不能夺走焦点」；`visual-system.md:18`「内容与控件竞争时，优先内容」 | 部分 | 只有「别抢焦点」，无「一屏一亮点、其余退让」的预算规则与验收；`SKILL.md:16` 还以「表现型…有意丰富」开豁免 |
| ③ 色彩架构 | 源 `SKILL.md:80-86`；`tokens.md:24-62`：一朝向世界的着色中性阶、三文本角色、一少用 accent、4.5:1 | `visual-system.md:18-20` 语义 token、对比度、「不强行固定数量的强调色」 | 部分 | 对比与语义 token 到位；中性阶、三文本角色、用量上限无对应，反以「不固定数量」拒绝简化判据 |
| ④ 渐变/光晕/彩影禁令 | 源 `SKILL.md:89,92`；`signs.md:7-14`：色相渐变、渐变文字、彩光/彩影/色晕一律移除，仅容中性内 tone shift | `quality-gate.md:11,13` 只查「无目的」的并「并非一刀切禁用」；`typography.md:181` 装饰只禁用于小字号中文 | 冲突 | 绝对禁令改成「无目的」「小字号」才禁，留下目的性豁免；源允许色彩丰富的是 Moments 而非 chrome（源 `SKILL.md:84`），关键边界丢失 |
| ⑤ 4px 间距 | 源 `SKILL.md:70-76`；`tokens.md:5-14`：4px 基线、同物同尺、组内紧组间松、导航 32–36 高、间距区间 | `visual-system.md:63` 同类有规律、组内更紧、组间清晰；`quality-gate.md:9` | 部分 | 原则同构，缺 4px 基线与区间；脚本只查中文排印，无间距/对齐检测 |
| ⑥ 字重与层级来源 | 源 `SKILL.md:118-119`：400/500 为主、600 极少、禁 700–900 标题，层级靠字号与颜色；`cjk.md:15` 仅 CJK 放宽到 600–700 | `product-patterns.md:12`「大标题 >=32px 方可使用 700–900」；`visual-system.md:50` 写「标题 600–700」但同段只严禁 ≤16px 中文 800–900；`typography.md:165` 又写「正文 400，标题最多 500/600」；`visual-system.md:59` 把字重列为层级手段 | 冲突（且内部不一致） | 与源相反，且本技能自己对大标题字重有三种口径（见主报告 P1） |
| ⑦ 图标与文案去味 | 源 `SKILL.md:96-100,104-113`；`signs.md:25-31,41-49`：emoji→单套 16/18px、1.5 stroke、同色同列线图标；禁感叹号、问候标题、hype、无参照变化、假 proof，短句无句号 | `typography.md:53` 不用 emoji 代图标；`visual-system.md:71` 图标风格统一；`quality-gate.md:15` 不伪造状态；`product-patterns.md:12` 不伪造评价；`typography.md:126` 标题末不加句号 | 部分 | 诚实性与图标统一有；图标尺寸/线宽/颜色/纵列，以及感叹号、问候、hype、比较基准等语言层 slop 几乎无规则 |
| ⑧ 首屏构图与动作层级 | 源 `SKILL.md:128-137`；`signs.md:63-73`：场景或非对称 split、文案落留白、一主一次动作、安静导航、无死空带、真实 app 比例（侧栏 240–280，上限 1440–1600） | 无（仅 `visual-system.md:71`「不要固定设备比例」；`SKILL.md:19` 保留现有内容与空间记忆） | 缺失 | 无 hero 构图、动作数量、桌面比例规则，无法诊断「全堆叠居中」「三个按钮」「app 缩成窄列」 |
| ⑨ 真实图像与生成法 | 源 `SKILL.md:157-166`；`visuals.md:7-10,42-50,62-80`：判断需要→一句场景句→代码产品预览→prompt（Subject/Setting/Light/Style/Composition/Exclusions/Format）→2x、alt、边缘融合、静态 | `visual-system.md:71` 图像须有产品情境与真实意义、无素材标注占位、不能假冒真实产品；`workflow.md:13` 主视觉 | 部分 | 只有「真实/占位」伦理，无何时要图、要什么、怎么生成和落位；仪表盘是否该生图也无判据 |
| ⑩ 动效纪律 | 源 `SKILL.md:170-175`；`tokens.md:123-135`：禁循环/弹跳/hover:scale；具名 transition；一条缓动、120–180/160–220/300–500ms、6–12px、0.97–0.98；至多一次入场 | `visual-system.md:75` 禁无休止脉冲、全局 transition-all，要求可中断与减动效；`quality-gate.md:25` 实测帧 | 部分 | 有反循环、可中断、实测；缺缓动/时长/位移 token、入场上限与 hover:scale 禁令 |
| ⑪ 九轮顺序与审计 | 源 `SKILL.md:39-46`：按 signs 逐项列点（39）→定重/轻/无 slop（41-43）→写 Direction 后停（44）→固定九轮 Spacing→Color→Icons→Copy→Type→Layout→Details→Visuals→Motion，每轮全屏走完（45） | `SKILL.md:28-33` 六步：定界→方向→表面→结构状态→实现打磨→验证；`SKILL.md:32`「先确立结构…再打磨颜色、材质与动态」 | 部分 | 有按范围区分，但无 signs 审计表、无逐轮闭环；「结构先行」与源「spacing 最先、copy 先于 type/layout」不同构 |
| ⑫ CJK 特例 | `cjk.md:9-30`：按文字选字族+lang+确认加载；CJK 标题 600–700、共三档字重；行高 1.5–1.7；正文/小字字距 0，**大标题可到 −0.01/−0.02em**（`cjk.md:18`）；禁斜体；keep-all / line-break strict / text-wrap balance；全角标点 | `typography.md:7-18,40-56,125-128`、`visual-system.md:39-56`：lang、CJK 回退栈、禁伪斜/字距、字号行高字宽、全角、line-break、balance、tabular、渲染验证 | 部分 | 覆盖深、多数更细；但 LeoForge 把中文负字距一律禁掉，比 `cjk.md:18` 更严，不能称同构；与通用中文排印常识重合，也不能单凭此证明取法 Unslop |

## 三、最有价值的发现

1. **最像的一处（强项）**：反模板测试几乎同构。源 `SKILL.md:238`「换掉产品名是否仍然成立」→ `quality-gate.md:17`「如果换一个领域还能原样套用，重新审视产品差异」；`SKILL.md:18` 的「移除 logo 后仍应有产品理由」同向。这是少数可判定的内化点。
2. **CJK 是覆盖最深的模块，但不是完全同构**（`typography.md:7-18` 对 `cjk.md:9-30`）：lang、显式回退栈、禁伪斜体、全角标点、balance 换行、真实渲染验证都成规则；但源 `cjk.md:18` 明许中文大标题 −0.01/−0.02em，LeoForge `typography.md:9` 却一律禁止，比源更严。它也可能是通用中文排印常识，无法单凭重合归因。
3. **最大缺口是「注意力分配」**：源把 Unslop 与普通 cleanup 区分开的是「丰富度只进 1–2 个内容时刻，chrome 退后」（源 `SKILL.md:19,25-26`）；LeoForge 只有否定式「别抢焦点」（`SKILL.md:16`），没有 Moments 字段与单屏验收，结果是「每处都克制，却没有亮点」。
4. **可检查的两条禁令被软化/否定**：`quality-gate.md:11,13` 的「无目的」+「并非一刀切禁用」让渐变/光晕可自称有目的而通过；`product-patterns.md:12` 允许大标题 700–900，直接撞上源 `SKILL.md:118-119` 与 `cjk.md:15` 的上限。审计因此给不出确定判定。
5. **流程不可复现**：五句 Direction、signs 清单、九轮顺序都没有落成交付物；LeoForge 用六步发散流程且「结构先行」（`SKILL.md:32`）。对「已能用的界面做去 slop 精修」，没有逐轮清单可执行。

## 四、按优先级补齐

1. **P0｜注意力预算**：在 `visual-system.md` §2 前加四条硬规则——一屏一个主亮点（至多再一个辅助 moment）；chrome 只用一中性 ramp 的三层文本 + 一个 accent；accent 只给主操作、选中、一个关键数字；chrome 不承载 glow、渐变文字或大色块。在 `quality-gate.md` 审美判断加问「本屏亮点是什么，哪些 chrome 颜色该退」。这补 ②③，且可验收。
2. **P0｜先决定颜色禁令的优先级**：Claude `41bbe19:45` 与 Impeccable `SKILL.md:14` 坚持 brief 主权，和 Unslop 的绝对禁令冲突；若决定 Unslop 优先，把 `quality-gate.md:11,13` 改为无条件清单（色相渐变、渐变文字、彩色 glow/shadow/wash、neon border；只容中性内 tone shift），把「表现型可大胆」限定为 Direction 声明的 Moments，删除 `typography.md:181` 按字号给的豁免；若更重视 brief 主权，则保留条件规则并写明这是主动取舍。
3. **P1｜新增 `references/visuals.md`**：写「是否需要图→一句场景句→代码产品预览→prompt 七段→落地（2x、alt、mask、静态）」；明确 dashboard 默认不生图，hero/空状态/引导才考虑。这是把 `visual-system.md:71` 一句原则变成流程的办法。
4. **P1｜方向与顺序成契约**：在 `workflow.md` 大改前加五句 Direction 卡（Product/Character/World/Moments/Signature），未获「直接做」授权则停下确认；再用固定九轮（Spacing→Color→Icons→Copy→Type→Layout→Details→Visuals→Motion）逐轮全屏改，结束按 signs 清单复验。`SKILL.md:32` 的「结构先行」只作结构范围，不替代精修顺序。
5. **P2｜补 token 与脚本**：给出 4/8/12/16 间距、400/500/600（CJK 至多 700）字重、一条缓动与三档时长、禁 hover:scale 与布局属性动画；让 `scripts/audit_typography.py` 报渐变文字、彩色 glow/shadow、emoji 图标、宽字距大写。
