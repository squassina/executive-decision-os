#!/usr/bin/env python3
"""Check in the full trace that the blind council really ran: separate, blind specialists, then the Counter-Agent.

Run the blind-council case with --keep-temp, then: python3 scripts/check-council.py evals/results/<run>/aggregate-result.json
Test this script: python3 scripts/check-council.py --self-test
Exits 1 and lists every problem. It does not check whether a prompt passes on the main session's own opinion: read the prompts for that.
"""
import json
import pathlib
import re
import sys

ROLE_RE = re.compile(r"references/roles/([a-z-]+)\.md")
AGENT_TOOLS = ("Agent", "Task")  # the CLI has used both names


def check(messages):
    """Problems in one trace. The order of messages proves blindness: a prompt written before any result cannot contain one."""
    launches, done, errors = [], {}, []
    for i, m in enumerate(messages):
        if m.get("subtype") == "task_notification" and m.get("status") == "completed":
            done[m["tool_use_id"]] = i
        content = (m.get("message") or {}).get("content")
        for block in content if isinstance(content, list) else []:
            if block.get("type") == "tool_use" and block["name"] in AGENT_TOOLS:
                if m.get("parent_tool_use_id"):
                    errors.append("a subagent started another agent")
                else:
                    launches.append((i, block["id"], block["input"]["prompt"]))

    specialists, counters = {}, []
    for at, id_, prompt in launches:
        roles = set(ROLE_RE.findall(prompt))
        if len(roles) > 1:
            errors.append(f"one agent got several roles: {', '.join(sorted(roles))}")
        elif roles and roles != {"board-mentor"}:
            specialists.setdefault(roles.pop(), []).append((at, id_, prompt))
        elif not roles and "decision-methodology.md" in prompt:
            counters.append((at, prompt))

    if len(specialists) < 3:
        errors.append(f"only {len(specialists)} separate specialists: {', '.join(sorted(specialists)) or 'none'}")
    finished = {role: [done[id_] for _, id_, _ in runs if id_ in done] for role, runs in specialists.items()}
    for role, runs in specialists.items():
        if not finished[role]:
            errors.append(f"{role} did not finish")
        others = [at for other, ends in finished.items() if other != role for at in ends]
        for n, (at, _, prompt) in enumerate(runs):
            # A retry may come later, but only with the same prompt.
            if others and at > min(others) and not (n and prompt == runs[0][2]):
                errors.append(f"{role} started after another specialist had finished, so it may have seen that answer")
    if not counters:
        errors.append("the Counter-Agent did not run")
    for at, prompt in counters:
        if any(end > at for ends in finished.values() for end in ends):
            errors.append("the Counter-Agent started before every specialist had finished")
        if absent := [role for role in specialists if not re.search(rf"\b{role}\b", prompt, re.I)]:
            errors.append(f"the Counter-Agent did not get the answer of: {', '.join(sorted(absent))}")
    return errors


def self_test():
    def start(id_, prompt, parent=None):
        return {"parent_tool_use_id": parent, "message": {"content": [{"type": "tool_use", "name": "Agent", "id": id_, "input": {"prompt": prompt}}]}}

    def end(id_, status="completed"):
        return {"subtype": "task_notification", "tool_use_id": id_, "status": status}

    cfo, cro, coo = (start(r, f"Read references/roles/{r}.md") for r in ("cfo", "cro", "coo"))
    ends = [end("cfo"), end("cro"), end("coo")]
    counter = start("x", "Read references/decision-methodology.md. CFO: no. CRO: yes. COO: maybe.")
    for name, trace, expected in (
        ("good", [cfo, cro, coo, *ends, counter], None),
        ("same-prompt retry", [cfo, cro, coo, end("cfo", "failed"), *ends[1:], start("cfo2", "Read references/roles/cfo.md"), end("cfo2"), counter], None),
        ("changed retry", [cfo, cro, coo, end("cfo", "failed"), *ends[1:], start("cfo2", "Read references/roles/cfo.md. CRO said yes."), end("cfo2"), counter], "cfo started after"),
        ("one after another", [cfo, ends[0], cro, ends[1], coo, ends[2], counter], "cro started after"),
        ("two specialists", [cfo, cro, *ends[:2], counter], "only 2"),
        ("no Counter-Agent", [cfo, cro, coo, *ends], "did not run"),
        ("early Counter-Agent", [cfo, cro, coo, *ends[:2], counter, ends[2]], "before every specialist"),
        ("answer withheld", [cfo, cro, coo, *ends, start("x", "Read references/decision-methodology.md. CFO: no. CRO: yes.")], "answer of: coo"),
        ("unfinished", [cfo, cro, coo, *ends[:2], counter], "coo did not finish"),
        ("nested", [cfo, cro, coo, start("y", "help", parent="cfo"), *ends, counter], "another agent"),
        ("shared agent", [start("z", "references/roles/cfo.md references/roles/cro.md"), cfo, cro, coo, *ends, counter], "several roles"),
        ("no agents", [], "only 0"),
    ):
        errors = check(trace)
        assert (not errors) if expected is None else any(expected in e for e in errors), (name, errors)
    print("OK: self-test passed.")


def main(path):
    report = json.loads(pathlib.Path(path).read_text())
    runs = [run for case in report["cases"] if case["name"] == "blind-council" for run in case["arms"]["with"]]
    if not runs:
        sys.exit("No blind-council run in this report.")
    failed = False
    for n, run in enumerate(runs, 1):
        trace = pathlib.Path(run.get("tracePath") or "missing")
        if not trace.is_file():
            errors = [f"no trace at {trace}: run the case again with --keep-temp"]
        else:
            errors = check([json.loads(line) for line in trace.read_text().splitlines() if line.strip()])
        failed |= bool(errors)
        print(f"blind-council run {n}: " + ("OK" if not errors else "FAILED\n  " + "\n  ".join(errors)))
    sys.exit(failed)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    self_test() if sys.argv[1] == "--self-test" else main(sys.argv[1])
