#!/usr/bin/env python3

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RUNTIME_PATHS = [ROOT / "SKILL.md", ROOT / "references", ROOT / "languages", ROOT / "frameworks", ROOT / "domains"]
FORBIDDEN = {
    "legacy grep heading": re.compile(r"^## Grep Search Patterns", re.MULTILINE),
    "legacy grep rule": re.compile(r"^Grep:", re.MULTILINE),
    "legacy audit mode": re.compile(r"`standard`|`deep`|standard/deep|quick\|standard"),
    "legacy phase marker": re.compile(r"\[PHASE\]|\[PLAN_ACK\]|\[LOADED\]|QUICK_EQUIVALENT"),
    "static CVE claim": re.compile(r"CVE-\d{4}-\d+"),
}
LINK_PATTERN = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def markdown_files() -> list[Path]:
    files: list[Path] = [ROOT / "README.md", ROOT / "README_CN.md"]
    for path in RUNTIME_PATHS:
        if path.is_file():
            files.append(path)
        else:
            files.extend(sorted(path.glob("*.md")))
    files.extend(sorted((ROOT / "evals").glob("*.md")))
    return files


def main() -> int:
    errors: list[str] = []
    skill_text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    frontmatter = re.match(r"\A---\n(.*?)\n---\n", skill_text, re.DOTALL)
    if not frontmatter:
        errors.append("SKILL.md: missing YAML frontmatter")
    else:
        metadata = frontmatter.group(1)
        if not re.search(r"^name: code-audit$", metadata, re.MULTILINE):
            errors.append("SKILL.md: name must be code-audit")
        description = re.search(r'^description:\s*["\']?(.+?)["\']?$', metadata, re.MULTILINE)
        if not description or len(description.group(1).strip()) < 40:
            errors.append("SKILL.md: description must explain behavior and trigger context")

    files = markdown_files()
    for file in files:
        text = file.read_text(encoding="utf-8")
        relative = file.relative_to(ROOT)
        for label, pattern in FORBIDDEN.items():
            if pattern.search(text):
                errors.append(f"{relative}: contains {label}")
        for target in LINK_PATTERN.findall(text):
            if "://" in target or target.startswith("#"):
                continue
            clean_target = target.split("#", 1)[0]
            if clean_target and not (file.parent / clean_target).resolve().exists():
                errors.append(f"{relative}: broken link {target}")
        if file.parent.name == "references" and len(text.splitlines()) > 100 and "## Contents" not in text:
            errors.append(f"{relative}: reference over 100 lines requires Contents")

    direct_links = {
        (ROOT / target.split("#", 1)[0]).resolve()
        for target in LINK_PATTERN.findall(skill_text)
        if target.startswith("references/")
    }
    for reference in (ROOT / "references").glob("*.md"):
        if reference.resolve() not in direct_links:
            errors.append(f"{reference.relative_to(ROOT)}: not linked directly from SKILL.md")

    for directory in ("languages", "frameworks", "domains"):
        for file in (ROOT / directory).glob("*.md"):
            if "## Candidate Discovery" not in file.read_text(encoding="utf-8"):
                errors.append(f"{file.relative_to(ROOT)}: missing Candidate Discovery")

    if errors:
        print("Skill validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Skill validation passed: {len(files)} markdown files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
