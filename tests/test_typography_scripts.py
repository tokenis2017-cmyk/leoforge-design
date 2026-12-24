from __future__ import annotations

import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts.audit_typography import main as audit_main
from scripts.audit_typography import audit_source
from scripts.check_typography import main as check_main
from scripts.check_typography import check_text, prose_mask


class CheckTypographyTests(unittest.TestCase):
    def rules(self, findings, severity=None):
        return {
            item.rule for item in findings
            if severity is None or item.severity == severity
        }

    def test_cjk_negative_tracking_is_error_even_at_display_size(self):
        findings = check_text(
            '<h1 style="font-size: 40px; letter-spacing: -0.01em">中文展示标题</h1>'
        )
        self.assertIn("letter-spacing-negative", self.rules(findings, "error"))

    def test_cjk_tracking_tight_is_error(self):
        findings = check_text('<p class="tracking-tight">中文标题</p>')
        self.assertIn("letter-spacing-negative", self.rules(findings, "error"))

    def test_pure_latin_display_negative_tracking_is_allowed_as_info(self):
        findings = check_text("h1 { font-size: 40px; letter-spacing: -0.01em; }", cjk=False)
        matching = [item for item in findings if item.rule == "letter-spacing-negative"]
        self.assertEqual(len(matching), 1)
        self.assertEqual(matching[0].severity, "info")
        self.assertEqual(self.rules(findings, "error"), set())

    def test_pure_latin_small_negative_tracking_warns(self):
        findings = check_text("p { font-size: 14px; letter-spacing: -0.02em; }", cjk=False)
        self.assertIn("letter-spacing-negative", self.rules(findings, "warn"))

    def test_inline_typography_ok_allows_verified_latin_display_in_mixed_project(self):
        text = (
            ".latin-hero { font-size: 40px; letter-spacing: -0.01em; } /* typography-ok: pure Latin */\n"
            "<p>中文正文保持正常字距</p>\n"
        )
        findings = check_text(text)
        self.assertNotIn("letter-spacing-negative", self.rules(findings))

    def test_clean_cjk_declaration_has_no_errors(self):
        text = (
            '<div lang="zh-CN" style="font-family: Inter, \'PingFang SC\', \'Microsoft YaHei\', sans-serif; '
            'font-size: 14px; line-height: 1.6; letter-spacing: 0">中文标签</div>'
        )
        self.assertEqual(self.rules(check_text(text), "error"), set())

    def test_multiline_css_comment_is_masked(self):
        masked = prose_mask("/* 第一行中文\n第二行说明 */\n<p>正文</p>")
        self.assertIn("正文", masked)
        self.assertNotIn("第一行", masked)
        self.assertNotIn("第二行", masked)

    def test_check_cli_json_exit_codes(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "sample.html"
            target.write_text('<html lang="zh-CN"><body><p class="italic">中文</p></body></html>', encoding="utf-8")
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                code = check_main([str(target), "--json"])
            self.assertEqual(code, 1)
            payload = json.loads(buf.getvalue())
            self.assertGreaterEqual(payload["errors"], 1)


class AuditTypographyTests(unittest.TestCase):
    def rules(self, findings, severity=None):
        return {
            item.rule for item in findings
            if severity is None or item.severity == severity
        }

    def test_any_nonzero_negative_letter_spacing_flags_cjk_but_zero_does_not(self):
        css = ".a { letter-spacing: -0.01em; }\n.b { letter-spacing: -0.0em; letter-spacing: 0; }\n"
        findings = audit_source(css, "styles.css", project_has_cjk=True)
        matching = [item for item in findings if item.rule == "CJK_NEGATIVE_TRACKING"]
        self.assertEqual(len(matching), 1)
        self.assertEqual(matching[0].line, 1)

    def test_tailwind_tracking_tight_and_arbitrary_negative_flag_cjk(self):
        html = (
            '<p class="tracking-tight">中文</p>\n'
            '<p class="tracking-[-0.01em]">中文</p>\n'
        )
        findings = audit_source(html, "View.tsx")
        self.assertEqual(len([f for f in findings if f.rule == "CJK_TIGHT_TRACKING"]), 2)

    def test_typography_ok_skips_cjk_typography_line(self):
        css = ".latin-hero { letter-spacing: -0.01em; } /* typography-ok: verified pure Latin */\n"
        findings = audit_source(css, "styles.css", project_has_cjk=True)
        self.assertNotIn("CJK_NEGATIVE_TRACKING", self.rules(findings))

    def test_cjk_font_stack_must_have_fallback_and_latin_first(self):
        findings = audit_source(
            '.a { font-family: Inter, sans-serif; }\n'
            '.b { font-family: Inter, "PingFang SC", "Microsoft YaHei", sans-serif; }\n',
            "styles.css",
            project_has_cjk=True,
        )
        missing = [item for item in findings if item.rule == "CJK_MISSING_FALLBACK"]
        self.assertEqual(len(missing), 1)
        self.assertEqual(missing[0].line, 1)
        self.assertNotIn("CJK_BEFORE_LATIN", self.rules(findings, "warning"))

    def test_card_cliches_and_new_tells_are_nonblocking_warnings(self):
        html = (
            '<div class="eyebrow uppercase tracking-widest">栏目</div>\n'
            '<div class="rounded-xl border-l-4">01</div><span>01</span>\n'
            '<section class="fade-up">中文一</section>\n'
            '<section class="fade-up">中文二</section>\n'
            '<section class="fade-up">中文三</section>\n'
        )
        findings = audit_source(html, "Page.html")
        rules = self.rules(findings)
        self.assertTrue({
            "TELL_EYEBROW_OR_WIDE_CAPS",
            "TELL_NUMBER_MARKER",
            "TELL_REPEATED_FADE_UP",
            "SLOP_ROUNDED_ACCENT_BAR",
        }.issubset(rules))
        self.assertEqual(self.rules(findings, "error"), set())

    def test_audit_cli_warnings_pass_errors_fail(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "page.html"
            target.write_text(
                '<section class="fade-up">甲</section>\n'
                '<section class="fade-up">乙</section>\n'
                '<section class="fade-up">丙</section>\n',
                encoding="utf-8",
            )
            buf = io.StringIO()
            with patch("sys.argv", ["audit_typography.py", str(target)]), contextlib.redirect_stdout(buf):
                self.assertEqual(audit_main(), 0)
            self.assertIn("TELL_REPEATED_FADE_UP", buf.getvalue())

            target.write_text('<p class="tracking-tight">中文</p>\n', encoding="utf-8")
            with patch("sys.argv", ["audit_typography.py", str(target)]), contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(audit_main(), 1)


if __name__ == "__main__":
    unittest.main()
