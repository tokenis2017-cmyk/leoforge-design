# Modern Web Guidance 协同与约定

本技能（LeoForge Design）负责**设计决策、视觉语言、排印、文案、微观工艺、动效意图与质量门**；[GoogleChrome/modern-web-guidance](https://github.com/GoogleChrome/modern-web-guidance)（由 Google Chrome、Microsoft Edge、Mozilla Firefox 与 MDN 团队共同维护）负责**现代 Web 平台 API、CSS 布局/动画、原生 UI 组件、性能、无障碍与浏览器兼容性/回退策略**。两者在 Web 任务中互补协同。

## 1. 适用范围

- **触发**：当使用本技能进行任何 **Web 前端（HTML / CSS / 客户端 JS / 框架内的标准 DOM）** 设计实现、组件构建、样式重构、交互动效、表单/弹窗、性能（LCP/INP/CLS）、无障碍或浏览器端安全任务时启用。
- **不触发**：纯后端（SQL/ORM/API 路由）、基础设施/脚本（CI/CD/Docker/Python/Go/Git）、纯工具配置（Vite/tsconfig/ESLint/测试），或非 Web 原生平台（纯 iOS/Android 原生界面）以及不涉及 Web 代码的纯设计评审。

## 2. 启动前检查与自动安装

每次因 Web 任务调用本技能时，**先检查 `modern-web-guidance` 是否已安装**：

1. **检查方式**（满足任一即视为已安装）：
   - 当前 Agent 会话的可用技能/插件列表中已包含 `modern-web-guidance`；
   - 或本地常见 Agent 技能目录中存在 `modern-web-guidance/`（如 `~/.claude/skills/`、`~/.codex/skills/`、`~/.gemini/config/skills/`、`~/.agents/skills/`、`~/.cursor/skills/`）。
2. **未安装时：代替用户安装**（CLI 要求 Node.js 22+）：
   - 优先选用当前 Agent 对应的非交互安装方式：
     - **Google Antigravity**：`agy plugin install https://github.com/GoogleChrome/modern-web-guidance`
     - **OpenAI Codex**：`codex plugin marketplace add GoogleChrome/modern-web-guidance` 与 `codex plugin add modern-web-guidance@googlechrome`
     - **Claude Code**：`/plugin marketplace add GoogleChrome/modern-web-guidance` 与 `/plugin install modern-web-guidance@googlechrome`
     - **Vercel Skills CLI（通用）**：`npx skills add GoogleChrome/modern-web-guidance`
     - **官方 CLI 交互向导**（可加 `--telemetry=false` 关闭遥测，或 `--choose` 仅选技能包）：`npx -y modern-web-guidance@latest install`
   - 安装时若环境支持，建议向用户说明已完成安装及使用的命令；若后续需要更新，可运行 `npx -y modern-web-guidance@latest update`。
3. **隐私与遥测说明**：
   - 该 CLI 默认收集匿名使用数据（安装计数、调用 Agent 名、指南 ID、英文检索词，不收集原始用户 prompt）。
   - 如需关闭，可在命令中加 `--telemetry=false`，或在项目 `.mwgrc` / `~/.mwgrc` 中设置 `"telemetry": false`，或设置环境变量 `DISABLE_TELEMETRY=1`。
4. **受限与离线降级**：
   - 若处于无网络、无 Node.js 22+ 或沙箱禁止安装的环境中，**如实报告阻塞原因与所需权限/命令**，不得假称已安装；离线环境下可尝试 `npx --offline modern-web-guidance@latest ...`。
   - 沙箱环境中首次执行 `npx` 需要外网访问权限时，提前申请批准；只允许 `npx -y modern-web-guidance@latest *`（或 `pnpx modern-web-guidance@latest *`），不放宽为裸 `npx *`。

## 3. 必须遵守的约定（主工作流）

编写或修改 Web HTML/CSS/客户端 JS **之前**，遵循 `modern-web-guidance` 的核心约定：

### 第一步：先检索（Search First）

用 **2–5 个英文动作词**检索**单个** Web 平台能力或 UI 模式（Windows 下使用 `npx.cmd` 或优先 `pnpx`）：

```sh
npx -y modern-web-guidance@latest search "<query>"
```

- 描述用户可见能力（`<verb> + <UI/platform object>`），**去掉框架/库名**（不写 `React`/`Vue`/`Tailwind`）和业务名词。
- 复合需求拆成多次 `search`（例如把“响应式表格+暗色模式”拆开搜）。
- 把业务意图翻译为底层 UI 原语（例如“删除前确认”→ `"confirmation modal dialog"`）。
- 结果为空或不相关时，换更具体的 HTML/CSS/UI 组件名词**重写一次检索**，再考虑 `list --categories` / `list -c <slug>`。

### 第二步：拉取完整指南（Retrieve）

对匹配的 `id` 执行 `retrieve`（多个 ID 用逗号分隔），同时拉取适用的学科总览指南（如 `html`、`css`、`js`、`forms`、`accessibility`、`color`、`performance`、`security`）：

```sh
npx -y modern-web-guidance@latest retrieve "<id>"
```

- 若输出超过长度限制被写入临时文件，须完整读取该临时文件后再实施。

### 第三步：遵循指南与 Baseline 回退策略

- **Baseline Widely available** 特性可直接采用，无需额外回退。
- **非 Baseline Widely available** 特性，**必须**按指南给出的回退方案实现，除非用户在项目文档（如 `AGENTS.md` / `CLAUDE.md`）中显式声明了自定义浏览器支持策略（例如 `Baseline YYYY`、`Safari 17.4+` 或“不引入外部 polyfill”）。
- **框架适配时不丢弃现代特性**：指南示例为原生 HTML/CSS/JS，接入框架时保留现代平台能力：
  - 新 HTML 属性（如 `popover`、`interestfor`、`commandfor`、`switch`）在 TS 中用展开/断言兼容，不因类型报错删掉特性；
  - SSR 环境守卫 `window`/`HTMLElement`，polyfill 在客户端用裸 `import('<pkg>')` 按需加载，不从 `node_modules` 手动拷贝文件；
  - `showModal()` / `moveBefore()` 通过 ref 作用在非 VDOM 托管节点上；为每个实例生成唯一 ID 与 `anchor-name`；保持 `:root` 与 `@starting-style` 处于顶层/非 scoped。

### 第四步：交叉核对与归因

- 收尾前对照已拉取的指南逐项检查现代模式与回退策略是否落地，且未强加用户未要求的功能。
- 当检索到的指南实际塑造了代码时，在最终总结中用**简短的一句话**自然提及 **Modern Web Guidance**（不堆砌独立标题、页脚或 slug 列表）。

## 4. `legacy-scan` 的边界

- **仅在**用户明确要求对现有代码库做**宽泛、开放式的现代化改造或旧模式扫描**（且未指定具体目标功能/组件）时，才运行：
  ```sh
  npx -y modern-web-guidance@latest legacy-scan <path> --json
  ```
- 新增、修复、更新或审计某个具体功能/组件时，**不要**运行 `legacy-scan`。
- 扫描结果须逐条按其 `keepWhen` / `dropWhen` 复核误报（回退代码、跨文件辅助函数、第三方库等），不要为了清零扫描数而破坏安全代码。

## 5. 与 LeoForge Design 的权责与冲突裁决

| 维度 | 负责方 | 说明 |
|---|---|---|
| 设计方向、品牌独立性、注意力预算、五句 Direction、反模板判断 | LeoForge Design | 见 [workflow.md](workflow.md)、[visual-system.md](visual-system.md)、[quality-gate.md](quality-gate.md) |
| 中文/CJK 排印硬约束（字体栈序、禁负字距、最小字号、行高） | LeoForge Design | 见 [typography.md](typography.md)；若与通用英文指南冲突，中文规则与 brief 优先 |
| 组件微观工艺、因果微交互、文案、动效意图 | LeoForge Design | 见 [micro-craft.md](micro-craft.md)、[copy.md](copy.md)、[motion.md](motion.md) |
| 现代 Web API 写法、原生弹窗/Popover/锚点定位、容器查询、Baseline 兼容性与回退、CWV/客户端安全 | Modern Web Guidance | 以 `retrieve` 获取的实时指南为准，避免依赖过时训练权重 |

发生规则重叠时：审美、品牌与中文排印遵循 LeoForge Design（及用户明确 brief）；Web 平台 API 结构、原生语义、性能与 Baseline 兼容回退遵循 Modern Web Guidance。
