"""Optional zero-dependency static CJK typography & AI-slop container audit for UI outputs."""
from __future__ import annotations

import argparse
import re
from dataclasses import dataclass
from pathlib import Path

UI_EXTENSIONS = {".html", ".htm", ".css", ".scss", ".less", ".jsx", ".tsx", ".vue", ".svelte"}
STYLE_EXTENSIONS = {".css", ".scss", ".less"}
SKIP_DIRS = {".git", "node_modules", "dist", "build", ".next", ".nuxt", "__pycache__"}

CJK_CHAR_RE = re.compile(r"[\u4e00-\u9fff]")
FONT_FAMILY_RE = re.compile(r"font-family\s*:\s*([^;}{\n]+)", re.IGNORECASE)
ITALIC_CSS_RE = re.compile(r"font-style\s*:\s*italic\b", re.IGNORECASE)
NEG_TRACKING_RE = re.compile(r"letter-spacing\s*:\s*-\s*(?!0+(?:\.0+)?\s*(?:em|rem|px)\b)(?:\d*\.\d+|\d+)\s*(?:em|rem|px)\b", re.IGNORECASE)
TIGHT_LINE_HEIGHT_RE = re.compile(r"line-height\s*:\s*(?:1(?:\.0+)?|0?\.\d+)\s*(?:;|\}|$)", re.IGNORECASE)
MICRO_FONT_CSS_RE = re.compile(r"font-size\s*:\s*(?:[1-9]|10|11)(?:\.\d+)?px\b", re.IGNORECASE)
IGNORE_MARK = "typography-ok"

# Non-blocking contemporary tell heuristics: hits require human review, never auto-fail on their own.
TELL_EYEBROW_RE = re.compile(r"(?<![\w-])(?:eyebrow|kicker)(?![\w-])", re.IGNORECASE)
TELL_WIDE_UPPERCASE_RE = re.compile(r"(?<![\w-])uppercase(?![\w-]).*(?<![\w-])tracking-(?:wider|widest)(?![\w-])")
TELL_NUMBER_MARKER_RE = re.compile(r">\s*0[1-9]\s*<")
TELL_FADE_UP_RE = re.compile(r"(?<![\w-])(?:fade-up|fade-in-up|animate-fade-up)(?![\w-])")

# Anti-slop container pattern detectors (2nd-gen AI card clichés)
CSS_LEFT_ACCENT_BAR_RE = re.compile(
    r"border-left\s*:\s*(?:[3-9]|1\d)px\s+solid\b|border-left-width\s*:\s*(?:[3-9]|1\d)px\b",
    re.IGNORECASE,
)
CSS_BORDER_RADIUS_RE = re.compile(r"border-radius\s*:\s*(?!0(?:px|rem|em|%)?\b)", re.IGNORECASE)
CSS_DASHED_BORDER_RE = re.compile(r"border(?:-[a-z]+)?\s*:\s*[^;\n]*\bdashed\b|border-style\s*:\s*dashed\b", re.IGNORECASE)
TW_LEFT_ACCENT_ROUNDED_RE = re.compile(
    r"(?=.*(?<![\w-])border-l-(?:[3-9]|\[\d+px\])(?![\w-]))(?=.*(?<![\w-])rounded(?:-(?:sm|md|lg|xl|2xl|3xl|\[[^\]]+\]))?(?![\w-]))"
)
TW_DASHED_ROUNDED_RE = re.compile(
    r"(?=.*(?<![\w-])border-dashed(?![\w-]))(?=.*(?<![\w-])rounded(?:-(?:sm|md|lg|xl|2xl|3xl|\[[^\]]+\]))?(?![\w-]))"
)

CJK_FONT_TOKENS = (
    "pingfang sc", "hiragino sans gb", "microsoft yahei", "noto sans sc",
    "noto sans cjk", "noto serif sc", "noto serif cjk", "source han",
    "songti sc", "stsong", "mi sans", "harmonyos sans", "alibaba puhuiti",
    "lxgw wenkai", "smiley sans", "stheiti", "heiti sc", "simhei", "kaiti sc",
)
SYSTEM_UI_TOKENS = ("system-ui", "-apple-system", "blinkmacsystemfont", "var(--font-")
GENERIC_ONLY = {"sans-serif", "serif", "monospace", "system-ui", "ui-sans-serif", "ui-serif", "ui-monospace", "inherit", "initial"}

TAILWIND_CJK_RULES = (
    (re.compile(r"(?<![\w-])italic(?![\w-])"), "CJK_FORBIDDEN_ITALIC", "error", "中文界面禁用 italic 伪斜体，请改用字重、颜色或衬线区分强调"),
    (re.compile(r"(?<![\w-])tracking-tight(?:er)?(?![\w-])|(?<![\w-])-tracking-tight(?:er)?(?![\w-])|tracking-\[\s*-"), "CJK_TIGHT_TRACKING", "error", "中文禁用 tracking-tight / tracking-tighter 或负值 arbitrary tracking，会导致汉字粘连"),
    (re.compile(r"(?<![\w-])leading-none(?![\w-])"), "CJK_TIGHT_LEADING", "error", "中文禁用 leading-none (1.0)，大标题行高至少 1.18"),
    (re.compile(r"(?<![\w-])text-\[(?:[1-9]|10|11)px\]"), "CJK_MICRO_FONT", "error", "中文可读字号不得低于 12px"),
)


@dataclass(frozen=True)
class Finding:
    file: str
    line: int
    rule: str
    severity: str
    message: str


def _normalize_family(raw: str) -> str:
    return raw.strip().strip("\"'").lower()


def _check_font_stack(stack_raw: str, filename: str, line_no: int) -> list[Finding]:
    findings: list[Finding] = []
    parts = [_normalize_family(item) for item in stack_raw.split(",") if item.strip()]
    if not parts or "monospace" in parts or "ui-monospace" in parts:
        return findings

    has_cjk_or_sys = any(
        any(tok in part for tok in (*CJK_FONT_TOKENS, *SYSTEM_UI_TOKENS))
        for part in parts
    )
    if not has_cjk_or_sys:
        findings.append(
            Finding(
                filename, line_no, "CJK_MISSING_FALLBACK", "error",
                f"字体栈缺少 CJK 与平台系统兜底，Windows 易回退为默认宋体: {stack_raw.strip()}",
            )
        )
        return findings

    first_cjk_idx = next((i for i, p in enumerate(parts) if any(t in p for t in CJK_FONT_TOKENS)), None)
    first_latin_idx = next(
        (i for i, p in enumerate(parts) if p not in GENERIC_ONLY and not any(t in p for t in (*CJK_FONT_TOKENS, *SYSTEM_UI_TOKENS))),
        None,
    )
    if first_cjk_idx is not None and first_latin_idx is not None and first_cjk_idx < first_latin_idx:
        findings.append(
            Finding(
                filename, line_no, "CJK_BEFORE_LATIN", "warning",
                f"中文字体排在西文字体之前，可能污染数字与西文字形: {stack_raw.strip()}",
            )
        )
    return findings


def _audit_slop_containers(content: str, filename: str) -> list[Finding]:
    findings: list[Finding] = []
    lines = content.splitlines()
    for idx, line in enumerate(lines, start=1):
        if TW_LEFT_ACCENT_ROUNDED_RE.search(line):
            findings.append(
                Finding(
                    filename, idx, "SLOP_ROUNDED_ACCENT_BAR", "warning",
                    "检测到圆角容器配左侧粗彩条 (border-l + rounded)，易产生 AI 样板卡片感，请改用留白/字阶或无框排版",
                )
            )
        if TW_DASHED_ROUNDED_RE.search(line):
            findings.append(
                Finding(
                    filename, idx, "SLOP_DASHED_NESTED_BOX", "warning",
                    "检测到圆角虚线框 (border-dashed + rounded)，请确认是否为文件拖拽上传区，避免在卡片内做边框套娃",
                )
            )

    # Inspect CSS rule blocks for border-left >= 3px combined with border-radius, or dashed callout boxes
    for block_match in re.finditer(r"\{[^{}]*\}", content, re.S):
        block = block_match.group(0)
        start_line = content.count("\n", 0, block_match.start()) + 1
        if CSS_LEFT_ACCENT_BAR_RE.search(block) and CSS_BORDER_RADIUS_RE.search(block):
            findings.append(
                Finding(
                    filename, start_line, "SLOP_ROUNDED_ACCENT_BAR", "warning",
                    "CSS 规则同时出现左侧粗边框 (border-left >= 3px) 与圆角，属典型 AI 样板卡片套路，建议移除彩条或改用无框结构",
                )
            )
        if CSS_DASHED_BORDER_RE.search(block) and CSS_BORDER_RADIUS_RE.search(block):
            findings.append(
                Finding(
                    filename, start_line, "SLOP_DASHED_NESTED_BOX", "warning",
                    "CSS 规则出现圆角虚线框，除非用于拖拽上传/明确占位，否则请避免卡片内嵌套虚线提示框",
                )
            )
    return findings


def _audit_tell_hints(content: str, filename: str) -> list[Finding]:
    findings: list[Finding] = []
    fade_hits: list[int] = []
    for idx, line in enumerate(content.splitlines(), start=1):
        if TELL_EYEBROW_RE.search(line) or TELL_WIDE_UPPERCASE_RE.search(line):
            findings.append(Finding(
                filename, idx, "TELL_EYEBROW_OR_WIDE_CAPS", "warning",
                "静态提示：疑似无功能眉标/eyebrow 或全大写宽字距标签；默认删除，仅 brief 明确指定或确有分类/栏目语义时保留",
            ))
        if TELL_NUMBER_MARKER_RE.search(line):
            findings.append(Finding(
                filename, idx, "TELL_NUMBER_MARKER", "warning",
                "静态提示：发现 01/02 式编号，请确认内容确为步骤、排名或时间序列，而非装饰性编号",
            ))
        fade_hits.extend([idx] * len(TELL_FADE_UP_RE.findall(line)))
    if len(fade_hits) >= 3:
        findings.append(Finding(
            filename, fade_hits[0], "TELL_REPEATED_FADE_UP", "warning",
            f"静态提示：发现 {len(fade_hits)} 处 fade-up 类入场；逐区块淡入上滑是常见模板默认，建议改为最多一个编排时刻或仅保留用户触发反馈",
        ))
    return findings


def audit_source(content: str, filename: str, project_has_cjk: bool = False) -> list[Finding]:
    findings: list[Finding] = _audit_slop_containers(content, filename)
    findings.extend(_audit_tell_hints(content, filename))

    file_has_cjk = bool(CJK_CHAR_RE.search(content))
    is_style = Path(filename).suffix.lower() in STYLE_EXTENSIONS
    if not file_has_cjk and not (project_has_cjk and is_style):
        return findings

    for idx, line in enumerate(content.splitlines(), start=1):
        if IGNORE_MARK in line:
            continue
        for match in FONT_FAMILY_RE.finditer(line):
            findings.extend(_check_font_stack(match.group(1), filename, idx))
        if ITALIC_CSS_RE.search(line):
            findings.append(Finding(filename, idx, "CJK_FORBIDDEN_ITALIC", "error", "中文界面禁用 font-style: italic 伪斜体"))
        if NEG_TRACKING_RE.search(line):
            findings.append(Finding(filename, idx, "CJK_NEGATIVE_TRACKING", "error", "中文禁用负字距（含 -0.01em）；仅纯拉丁展示文字可例外并需实测"))
        if TIGHT_LINE_HEIGHT_RE.search(line):
            findings.append(Finding(filename, idx, "CJK_TIGHT_LEADING", "warning", "行高 <= 1.0 对中文过紧，大标题建议 1.18–1.35"))
        if MICRO_FONT_CSS_RE.search(line):
            findings.append(Finding(filename, idx, "CJK_MICRO_FONT", "warning", "字号低于 12px，请确认不用于任何中文可读文本"))
        if CJK_CHAR_RE.search(line):
            for pattern, rule, severity, msg in TAILWIND_CJK_RULES:
                if pattern.search(line):
                    findings.append(Finding(filename, idx, rule, severity, msg))
    return findings


def collect_files(target: Path) -> list[Path]:
    if target.is_file():
        return [target] if target.suffix.lower() in UI_EXTENSIONS else []
    files: list[Path] = []
    for path in sorted(target.rglob("*")):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.is_file() and path.suffix.lower() in UI_EXTENSIONS:
            files.append(path)
    return files


def audit_path(target: Path, force_cjk: bool = False) -> list[Finding]:
    files = collect_files(target)
    cached = [(p, p.read_text(encoding="utf-8", errors="ignore")) for p in files]
    project_has_cjk = force_cjk or any(CJK_CHAR_RE.search(text) for _, text in cached)
    findings: list[Finding] = []
    for path, text in cached:
        rel = str(path.relative_to(target)) if target.is_dir() else path.name
        findings.extend(audit_source(text, rel, project_has_cjk=project_has_cjk))
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description="Static CJK typography & AI-slop container audit for UI outputs.")
    parser.add_argument("target", type=Path, help="File or directory of generated UI code")
    parser.add_argument("--force-cjk", action="store_true", help="Apply CJK rules even if no Chinese text is detected")
    args = parser.parse_args()
    if not args.target.exists():
        print(f"FAIL: Target not found: {args.target}")
        return 2

    findings = audit_path(args.target, force_cjk=args.force_cjk)
    errors = [f for f in findings if f.severity == "error"]
    for item in findings:
        print(f"[{item.severity.upper()}] {item.file}:{item.line} ({item.rule}) {item.message}")
    if errors:
        print(f"FAIL: {len(errors)} error(s), {len(findings) - len(errors)} warning(s)")
        return 1
    print(f"PASS: 0 errors, {len(findings)} warning(s)")
    print("Static audit does not replace real rendered font & visual inspection.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
