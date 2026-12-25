from __future__ import annotations

import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from scripts.audit_typography import audit_source
from scripts.check_typography import check_text
from scripts.preview_kit import (
    audit_token_contrast,
    compile_tokens_css,
    contrast_ratio,
    main as preview_main,
    starter_tokens,
)


class PreviewKitTests(unittest.TestCase):
    def test_starter_tokens_pass_both_light_and_dark_contrast(self):
        for mode in ("operate", "monitor", "read", "persuade", "experience"):
            doc = starter_tokens("示例工作台", mode=mode)
            rows = audit_token_contrast(doc)
            self.assertTrue(any(r["theme"] == "light" for r in rows))
            self.assertTrue(any(r["theme"] == "dark" for r in rows))
            failures = [r for r in rows if not r["passed"]]
            self.assertEqual(failures, [], f"Mode {mode} failed contrast: {failures}")

    def test_compile_tokens_resolves_references_and_catches_dark_contrast_failure(self):
        doc = starter_tokens("监护台", mode="monitor")
        # Introduce a dark-mode button regression: white text on light red fill (approx 2.8:1)
        doc["dark"]["semantic"]["color"]["on-danger"] = {"$value": "#ffffff", "$type": "color"}
        doc["dark"]["semantic"]["color"]["danger"] = {"$value": "#f87171", "$type": "color"}

        css = compile_tokens_css(doc)
        self.assertIn("--color-canvas: #f5f7f9;", css)
        self.assertIn("@media (prefers-color-scheme: dark)", css)
        self.assertIn("@media (prefers-contrast: more)", css)

        with tempfile.TemporaryDirectory() as tmp:
            tok_path = Path(tmp) / "tokens.json"
            tok_path.write_text(json.dumps(doc), encoding="utf-8")
            out_buf = io.StringIO()
            err_buf = io.StringIO()
            with contextlib.redirect_stdout(out_buf), contextlib.redirect_stderr(err_buf):
                code = preview_main(["compile-tokens", str(tok_path), "--strict"])
            self.assertEqual(code, 1)
            self.assertIn("FAIL", err_buf.getvalue())
            self.assertIn("dark", err_buf.getvalue())

    def test_contrast_ratio_math(self):
        self.assertEqual(contrast_ratio("#000000", "#ffffff"), 21.0)
        self.assertIsNone(contrast_ratio("not-a-color", "#ffffff"))

    def test_scaffold_non_destructive_and_passes_static_typography_audits(self):
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp) / ".design-preview"
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                code = preview_main(["scaffold", "--title", "订单审核台", "--out", str(out_dir), "--mode", "operate"])
            self.assertEqual(code, 0)

            preview_html = (out_dir / "preview.html").read_text(encoding="utf-8")
            self.assertIn('<html lang="zh-CN">', preview_html)
            self.assertIn('<link rel="icon" href="data:,">', preview_html)
            self.assertIn("@media (prefers-color-scheme: dark)", preview_html)
            self.assertIn("@media (prefers-reduced-motion: reduce)", preview_html)
            self.assertIn("isComposing", preview_html)
            self.assertIn("caret-color", preview_html)
            self.assertIn("::selection", preview_html)
            self.assertIn("text-underline-offset", preview_html)
            self.assertIn('data-loading="false"', preview_html)

            # Generated preview must pass both typography static checkers with zero errors and zero slop hints
            check_findings = check_text(preview_html, "preview.html")
            check_errors = [f for f in check_findings if f.severity == "error"]
            self.assertEqual(check_errors, [], f"check_typography errors: {check_errors}")

            audit_findings = audit_source(preview_html, "preview.html", project_has_cjk=True)
            self.assertEqual(audit_findings, [], f"audit_typography findings: {audit_findings}")

            # Non-destructive default: modifying preview.html must survive a re-run without --force
            marker = "<!-- user-custom-edit -->"
            (out_dir / "preview.html").write_text(preview_html + marker, encoding="utf-8")
            buf2 = io.StringIO()
            with contextlib.redirect_stdout(buf2):
                code2 = preview_main(["scaffold", "--title", "订单审核台", "--out", str(out_dir)])
            self.assertEqual(code2, 0)
            self.assertIn("SKIPPED_EXISTS", buf2.getvalue())
            self.assertIn(marker, (out_dir / "preview.html").read_text(encoding="utf-8"))

            # Explicit --force overwrites cleanly
            buf3 = io.StringIO()
            with contextlib.redirect_stdout(buf3):
                code3 = preview_main(["scaffold", "--title", "订单审核台", "--out", str(out_dir), "--force"])
            self.assertEqual(code3, 0)
            self.assertNotIn(marker, (out_dir / "preview.html").read_text(encoding="utf-8"))

    def test_probe_output_contains_expected_checks_and_compact_mode(self):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = preview_main(["probe"])
        self.assertEqual(code, 0)
        js = buf.getvalue()
        for token in (
            "cjkIssues", "smallWebTargets", "horizontalOverflow", "prefersDark",
            "contrastWarnings", "concentricIssues", "headingProximityIssues",
            "microCraftAdvisoryCount",
        ):
            self.assertIn(token, js)

        compact_buf = io.StringIO()
        with contextlib.redirect_stdout(compact_buf):
            code_c = preview_main(["probe", "--compact"])
        self.assertEqual(code_c, 0)
        self.assertEqual(len(compact_buf.getvalue().strip().splitlines()), 1)


if __name__ == "__main__":
    unittest.main()
