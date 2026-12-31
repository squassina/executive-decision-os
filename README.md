# Executive Decision OS

[![check](https://github.com/squassina/executive-decision-os/actions/workflows/check.yml/badge.svg)](https://github.com/squassina/executive-decision-os/actions/workflows/check.yml)

**Ask one AI about a decision and it often agrees with you. This makes it argue first, then leaves the decision to you.**

A Claude Code plugin for founders and executives facing a commitment: hiring, pricing, contracts, equity, investment, vendors and priorities. It checks your numbers, asks the affected executive roles, tests their claims with a Counter-Agent, and compares your plan with a smaller step.

## Example

> We have $400k in the bank and net burn is $50k a month, so we've got 12 months of runway. Should we sign a 12-month contract for a $15k/month data vendor? No early exit.

> **Do not sign. Offer a two-month paid pilot for $30k instead.** Your runway is 8 months, not 12. With this contract it falls to about 6, so the contract would outlast your cash.

[Read the full answer](docs/example-decision.md): advisors, disagreements, options and stop rules. The company is fictional.

## Install

In Claude Code:

```text
/plugin marketplace add squassina/executive-decision-os
/plugin install executive-decision-os@squassina
```

## Use

- **Quick council:** ask a decision question. Claude works through the affected roles in one conversation and gives a recommendation with options A, B and C.
- **Blind council:** `/executive-decision-os:executive-decision-os <decision>`. Each role runs as a separate subagent that cannot see the others, then a Counter-Agent tests their claims. In our last test, with two runs of each on the same question, it cost about three times as much as the quick council ($1.05 against $0.32) and took almost four times as long (2 minutes against 30 seconds).
- **One advisor:** `/executive-decision-os:cfo <question>`. Also `ceo`, `cto`, `cso`, `coo`, `cro`, `cpo` and `clo`.
- **Audit a past decision:** `/executive-decision-os:board-mentor <decision record>`.

Include the figures you have: cash, net burn, revenue, margin and team capacity. With your approval, the council saves company context and decision records in `executive-decisions/` in your working directory, for reuse in later sessions. Keep that folder out of public repositories.

## Limits

- It gives analysis, not legal, tax or financial advice.
- It does not approve or execute anything, and it includes no enforcement backend. `references/backend/` in the main skill is a specification for building one.
- Its roles run on one model, so their agreement is not independent confirmation.
- The numeric limits, such as 85% team utilization, are starting points to adjust, not benchmarks.

## Tests

- **On every push and pull request:** references, thresholds and the decision schema are checked, and Claude Code validates the plugin.
- **On demand:** fourteen [test cases](evals) grade real answers, with and without the plugin. They check, for example, that it corrects a wrong runway, refuses to invent missing data, says yes when yes is right, and never signs for an absent co-founder. Results are not published yet. [How to read them](evals/README.md)

```bash
python3 scripts/check-refs.py
uv run --with jsonschema python3 scripts/test-schema.py
claude plugin eval . --scaffold --allow-tools Write --judge-model sonnet   # uses paid model runs
```

## License

[MIT](LICENSE)
