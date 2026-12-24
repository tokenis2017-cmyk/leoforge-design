# Apple Design 原则内化审计

**一句话结论：部分内化，2 / 5。** LeoForge 最像一本「通用产品设计方法论 + 中文排版手册」：它在交互段落里吸收了 Apple 的几句结论——即时反馈、可中断、从当前呈现值开始、保留抓取位置；但没有内化 *Designing Fluid Interfaces* 的运动物理：弹簧、速度交接、动量投影、橡皮筋全无，材质与多模态同样空白。**最大缺口是「释放之后」没有模型**：「可中断」只有目标，没有实现与验收抓手。

评分标准：0 无对应；1 只点名/换词；2 有方向与零星可执行约束；3 关键机制可执行但不完整；4 大部分同构；5 完整、可执行、可验证。`influences.md:6` 的自述只作线索，不作内化证据。

## 1. 对照源基线

- **对照源**：`C:\Users\Administrator\.dsh\skills\apple-design\SKILL.md`——单文件 291 行、22,911 字节、mtime 2026-12-13，frontmatter 无 version/commit；社区整理，自述译自 WWDC（主要 *Designing Fluid Interfaces* WWDC 2018，另有 *Principles of Great Design* WWDC 2026、*Details of UI Typography* 2020、*Designing Audio-Haptic Experiences*），**不是 Apple 官方发布**。通读 291 行。
- **被审对象**：`E:\build-code\leoforge-design` @ `58544c7`（2026-12-24 22:02 +0800），`metadata.version` 2.0.1，工作树干净；SKILL.md 与 `C:\Users\Administrator\.dsh\skills\leoforge-design\SKILL.md` SHA-256 同为 `E135F61E…`。实读 SKILL.md(37)、visual-system.md(79)、product-patterns.md(26)、workflow.md(22)、quality-gate.md(32)、typography.md(204)、influences.md(12)、brand-profile.md(25)，及 README、CHANGELOG、scripts/validate.py。

## 2. 证据矩阵

| 维度 | 对照源可执行要求（源:行） | LeoForge 对应（文件:行）或「无」 | 判定 | 说明 |
|---|---|---|---|---|
| 1 响应 | pointerdown 即高亮；清 debounce/定时器；拖拽全程连续反馈（源:32–34） | visual-system.md:75「输入反馈即时」；quality-gate.md:25 性能实测 | 部分 | 只有「即时」目标；无 pointerdown、延迟审计、连续反馈规约。 |
| 2 直接操控 | setPointerCapture；保留抓取偏移；记录速度/位置历史（源:50–51,56） | visual-system.md:75「拖拽保留抓取位置，事件在跨子元素/失焦时正确结束」；quality-gate.md:24「拖拽跨元素、指针捕获丢失」 | 部分 | 全仓最实的对应：抓取偏移与捕获丢失入了验收；无 1:1 跟随、速度历史、指针事件机制。 |
| 3 可中断 | 不锁输入；从呈现值重启；速度连续；2D 分轴（源:67–71） | visual-system.md:75「位移动画从当前呈现状态开始、可被中断」；quality-gate.md:24「快速反向」 | 部分 | 核心一句已吸收且有测试项；缺速度连续、2D 分轴、禁止锁输入。 |
| 4 弹簧 | damping 1.0/0.8、response 0.3–0.4；仅动量回弹；参数表（源:81–96） | 无 | 缺失 | 技能文档中 spring/damping/response/弹簧/阻尼零命中；动效只是「表达趣味」的审美分类（visual-system.md:75）。 |
| 5 速度交接 + 动量投影 | 释放速度作初速（源:112–118）；指数投影 d≈0.998 后选吸附点（源:128–137） | 无 | 缺失 | 无 velocity，flick/抛掷/吸附没有任何实现路径。 |
| 6 空间一致性、方向提示、手势细节 | 出入同路径、origin 随触发源；中间帧指向终点；10px 迟滞、并行识别、拖离取消（源:145–150,165–168） | 无；仅 quality-gate.md:24 测「取消」 | 缺失 | 有取消测试，无阈值、进出路径、锚点规则。 |
| 7 橡皮筋边界 | 越界递增阻尼 + rubberband 公式（源:154–161） | 无 | 缺失 | 技能正文的「边界」均指布局/范围，无越界阻力。 |
| 8 材质与深度 | 半透明浮层、内容滚动其下；材质轻重表层级；不叠浅材质；blur+saturate；vibrancy；滚动边缘效应；材质化（源:179–187） | 仅 visual-system.md:63「阴影和透明材质可用，但须表达真实关系」 | 缺失 | 只有许可句；无层级、对比、backdrop-filter 与降级机制。 |
| 9 多模态 | 因果、同帧、节制（源:201–203） | 无 | 缺失 | 无触觉/声音反馈规则；visual-system.md:11、product-patterns.md:15 的声音只作识别或氛围。 |
| 10 减少运动 | prefers-reduced-motion 改为交叉淡入/静态并去弹性；reduced-transparency；prefers-contrast；避 5s 循环等（源:209–213） | visual-system.md:75「提供减少运动和低性能回退」；quality-gate.md:25「尊重减少运动模式」 | 部分 | 只有开关意识；无替代行为，未覆盖 reduced-transparency，高对比只是可选主题（visual-system.md:20）。 |
| 11 排版 | 字号相关 tracking（大号负字距）；行高反向；weight+size+leading；Dynamic Type；系统字体；optical sizing（源:228–242） | typography.md:9,12,33,140–143；visual-system.md:59 | 部分 + 冲突 | 行高反向、组合层级、rem 字号、Dynamic Type、系统优先均落地且更细；但大字负字距被「中文不用负字距」反转，font-optical-sizing 无。 |
| 12 八原则 | Purpose/Agency/Responsibility/Familiarity/Flexibility/Simplicity/Craft/Delight；反馈四类、wayfinding、grouping（源:249–263） | SKILL.md:10,14,16,17；workflow.md:11；quality-gate.md:16,21–25；product-patterns.md:6 | 部分 | Purpose、Simplicity、Craft 在；Agency 有取消/恢复/撤销；Responsibility（隐私、安全、AI 伤害）、Delight 无，Familiarity 只剩一致性。 |

## 3. 最有价值的发现

1. **强项：可中断是真吸收，却停在原则句。** `visual-system.md:75` 一句同时写入「保留抓取位置」「从当前呈现状态开始、可被中断」，`quality-gate.md:24` 又落成「快速反向、指针捕获丢失」的测试项——全仓最接近源的方法，区别于空喊。但没有读 presentation value、传递 release velocity 的做法，执行者仍做不对。
2. **强项：排版远超源深度，但大半不是 Apple 的功劳。** `typography.md` 的 CJK 字体栈、回退、字重与渲染验证比源 §15 细得多；与 Apple 真正同构的是行高反向、组合层级、rem 跟随用户字号、默认系统字体。应如实标注这是中文排版工程 + 少量 Apple 原则。
3. **最大缺口：没有「释放后」的物理。** 只吸收响应与可中断两句，弹簧、速度交接、动量投影全无。动效因此是静止审美：`visual-system.md:75` 只要求「表达连续性或趣味」，`quality-gate.md:30` 有「响应与动效」一项却没有判据；`quality-gate.md:25` 的真实帧/录屏取证反而比源 §11 更严，值得保留。
4. **材质、多模态、减少运动被压成许可或口号。** 「透明材质可用」不含层级（visual-system.md:63）；「声音」只是品牌识别（visual-system.md:11）；减少运动仅一句，无交叉淡入替代，也无 reduced-transparency。整类「Apple 手感」因此无法产出。
5. **冲突/失真：中文规则反转了 Apple 的字距律，责任伦理整块缺席。** Apple 对拉丁大字号用负 tracking −0.02em、leading 1.05（源:239–240）；LeoForge 禁止中文负字距、标题行高 1.15–1.45（typography.md:9,12）。对中文采取更严格 house rule 可以成立，但要注意 Unslop 的 `cjk.md:18` 允许中文大标题 −0.01/−0.02em，所以这不是来源共识；应写明这是主动选择，并给拉丁展示字保留适用规则。八原则中的 Responsibility——隐私询问时机、AI 安全、危险操作确认——技能正文中无对应，是最重的价值观缺口。

## 4. 补齐优先级

1. **P0｜新增 references/motion.md 并接入入口。** 写死参数与公式：默认 damping 1.0、response 0.3–0.4；只有动量场景 damping≈0.8；释放以指针速度为初速；`current + v/1000·r/(1−r)`（r=0.998）求投影再取最近吸附点；越界用 rubberband；起点=当前呈现值、不锁输入、2D 分 X/Y。没有参数表不算内化。
2. **P0｜把 quality-gate.md:24–25 变成可复现动作清单。** pointerdown 起 1:1；出元素仍跟踪；动画中途反向不跳；释放速度与动画连续；flick 按投影吸附；越界渐进阻力；过渡期不锁输入。每项留录屏/时间线证据，而不是只写「快速反向」。
3. **P1｜给材质深度立最小制度。** 仅在「浮层 + 下滚内容」成立时用 backdrop-filter；材质轻重表层级、不叠浅层、vibrancy 对比、reduced-transparency 降级；同时写反例，避免变成通用玻璃拟态模板。把 visual-system.md:63 的许可句改成这条。
4. **P1｜减少运动与多模态写成条件。** 减动作用交叉淡入/静态替代位移并去弹性；补 reduced-transparency、prefers-contrast；多模态依因果、同帧、节制三条，Web 无触觉就明确「不做」，停止把声音当装饰。验收要查到三条媒体查询与同帧触发。
5. **P2｜补八原则的 Responsibility 与 Familiarity，并给例外加标签。** 写隐私询问时机与最小化、AI/健康高风险护栏、确认仅用于不可逆；同名同物、同地同理；typography.md 负字距旁注明「CJK 例外，拉丁展示字仍按 Apple 负 tracking」。否则八原则只剩换词的伦理清单。
