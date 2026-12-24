# 字体与排版（中文优先）

字体同时决定可读性与气质，不是最后的装饰。本文件是排版的唯一细则来源：`visual-system.md` 只保留决策框架。含文字的界面都必须遵守；数值是安全起点，不是风格默认值，偏离要写明理由并实测。

## 1. 硬约束（违反即缺陷）

1. **字体栈显式包含中文回退**：拉丁/数字字体 → 中文字体 → 通用族。禁止只写拉丁字体或只写 `sans-serif`；禁止虚构字体名。
2. **中文不用斜体**：强调用字重、颜色、下划线或着重号；中文内容里的 `em`、`i`、`cite` 显式 `font-style: normal`。
3. **中文不用负字距**：`letter-spacing` 不得为负；正文 0，标题 0–0.06em。Tailwind 的 `tracking-tight` / `tracking-tighter` 是负值，禁止用于中文。纯拉丁展示文字可基于光学尺寸例外，但必须确认该处不含中文并实测；在含中文的混合项目中，静态检查默认对负字距报错，已人工确认该元素为纯拉丁展示块后，可用行内 `typography-ok` 注释局部豁免并重跑实机检查。
4. **只用字体真实存在的字重**：不确定就用 400/700。请求 300/500/600 而字体没有对应字面时，浏览器会静默取整到最近字重，层级在跨平台跳变；完全没有粗体字面时还会合成加粗。中文密集文本建议 `font-synthesis: none` 并验证。
5. **中文正文不小于 13px**：常规 14–16px，阅读型 15–17px（长文可至 18px）；12px 仅限次要元信息且需实测可读。
6. **中文正文行高不低于 1.5**：作业高密 1.55–1.65，常规 1.5–1.75，阅读型 1.7–1.9；标题行高 1.15–1.45（展示标题 1.18–1.35），禁止 1 或更小（Tailwind `leading-none`）。中文没有升部与降部，字身撑满字框，行高偏小会明显发挤。
7. **中文正文每行 28–40 字**：用 `max-width: 28–40em` 直接控制；不要套用英文 60–75 字符的规则。
8. **中文标点用全角**：，。、；：！？（）《》“”‘’——……·；ASCII 标点不混进中文句子。
9. **中英混排不断词**：不全局 `word-break: break-all`；按需用 `overflow-wrap: break-word` 与 `line-break: strict`。
10. **声明正确语言**：`<html lang="zh-CN">`（或 `zh-Hans`、`zh-TW`、`ja`、`ko`），否则浏览器可能选错地区字形（Han 统一）。
11. **字体必须可授权、可加载**：系统字体（苹方、微软雅黑、HarmonyOS Sans 等）只能通过系统字体栈或 `local()` 引用，不要打包成 woff2 分发；开源字体（思源、Noto、霞鹜文楷等 OFL）子集化后分发并保留许可文件；其他“免费商用”字体落地前确认许可条款。Web 字体要子集或 `unicode-range` + `font-display: swap` + 度量回退。
12. **不伪造验证**：实际生效字体、是否回退、是否合成粗体或斜体，必须看真实渲染；不能验证就写明未验证。

## 2. 选字体的顺序（证据优先）

1. 已有品牌、设计系统或平台规范 → 直接遵守，记录字体文件与授权。
2. 无规范的工具型与系统型界面 → 平台原生字体（见 §3），渲染最稳、风险最低。
3. 需要跨平台一致的品牌感 → 可授权开源中文字体（思源黑体与思源宋体、Noto Sans SC 与 Noto Serif SC、阿里巴巴普惠体、HarmonyOS Sans SC、霞鹜文楷等），必须子集化 + 度量回退 + 授权确认。
4. 表达型与编辑感 → 标题或短文本可用宋体、楷体、圆体或展示字体；正文仍用可读性高的黑体。
5. 任何情况都不虚构字体名。用 `fc-list`、DevTools → Computed → Rendered fonts 或 `document.fonts.check('16px "X"', '中文')` 验证。

配对原则：

- 同源配对最稳：思源黑体 + 思源宋体、Noto Sans SC + Noto Serif SC、苹方 + 宋体-简。
- 拉丁与中文的视觉重量要匹配（如 Inter 500 对应苹方 Medium），x-height 差异过大时用字号微调。
- 一个界面最多两个中文字族（正文黑体 + 标题宋体或展示体），再加一个拉丁或数字字体。
- 中文可用字重通常少于拉丁，层级更多靠字号、间距与颜色，不要只靠字重拉层级。
- 不要为了“高级感”给中文配纯拉丁展示字体（如仅用于英文标题的 Didone、压缩体）；气质应由中文字形承担。

## 3. 字体栈（拉丁在前，中文在后）

浏览器按字符逐个回退，所以拉丁与数字字体在前、中文在后，数字和英文才会用拉丁字体。

| 场景 | 推荐栈 |
|---|---|
| macOS / iOS | `-apple-system, "SF Pro Text", "PingFang SC", "Hiragino Sans GB", "Heiti SC", sans-serif` |
| Windows | `"Segoe UI", "Microsoft YaHei UI", "Microsoft YaHei", sans-serif` |
| Android | `Roboto, "Noto Sans CJK SC", "Noto Sans SC", sans-serif` |
| HarmonyOS | `"HarmonyOS Sans SC", "HarmonyOS Sans", sans-serif` |
| Linux | `"Noto Sans CJK SC", "Source Han Sans SC", "WenQuanYi Micro Hei", sans-serif` |
| 跨平台 UI | `system-ui, -apple-system, "Segoe UI", Roboto, "PingFang SC", "HarmonyOS Sans SC", "Microsoft YaHei UI", "Noto Sans CJK SC", sans-serif` |
| 宋体 / 编辑感 | `"Songti SC", "Noto Serif CJK SC", "Source Han Serif SC", "STSong", serif`（正文不小于 16px） |
| 楷体 / 引用 | `"Kaiti SC", "STKaiti", "KaiTi", "LXGW WenKai", serif` |
| 等宽 / 代码 | `"SF Mono", "JetBrains Mono", "Cascadia Mono", Consolas, "PingFang SC", "Microsoft YaHei UI", monospace` |
| 繁体 | `"PingFang TC", "Microsoft JhengHei", "Noto Sans CJK TC", sans-serif` |
| 日文 / 韩文 | `"Hiragino Sans", "Yu Gothic", "Noto Sans JP"` / `"Apple SD Gothic Neo", "Malgun Gothic", "Noto Sans KR"` |
| Emoji | `"Apple Color Emoji", "Segoe UI Emoji", "Noto Color Emoji"`（不要用 emoji 代替图标） |

要点：

- 3–6 个家族足够；只写你确认存在的字体，不要堆砌。
- 等宽栈也要带中文字体，否则中文注释会回退到不可控字体。
- 不要把日文字体排进简体栈，也不要用简体字体排繁体或日文。
- 需要精致数字时把 Inter、DIN、SF、Roboto 等放在最前，并配 `font-variant-numeric: tabular-nums`。
- 只写 `serif` 会让 Windows 落到中易宋体（SimSun），笔画极细、锯齿感明显；中文衬线必须显式写宋体族。
- 只写 `"PingFang SC"` 而不带 Windows 与 Android 回退，等于把排版交给对方系统的默认字体。

Web 字体模板（子集 + swap + 度量回退；`unicode-range` 与度量数值必须按实际字体测量，不要照抄）：

```css
@font-face {
  font-family: "Brand Sans";
  src: url("/fonts/brand-sans.woff2") format("woff2");
  font-display: swap;
  unicode-range: U+0000-00FF, U+2000-206F, U+3000-303F, U+4E00-9FFF, U+FF00-FFEF;
}
@font-face {
  font-family: "Brand Sans Fallback";
  src: local("PingFang SC"), local("Microsoft YaHei UI"), local("Noto Sans CJK SC");
  size-adjust: 100%;
  ascent-override: 95%;
  descent-override: 22%;
  line-gap-override: 0%;
}
body { font-family: "Brand Sans", "Brand Sans Fallback", system-ui, sans-serif; }
```

子集说明：示例里的 `U+4E00-9FFF` 覆盖整个常用汉字区，仍是数千字形、文件很大。真实项目应按实际用字子集化（如 fonttools 的 `pyftsubset`、构建期抽取、或字体服务按切片下发），并验证子集覆盖全部用字（含生僻字、标点、少数民族文字）。

## 4. 中文排版细则

### 字号与行高（起点，按表面模式调整）

| 用途 | 字号 | 行高 | 备注 |
|---|---|---|---|
| 密集工具正文 / 表格 | 13–14px | 1.55–1.65 | 12px 仅次要元信息 |
| 常规 UI 正文 | 14–16px | 1.5–1.75 | |
| 阅读型正文 | 15–17px | 1.7–1.9 | 长文可至 18px，配 28–40em 行宽 |
| 区块标题 | 18–24px | 1.3–1.45 | |
| 页面标题 | 24–32px | 1.25–1.4 | |
| 展示标题 | 32–56px | 1.18–1.35 | 中文墨量大，比拉丁方案小 10–15%；更大字号需按容器宽度实测 |

### 字距

- 中文正文 `letter-spacing: 0`；不用 em 级大字距制造“高级感”。
- 中文标题 0–0.06em（想加呼吸感用 0.02–0.06em）；中文负值禁止。纯拉丁展示文字可基于光学尺寸例外，须确认不含中文并实测。
- 支持光学尺寸的字体在 Web 上可启用 `font-optical-sizing: auto`；纯拉丁大标题的负 tracking 按实际字体光学尺寸微调，不设脱离字体的固定豁免值。
- 大写与宽字距是拉丁手法，不套到中文标签。

### 字重

- 常见可用字重（落地前实测）：苹方 6 档（Ultralight–Semibold）且没有 Bold，请求 700 会落到 Semibold；微软雅黑 Light / Regular / Bold；思源黑体 7 档（ExtraLight–Heavy）；Noto Sans SC 多档或可变；宋体-简 Light / Regular / Bold / Black；HarmonyOS Sans SC 以实际文件的字重为准。
- 先确认字体实际档位：正文 400，UI 标签/强调 500，标题 600–700（字体确有该档位时）；展示大标题（>=32px）可用 700–900，但须实际提供并实测。不确定就用 400/700；需要跨平台一致时，不要依赖 500/600 与 700 的差异。
- 中文没有斜体传统，`font-style: italic` 只会得到合成倾斜，禁止。
- 正文不要用 200/300 的细字重：中文笔画多，低分辨率下会发虚断裂。

### 强调

```css
em, i, cite { font-style: normal; }
em {
  font-weight: 600;              /* 字体确有该字重时；否则用 700 */
  text-emphasis: filled circle;  /* 着重号 */
  text-emphasis-position: under; /* 中文着重号在字下方 */
}
```

### 标点、禁则与混排

- 全角标点；中文引号“”‘’；书名号《》；破折号——；省略号……；间隔号·。
- 标题末尾不加句号；列表项是否加标点要全站一致。
- 行首行尾禁则：按需启用 `line-break: strict`，避免闭合标点落在行首；标题用 `text-wrap: balance` 减少孤字。
- 标点挤压与中英间距：优先 `text-spacing-trim: normal` 与 `text-autospace: normal`（CSS Text 4，渐进增强，需实测目标浏览器）；动态数据里不要手写空格。
- 数字用半角阿拉伯数字；金额、编号、指标用 `font-variant-numeric: tabular-nums` 对齐；数字与单位之间不换行（`white-space: nowrap` 或不换行包裹）。
- 竖排仅在方向需要时使用：`writing-mode: vertical-rl`，数字纵中横用 `text-combine-upright: all`；必须验证标点旋转、滚动方向与可访问性。

### 繁简日韩

- 用对应地区字体与 `lang`；不要用简体字体排繁体或日文。
- 同一码位在不同地区字形不同（Han 统一），`lang` 缺失会导致字形与标点错位。

## 5. 实现与平台

- **Web**：字体栈、字号、行高、字距、字重只定义一次（CSS 变量或 token），组件引用 token，不在组件里零散写 `font-family`。
- **Web 字号单位**：用 `rem` / `em` 表达字号以尊重用户字号设置；不要用 `transform: scale()` 放大文字；不要用 `user-scalable=no` 或 `maximum-scale=1` 禁止缩放。
- **Tailwind**：覆盖 `fontFamily.sans` / `serif` / `mono`（v4 为 `--font-sans` 等），不要靠默认 `font-sans` 兜中文；中文禁用 `tracking-tight`、`tracking-tighter`、`italic`、`leading-none`，正文禁用 `font-extralight` / `font-light`。
- **移动端**：`-webkit-text-size-adjust: 100%` 避免横屏文字被浏览器擅自放大；验证系统字号放大后的折行。
- **iOS**：用系统苹方与 Dynamic Type（`preferredFont`），文字用可缩放单位；苹方没有 Bold，粗体用 `.semibold`。
- **Android**：文字用 `sp`，显式设置 `lineHeight`；中文由系统 Noto Sans CJK 承担，不要给中文套拉丁字体文件。
- **HarmonyOS**：中文用 HarmonyOS Sans SC。
- **设计工具**：交付前确认中文字体在本机已安装、文件内无缺字回退；只写 `Inter` 这类拉丁字体的设计稿在实现时会走样。

## 6. 按表面模式的排版起点

- **Operate**：13–14px 正文、1.55–1.65 行高；标签短、动词开头；数字等宽对齐；层级靠间距与 400/600–700 字重。
- **Read**：15–17px 正文（长文可至 18px）、1.7–1.9 行高、28–40em 行宽；标题与正文比例克制；长文用宋体需不小于 16px 并验证可读性。
- **Persuade**：展示标题可比正文大 3–5 倍，但中文要按视觉重量收小；价格、条件、证据等关键信息用可读字号，不做装饰性小字。
- **Experience**：允许展示字体与竖排，但仍要满足最小字号、对比度与退出路径；内容是主角时外层字体保持安静。
- **Monitor**：数字、单位、时间统一对齐（`tabular-nums`）；异常用字重、颜色与形态共同表达，不只靠颜色。

## 7. 常见失败模式

| 失败写法 | 为什么糟 | 修正 |
|---|---|---|
| `font-family: Inter, sans-serif` | 中文回退不可控，跨平台不一致 | 显式加中文字体或 `system-ui` |
| 只写 `"PingFang SC"` | Windows 与 Android 无此字体，排版交给系统默认 | 补齐跨平台回退栈 |
| Tailwind `font-serif` 用于中文标题 | Windows 落到 SimSun，笔画极细、锯齿明显 | 显式宋体族（Songti SC / 思源宋体） |
| `letter-spacing: -0.02em`、`tracking-tight` 用于中文 | 字形相互挤压 | 正文 0，标题 0–0.06em |
| `font-style: italic`、`italic` 类用于中文 | 合成倾斜，笔画发糊 | 用字重、颜色或着重号 |
| `font-weight: 200/300`、`font-light` 做中文正文 | 细笔画在屏幕上发虚 | 正文 400，标题 600–700；展示大标题可用 700–900 |
| 依赖 `500/600` 但字体只有 400/700 | 字重被静默取整，层级跨平台跳变 | 确认字重，或改用字号与间距 |
| 中文正文 `line-height: 1.2–1.4` | 中文无升部降部，视觉过挤 | 正文不低于 1.5，阅读型 1.7 以上 |
| 中文标题 `leading-none` | 行高 1 会让上下行笔画粘连 | 标题 1.15–1.45 |
| 中文正文 11–12px | 笔画密集，读不清 | 不小于 13px，常规 14–16px |
| `text-transform: uppercase` 加 `letter-spacing: 0.2em` 套中文 | 拉丁手法，中文变成散字 | 中文标签不加宽字距 |
| ASCII 标点混进中文 | 排版不专业 | 用全角标点 |
| 中文字之间手动加空格 | 破坏字面与断行 | 去掉空格，用字号与行距调节 |
| 全局 `word-break: break-all` | 英文单词与数字被切断 | `overflow-wrap: break-word` 加 `line-break: strict` |
| 中文大标题配负字距 | 字形相互挤压 | 中文禁用负字距，标题字距 0–0.06em，并按中文视觉重量比拉丁方案收小 10–15% |
| 引入完整中文字体（数 MB） | 首屏阻塞、布局跳动 | 子集、`unicode-range`、swap 与度量回退 |
| 把苹方或微软雅黑打包成 woff2 | 系统字体授权不允许再分发 | 用系统字体栈或 `local()`；需要分发就换开源字体 |
| 虚构字体名（如“苹方 Pro”） | 加载失败后静默回退 | 只写验证过的字体名 |
| 全局 `-webkit-font-smoothing: antialiased` | macOS 上中文变细发虚 | 不全局设置，按需实测 |
| 用 `transform: scale()` 放大文字 | 模糊、像素化 | 直接改 `font-size` |
| 缺 `lang` 或用简体字体排繁体 | 字形与标点不合规范 | 声明 `lang` 并用对应地区字体 |
| 渐变、描边或发光文字用于小字号或正文中文 | 笔画断裂、可读性下降 | 正文与小标签禁用；仅 brief/方向明确且经实机验证可读的展示时刻才考虑，不因字号大就自动豁免 |

## 8. 交付前 60 秒自检

1. 字体栈里有没有中文字体？Windows 与 Android 的回退写了吗？
2. 中文有没有出现负字距、斜体、宽字距大写？
3. 正文是否不小于 13px（阅读型 15–17px）、行高不低于 1.5？标题行高是否不小于 1.15？
4. 正文是否 28–40 字一行？窄屏有没有孤字、断词、标点行首？
5. 标点是否全角？中英之间有没有手写空格？数字要不要 `tabular-nums`？
6. `lang` 声明了吗？Web 字体是否子集 + swap + 度量回退？
7. 实际渲染里生效的是哪个字体？有没有合成粗斜体或意外回退？

## 9. 验收（证据）

- 用真实中文文案渲染：含全角标点、数字、英文混排、长字符串、极值与空状态；不用 Lorem ipsum。
- 确认实际生效字体：DevTools → Computed → Rendered fonts，或 `document.fonts.check('16px "X"', '中文')`。
- 确认没有合成粗体或斜体（`font-synthesis`），没有意外回退到点阵宋体。
- 检查 100% 与 200% 缩放、系统字号放大、亮暗主题、窄屏折行与禁则、标题孤字。
- 检查字体加载：FOIT 与 FOUT、布局跳动、子集是否覆盖全部用字。
- 无法在目标平台验证时写明“未验证：某平台字体回退与渲染”。

## 10. 记录

把字体栈、字号与行高与字距与字重表、回退与授权写进项目设计源（DESIGN.md、tokens 或团队文档），不要写回本技能。
