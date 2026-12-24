# Changelog

## 2.1.0 — 2026-12-24

- 新增 [references/motion.md](references/motion.md)：motion thesis、即时响应、1:1 拖拽与抓取偏移、指针捕获、可中断与速度交接、弹簧参数、固定过渡时长与 hover 稳定、动量投影与吸附、橡皮筋、空间一致性、材质深度、多模态反馈与减少运动等价替代。
- 新增 [references/copy.md](references/copy.md)：按状态的消息层级、操作与命名、CTA 与结果全流程同名、表单、错误/权限/恢复、加载/空态/成功、帮助与链接、语气术语本地化与逐屏文案验收。
- 新增 [references/visuals.md](references/visuals.md)：是否需要图像的判断、场景句、提示词结构、真实/生成素材来源、2x 与 alt、遮罩与静态回退及实机落位验收。
- 在 [SKILL.md](SKILL.md) 中显式直连路由全部参考文件（含 `typography.md`），补充按意图直达表、注意力预算、brief 主权、责任与熟悉感原则，并收紧暖纸主题档案的显式选择条件。
- 统一排版单一事实源：[references/typography.md](references/typography.md) 独占字号、行高、字距、行宽与字重硬数字；[references/visual-system.md](references/visual-system.md) 与 [references/product-patterns.md](references/product-patterns.md) 改为引用而不重复漂移数字。中文一律禁止负字距（纯拉丁展示文字可经确认后局部豁免），明确拉丁展示例外与光学尺寸。
- [references/workflow.md](references/workflow.md) 增加五句 Direction 卡、写码前紧凑计划与两遍复审门（含相似 prompt 自测与修订留痕）、轻量新世界派生程序、去模板九轮顺序、重设计保留项与韧性契约。
- [references/product-patterns.md](references/product-patterns.md) 增加五种模式的“世界可占用层 / 平台惯例层 / 渲染自检”权限表。
- [references/quality-gate.md](references/quality-gate.md) 接入注意力预算验收、当代版式/动效/五类外观反默认清单（保留 brief 优先）、逐屏文案验收、可复现手势与动效动作、计划门核查、P0–P3 严重度、认知负荷与 persona 走查；明确静态脚本可选。
- [references/influences.md](references/influences.md) 重建为可核验来源台账：点名 Apple 社区技能属性、Impeccable 4.13.20、Anthropic 官方 `frontend-design` 41bbe19 与历史版 007561、Unslop commit 与许可，并登记源间冲突取舍。
- [references/brand-profile.md](references/brand-profile.md) 校准为“暖纸主题示范，非外部认证品牌资产”，注明其接近当前官方 `frontend-design` 的暖奶油/衬线/陶土默认 tell。
- 修正静态脚本与规则的负字距阈值一致性；修复 `check_typography.py` 的 `_mask()` 将已编译正则与 `flags` 同传 `re.sub` 导致检查崩溃的原生 bug；`audit_typography.py` 增加眉标/全大写宽字距、装饰编号与重复淡入上滑的非阻断提示；补齐 `LICENSE`（Apache-2.0）以及校验器、排版检查脚本测试和 README/维护文档。

## 2.0.1 — 2026-12-24

- 增加 [references/typography.md](references/typography.md) 与 CJK 字体栈、字号、字距、行高硬约束及 `lang`、全角标点、Web 字体授权规则。
- 增加 `scripts/check_typography.py`、`scripts/audit_typography.py` 与反 AI 卡片套娃（圆角+左粗彩条、圆角虚线套娃）的静态检查。
- `metadata.version` 升至 2.0.1，但当时漏补 `CHANGELOG` 与 `SKILL.md` 对 `typography.md` 的直接路由，导致发布校验失败；本版本一并补齐历史记录与入口路由。

## 2.0.0 — 2026-12-24

- 首次公开仓库版本。
- 将核心改为行业、项目、品牌与技术栈无关的设计决策方法。
- 将原先的品牌视觉值迁移至独立、显式选择的品牌档案；默认不加载。
- 按任务表面区分设计策略，补充产品推导方向和反过拟合验收。
- 添加无外部依赖的结构校验、回归测试、GitHub Actions 与维护说明。

## 1.0.0 — 本地原型阶段

完成初版设计方法与品牌视觉实验。此版本没有作为公开 Git 版本发布，2.0.0 为首个仓库版本。
