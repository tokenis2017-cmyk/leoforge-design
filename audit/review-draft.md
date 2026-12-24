> **审稿对象是初稿**（2026-12-24 22:17 的 `AUDIT.md`）。主报告随后已吸收主要意见：取消综合均分、纠正 Unslop CJK 与字重引用、补充源间冲突台账、收敛发布项级别。以下行号指初稿。

# LeoForge Design 审计报告复核（反方）

> 复核快照：AUDIT.md 156 行（2026-12-24 22:17 读取，行号以此为准）；并核对四份子审计、仓库实际文件与四源原文。

## 结论

“部分融合、不是换皮合集、CJK 是本地化强项”的主结论成立，但证据与评分尺需修正：四份子审计的 0–5 锚点各不相同、一处分量引用行号错误、shingle 数字不可按字面复现，且把源间冲突误记为单向缺口。2.5 只能作“四源内化均分”的粗略描述；不作综合质量分。

## 必须修正（按严重度）

1. **高｜评分锚点不统一，平均无定义。** AUDIT:21 与 apple.md:5（2=“有方向与零星可执行约束”）、claude-frontend.md:3（2=“有方向无机制”）、unslop.md:5（3=“多数可执行”）各说各话；2/2/3/3 不可直接比较，2.5 的小数位是伪精度。先统一 rubric，否则标“内化均分，非质量分”。
2. **高｜误读 Unslop 的 CJK 规则。** Unslop `cjk.md:18` 明许大标题 −0.01/−0.02em，`:15` 标题 600–700 正常。AUDIT:53 的“合理本土化”、unslop.md:27 的“禁负字距、唯一同构”不成立：`typography.md:9` 比源更严；AUDIT:118 的冲突裁决也应列出源立场。
3. **高｜行号硬伤。** AUDIT:120、unslop.md:21 引 `typography.md:50` 证“仅禁 ≤16px 的 800–900”。该行实为“等宽/代码”字体栈；该禁令只见于 `visual-system.md:50`，`typography.md` 无此句（:165 反说“标题最多 500/600”）。
4. **中｜“独立改写成立”超证据。** 按字面复算全部参考 Markdown（小写英文 token、含代码）得 2 条共享 6-gram：Unslop 署名 “unslop by damir sokolovsky heydamir https”、Impeccable `optimize.md` 的 `@font-face` 片段；最长共享 6 词，不是 AUDIT:25 的“3 条短碎片、最长 4 词”。剔代码后 Unslop 署名仍 6 词。请附脚本并写清 token 化与文件集，把“独立改写成立”降为“未发现成段英文复用（中文未覆盖）”，与 AUDIT:156 的“辅助证据”对齐。
5. **中｜“文案基本缺失”过头。** AUDIT:75/:88 称“全库只有……没有写作规则”“无错误规则”。实有 `typography.md:150`“标签短、动词开头”、`:126`“标题末不加句号”、`quality-gate.md:15` 不伪造、`product-patterns.md:12` 不伪造评价、`SKILL.md:17` 错误可行动。应为“无 design-writing 专章与逐屏验收，仅零散规则”。
6. **中｜P0/P1 膨胀。** `quality-gate.md:22` 是“可先运行”而非“要求运行”，脚本不在 README 安装契约内，构不成“打架”；“failures=2”同因 `validate()==[]`（`tests/test_validate.py:24–33`）；AUDIT:118–121 只有负字距是直接矛盾，其余含“起点/按模式”的漂移与一处断章引用（`typography.md:11` 明写“常规 14–16／阅读 16–18”，被截成“16–18”）；`typography.md:3` 已自宣“唯一细则来源”可作优先级。P0 只留负字距，其余 P1。

## 建议澄清但不阻断

- **最重要遗漏：源间冲突未登记。** Unslop `SKILL.md:89` 无条件禁渐变/彩影，Claude `41bbe19:45`、Impeccable `SKILL.md:14` 却说 brief 永远优先；Unslop `:171` 禁 bouncy springs，Apple `SKILL.md:86` 要动量场景用 damping≈0.8；Impeccable `craft-floor.md:27` 的 kicker 绝对禁也与它自己的 brief wins 冲突。报告没有“冲突→取舍→理由”表，把 LeoForge 的折中（`quality-gate.md:13`）一律记为缺口，unslop.md:40 甚至建议恢复无条件禁令（会违反另两源）。有理由的取舍不应扣分；否则“完整融合”不可定义。
- AUDIT:36 的 41bbe19 是该路径最后改动（2026-09-03），非 main HEAD（现 `719bc4d`）；AUDIT:37“哈希等于 commit”应为文件 SHA-256 `B81E2FF8…` 与 007561 内容一致。
- claude-frontend.md:3“最像 2235be”无对照证据，且 2235be 已有 writing（45–56）、两遍计划（33–35）、暖奶油 tell（31）。AUDIT:19/:75“五类外观 + template chrome”重复计数；`visual-system.md:48` 的眉标字距与禁眉标不直接冲突。

## 最终建议：是否支持 2.5/5 综合判定

**支持“部分融合”的定性；不支持把 2.5/5 当综合判定。** 2/2/3/3 在各自锚点下大体不冤（Apple、Unslop 的 2 在容差内；Impeccable、Claude 的 3 不宽），但锚点不一、平均无定义、部分扣分是“未照抄/源冲突”误罚。修正后请写“四源内化均分约 2.5（非质量分）”；要“综合”分须另立质量或行为标准。
