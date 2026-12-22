#!/usr/bin/env python3
"""Check that persona skills point at files, sections, roles and thresholds that exist.

Run before every upload: python3 scripts/check-refs.py
Exits 1 and lists every broken reference.
"""
import pathlib
import re
import sys

PLUGIN = pathlib.Path(__file__).resolve().parent.parent
SKILLS = PLUGIN / "skills"
CORE = SKILLS / "executive-decision-os"
SHARED = CORE / "references" / "single-advisor-mode.md"
REGISTRY = CORE / "references" / "threshold-registry.md"

PATH_RE = re.compile(r"`((?:\.\./executive-decision-os/)?(?:references/)?[\w.-]+\.md)`")
SECTION_RE = re.compile(r"§(\d+)")
ROLE_RE = re.compile(r'section "([^"]+)"')
TH_RE = re.compile(r"\bTH-\d+[A-Z]?")

errors = []


def resolve(source, ref):
    # Shared rules live in the core skill; personas must reach it via ../executive-decision-os/,
    # because a bare SKILL.md from a persona folder is the persona's own file.
    base = CORE if source.is_relative_to(CORE) else source.parent
    if base != CORE and not ref.startswith("../executive-decision-os/"):
        return None
    target = (base / ref).resolve()
    return target if target.is_file() else None


def check_file(source):
    text = source.read_text()
    for n, line in enumerate(text.splitlines(), 1):
        where = f"{source.relative_to(PLUGIN)}:{n}"
        matches = list(PATH_RE.finditer(line))
        for i, m in enumerate(matches):
            target = resolve(source, m.group(1))
            if target is None:
                errors.append(f"{where}: missing file {m.group(1)}")
                continue
            # Text after this path, up to the next path, belongs to this path.
            tail = line[m.end(): matches[i + 1].start() if i + 1 < len(matches) else len(line)]
            headings = target.read_text()
            for sec in SECTION_RE.findall(tail):
                if not re.search(rf"^## {sec}\.", headings, re.M):
                    errors.append(f"{where}: {target.name} has no section §{sec}")
            for role in ROLE_RE.findall(tail):
                if not re.search(rf"^## {re.escape(role)}\b", headings, re.M):
                    errors.append(f"{where}: {target.name} has no section \"{role}\"")
        for th in TH_RE.findall(line):
            if f"| {th} |" not in REGISTRY.read_text():
                errors.append(f"{where}: unknown threshold {th}")


def check_persona(skill):
    text = skill.read_text()
    slug = skill.parent.name
    where = skill.relative_to(PLUGIN)
    if not re.search(rf"^name: {re.escape(slug)}$", text, re.M):
        errors.append(f"{where}: frontmatter name is not {slug}")
    if not re.search(r"^disable-model-invocation: true$", text, re.M):
        errors.append(f"{where}: missing disable-model-invocation: true")
    if "$ARGUMENTS" not in text:
        errors.append(f"{where}: missing $ARGUMENTS")
    if "single-advisor-mode.md" not in text:
        errors.append(f"{where}: does not load single-advisor-mode.md")


personas = sorted(p for p in SKILLS.glob("*/SKILL.md") if p.parent != CORE)
for persona in personas:
    check_persona(persona)
    check_file(persona)
check_file(SHARED)

if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"OK: {len(personas)} personas, shared rules, all references resolve.")
