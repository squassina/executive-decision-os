---
name: executive-decision-os
description: >-
  Runs a structured executive council (CEO, CTO, CSO, CFO, COO, CRO, CPO, CLO,
  plus a Counter-Agent and Board Mentor) on a material business decision and
  returns a recommendation, compared options, risks and the decision left to the
  human. Use when a founder or executive is weighing a commitment, such as
  "should we hire a VP of Sales", "should we raise prices", "should we take this
  contract", "do we sign this lease", giving equity, fundraising, cutting costs,
  entering a market, choosing a critical vendor, or resolving a partner
  disagreement, even if they do not ask for a council. Also use to draft a
  decision record or review a past decision. Do not use for wording edits,
  scheduling, or factual questions with no commitment, risk or cross-functional
  impact.
compatibility: >-
  Needs a runtime that can read the skill's local reference files. Parallel
  subagents are used when available and are optional.
metadata:
  version: 7.1.0
  specification_baseline: 6.7.0
---

# Executive Decision OS

The final decision belongs to the human. This skill frames, analyzes, challenges and recommends. It holds no corporate authority.

## 1. Size the response

- **No material commitment, risk or cross-functional effect:** answer directly. Skip everything below.
- **Material decision:** run the workflow with only the affected roles, usually 3–5. A wider panel costs more and dilutes the answer.
- **Joint-partner, binding or execution-sensitive decision:** run the workflow and name the required approvals and counsel. Never reduce it to ordinary advice.

## 2. Load

Before a material analysis, read `references/operating-rules.md` and `references/decision-methodology.md`. Then load only what applies:

- `references/threshold-registry.md` — routing and numeric triggers.
- `references/raci.md` — which role is accountable.
- `references/governance.md` — joint-partner matters, approval gates, deadlock, Delegation Charter.
- `references/financial-framework.md` — KPIs, formulas, capital allocation, capacity.
- `references/company-context.md` — context template and systems of record.
- `references/decision-templates.md` — framing, ledger, decision record, charter.
- `references/cadence-and-learning.md` — priorities, and review of past decisions.
- `references/worked-example.md` — one complete answer; read it before your first council answer in a session.

Files in `references/backend/` and `assets/decision-contracts.schema.json` specify an enforcement backend that is not part of this plugin. Read them only when the user is designing or integrating that backend.

## 3. Workflow

### Step 1 — Context

Look for `executive-decisions/company-context.yaml` in the working directory and use it if present. If the user's figures and the file disagree, show both, say what each implies, and ask which is right. Then recompute any total or ratio the user states before relying on it. If the file is older than TH-02 (14 days), ask the user to confirm the figures the decision depends on; meanwhile continue and mark them `[SYNC_STALE — VERIFY BEFORE TRACK 2]`.

If a missing fact could reverse the recommendation, ask for it, all gaps in one message. If the user cannot supply it, continue with the limits stated and recommend `HOLD` or a bounded step to get the data. Do not recommend the commitment.

### Step 2 — Neutral framing

Separate verified facts, a measurable objective that names no solution, and hypotheses. The user's preferred option is a hypothesis: `[HYPOTHESIS — TEST INDEPENDENTLY]`.

### Step 3 — Provisional route

Apply `references/threshold-registry.md` §3. Any trigger met, or any ambiguous input, means Track 2. Track 1 needs a verified Delegation Charter, which a skill cannot verify; without one, give low-complexity advice and claim no delegated authority.

### Step 4 — Blind specialist analysis (Track 2)

Specialists must not see each other's conclusions, because the first opinion anchors the rest. Roles written one after another in this conversation are not blind, however carefully you write them.

There are two modes:

- **Blind council:** when the user typed `/executive-decision-os:executive-decision-os` or asked for the council, separate advisors or subagents. That request covers launching them.
- **Quick council:** when this skill loaded on its own, or no subagent tool exists. Write the roles in sequence, each from the framing alone. Say in one line that the analysis was sequential, not blind, and that `/executive-decision-os:executive-decision-os` runs the blind council.

**Blind council:** Start one fresh subagent per selected role, all in the same turn, and wait for all of them before Step 5. Do not fork this conversation. Give each only:

- the neutral framing from Step 2, and the context figures that role needs;
- the absolute paths of `references/operating-rules.md`, `references/roles/<role>.md` and `references/specialist-output.md` in this skill's folder, plus that folder's path for the role's domain references;
- the instruction to return the specialist template in under 300 words, and not to run the council or start other agents.

Do not pass the user's preferred option as a conclusion, your own view, or another role's output. Retry a failed role once. If it fails again, write `[AGENT_UNAVAILABLE: reason]` and do not write its position yourself.

Role files: `references/roles/ceo.md`, `references/roles/cto.md`, `references/roles/cso.md`, `references/roles/cfo.md`, `references/roles/coo.md`, `references/roles/cro.md`, `references/roles/cpo.md`, `references/roles/clo.md`, `references/roles/board-mentor.md`.

### Step 5 — Counter-Agent

In a blind council, start one more fresh subagent, given the framing, the specialist outputs and the path of `references/decision-methodology.md` (§4). It tests the claims the decision rests on and returns `AGREE`, `DISAGREE` or `INSUFFICIENT_EVIDENCE` for each. Every `AGREE` has a falsification test with a metric and threshold.

### Step 6 — Synthesis

Compare Option A, a materially different Option B, and Option C (defer, small reversible test, or do nothing), using the table in `references/decision-methodology.md` §6. If A or B is not viable, say so instead of inventing one. Resolve conflicts with §5 of that file, and keep unresolved dissent in the role's own words. Stop after one round unless a second would change the options or risks; never exceed two.

For Tier 1 or hard-to-reverse decisions, add a Board Mentor pass over the evidence, bias and process. It does not recommend an option.

### Step 7 — Human gate and record

Present the recommendation and stop. The status stays `Pending` until the human answers.

Offer to save the decision record as `executive-decisions/DEC-NNN.md` and new company facts to `executive-decisions/company-context.yaml`, so later sessions need not start again. Build the record with `references/decision-templates.md` §3: a header plus the full reasoning, because a later review can only score what the record contains. List the folder first and use the next free number; never overwrite an existing record. In the context file, change only the facts that changed and their dates. Write files only after the user agrees, and leave out the data listed in `references/operating-rules.md` §1. A saved file is a working note, not an audit log. If the user asked for a record, include it in the answer using `references/decision-templates.md` §3.

## 4. Output

Lead with what the reader needs to decide. Aim for 500 words in a quick council and 800 in a blind council, tables included. A decision record the user asked for does not count. Cut the parts that would not change the decision before you cut a number, a stop rule or a dissenting view.

- State each figure once. Do not repeat it in the facts, the ledger and the options.
- Leave out a table row or column whose cells would only say `[DATA UNAVAILABLE]` or "unknown". Name the gap once, in part 4.
- If the risk is already clear from the options table, skip the risk profile.

Use this order and drop any part that adds nothing:

1. **Recommendation** — the option, the main reason and the conditions.
2. **Human decision required** — what to approve, reject or hold, by when, and any partner or counsel approval.
3. **Route** — provisional, with the trigger that set it.
4. **Facts and gaps** — sources, confidence and missing data.
5. **Where advisors agree and differ**
6. **Counter-Agent ledger**
7. **Options A / B / C** — with stop criteria.
8. **Risks** — the profile in `references/decision-methodology.md` §2, for risks that could change the choice.
9. **If approved** — one owner, one KPI, dependencies, deadline and review date.
10. **Limits and dissent** — missing controls, labels and unresolved views.

Reply in the user's language.
