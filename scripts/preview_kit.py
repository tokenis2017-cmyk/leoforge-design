"""Optional zero-dependency helper for LeoForge Preview-Before-Implementation.

Provides three stdlib-only utilities aligned with references/preview-workflow.md:
  1. `probe`          Print the standardized Playwright `browser_evaluate` DOM/CJK/WCAG 2.2 probe.
  2. `compile-tokens` Compile a W3C DTCG JSON file to CSS variables and audit light/dark contrast.
  3. `scaffold`       Create a clean, non-destructive single-file preview sandbox + DTCG tokens.

Stdlib only. Keeping only SKILL.md + references/ works without this script.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from html import escape
from pathlib import Path
from typing import Any

TOKEN_SCHEMA = "https://design-tokens.org/schema.json"
HEX_RE = re.compile(r"^#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6})$")
SAFE_FONT_RE = re.compile(r"[^\w\s,\"'-]")

MODE_DENSITY_SPACES = {
    "operate": {"xs": "4px", "sm": "8px", "md": "12px", "lg": "16px", "xl": "24px", "2xl": "32px"},
    "monitor": {"xs": "4px", "sm": "8px", "md": "12px", "lg": "16px", "xl": "20px", "2xl": "28px"},
    "read": {"xs": "4px", "sm": "8px", "md": "16px", "lg": "24px", "xl": "36px", "2xl": "56px"},
    "persuade": {"xs": "4px", "sm": "8px", "md": "16px", "lg": "24px", "xl": "48px", "2xl": "72px"},
    "experience": {"xs": "4px", "sm": "8px", "md": "16px", "lg": "24px", "xl": "40px", "2xl": "64px"},
}

CONTRAST_PAIRS = (
    ("正文 / 画布", "text-primary", "canvas", 4.5),
    ("次要文字 / 面板", "text-secondary", "surface", 4.5),
    ("主操作文字 / 主操作底", "on-accent", "accent", 4.5),
    ("危急文字 / 危急底", "on-danger", "danger", 4.5),
    ("边框 / 面板（非文本）", "border-strong", "surface", 3.0),
)

PLAYWRIGHT_PROBE_JS = r"""() => {
  const cjkRe = /[\u3400-\u4dbf\u4e00-\u9fff]/;
  const parsePx = (v) => parseFloat(v) || 0;
  const parseRgb = (s) => {
    const m = s && s.match(/rgba?\((\d+),\s*(\d+),\s*(\d+)(?:,\s*([0-9.]+))?\)/);
    if (!m) return null;
    return { r: +m[1], g: +m[2], b: +m[3], a: m[4] === undefined ? 1 : +m[4] };
  };
  const lum = ({ r, g, b }) => {
    const f = (c) => {
      const n = c / 255;
      return n <= 0.04045 ? n / 12.92 : Math.pow((n + 0.055) / 1.055, 2.4);
    };
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b);
  };
  const contrast = (fg, bg) => {
    if (!fg || !bg) return null;
    const l1 = lum(fg);
    const l2 = lum(bg);
    return +((Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05)).toFixed(2);
  };
  const effectiveBg = (el) => {
    let cur = el;
    while (cur && cur.nodeType === 1) {
      const c = parseRgb(getComputedStyle(cur).backgroundColor);
      if (c && c.a >= 0.95) return c;
      cur = cur.parentElement;
    }
    return parseRgb(getComputedStyle(document.body).backgroundColor) || { r: 255, g: 255, b: 255, a: 1 };
  };
  const hasLabel = (input) => {
    if (input.getAttribute('aria-label') || input.getAttribute('aria-labelledby')) return true;
    if (input.closest('label')) return true;
    if (input.id && document.querySelector(`label[for="${CSS.escape(input.id)}"]`)) return true;
    return false;
  };

  const root = document.documentElement;
  const isTouchViewport = window.innerWidth <= 480;
  const cjkIssues = [];
  const smallWebTargets = [];
  const smallTouchTargets = [];
  const unlabeledControls = [];
  const unlabeledInputs = [];
  const missingAlt = [];
  const contrastWarnings = [];
  const concentricIssues = [];
  const headingProximityIssues = [];
  const tablesMissingTabularNums = [];
  const linksWithDefaultUnderline = [];

  for (const el of document.querySelectorAll('body *')) {
    const s = getComputedStyle(el);
    if (s.display === 'none' || s.visibility === 'hidden' || el.closest('[hidden]')) continue;
    const rect = el.getBoundingClientRect();
    if (rect.width === 0 && rect.height === 0) continue;

    // L3 Micro-Craft: Concentric radius check on padded rounded containers with rounded direct children
    const outerR = parsePx(s.borderTopLeftRadius);
    const padL = parsePx(s.paddingLeft);
    if (outerR >= 4 && outerR < 400 && padL >= 2 && padL <= 16) {
      const expectedInner = Math.max(0, outerR - padL);
      for (const child of el.children) {
        const cs = getComputedStyle(child);
        if (cs.display === 'none' || cs.visibility === 'hidden') continue;
        const cr = child.getBoundingClientRect();
        if (cr.width <= 24 || cr.height <= 24) continue;
        const innerR = parsePx(cs.borderTopLeftRadius);
        if (innerR > 0 && innerR < 400 && innerR > expectedInner + 1.5) {
          concentricIssues.push({
            parent: el.tagName + (el.className ? '.' + String(el.className).trim().split(/\s+/)[0] : ''),
            outerR: +outerR.toFixed(1),
            pad: +padL.toFixed(1),
            innerR: +innerR.toFixed(1),
            expectedInnerR: +expectedInner.toFixed(1),
          });
          break;
        }
      }
    }

    // L3 Micro-Craft: Heading proximity (non-first headings should have more air above than below)
    if (el.matches('h2, h3') && el.previousElementSibling) {
      const mt = parsePx(s.marginTop);
      const mb = parsePx(s.marginBottom);
      if (mb > 0 && mt < mb) {
        headingProximityIssues.push({ tag: el.tagName, text: (el.innerText || '').slice(0, 24), marginTop: mt, marginBottom: mb });
      }
    }

    // L3 Micro-Craft: Table tabular-nums & prose link underline-offset
    if (el.tagName === 'TABLE' && !s.fontVariantNumeric.includes('tabular-nums')) {
      tablesMissingTabularNums.push(el.id || 'table');
    }
    if (el.matches('p a') && s.textDecorationLine.includes('underline') && s.textUnderlineOffset === 'auto') {
      linksWithDefaultUnderline.push((el.innerText || '').slice(0, 24));
    }

    const directText = Array.from(el.childNodes)
      .filter((n) => n.nodeType === 3)
      .map((n) => n.textContent)
      .join('')
      .trim();

    if (directText && cjkRe.test(directText)) {
      const fs = parsePx(s.fontSize);
      const ls = s.letterSpacing === 'normal' ? 0 : parsePx(s.letterSpacing);
      const lh = s.lineHeight === 'normal' ? null : parsePx(s.lineHeight) / fs;
      if (fs < 12) {
        cjkIssues.push({ severity: 'error', tag: el.tagName, text: directText.slice(0, 24), issue: `fontSize ${fs.toFixed(1)}px < 12px` });
      } else if (fs < 13) {
        cjkIssues.push({ severity: 'warning', tag: el.tagName, text: directText.slice(0, 24), issue: `fontSize ${fs.toFixed(1)}px (12px only for secondary meta)` });
      }
      if (ls < 0) {
        cjkIssues.push({ severity: 'error', tag: el.tagName, text: directText.slice(0, 24), issue: `negative letterSpacing ${ls.toFixed(2)}px` });
      }
      if (s.fontStyle === 'italic' || s.fontStyle === 'oblique') {
        cjkIssues.push({ severity: 'error', tag: el.tagName, text: directText.slice(0, 24), issue: 'CJK italic/oblique' });
      }
      if (lh !== null && fs <= 18 && lh < 1.5 && !el.matches('button, th, td, h1, h2, h3, h4, h5, h6, code, text')) {
        cjkIssues.push({ severity: 'warning', tag: el.tagName, text: directText.slice(0, 24), issue: `body lineHeight ${lh.toFixed(2)} < 1.5` });
      }
    }

    if (el.matches('a:not(.skip-link), button, input:not([type="hidden"]), select, textarea, [role="button"], [role="tab"]')) {
      if (rect.width < 24 || rect.height < 24) {
        smallWebTargets.push({ tag: el.tagName, text: (el.innerText || el.getAttribute('aria-label') || '').slice(0, 24), w: Math.round(rect.width), h: Math.round(rect.height) });
      }
      if (isTouchViewport && (rect.width < 44 || rect.height < 44)) {
        smallTouchTargets.push({ tag: el.tagName, text: (el.innerText || el.getAttribute('aria-label') || '').slice(0, 24), w: Math.round(rect.width), h: Math.round(rect.height) });
      }
      if (el.matches('button, [role="button"], [role="tab"]') && !(el.innerText.trim() || el.getAttribute('aria-label') || el.getAttribute('aria-labelledby'))) {
        unlabeledControls.push(el.outerHTML.slice(0, 80));
      }
      if (el.matches('input:not([type="hidden"]):not([type="submit"]):not([type="button"]), select, textarea') && !hasLabel(el)) {
        unlabeledInputs.push(el.outerHTML.slice(0, 80));
      }
    }

    if (el.tagName === 'IMG' && el.getAttribute('alt') === null) {
      missingAlt.push(el.getAttribute('src') || el.outerHTML.slice(0, 80));
    }

    if (el.matches('button, [role="alert"], h1, h2, a:not(.skip-link)') && directText) {
      const fg = parseRgb(s.color);
      const bg = effectiveBg(el);
      const r = contrast(fg, bg);
      const fs = parsePx(s.fontSize);
      const minRatio = fs >= 24 || (fs >= 18.66 && parseInt(s.fontWeight, 10) >= 700) ? 3.0 : 4.5;
      if (r !== null && r < minRatio) {
        contrastWarnings.push({ tag: el.tagName, text: directText.slice(0, 24), ratio: r, minRatio });
      }
    }
  }

  const loadedFonts = Array.from(
    new Set(Array.from(document.fonts).filter((f) => f.status === 'loaded').map((f) => `${f.family} (${f.weight})`))
  );
  const bodyStyle = getComputedStyle(document.body);
  const codeEl = document.querySelector('code, pre');
  const codeStyle = codeEl ? getComputedStyle(codeEl) : null;
  const horizontalOverflow = root.scrollWidth > window.innerWidth;
  const cjkErrors = cjkIssues.filter((i) => i.severity === 'error');
  const errorCount =
    (root.lang ? 0 : 1) +
    (horizontalOverflow ? 1 : 0) +
    cjkErrors.length +
    smallWebTargets.length +
    unlabeledControls.length +
    unlabeledInputs.length +
    missingAlt.length +
    contrastWarnings.length;

  return {
    lang: root.lang || null,
    dir: root.dir || 'ltr',
    viewport: { width: window.innerWidth, height: window.innerHeight },
    media: {
      prefersDark: matchMedia('(prefers-color-scheme: dark)').matches,
      prefersReducedMotion: matchMedia('(prefers-reduced-motion: reduce)').matches,
      prefersMoreContrast: matchMedia('(prefers-contrast: more)').matches,
    },
    horizontalOverflow,
    scrollWidth: root.scrollWidth,
    scrollPaddingTop: getComputedStyle(root).scrollPaddingTop,
    loadedFonts,
    bodyComputed: {
      fontFamily: bodyStyle.fontFamily,
      fontSize: bodyStyle.fontSize,
      lineHeight: bodyStyle.lineHeight,
      contrast: contrast(parseRgb(bodyStyle.color), parseRgb(bodyStyle.backgroundColor)),
    },
    codeFontFamily: codeStyle ? codeStyle.fontFamily : null,
    cjkIssues,
    smallWebTargets,
    smallTouchTargets,
    unlabeledControls,
    unlabeledInputs,
    missingAlt,
    contrastWarnings,
    microCraft: {
      concentricIssues,
      headingProximityIssues,
      tablesMissingTabularNums,
      linksWithDefaultUnderline,
    },
    summary: {
      ok: errorCount === 0,
      errorCount,
      warningCount: cjkIssues.length - cjkErrors.length + smallTouchTargets.length,
      microCraftAdvisoryCount:
        concentricIssues.length +
        headingProximityIssues.length +
        tablesMissingTabularNums.length +
        linksWithDefaultUnderline.length,
    },
  };
}"""


def relative_luminance(hex_color: str) -> float | None:
    raw = (hex_color or "").strip()
    if not HEX_RE.match(raw):
        return None
    body = raw[1:]
    if len(body) == 3:
        body = "".join(ch * 2 for ch in body)
    rgb = [int(body[i:i + 2], 16) / 255.0 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast_ratio(first: str, second: str) -> float | None:
    l1 = relative_luminance(first)
    l2 = relative_luminance(second)
    if l1 is None or l2 is None:
        return None
    hi, lo = max(l1, l2), min(l1, l2)
    return round((hi + 0.05) / (lo + 0.05), 2)


def wcag_grade(ratio: float | None, minimum: float = 4.5) -> str:
    if ratio is None:
        return "N/A"
    if ratio >= 7.0 and minimum >= 4.5:
        return "AAA"
    if ratio >= minimum:
        return "AA"
    return "FAIL"


def starter_tokens(project_name: str, mode: str = "operate") -> dict[str, Any]:
    """Return neutral high-contrast starter DTCG tokens (not a fixed brand theme)."""
    spaces = MODE_DENSITY_SPACES.get(mode, MODE_DENSITY_SPACES["operate"])
    return {
        "$schema": TOKEN_SCHEMA,
        "$description": (
            f"Starter W3C DTCG tokens for {project_name} ({mode} mode). "
            "Replace neutral starter values with the product-derived palette from Plan Gate."
        ),
        "primitive": {
            "neutral": {
                "0": {"$value": "#ffffff", "$type": "color"},
                "50": {"$value": "#f5f7f9", "$type": "color"},
                "100": {"$value": "#e9eef3", "$type": "color"},
                "300": {"$value": "#cbd4de", "$type": "color"},
                "500": {"$value": "#617080", "$type": "color"},
                "700": {"$value": "#394654", "$type": "color"},
                "900": {"$value": "#121a22", "$type": "color"},
                "950": {"$value": "#0b1117", "$type": "color"},
            },
            "signal": {
                "accent-light": {"$value": "#0f5298", "$type": "color"},
                "accent-dark": {"$value": "#6cb2ff", "$type": "color"},
                "danger-light": {"$value": "#b42318", "$type": "color"},
                "danger-dark": {"$value": "#f97066", "$type": "color"},
                "danger-ink-dark": {"$value": "#1b0605", "$type": "color"},
            },
        },
        "font": {
            "sans": {
                "$value": 'system-ui, -apple-system, "Segoe UI", Roboto, "PingFang SC", "HarmonyOS Sans SC", "Microsoft YaHei UI", "Noto Sans CJK SC", sans-serif',
                "$type": "fontFamily",
            },
            "mono": {
                "$value": '"SF Mono", "JetBrains Mono", "Cascadia Mono", Consolas, "PingFang SC", "Microsoft YaHei UI", monospace',
                "$type": "fontFamily",
            },
        },
        "space": {k: {"$value": v, "$type": "dimension"} for k, v in spaces.items()},
        "semantic": {
            "color": {
                "canvas": {"$value": "{primitive.neutral.50}", "$type": "color"},
                "surface": {"$value": "{primitive.neutral.0}", "$type": "color"},
                "surface-subtle": {"$value": "{primitive.neutral.100}", "$type": "color"},
                "text-primary": {"$value": "{primitive.neutral.900}", "$type": "color"},
                "text-secondary": {"$value": "{primitive.neutral.700}", "$type": "color"},
                "border": {"$value": "{primitive.neutral.300}", "$type": "color"},
                "border-strong": {"$value": "{primitive.neutral.500}", "$type": "color"},
                "accent": {"$value": "{primitive.signal.accent-light}", "$type": "color"},
                "on-accent": {"$value": "{primitive.neutral.0}", "$type": "color"},
                "danger": {"$value": "{primitive.signal.danger-light}", "$type": "color"},
                "on-danger": {"$value": "{primitive.neutral.0}", "$type": "color"},
                "focus-ring": {"$value": "{primitive.signal.accent-light}", "$type": "color"},
            },
            "font": {
                "sans": {"$value": "{font.sans}", "$type": "fontFamily"},
                "mono": {"$value": "{font.mono}", "$type": "fontFamily"},
            },
            "space": {k: {"$value": f"{{space.{k}}}", "$type": "dimension"} for k in spaces},
        },
        "dark": {
            "semantic": {
                "color": {
                    "canvas": {"$value": "{primitive.neutral.950}", "$type": "color"},
                    "surface": {"$value": "{primitive.neutral.900}", "$type": "color"},
                    "surface-subtle": {"$value": "#18232e", "$type": "color"},
                    "text-primary": {"$value": "#edf2f7", "$type": "color"},
                    "text-secondary": {"$value": "#b6c2cf", "$type": "color"},
                    "border": {"$value": "#2c3a49", "$type": "color"},
                    "border-strong": {"$value": "#6b7d90", "$type": "color"},
                    "accent": {"$value": "{primitive.signal.accent-dark}", "$type": "color"},
                    "on-accent": {"$value": "{primitive.neutral.950}", "$type": "color"},
                    "danger": {"$value": "{primitive.signal.danger-dark}", "$type": "color"},
                    "on-danger": {"$value": "{primitive.signal.danger-ink-dark}", "$type": "color"},
                    "focus-ring": {"$value": "{primitive.signal.accent-dark}", "$type": "color"},
                }
            }
        },
    }


def resolve_ref(value: Any, doc: dict[str, Any], _depth: int = 0) -> Any:
    if _depth > 8 or not isinstance(value, str) or not (value.startswith("{") and value.endswith("}")):
        return value
    node: Any = doc
    for part in value[1:-1].split("."):
        if not isinstance(node, dict) or part not in node:
            return value
        node = node[part]
    if isinstance(node, dict) and "$value" in node:
        return resolve_ref(node["$value"], doc, _depth + 1)
    return value


def flatten_group(group: dict[str, Any], doc: dict[str, Any], prefix: list[str] | None = None) -> dict[str, str]:
    prefix = prefix or []
    out: dict[str, str] = {}
    if not isinstance(group, dict):
        return out
    for key, val in group.items():
        if key.startswith("$") or not isinstance(val, dict):
            continue
        path = [*prefix, key]
        if "$value" in val:
            css_name = "--" + "-".join(path).replace("_", "-")
            out[css_name] = str(resolve_ref(val["$value"], doc))
        else:
            out.update(flatten_group(val, doc, path))
    return out


def compile_tokens_css(doc: dict[str, Any]) -> str:
    semantic = flatten_group(doc.get("semantic") or {}, doc)
    dark_semantic = flatten_group((doc.get("dark") or {}).get("semantic") or {}, doc)

    def fmt_block(mapping: dict[str, str], indent: str = "  ") -> str:
        return "\n".join(f"{indent}{k}: {v};" for k, v in mapping.items())

    parts = [
        "/* Compiled from W3C DTCG tokens.json */",
        ":root {",
        fmt_block(semantic),
        "}",
    ]
    if dark_semantic:
        parts.extend([
            "",
            "@media (prefers-color-scheme: dark) {",
            "  :root {",
            fmt_block(dark_semantic, indent="    "),
            "  }",
            "}",
        ])
    parts.extend([
        "",
        "@media (prefers-contrast: more) {",
        "  :root {",
        "    --color-border: var(--color-text-secondary);",
        "    --color-border-strong: var(--color-text-primary);",
        "  }",
        "}",
        "",
    ])
    return "\n".join(parts)


def audit_token_contrast(doc: dict[str, Any]) -> list[dict[str, Any]]:
    light_colors = flatten_group(((doc.get("semantic") or {}).get("color") or {}), doc)
    dark_colors = {
        **light_colors,
        **flatten_group((((doc.get("dark") or {}).get("semantic") or {}).get("color") or {}), doc),
    }
    rows: list[dict[str, Any]] = []
    for theme_name, palette in (("light", light_colors), ("dark", dark_colors)):
        if theme_name == "dark" and not (doc.get("dark") or {}).get("semantic"):
            continue
        for label, fg_key, bg_key, minimum in CONTRAST_PAIRS:
            fg = palette.get(f"--{fg_key}", "")
            bg = palette.get(f"--{bg_key}", "")
            if not fg or not bg:
                continue
            ratio = contrast_ratio(fg, bg)
            grade = wcag_grade(ratio, minimum)
            rows.append({
                "theme": theme_name,
                "label": label,
                "fg": fg,
                "bg": bg,
                "ratio": ratio,
                "minimum": minimum,
                "grade": grade,
                "passed": ratio is not None and ratio >= minimum,
            })
    return rows


def render_preview_html(title: str, doc: dict[str, Any], lang: str = "zh-CN", mode: str = "operate") -> str:
    css_tokens = compile_tokens_css(doc)
    contrast_rows = audit_token_contrast(doc)
    color_map = flatten_group(((doc.get("semantic") or {}).get("color") or {}), doc)

    swatch_items = []
    for var_name, hex_val in color_map.items():
        swatch_items.append(
            f'<li class="token-row">'
            f'<span class="token-id"><span class="swatch" style="background:var({escape(var_name)})" aria-hidden="true"></span>'
            f'<code>{escape(var_name)}</code></span>'
            f'<code>{escape(hex_val)}</code></li>'
        )

    contrast_items = []
    for row in contrast_rows:
        status = "通过" if row["passed"] else "不达标"
        contrast_items.append(
            f'<tr>'
            f'<td>{escape(row["theme"])}</td>'
            f'<td>{escape(row["label"])}</td>'
            f'<td class="num">{row["ratio"]}:1</td>'
            f'<td class="num">&gt;={row["minimum"]}:1</td>'
            f'<td>{escape(row["grade"])}（{status}）</td>'
            f'</tr>'
        )

    safe_title = escape(title)
    safe_lang = escape(lang)
    safe_mode = escape(mode)

    return f"""<!DOCTYPE html>
<html lang="{safe_lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="light dark">
  <link rel="icon" href="data:,">
  <title>{safe_title} · 预览沙箱</title>
  <style>
{css_tokens}
    *, *::before, *::after {{ box-sizing: border-box; }}
    html {{
      font-size: 16px;
      scroll-padding-top: 64px;
    }}
    body {{
      margin: 0;
      min-height: 100dvh;
      font-family: var(--font-sans);
      font-size: 0.9375rem;
      line-height: 1.6;
      color: var(--color-text-primary);
      background: var(--color-canvas);
      caret-color: var(--color-accent);
      -webkit-text-size-adjust: 100%;
    }}
    ::selection {{
      background: color-mix(in srgb, var(--color-accent) 22%, transparent);
    }}
    p a {{
      color: var(--color-text-primary);
      text-underline-offset: 0.22em;
      text-decoration-color: color-mix(in srgb, var(--color-text-primary) 35%, transparent);
    }}
    .skip-link {{
      position: absolute;
      left: -9999px;
      top: 0;
      padding: 8px 14px;
      background: var(--color-accent);
      color: var(--color-on-accent);
      font-weight: 600;
      z-index: 100;
    }}
    .skip-link:focus {{ left: 8px; top: 8px; }}
    :focus-visible {{
      outline: 2px solid var(--color-focus-ring);
      outline-offset: 2px;
    }}
    header {{
      position: sticky;
      top: 0;
      z-index: 10;
      background: var(--color-surface);
      border-bottom: 1px solid var(--color-border);
      padding: 10px 20px;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
    }}
    h1 {{
      margin: 0;
      font-size: 1.125rem;
      line-height: 1.35;
    }}
    h2 {{
      margin: 0 0 8px;
      font-size: 1rem;
      line-height: 1.4;
    }}
    .meta {{
      color: var(--color-text-secondary);
      font-size: 0.875rem;
    }}
    .tablist {{
      display: flex;
      flex-wrap: wrap;
      gap: 4px;
      padding: 3px;
      border-radius: 9px;
      background: var(--color-surface-subtle);
      border: 1px solid var(--color-border);
    }}
    .tab-btn {{
      font: inherit;
      font-weight: 600;
      min-height: 36px;
      padding: 6px 14px;
      border-radius: 6px;
      border: 1px solid transparent;
      background: transparent;
      color: var(--color-text-secondary);
      cursor: pointer;
    }}
    .btn {{
      font: inherit;
      font-weight: 600;
      min-height: 36px;
      padding: 6px 14px;
      border-radius: 6px;
      border: 1px solid var(--color-border-strong);
      background: var(--color-surface);
      color: var(--color-text-primary);
      cursor: pointer;
      display: inline-grid;
      place-items: center;
      transition: transform 120ms ease, border-color 140ms ease;
    }}
    .btn:active {{ transform: scale(0.985); }}
    .btn-label {{ grid-area: 1 / 1; transition: opacity 120ms ease; }}
    .btn-spinner {{
      grid-area: 1 / 1;
      width: 15px;
      height: 15px;
      border-radius: 50%;
      border: 2px solid currentColor;
      border-right-color: transparent;
      opacity: 0;
      pointer-events: none;
    }}
    .btn[data-loading="true"] .btn-label {{ opacity: 0; }}
    .btn[data-loading="true"] .btn-spinner {{ opacity: 1; animation: lf-spin 650ms linear infinite; }}
    @keyframes lf-spin {{ to {{ transform: rotate(360deg); }} }}
    .tab-btn[aria-selected="true"], .btn-primary {{
      background: var(--color-accent);
      border-color: var(--color-accent);
      color: var(--color-on-accent);
    }}
    .btn-danger {{
      background: var(--color-danger);
      border-color: var(--color-danger);
      color: var(--color-on-danger);
    }}
    main {{
      max-width: 1200px;
      margin: 0 auto;
      padding: 20px;
    }}
    [hidden] {{ display: none !important; }}
    .surface-box {{
      background: var(--color-surface);
      border: 1px solid var(--color-border);
      border-radius: 8px;
      padding: 20px;
      min-width: 0;
    }}
    .grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
      gap: 16px;
    }}
    .grid > * {{ min-width: 0; }}
    .token-list {{
      list-style: none;
      margin: 12px 0 0;
      padding: 0;
      display: grid;
      gap: 8px;
    }}
    .token-row {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 10px;
      padding-bottom: 8px;
      border-bottom: 1px solid var(--color-border);
    }}
    .token-row:last-child {{ border-bottom: 0; padding-bottom: 0; }}
    .token-id {{
      display: inline-flex;
      align-items: center;
      gap: 8px;
      min-width: 0;
    }}
    .swatch {{
      width: 22px;
      height: 22px;
      border-radius: 4px;
      border: 1px solid var(--color-border-strong);
      flex-shrink: 0;
    }}
    code {{
      font-family: var(--font-mono);
      font-size: 0.875rem;
      overflow-wrap: anywhere;
    }}
    .table-wrap {{ overflow-x: auto; }}
    table {{
      width: 100%;
      border-collapse: collapse;
      text-align: left;
      font-variant-numeric: tabular-nums;
    }}
    th, td {{
      padding: 8px 10px;
      border-bottom: 1px solid var(--color-border);
      white-space: nowrap;
    }}
    th {{
      background: var(--color-surface-subtle);
      color: var(--color-text-secondary);
      font-size: 0.875rem;
    }}
    .num {{
      text-align: right;
      font-family: var(--font-mono);
    }}
    .field {{
      display: grid;
      gap: 6px;
      margin-top: 12px;
      max-width: 28rem;
    }}
    label {{ font-weight: 600; }}
    input[type="text"] {{
      font: inherit;
      min-height: 40px;
      padding: 8px 12px;
      border: 1px solid var(--color-border-strong);
      border-radius: 6px;
      background: var(--color-surface);
      color: var(--color-text-primary);
    }}
    input[aria-invalid="true"] {{ border-color: var(--color-danger); }}
    .field-error {{
      margin: 0;
      color: var(--color-danger);
      font-weight: 600;
      font-size: 0.875rem;
    }}
    .actions {{
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      margin-top: 14px;
    }}
    @media (max-width: 480px) {{
      main {{ padding: 14px; }}
      header {{ padding: 10px 14px; }}
      .tab-btn, .btn, input[type="text"] {{ min-height: 44px; }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      *, *::before, *::after {{
        animation: none !important;
        transition: none !important;
        scroll-behavior: auto !important;
      }}
    }}
  </style>
</head>
<body>
  <a class="skip-link" href="#main-content">跳至主要内容</a>
  <header>
    <div>
      <h1>{safe_title}</h1>
      <span class="meta">表面模式：{safe_mode} · 预览沙箱（示例数据）</span>
    </div>
    <nav class="tablist" role="tablist" aria-label="预览视图">
      <button id="tab-hero" class="tab-btn" role="tab" type="button" aria-selected="true" aria-controls="panel-hero">首屏业务原型</button>
      <button id="tab-spec" class="tab-btn" role="tab" type="button" aria-selected="false" aria-controls="panel-spec">Token 与状态标本</button>
    </nav>
  </header>

  <main id="main-content">
    <section id="panel-hero" class="surface-box" role="tabpanel" aria-labelledby="tab-hero">
      <h2>首屏原型工作区（请替换为本产品真实布局与真实文案）</h2>
      <p>此区域用于按 Plan Gate 渲染产品真实首屏、单一注意力焦点与核心交互，不直接把通用色卡页作为设计交付物。</p>
      <div class="actions">
        <button id="demo-primary-btn" class="btn btn-primary" type="button" data-loading="false"><span class="btn-label">执行主要业务动作</span><span class="btn-spinner" aria-hidden="true"></span></button>
        <button class="btn" type="button">次要操作</button>
        <button class="btn btn-danger" type="button">不可逆危险操作示例</button>
      </div>
    </section>

    <section id="panel-spec" role="tabpanel" aria-labelledby="tab-spec" hidden>
      <div class="grid">
        <div class="surface-box">
          <h2>语义色彩与等宽代码标本</h2>
          <ul class="token-list">
            {"".join(swatch_items)}
          </ul>
        </div>
        <div class="surface-box">
          <h2>高韧性表单与 IME 提交标本</h2>
          <form id="sample-form" novalidate>
            <div class="field">
              <label for="sample-input">项目标识符（必填，至少 3 个字符）</label>
              <input id="sample-input" type="text" value="ab" aria-invalid="true" aria-describedby="sample-err">
              <p id="sample-err" class="field-error" role="alert">请输入至少 3 个字符的标识符。</p>
            </div>
            <div class="actions">
              <button class="btn btn-primary" type="submit">保存配置</button>
            </div>
          </form>
        </div>
      </div>

      <div class="surface-box" style="margin-top:16px">
        <h2>亮暗双主题 WCAG 对比度预检表</h2>
        <div class="table-wrap">
          <table>
            <thead>
              <tr>
                <th scope="col">主题</th>
                <th scope="col">语义组合</th>
                <th scope="col" class="num">实测比值</th>
                <th scope="col" class="num">目标下限</th>
                <th scope="col">结论</th>
              </tr>
            </thead>
            <tbody>
              {"".join(contrast_items)}
            </tbody>
          </table>
        </div>
      </div>
    </section>
  </main>

  <script>
    const tabs = Array.from(document.querySelectorAll('[role="tab"]'));
    tabs.forEach((tab) => {{
      tab.addEventListener('click', () => {{
        tabs.forEach((item) => {{
          const active = item === tab;
          item.setAttribute('aria-selected', String(active));
          const panel = document.getElementById(item.getAttribute('aria-controls'));
          if (panel) panel.hidden = !active;
        }});
      }});
    }});

    const demoPrimaryBtn = document.getElementById('demo-primary-btn');
    if (demoPrimaryBtn) {{
      demoPrimaryBtn.addEventListener('click', () => {{
        demoPrimaryBtn.dataset.loading = String(demoPrimaryBtn.dataset.loading !== 'true');
      }});
    }}

    const input = document.getElementById('sample-input');
    const err = document.getElementById('sample-err');
    const form = document.getElementById('sample-form');
    if (input && err) {{
      input.addEventListener('input', () => {{
        if (input.getAttribute('aria-invalid') === 'true' && input.value.trim().length >= 3) {{
          input.setAttribute('aria-invalid', 'false');
          err.textContent = '';
        }}
      }});
      input.addEventListener('keydown', (e) => {{
        if (e.key !== 'Enter' || e.shiftKey || e.ctrlKey || e.metaKey || e.altKey) return;
        e.preventDefault();
        if (e.isComposing || e.keyCode === 229) return;
        if (!e.repeat && form) form.requestSubmit();
      }});
    }}
    if (form && input && err) {{
      form.addEventListener('submit', (e) => {{
        e.preventDefault();
        if (input.value.trim().length < 3) {{
          input.setAttribute('aria-invalid', 'true');
          err.textContent = '请输入至少 3 个字符的标识符。';
          input.focus();
        }}
      }});
    }}
  </script>
</body>
</html>
"""


def write_guarded(path: Path, content: str, force: bool = False) -> str:
    if path.exists() and not force:
        return "skipped_exists"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return "written"


def cmd_probe(args: argparse.Namespace) -> int:
    text = PLAYWRIGHT_PROBE_JS.strip()
    if args.compact:
        text = " ".join(line.strip() for line in text.splitlines())
    print(text)
    return 0


def cmd_compile_tokens(args: argparse.Namespace) -> int:
    doc = json.loads(args.tokens_file.read_text(encoding="utf-8"))
    css = compile_tokens_css(doc)
    rows = audit_token_contrast(doc)
    failed = [row for row in rows if not row["passed"]]

    if args.out:
        status = write_guarded(args.out, css, force=args.force)
        if status == "skipped_exists":
            print(f"SKIP: {args.out} already exists (pass --force to overwrite)", file=sys.stderr)
            return 2
        print(f"WROTE: {args.out}")
    else:
        sys.stdout.write(css)

    if args.audit_json:
        print(json.dumps({"checks": rows, "failed": len(failed)}, ensure_ascii=False, indent=2), file=sys.stderr)
    else:
        for row in rows:
            mark = "PASS" if row["passed"] else "FAIL"
            print(
                f"[{mark}] {row['theme']} {row['label']}: {row['ratio']}:1 "
                f"(target >={row['minimum']}:1, {row['grade']})",
                file=sys.stderr,
            )
    return 1 if (args.strict and failed) else 0


def cmd_scaffold(args: argparse.Namespace) -> int:
    if args.tokens:
        doc = json.loads(args.tokens.read_text(encoding="utf-8"))
    else:
        doc = starter_tokens(args.title, mode=args.mode)

    out_dir: Path = args.out
    targets = {
        out_dir / "tokens.json": json.dumps(doc, ensure_ascii=False, indent=2) + "\n",
        out_dir / "tokens.css": compile_tokens_css(doc),
        out_dir / "preview.html": render_preview_html(args.title, doc, lang=args.lang, mode=args.mode),
    }

    statuses: dict[str, str] = {}
    for file_path, content in targets.items():
        statuses[str(file_path)] = write_guarded(file_path, content, force=args.force)

    rows = audit_token_contrast(doc)
    failed = [row for row in rows if not row["passed"]]
    for path_str, st in statuses.items():
        print(f"{st.upper()}: {path_str}")
    if failed:
        for row in failed:
            print(f"CONTRAST FAIL: {row['theme']} {row['label']} = {row['ratio']}:1 (< {row['minimum']}:1)")
        return 1
    print("NEXT: Serve the preview directory over 127.0.0.1 and run Playwright with `preview_kit.py probe`.")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)

    p_probe = sub.add_parser("probe", help="Output Playwright browser_evaluate DOM/CJK/WCAG 2.2 probe JS")
    p_probe.add_argument("--compact", action="store_true", help="Collapse probe into a single line")
    p_probe.set_defaults(func=cmd_probe)

    p_compile = sub.add_parser("compile-tokens", help="Compile W3C DTCG tokens JSON to CSS and audit contrast")
    p_compile.add_argument("tokens_file", type=Path, help="Input W3C DTCG JSON file")
    p_compile.add_argument("--out", type=Path, help="Output CSS file path (prints to stdout when omitted)")
    p_compile.add_argument("--force", action="store_true", help="Overwrite existing output file")
    p_compile.add_argument("--strict", action="store_true", help="Exit 1 if any light/dark contrast check fails")
    p_compile.add_argument("--audit-json", action="store_true", help="Print contrast audit report as JSON on stderr")
    p_compile.set_defaults(func=cmd_compile_tokens)

    p_scaf = sub.add_parser("scaffold", help="Generate isolated preview.html + tokens.json + tokens.css")
    p_scaf.add_argument("--title", required=True, help="Project or surface title")
    p_scaf.add_argument("--out", type=Path, required=True, help="Isolated output directory (e.g. .design-preview)")
    p_scaf.add_argument("--lang", default="zh-CN", help="Document lang attribute (default: zh-CN)")
    p_scaf.add_argument("--mode", choices=sorted(MODE_DENSITY_SPACES.keys()), default="operate", help="Surface mode")
    p_scaf.add_argument("--tokens", type=Path, help="Optional existing W3C DTCG tokens.json to render")
    p_scaf.add_argument("--force", action="store_true", help="Overwrite existing preview/token files")
    p_scaf.set_defaults(func=cmd_scaffold)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
