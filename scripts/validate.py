"""Validate the stable skill contract without third-party packages."""
from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL_NAME = "leoforge-design"
BRAND = "brand-profile.md"
REQUIRED = {
    "visual-system.md", "typography.md", "product-patterns.md", "workflow.md",
    "motion.md", "copy.md", "visuals.md", "data-viz.md", "preview-workflow.md",
    "micro-craft.md", "modern-web.md", "quality-gate.md", "influences.md", BRAND,
}
VERSION = re.compile(r"\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?")
HEX = re.compile(r"(?<![\w#])#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{4}|[0-9a-fA-F]{3})\b")
LOCAL_PATH = re.compile(r"(?i)(?:\b[A-Z]:[\\/]|/(?:Users|home)/)[^\s\x60<>]+")
LINK = re.compile(r"\]\(([^)]+)\)")
def validate(root: Path, tag: str | None = None) -> list[str]:
    root = root.resolve()
    errors: list[str] = []
    entry = root / "SKILL.md"
    if not entry.is_file():
        return ["SKILL.md is missing"]
    if not (root / "LICENSE").is_file():
        errors.append("LICENSE is missing")
    text = entry.read_text(encoding="utf-8-sig")
    fields = re.match(r"\A---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    if not fields:
        return ["Invalid frontmatter"]
    header = fields.group(1)
    if not re.search(rf"(?m)^name:\s*{re.escape(SKILL_NAME)}\s*$", header):
        errors.append("Skill name is missing or changed")
    if not re.search(r"(?m)^description:\s*\S", header):
        errors.append("Description is missing")
    version_match = re.search(r'(?m)^  version:\s*"?([^"\r\n]+)"?\s*$', header)
    version = version_match.group(1).strip() if version_match else ""
    if not VERSION.fullmatch(version):
        errors.append("Expected metadata.version to be a semantic version")
    changelog = root / "CHANGELOG.md"
    if not changelog.is_file() or not re.search(rf"(?m)^## {re.escape(version)}(?:\s|$)", changelog.read_text(encoding="utf-8-sig")):
        errors.append("CHANGELOG is missing the current skill version")
    if tag is not None and tag != "v" + version:
        errors.append(f"Tag {tag!r} does not match v{version}")
    refs = root / "references"
    docs = sorted(refs.glob("*.md"))
    missing = REQUIRED - {p.name for p in docs}
    if missing:
        errors.append(f"Missing references: {', '.join(sorted(missing))}")
    for p in docs:
        if f"references/{p.name}" not in text:
            errors.append(f"Unrouted reference: {p.name}")
    readme = root / "README.md"
    if readme.is_file():
        body = readme.read_text(encoding="utf-8-sig")
        for raw in LINK.findall(body):
            if raw.startswith(("https://", "http://", "mailto:", "#")):
                continue
            target = (readme.parent / raw.split("#", 1)[0]).resolve()
            if not target.is_relative_to(root) or not target.is_file():
                errors.append(f"Invalid relative link in README.md: {raw}")
    for p in [entry, *docs]:
        body = p.read_text(encoding="utf-8-sig")
        if p.name != BRAND and HEX.search(body):
            errors.append(f"Literal color in a generic guide: {p.name}")
        if LOCAL_PATH.search(body):
            errors.append(f"Machine-specific path: {p.name}")
        if p != entry and p.name != BRAND and BRAND in body:
            errors.append(f"Brand reference routed outside explicit entrypoint: {p.name}")
        for raw in LINK.findall(body):
            if raw.startswith(("https://", "http://", "mailto:", "#")):
                continue
            target = (p.parent / raw.split("#", 1)[0]).resolve()
            if not target.is_relative_to(root) or not target.is_file():
                errors.append(f"Invalid relative link in {p.name}: {raw}")
    if BRAND not in text or "显式" not in text:
        errors.append("Entrypoint must route the brand as opt-in")
    return errors

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--tag")
    args = parser.parse_args()
    errors = validate(args.root, args.tag)
    if errors:
        for error in errors:
            print("FAIL:", error)
        return 1
    print("PASS: skill structure, version, reference routing and generic/brand separation")
    print("Static validation does not establish visual quality or agent behavior.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
