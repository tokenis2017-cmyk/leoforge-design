"""Chinese-first typography checker for HTML/CSS/JSX-like UI sources.

Stdlib only. Reports likely violations of references/typography.md. It is
evidence, not proof: the actual rendered font, fallback and synthesis must
still be confirmed in a real browser.

Usage:
    python scripts/check_typography.py <file-or-dir> [--cjk] [--strict] [--json]
    python scripts/check_typography.py <file-or-dir> --allow italic-cjk,lang-missing

Suppress a single line with a `typography-ok` comment on that line.
"""
from __future__ import annotations

import argparse
import bisect
import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path

TEXT_SUFFIXES = {
    ".html", ".htm", ".css", ".scss", ".less",
    ".jsx", ".tsx", ".vue", ".svelte", ".astro",
}
STYLE_SUFFIXES = {".css", ".scss", ".less"}
SKIP_DIRS = {
    ".git", "node_modules", "dist", "build", ".next", ".nuxt",
    "coverage", "__pycache__", ".venv", "venv",
}

CJK_RANGE = "\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff"
CJK_CHAR = re.compile(f"[{CJK_RANGE}]")

CJK_FAMILY = re.compile(
    r"(?i)(ping\s?fang|hiragino\s+sans\s+gb|heiti\s*sc|stheiti|microsoft\s+yahei|yahei|jhenghei|"
    r"noto\s+(?:sans|serif)\s+(?:cjk|sc|tc|jp|kr|hk)\b|source\s+han\s+(?:sans|serif)|"
    r"harmonyos\s+sans|mi\s+sans|songti|stsong|kaiti|stkaiti|fangsong|youyuan|simhei|"
    r"lxgw\s+wenkai|smiley\s+sans|wenquanyi|alibaba\s+puhuiti|阿里巴巴|思源|苹方|微软雅黑|宋体|黑体|楷体|圆体)"
)
LEGACY_FAMILY = re.compile(r"(?i)\b(simsun|nsimsun|fangsong|simhei|youyuan|fixedsys)\b")
SYSTEM_GENERIC = re.compile(
    r"(?i)\b(system-ui|ui-sans-serif|ui-serif|ui-monospace|ui-rounded|-apple-system|blinkmacsystemfont)\b"
)
TERMINAL_GENERIC = re.compile(r"(?i)\b(sans-serif|serif|monospace|cursive|fantasy)\b")

FONT_FAMILY_CSS = re.compile(r"(?i)(?<![\w-])font-family\s*:\s*([^;{}]{0,400})")
FONT_FAMILY_JS = re.compile(r"(?i)fontFamily\s*:\s*[\"'`]([^\"'`\n]{0,400})[\"'`]")
FONT_FAMILY_OBJ = re.compile(r"(?i)fontFamily\s*:\s*\{([^{}]{0,800})\}")
FONT_VAR = re.compile(r"(?i)--font-[\w-]+\s*:\s*([^;}{]{0,400})")
FONT_SHORTHAND = re.compile(r"(?i)(?<![\w-])font\s*:\s*([^;{}]{0,400})")

SHORTHAND_KEYWORD = (
    r"(?:italic|oblique|normal|small-caps|bold|bolder|lighter|\d{3}|"
    r"ultra-condensed|extra-condensed|condensed|semi-condensed|semi-expanded|"
    r"expanded|extra-expanded|ultra-expanded)"
)
SHORTHAND_PARTS = re.compile(
    r"(?i)^\s*(?P<prefix>(?:" + SHORTHAND_KEYWORD + r")\s+)*"
    r"(?P<size>\d*\.?\d+)(?P<sizeunit>px|rem|em|pt|%|vw|vh)?"
    r"(?:\s*/\s*(?P<lh>\d*\.?\d+)(?P<lhunit>px|rem|em|%)?)?"
    r"\s+(?P<family>.+?)\s*$"
)
SHORTHAND_SKIP = re.compile(
    r"(?i)\b(inherit|initial|unset|revert|caption|icon|menu|message-box|small-caption|status-bar)\b"
)

FONT_SIZE = re.compile(r"(?i)(?<![\w-])font-size\s*:\s*(\d*\.?\d+)\s*(px|rem|em|pt|%)?")
FONT_SIZE_JS = re.compile(r"(?i)fontSize\s*:\s*[\"'`]?(\d*\.?\d+)\s*(px|rem|em|pt|%)?")
LINE_HEIGHT = re.compile(r"(?i)(?<![\w-])line-height\s*:\s*(\d*\.?\d+)\s*(px|rem|em|%)?")
LINE_HEIGHT_JS = re.compile(r"(?i)lineHeight\s*:\s*[\"'`]?(\d*\.?\d+)\s*(px|rem|em|%)?")
LETTER_SPACING = re.compile(r"(?i)(?<![\w-])letter-spacing\s*:\s*(-?\s*\d*\.?\d+)\s*(em|rem|px)?")
LETTER_SPACING_JS = re.compile(r"(?i)letterSpacing\s*:\s*[\"'`]?(-?\s*\d*\.?\d+)\s*(em|rem|px)?")
FONT_WEIGHT = re.compile(r"(?i)(?<![\w-])font-weight\s*:\s*(\d{3})\b")
FONT_WEIGHT_JS = re.compile(r"(?i)fontWeight\s*:\s*[\"'`]?(\d{3})\b")

TW_SIZE_ARBITRARY = re.compile(r"(?<![\w-])text-\[(\d*\.?\d+)(px|rem|em|pt)\]")
TW_SIZE_NAMED = {
    "text-xs": 12.0, "text-sm": 14.0, "text-base": 16.0, "text-lg": 18.0,
    "text-xl": 20.0, "text-2xl": 24.0, "text-3xl": 30.0, "text-4xl": 36.0,
    "text-5xl": 48.0, "text-6xl": 60.0, "text-7xl": 72.0, "text-8xl": 96.0,
    "text-9xl": 128.0,
}
TW_LEADING_ARBITRARY = re.compile(r"(?<![\w-])leading-\[(\d*\.?\d+)\]")
TW_LEADING_NAMED = {
    "leading-none": 1.0, "leading-tight": 1.25, "leading-snug": 1.375,
}
TW_TRACKING_ARBITRARY = re.compile(r"(?<![\w-])tracking-\[(-?\d*\.?\d+)(em|px)\]")
TW_TRACKING_NAMED = {
    "tracking-tighter": -0.05, "tracking-tight": -0.025,
    "tracking-widest": 0.1,
}
TW_ITALIC = re.compile(r"(?<![\w-])italic(?![\w-])")
TW_LIGHT_WEIGHT = re.compile(r"(?<![\w-])font-(?:thin|extralight|light)(?![\w-])")
TW_HEAVY_WEIGHT = re.compile(r"(?<![\w-])font-(?:extrabold|black)(?![\w-])")

WORD_BREAK_ALL = re.compile(
    r"(?i)word-break\s*:\s*break-all|wordBreak\s*:\s*[\"'`]break-all[\"'`]"
)
UPPERCASE = re.compile(
    r"(?i)text-transform\s*:\s*uppercase|textTransform\s*:\s*[\"'`]uppercase[\"'`]"
    r"|(?<![\w-])uppercase(?![\w-])"
)
WIDE_TRACKING = re.compile(r"(?i)letter-spacing\s*:\s*0\.(?:1[5-9]|[2-9])\d*\s*em")
ANTIALIAS = re.compile(r"(?i)-webkit-font-smoothing\s*:\s*antialiased")
FONT_FACE = re.compile(r"(?i)@font-face\s*\{[^{}]*\}")
EXTERNAL_FONT_CDN = re.compile(
    r"(?i)(fonts\.googleapis\.com|fonts\.gstatic\.com|use\.typekit\.net|fonts\.bunny\.net|cdn\.jsdelivr\.net/npm/@fontsource)"
)
HTML_TAG = re.compile(r"(?i)<html\b[^>]*>")
TABLE_MARKUP = re.compile(r"(?i)<t[dh]\b|<table\b")
TABULAR_NUMS = re.compile(r"(?i)tabular-nums|font-variant-numeric\s*:\s*[^;}]*tabular-nums")

ASCII_PUNCT_AFTER_CJK = re.compile(f"[{CJK_RANGE}][,.;:!?()]+")
ASCII_PUNCT_BEFORE_CJK = re.compile(r"[,.;:!?()]+" + f"[{CJK_RANGE}]")
CJK_SPACE_CJK = re.compile(f"[{CJK_RANGE}][ \t\r\n]+[{CJK_RANGE}]")

IGNORE_MARK = "typography-ok"
MAX_PER_RULE = 12

ERROR = "error"
WARN = "warn"
INFO = "info"


@dataclass
class Finding:
    path: str
    line: int
    severity: str
    rule: str
    message: str
    snippet: str


def to_px(value: float, unit: str | None, base: float = 16.0) -> float:
    unit = (unit or "px").lower()
    if unit == "pt":
        return value * 96 / 72
    if unit in {"rem", "em"}:
        return value * base
    if unit == "%":
        return value * base / 100
    return value


def _line_offsets(text: str) -> list[int]:
    return [index for index, char in enumerate(text) if char == "\n"]


def _line_of(offsets: list[int], index: int) -> int:
    return bisect.bisect_right(offsets, index) + 1


def _mask(text: str, pattern: re.Pattern[str], flags: int = 0) -> str:
    if isinstance(pattern, str):
        compiled = re.compile(pattern, flags)
    elif flags:
        compiled = re.compile(pattern.pattern, pattern.flags | flags)
    else:
        compiled = pattern
    return compiled.sub(lambda match: "\x00" * len(match.group(0)), text)


def prose_mask(text: str) -> str:
    """Blank out code so punctuation rules only see rendered text."""
    masked = _mask(text, re.compile(r"<[^>]*>"))
    masked = _mask(masked, re.compile(r"/\*.*?\*/"), re.S)
    for _ in range(4):
        masked = _mask(masked, re.compile(r"\{[^{}]*\}"))
    masked = _mask(masked, re.compile(r"(?m)//.*$"))
    masked = _mask(
        masked,
        re.compile(
            r"(?m)^\s*(?:import|export|const|let|var|function|return|if|for|while|switch|"
            r"class|interface|type|@)\b.*$"
        ),
    )
    return masked


def _block_spans(text: str) -> list[tuple[int, int]]:
    return [(match.start(), match.end()) for match in re.finditer(r"\{[^{}]*\}", text, re.S)]


def _size_at(sizes: list[tuple[int, float]], blocks: list[tuple[int, int]], index: int) -> float | None:
    block = next(((start, end) for start, end in blocks if start <= index <= end), None)
    if block is not None:
        inside = [size for offset, size in sizes if block[0] <= offset <= block[1] and offset <= index]
        if inside:
            return inside[-1]
    nearby = [size for offset, size in sizes if 0 <= index - offset <= 300]
    return nearby[-1] if nearby else None


def _tw_size_near(text: str, index: int) -> float | None:
    start = text.rfind("\n", 0, index) + 1
    end = text.find("\n", index)
    window = text[start:end if end != -1 else len(text)]
    arbitrary = TW_SIZE_ARBITRARY.search(window)
    if arbitrary:
        return to_px(float(arbitrary.group(1)), arbitrary.group(2))
    best: float | None = None
    for name, size in TW_SIZE_NAMED.items():
        if re.search(rf"(?<![\w-]){re.escape(name)}(?![\w-])", window):
            best = size if best is None else max(best, size)
    return best


def _snippet(lines: list[str], line: int) -> str:
    if 1 <= line <= len(lines):
        return lines[line - 1].strip()[:160]
    return ""


def _family_findings(value: str, add, index: int, cjk: bool) -> None:
    if "var(" in value or "env(" in value:
        return
    stack = value.strip()
    if not stack or SHORTHAND_SKIP.search(stack):
        return
    has_cjk = bool(CJK_FAMILY.search(stack))
    has_system = bool(SYSTEM_GENERIC.search(stack))
    is_mono = bool(re.search(r"(?i)mono", stack))
    if not has_cjk and not has_system:
        add(index, WARN if is_mono else (ERROR if cjk else WARN), "font-stack-missing-cjk",
            f"字体栈缺少中文字体与系统兜底，Windows 易回退到中易宋体：{stack[:90]}")
    elif not has_cjk and cjk:
        add(index, WARN, "font-stack-system-only",
            f"只有系统通用族，未显式列出中文字体：{stack[:90]}")
    if LEGACY_FAMILY.search(stack):
        add(index, WARN, "font-stack-legacy",
            f"字体栈包含老旧点阵字体（SimSun / FangSong 等），笔画发虚：{stack[:90]}")
    terminal = TERMINAL_GENERIC.search(stack)
    family = CJK_FAMILY.search(stack)
    if terminal and family and terminal.start() < family.start():
        add(index, ERROR, "font-stack-order",
            f"通用族 {terminal.group(0)} 写在中文字体之前，其后的字体永远不会被用到：{stack[:90]}")
    latin = re.search(r"(?i)[\"'`]?\s*(inter|roboto|helvetica|arial|segoe ui|sf pro|dm sans|manrope|"
                      r"playfair|poppins|montserrat|lato|open sans|work sans|space grotesk|din)\b", stack)
    if latin and family and family.start() < latin.start():
        add(index, WARN, "font-stack-cjk-before-latin",
            f"中文字体排在西文字体之前，数字与英文会用中文字体内置的西文字形：{stack[:90]}")


def check_text(text: str, path: str = "<input>", cjk: bool | None = None,
               allow: set[str] | None = None) -> list[Finding]:
    offsets = _line_offsets(text)
    lines = text.splitlines()
    findings: list[Finding] = []
    counts: dict[str, int] = {}
    allow = allow or set()
    ignored_lines = {number for number, line in enumerate(lines, start=1) if IGNORE_MARK in line}

    if cjk is None:
        cjk = bool(CJK_CHAR.search(text)) or bool(re.search(r"(?i)lang\s*=\s*[\"']zh", text))

    def add(index: int, severity: str, rule: str, message: str) -> None:
        if rule in allow:
            return
        line = _line_of(offsets, index)
        if line in ignored_lines:
            return
        counts[rule] = counts.get(rule, 0) + 1
        if counts[rule] > MAX_PER_RULE:
            return
        findings.append(Finding(path, line, severity, rule, message, _snippet(lines, line)))

    sizes: list[tuple[int, float]] = []
    for pattern in (FONT_SIZE, FONT_SIZE_JS):
        for match in pattern.finditer(text):
            sizes.append((match.start(), to_px(float(match.group(1)), match.group(2))))
    blocks = _block_spans(text)

    def check_size(index: int, px: float, source: str) -> None:
        if px < 11.95:
            add(index, ERROR if cjk else WARN, "font-size-micro",
                f"{source} 约 {px:.1f}px，中文可读文字不得低于 12px")
        elif px < 12.95 and cjk:
            add(index, WARN, "font-size-small",
                f"{source} 约 {px:.1f}px，12px 仅限次要元信息并需实测可读")
        elif px >= 96 and cjk:
            add(index, WARN, "font-size-display",
                f"{source} 约 {px:.0f}px，中文展示标题过大，按视觉重量比拉丁方案收小")

    def check_line_height(index: int, ratio: float, source: str) -> None:
        if ratio < 1.15:
            add(index, ERROR if cjk else WARN, "line-height-tight",
                f"{source} 行高 {ratio:.2f}，中文标题不得低于 1.15，正文不得低于 1.5")
        elif ratio < 1.5 and cjk:
            add(index, WARN, "line-height-body",
                f"{source} 行高 {ratio:.2f} 只适合标题；中文正文不得低于 1.5")

    def check_tracking(index: int, em_value: float, source: str) -> None:
        if em_value < 0:
            size = _size_at(sizes, blocks, index)
            if cjk:
                add(index, ERROR, "letter-spacing-negative",
                    f"{source} 负字距 {em_value:g}em，中文 UI 与正文禁止负字距；仅经确认不含中文的纯拉丁展示块可用行内 typography-ok 局部豁免并实测")
            elif size is not None and size >= 32 and em_value >= -0.02:
                add(index, INFO, "letter-spacing-negative",
                    f"{source} 字距 {em_value:g}em 用于 {size:.0f}px 纯拉丁展示标题，属允许的展示例外，需实测光学间距")
            else:
                add(index, WARN, "letter-spacing-negative",
                    f"{source} 负字距 {em_value:g}em 不在纯拉丁展示标题（>=32px 且 >=-0.02em）的保守提示范围内，请实测")
        elif em_value >= 0.15 and cjk:
            add(index, WARN, "letter-spacing-wide",
                f"{source} 字距 {em_value:g}em 是拉丁手法，中文短标签最多 0.12em")

    for match in FONT_FAMILY_CSS.finditer(text):
        _family_findings(match.group(1), add, match.start(), cjk)
    for match in FONT_FAMILY_JS.finditer(text):
        _family_findings(match.group(1), add, match.start(), cjk)
    for match in FONT_FAMILY_OBJ.finditer(text):
        for inner in re.finditer(r"[\"'`]([^\"'`\n]{2,400})[\"'`]", match.group(1)):
            _family_findings(inner.group(1), add, match.start(), cjk)
    for match in FONT_VAR.finditer(text):
        _family_findings(match.group(1), add, match.start(), cjk)

    for match in FONT_SHORTHAND.finditer(text):
        value = match.group(1)
        if "var(" in value or SHORTHAND_SKIP.search(value):
            continue
        parts = SHORTHAND_PARTS.match(value)
        if not parts:
            continue
        index = match.start()
        px = to_px(float(parts.group("size")), parts.group("sizeunit"))
        sizes.append((index, px))
        check_size(index, px, "font 简写")
        if parts.group("lh"):
            lh_raw = float(parts.group("lh"))
            lh_unit = parts.group("lhunit")
            ratio = lh_raw if not lh_unit else to_px(lh_raw, lh_unit) / px
            check_line_height(index, ratio, "font 简写")
        prefix = parts.group("prefix") or ""
        if re.search(r"(?i)\b(italic|oblique)\b", prefix) and cjk:
            add(index, ERROR, "italic-cjk", "font 简写含 italic/oblique，中文不使用斜体")
        weight = re.search(r"(?i)\b(\d{3})\b", prefix)
        if weight and int(weight.group(1)) <= 300:
            add(index, WARN, "font-weight-thin",
                f"字重 {weight.group(1)} 偏细；确认是标题且字体确有该字重，正文请用 400")
        _family_findings(parts.group("family"), add, index, cjk)

    for pattern, source in ((FONT_SIZE, "font-size"), (FONT_SIZE_JS, "fontSize")):
        for match in pattern.finditer(text):
            check_size(match.start(), to_px(float(match.group(1)), match.group(2)), source)

    for match in TW_SIZE_ARBITRARY.finditer(text):
        check_size(match.start(), to_px(float(match.group(1)), match.group(2)), "text-[…]")
    for name, px in TW_SIZE_NAMED.items():
        for match in re.finditer(rf"(?<![\w-]){re.escape(name)}(?![\w-])", text):
            if px < 13:
                check_size(match.start(), px, name)
            elif px >= 96 and cjk:
                check_size(match.start(), px, name)

    for pattern, source in ((LINE_HEIGHT, "line-height"), (LINE_HEIGHT_JS, "lineHeight")):
        for match in pattern.finditer(text):
            raw = float(match.group(1))
            unit = match.group(2)
            if unit in {None, ""}:
                ratio = raw
            else:
                size = _size_at(sizes, blocks, match.start())
                if size is None:
                    continue
                ratio = to_px(raw, unit) / size
            check_line_height(match.start(), ratio, source)

    for match in TW_LEADING_ARBITRARY.finditer(text):
        check_line_height(match.start(), float(match.group(1)), "leading-[…]")
    for name, ratio in TW_LEADING_NAMED.items():
        for match in re.finditer(rf"(?<![\w-]){re.escape(name)}(?![\w-])", text):
            check_line_height(match.start(), ratio, name)

    for pattern, source in ((LETTER_SPACING, "letter-spacing"), (LETTER_SPACING_JS, "letterSpacing")):
        for match in pattern.finditer(text):
            raw = float(match.group(1).replace(" ", ""))
            unit = (match.group(2) or "em").lower()
            em_value = raw if unit == "em" else raw / 16 if unit == "rem" else raw / 16
            check_tracking(match.start(), em_value, source)
    for match in TW_TRACKING_ARBITRARY.finditer(text):
        raw = float(match.group(1))
        unit = match.group(2).lower()
        check_tracking(match.start(), raw if unit == "em" else raw / 16, "tracking-[…]")
    for name, em_value in TW_TRACKING_NAMED.items():
        for match in re.finditer(rf"(?<![\w-]){re.escape(name)}(?![\w-])", text):
            check_tracking(match.start(), em_value, name)

    if cjk:
        for match in re.finditer(r"(?i)font-style\s*:\s*(?:italic|oblique)", text):
            add(match.start(), ERROR, "italic-cjk",
                "中文不使用斜体，强调用字重、颜色、下划线或着重号")
        for match in re.finditer(r"(?i)fontStyle\s*:\s*[\"'`](?:italic|oblique)[\"'`]", text):
            add(match.start(), ERROR, "italic-cjk",
                "中文不使用斜体，强调用字重、颜色、下划线或着重号")
        for match in TW_ITALIC.finditer(text):
            add(match.start(), ERROR, "italic-cjk",
                "italic 类会合成伪斜体，中文强调用字重、颜色、下划线或着重号")
        for pattern in (FONT_WEIGHT, FONT_WEIGHT_JS):
            for match in pattern.finditer(text):
                weight = int(match.group(1))
                size = _size_at(sizes, blocks, match.start())
                if weight <= 200:
                    add(match.start(), WARN, "font-weight-thin",
                        f"字重 {weight} 过细，中文小于 24px 会断笔发虚")
                elif weight <= 300:
                    add(match.start(), WARN, "font-weight-thin",
                        f"字重 {weight} 偏细；确认是标题且字体确有该字重，正文请用 400")
                elif weight >= 800 and size is not None and size <= 16:
                    add(match.start(), WARN, "font-weight-heavy",
                        f"字重 {weight} 用于 {size:.0f}px 中文，多笔画汉字会糊成黑团")
        for match in TW_LIGHT_WEIGHT.finditer(text):
            add(match.start(), WARN, "font-weight-thin",
                "font-thin / font-extralight / font-light 偏细；确认是标题且字体确有该字重")
        for match in TW_HEAVY_WEIGHT.finditer(text):
            size = _tw_size_near(text, match.start())
            if size is not None and size <= 16:
                add(match.start(), WARN, "font-weight-heavy",
                    f"font-extrabold / font-black 用于 {size:.0f}px 中文，多笔画汉字会糊成黑团")
        uppercase = UPPERCASE.search(text)
        if uppercase and WIDE_TRACKING.search(text):
            add(uppercase.start(), WARN, "uppercase-tracking",
                "uppercase 加宽字距是拉丁手法，不要套到中文标签")

    for match in WORD_BREAK_ALL.finditer(text):
        add(match.start(), WARN, "word-break-all",
            "break-all 会切断英文单词与数字，改用 overflow-wrap: break-word 加 line-break: strict")
    for match in ANTIALIAS.finditer(text):
        add(match.start(), WARN, "font-smoothing",
            "全局 antialiased 会让 macOS 中文变细发虚，按需实测")

    for match in FONT_FACE.finditer(text):
        block = match.group(0)
        if "font-display" not in block.lower():
            add(match.start(), WARN, "font-display-missing", "@font-face 缺少 font-display，建议 swap")
        if "unicode-range" not in block.lower():
            add(match.start(), WARN, "unicode-range-missing",
                "@font-face 缺少 unicode-range；中文字体必须子集化或按范围切片")
        if re.search(r"(?i)url\([^)]*\.(?:ttf|otf)\b", block):
            add(match.start(), WARN, "font-format", "优先使用 woff2，避免直接加载 ttf/otf")
    for match in EXTERNAL_FONT_CDN.finditer(text):
        add(match.start(), WARN, "font-cdn-external",
            "境外字体 CDN：确认目标地区可达并提供本地或系统兜底，不能作为唯一保障")

    for match in HTML_TAG.finditer(text):
        tag = match.group(0)
        lang = re.search(r"(?i)lang\s*=\s*[\"']([^\"']+)[\"']", tag)
        if not lang:
            add(match.start(), ERROR if cjk else WARN, "lang-missing",
                "<html> 缺少 lang；中文界面应声明 zh-CN / zh-Hans / zh-TW")
        elif cjk and not lang.group(1).lower().startswith(("zh", "ja", "ko")):
            add(match.start(), WARN, "lang-mismatch",
                f"内容含中文但 lang=\"{lang.group(1)}\"，请声明正确的语言与地区")

    if cjk:
        prose = prose_mask(text)
        for pattern, message in (
            (ASCII_PUNCT_AFTER_CJK, "中文后面出现 ASCII 标点，改用全角标点"),
            (ASCII_PUNCT_BEFORE_CJK, "中文前面出现 ASCII 标点，改用全角标点"),
            (CJK_SPACE_CJK, "中文字之间有空白；源码换行或空格会渲染成可见空格"),
        ):
            for match in pattern.finditer(prose):
                add(match.start(), WARN, "punctuation", message)
        if TABLE_MARKUP.search(text) and not TABULAR_NUMS.search(text):
            add(TABLE_MARKUP.search(text).start(), INFO, "tabular-nums-missing",
                "含表格但未启用 tabular-nums；金额、指标、时间列需要等宽数字对齐")

    findings.sort(key=lambda finding: (finding.line, finding.severity, finding.rule))
    return findings


def iter_files(paths: list[Path]) -> list[Path]:
    files: list[Path] = []
    for path in paths:
        if path.is_dir():
            files.extend(
                candidate for candidate in sorted(path.rglob("*"))
                if candidate.is_file()
                and candidate.suffix.lower() in TEXT_SUFFIXES
                and not SKIP_DIRS.intersection(candidate.parts)
            )
        elif path.is_file():
            files.append(path)
    return files


def check_paths(paths: list[Path], cjk: bool | None = None,
                allow: set[str] | None = None) -> list[Finding]:
    files = iter_files(paths)
    cached: list[tuple[Path, str]] = []
    for file in files:
        try:
            cached.append((file, file.read_text(encoding="utf-8")))
        except (OSError, UnicodeDecodeError):
            continue
    if cjk is None:
        cjk = any(
            CJK_CHAR.search(text) or re.search(r"(?i)lang\s*=\s*[\"']zh", text)
            for _, text in cached
        )
    findings: list[Finding] = []
    for file, text in cached:
        findings.extend(check_text(text, str(file), cjk, allow))
    return findings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("paths", nargs="+", type=Path, help="要检查的文件或目录")
    parser.add_argument("--cjk", action="store_true", help="强制按中文界面检查（默认按项目内容自动判断）")
    parser.add_argument("--strict", action="store_true", help="把警告也视为失败")
    parser.add_argument("--json", action="store_true", help="输出 JSON")
    parser.add_argument("--allow", default="", help="忽略的规则，逗号分隔")
    args = parser.parse_args(argv)

    allow = {rule.strip() for rule in args.allow.split(",") if rule.strip()}
    findings = check_paths(args.paths, True if args.cjk else None, allow)
    errors = sum(1 for finding in findings if finding.severity == ERROR)
    warnings = sum(1 for finding in findings if finding.severity == WARN)
    infos = len(findings) - errors - warnings

    if args.json:
        print(json.dumps(
            {
                "errors": errors,
                "warnings": warnings,
                "infos": infos,
                "findings": [asdict(finding) for finding in findings],
            },
            ensure_ascii=False,
            indent=2,
        ))
    else:
        for finding in findings:
            print(f"{finding.path}:{finding.line}: {finding.severity} [{finding.rule}] {finding.message}")
            if finding.snippet:
                print(f"    {finding.snippet}")
        print(f"{len(findings)} 项：{errors} 个错误，{warnings} 个警告，{infos} 个提示")
        print("静态检查只是证据：实际生效字体、回退与合成粗斜体必须在真实渲染中确认。")

    if errors or (args.strict and warnings):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
