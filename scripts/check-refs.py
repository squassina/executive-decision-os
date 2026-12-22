#!/usr/bin/env python3
"""Check that every file, section, role and threshold the skills mention exists.

Run before every release: python3 scripts/check-refs.py
After editing the core skill: python3 scripts/check-refs.py --update-manifest
Exits 1 and lists every problem.
"""
import hashlib
import json
import pathlib
import re
import sys

PLUGIN = pathlib.Path(__file__).resolve().parent.parent
SKILLS = PLUGIN / "skills"
CORE = SKILLS / "executive-decision-os"
MANIFEST = CORE / "package-manifest.json"
PREFIX = "${CLAUDE_PLUGIN_ROOT}/skills/executive-decision-os/"
REGISTRIES = [CORE / "references/threshold-registry.md", CORE / "references/backend/backend-thresholds.md"]

# Any backticked .md or .json path that contains a slash.
PATH_RE = re.compile(r"`([^`\s]+/[^`\s]+\.(?:md|json))`")
BARE_RE = re.compile(r"`([\w-]+\.md)`")
SECTION_RE = re.compile(r"§(\d+)(?:[–-](\d+))?")
TH_RE = re.compile(r"\bTH-\d+[A-Z]?")
# Sibling thresholds may be cited as a group: TH-03 covers TH-03A to TH-03D.
KNOWN_TH = set(re.findall(r"^\| (TH-\d+[A-Z]?) \|", "\n".join(r.read_text() for r in REGISTRIES), re.M))
KNOWN_TH |= {th.rstrip("ABCD") for th in KNOWN_TH}

errors = []


def check_sections(where, target, text):
    headings = target.read_text()
    for first, last in SECTION_RE.findall(text):
        for sec in range(int(first), int(last or first) + 1):
            if not re.search(rf"^## {sec}\.", headings, re.M):
                errors.append(f"{where}: {target.name} has no section §{sec}")


def check_file(source):
    persona = source.name == "SKILL.md" and source.parent != CORE
    for n, line in enumerate(source.read_text().splitlines(), 1):
        where = f"{source.relative_to(PLUGIN)}:{n}"
        matches = []
        for m in PATH_RE.finditer(line):
            ref = m.group(1)
            # User files, and the <role> placeholder, are not shipped with the plugin.
            if ref.startswith("executive-decisions/") or "<" in ref or ref == "references/...":
                continue
            matches.append(m)
        for m in BARE_RE.finditer(line):
            errors.append(f"{where}: write {m.group(1)} as a path from the skill folder")
        for i, m in enumerate(matches):
            ref = m.group(1)
            if persona and not ref.startswith(PREFIX):
                errors.append(f"{where}: persona path must start with {PREFIX}")
                continue
            target = CORE / ref.removeprefix(PREFIX)
            if not target.is_file():
                errors.append(f"{where}: missing file {ref}")
                continue
            # Text after this path, up to the next path, belongs to this path.
            end = matches[i + 1].start() if i + 1 < len(matches) else len(line)
            check_sections(where, target, line[m.end():end])
        for th in TH_RE.findall(line):
            if th not in KNOWN_TH:
                errors.append(f"{where}: unknown threshold {th}")


def check_persona(skill):
    text = skill.read_text()
    slug = skill.parent.name
    where = skill.relative_to(PLUGIN)
    for needed in (f"\nname: {slug}\n", "\ndisable-model-invocation: true\n", "$ARGUMENTS",
                   "references/single-advisor-mode.md", f"references/roles/{slug}.md"):
        if needed not in text:
            errors.append(f"{where}: missing {needed.strip()}")


def check_release():
    version = json.loads((PLUGIN / ".claude-plugin/plugin.json").read_text())["version"]
    manifest = json.loads(MANIFEST.read_text())
    if f"\n  version: {version}\n" not in (CORE / "SKILL.md").read_text():
        errors.append(f"SKILL.md: metadata.version is not {version}")
    if manifest["skill_version"] != version:
        errors.append(f"package-manifest.json: skill_version is not {version}")
    if f"\n## {version} " not in (CORE / "CHANGELOG.md").read_text():
        errors.append(f"CHANGELOG.md: no entry for {version}")
    if manifest["files"] != hash_files():
        errors.append("package-manifest.json: out of date, run with --update-manifest")


def hash_files():
    files = sorted(p for p in CORE.rglob("*") if p.is_file() and p != MANIFEST)
    return {str(p.relative_to(CORE)): {"sha256": hashlib.sha256(p.read_bytes()).hexdigest(),
                                       "bytes": p.stat().st_size} for p in files}


if "--update-manifest" in sys.argv:
    data = json.loads(MANIFEST.read_text())
    data["skill_version"] = json.loads((PLUGIN / ".claude-plugin/plugin.json").read_text())["version"]
    data["files"] = hash_files()
    MANIFEST.write_text(json.dumps(data, indent=2) + "\n")

personas = sorted(p for p in SKILLS.glob("*/SKILL.md") if p.parent != CORE)
for persona in personas:
    check_persona(persona)
    check_file(persona)
references = sorted((CORE / "references").rglob("*.md"))
for source in [CORE / "SKILL.md", *references]:
    check_file(source)
check_release()

if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"OK: {len(personas)} personas, {len(references)} references, version and manifest match.")
