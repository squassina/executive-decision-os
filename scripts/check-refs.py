#!/usr/bin/env python3
"""Check that every file, section, role, command, threshold, marker and state the plugin mentions exists.

Run before every release: python3 scripts/check-refs.py
Exits 1 and lists every problem.
"""
import json
import pathlib
import re
import sys

PLUGIN = pathlib.Path(__file__).resolve().parent.parent
SKILLS = PLUGIN / "skills"
CORE = SKILLS / "executive-decision-os"
PREFIX = "${CLAUDE_PLUGIN_ROOT}/skills/executive-decision-os/"
REGISTRIES = [CORE / "references/threshold-registry.md", CORE / "references/backend/backend-thresholds.md"]

# Any backticked folder, or .md or .json path that contains a slash.
PATH_RE = re.compile(r"`([^`\s]+/(?:[^`\s]+\.(?:md|json))?)`")
BARE_RE = re.compile(r"`([\w-]+\.md)`")
SECTION_RE = re.compile(r"§(\d+)(?:[–-](\d+))?")
TH_RE = re.compile(r"\bTH-\d+[A-Z]?")
# Sibling thresholds may be cited as a group: TH-03 covers TH-03A to TH-03D.
TH_VALUES = dict(re.findall(r"^\| (TH-\d+[A-Z]?) \|[^|]*\|[^|]*\|([^|]*)\|", "\n".join(r.read_text() for r in REGISTRIES), re.M))
KNOWN_TH = set(TH_VALUES) | {th.rstrip("ABCD") for th in TH_VALUES}
# A value repeated next to its ID: "TH-14 (90 days)" or "TH-04: 20%".
TH_VALUE_RE = re.compile(r"\b(TH-\d+[A-Z]?)(?: \(|: )(\d[\d,]*(?:\.\d+)?)")
COMMAND_RE = re.compile(r"/executive-decision-os:([\w-]+)")
MARKER_RE = re.compile(r"\[((?:[A-Z]{2,}[_ ]|[A-Z]{5,})[^\]]*)\]")
MARKERS = {
    "AGENT_UNAVAILABLE",
    "DATA UNAVAILABLE",
    "ENFORCEMENT_LAYER_REQUIRED",
    "HYPOTHESIS — TEST INDEPENDENTLY",
    "INSUFFICIENT_CHURN_SAMPLE",
    "JPA_CRYPTO_VERIFICATION_FAILED",
    "MENTOR_EXCEPTION_SIGNED",
    "NON_INDEPENDENT_STRUCTURED_ANALYSIS",
    "REQUIRES LICENSED LEGAL OR TAX COUNSEL IN APPLICABLE JURISDICTION BEFORE EXECUTION",
    "SANITIZATION_GATE_BLOCKED",
    "SYNC_STALE — VERIFY BEFORE TRACK 2",
    "TENANT_ISOLATION_VIOLATION",
    "UNVERIFIED EXTERNALLY — REQUIRES CURRENT SOURCE",
}
STATE_RE = re.compile(r"`(?:\w+: )?(\w+)`")
CONTRACTS = json.loads((CORE / "assets/decision-contracts.schema.json").read_text())["$defs"]
STATES = {state for name in ("DecisionLogEntry", "CounterAgentLedgerEntry")
          for field in CONTRACTS[name]["properties"].values() for state in field.get("enum", []) if state}
STATE_BY_FOLD = {s.casefold(): s for s in STATES}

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
        for m in BARE_RE.finditer(line) if source.name != "README.md" else ():
            errors.append(f"{where}: write {m.group(1)} as a path from the skill folder")
        # A section number with no path before it refers to this file.
        check_sections(where, source, line[:matches[0].start()] if matches else line)
        for i, m in enumerate(matches):
            ref = m.group(1)
            if persona and not ref.startswith(PREFIX):
                errors.append(f"{where}: persona path must start with {PREFIX}")
                continue
            target = CORE / ref.removeprefix(PREFIX)
            if ref.endswith("/"):
                if not target.is_dir() and not (PLUGIN / ref).is_dir():
                    errors.append(f"{where}: missing folder {ref}")
                continue
            if not target.is_file():
                errors.append(f"{where}: missing file {ref}")
                continue
            # Text after this path, up to the next path, belongs to this path.
            end = matches[i + 1].start() if i + 1 < len(matches) else len(line)
            check_sections(where, target, line[m.end():end])
        for th in TH_RE.findall(line):
            if th not in KNOWN_TH:
                errors.append(f"{where}: unknown threshold {th}")
        for th, value in TH_VALUE_RE.findall(line):
            if th in KNOWN_TH and value.replace(",", "") not in re.findall(r"\d+(?:\.\d+)?", TH_VALUES.get(th, "")):
                errors.append(f"{where}: {th} is not {value}; copy the value from its registry row")
        for command in COMMAND_RE.findall(line):
            if not (SKILLS / command / "SKILL.md").is_file():
                errors.append(f"{where}: no skill for /executive-decision-os:{command}")
        for marker in MARKER_RE.findall(line):
            if marker.split(":")[0] not in MARKERS:
                errors.append(f"{where}: unknown marker [{marker}]; copy one from MARKERS in check-refs.py, or add it there")
        # Backend files also name orchestrator states, such as HOLD_TIMEOUT, that are not record values.
        for state in STATE_RE.findall(line) if "backend" not in source.parts else ():
            if state not in STATES and state.casefold() in STATE_BY_FOLD:
                errors.append(f"{where}: write {state} as {STATE_BY_FOLD[state.casefold()]}, the value in the schema")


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
    if f"\n  version: {version}\n" not in (CORE / "SKILL.md").read_text():
        errors.append(f"SKILL.md: metadata.version is not {version}")
    if f"\n## {version} " not in (CORE / "CHANGELOG.md").read_text():
        errors.append(f"CHANGELOG.md: no entry for {version}")


personas = sorted(p for p in SKILLS.glob("*/SKILL.md") if p.parent != CORE)
for persona in personas:
    check_persona(persona)
    check_file(persona)
references = sorted((CORE / "references").rglob("*.md"))
for role in sorted((CORE / "references/roles").glob("*.md")):
    if not (SKILLS / role.stem / "SKILL.md").is_file():
        errors.append(f"{role.relative_to(PLUGIN)}: no advisor skill at skills/{role.stem}/SKILL.md")
evals = sorted([*PLUGIN.glob("evals/*/prompt.md"), *PLUGIN.glob("evals/*/graders/*.md")])
for source in [PLUGIN / "README.md", CORE / "README.md", CORE / "SKILL.md", *references, *evals]:
    check_file(source)
check_release()

if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"OK: {len(personas)} personas, {len(references)} references, {len(evals)} eval files, version matches.")
