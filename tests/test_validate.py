from __future__ import annotations

import shutil
import tempfile
import unittest
from pathlib import Path

from scripts.validate import ROOT, validate


class ValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for name in ("SKILL.md", "CHANGELOG.md", "LICENSE", "README.md", "CONTRIBUTING.md"):
            shutil.copy2(ROOT / name, self.root / name)
        shutil.copytree(ROOT / "references", self.root / "references")

    def append(self, relative: str, text: str):
        with (self.root / relative).open("a", encoding="utf-8") as file:
            file.write("\n" + text)

    def test_current_package(self):
        self.assertEqual(validate(self.root), [])

    def test_generic_literal_color_is_rejected(self):
        self.append("references/visual-system.md", "#AABBCC")
        self.assertTrue(any("Literal color" in e for e in validate(self.root)))

    def test_optional_brand_color_is_allowed(self):
        self.append("references/brand-profile.md", "#AABBCC")
        self.assertEqual(validate(self.root), [])

    def test_machine_specific_path_is_rejected(self):
        self.append("references/workflow.md", "C:/Users/demo/private")
        self.assertTrue(any("Machine-specific path" in e for e in validate(self.root)))

    def test_missing_reference_is_rejected(self):
        (self.root / "references" / "quality-gate.md").unlink()
        self.assertTrue(any("Missing references" in e for e in validate(self.root)))

    def test_broken_link_is_rejected(self):
        self.append("references/workflow.md", "[missing](not-present.md)")
        self.assertTrue(any("Invalid relative link" in e for e in validate(self.root)))

    def test_brand_auto_routing_is_rejected(self):
        self.append("references/workflow.md", "[brand](brand-profile.md)")
        self.assertTrue(any("outside explicit entrypoint" in e for e in validate(self.root)))

    def test_invalid_version_tag_is_rejected(self):
        self.assertTrue(any("does not match" in e for e in validate(self.root, "v99.0.0")))

    def test_missing_license_is_rejected(self):
        (self.root / "LICENSE").unlink()
        self.assertTrue(any("LICENSE is missing" in e for e in validate(self.root)))

    def test_typography_requires_direct_entrypoint_route(self):
        entry = self.root / "SKILL.md"
        text = entry.read_text(encoding="utf-8")
        entry.write_text(text.replace("references/typography.md", "references/visual-system.md"), encoding="utf-8")
        self.assertTrue(any("Unrouted reference: typography.md" in e for e in validate(self.root)))

    def test_required_companion_references_are_required_and_routed(self):
        for ref_name in ("data-viz.md", "preview-workflow.md", "micro-craft.md", "modern-web.md"):
            copy_dir = Path(tempfile.mkdtemp())
            self.addCleanup(shutil.rmtree, copy_dir)
            for name in ("SKILL.md", "CHANGELOG.md", "LICENSE", "README.md", "CONTRIBUTING.md"):
                shutil.copy2(ROOT / name, copy_dir / name)
            shutil.copytree(ROOT / "references", copy_dir / "references")
            (copy_dir / "references" / ref_name).unlink()
            self.assertTrue(any("Missing references" in e and ref_name in e for e in validate(copy_dir)))

    def test_broken_readme_link_is_rejected(self):
        self.append("README.md", "[missing](missing-doc.md)")
        self.assertTrue(any("Invalid relative link in README.md" in e for e in validate(self.root)))


if __name__ == "__main__":
    unittest.main()
