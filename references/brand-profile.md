# 可选主题示范：暖纸与石墨

> **定位与风险说明（先读）**：这是一个“暖纸表面 + 深石墨界面 + 铜橙点缀 + 局部衬线”的主题示范，**不是经外部品牌认证的 LeoForge 官方品牌资产，也不是任何厂商的品牌规范**。它明确命中 Anthropic 当前官方 `frontend-design` 所列的常见模板化外观之一——暖奶油/暖纸底、高对比衬线与陶土色点缀（该组合常被识别为接近 Claude 的视觉印象，见 [`41bbe19` 官方 skill](https://github.com/anthropics/skills/blob/41bbe19d1a1a7eaab5e7bb9050a417e5c6cffc8f/skills/frontend-design/SKILL.md)）。

**只有用户明确选择这套暖纸/铜橙配色（如“使用 LeoForge 暖纸配色”），或既有项目已采用这套确切 token 时才使用本档案。** 仅调用技能名、说“LeoForge 风格”“我们的设计语言”“优化 UI”，或只说“想要一点品牌感”，都不加载本文件；这些情况应从项目资产、任务与文化语境重新推导方向。若目标是“不像常见 AI 模板”，且用户没有点名暖纸主题，优先走 [workflow.md](workflow.md) 的新方向候选派生，而不是选本示范。

本文件可替换、可编辑；没有任何特定项目、业务数据、路径或外部依赖。真实品牌项目始终以其已验证的品牌资产和用户最新要求为准。

方向：偏编辑式、宁静精准的视觉氛围；暖纸表面与深石墨文字，铜橙只给关键动作、当前选择与焦点。适合客户或既有品牌本身就要求这种材料感的情况，不代表通用审美，也不因加载本文件而推翻可读性与平台惯例。

| 角色示范 | Light | Dark |
|---|---|---|
| canvas | #F6F4EF | #181917 |
| surface | #FFFFFF | #22231F |
| inset | #EEEBE4 | #2A2B27 |
| text-primary | #252722 | #F2F0E9 |
| text-secondary | #5B5E55 | #B8BAB0 |
| text-muted | #686B62 | #A2A59A |
| line-decorative | #DDDAD1 | #343630 |
| line-control | #85887D | #85887D |
| accent/action | #9C421F | #FAA77C |
| on-accent | #FFFFFF | #24140E |
| focus | #A34D2E | #FAA77C |
| success-text | #256344 | #8DD9AC |
| warning-text | #80500A | #F3C579 |
| danger-text | #A33030 | #FFA19D |
| info-text | #215F82 | #94CBE7 |

字体示范：操作采用设备匹配的系统 UI 字体；阅读标题在有品牌理由时可配明确宋体族，但不让衬线变成无差别装饰。所有字号、行高、字距（含中文禁负字距）、字重、字体栈与授权硬约束均以 [typography.md](typography.md) 为唯一来源，不在此另设数值。正文、按钮、表单与状态文案按 [copy.md](copy.md) 验收；铜橙强调面积遵守 [visual-system.md](visual-system.md) 的注意力预算，不铺满卡片和背景。

落地时：把表中角色映射到项目现有语义 token，不在各页面硬编码色值；逐项验证文字/背景、焦点环、边框与强调按钮在真实透明叠加和亮暗主题下的对比度（普通文本至少 4.5:1，大文本与关键非文本指示至少 3:1）。若用户提供了更新品牌资产或明确偏好，优先其要求。
