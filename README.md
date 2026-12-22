# Executive Decision OS

A Claude Code plugin that helps founders and executives work through material decisions: hiring, pricing, contracts, equity, investment, vendors and priorities. It challenges the plan, compares options and leaves the decision to you.

## Use

- **Quick council:** ask a decision question. Claude works through the affected roles in one conversation and gives a recommendation with options A, B and C.
- **Blind council:** `/executive-decision-os:executive-decision-os <decision>`. Each role runs as a separate subagent that cannot see the others, then a Counter-Agent tests their claims. In our test it cost about three times as much as the quick council and took about twice as long.
- **One advisor:** `/executive-decision-os:cfo <question>`. Also `ceo`, `cto`, `cso`, `coo`, `cro`, `cpo` and `clo`.
- **Audit a past decision:** `/executive-decision-os:board-mentor <decision record>`.

Include the figures you have: cash, net burn, revenue, margin and team capacity. With your approval, the council saves company context and decision records in `executive-decisions/` in your working directory, for reuse in later sessions. Keep that folder out of public repositories.

## Limits

- It gives analysis, not legal, tax or financial advice.
- It does not approve or execute anything, and it includes no enforcement backend. `references/backend/` in the main skill is a specification for building one.
- Its roles run on one model, so their agreement is not independent confirmation.

## Develop

CI checks (`scripts/check-refs.py`, `scripts/test-schema.py`, `claude plugin validate .`) run on push and PR — see [`.github/workflows/check.yml`](.github/workflows/check.yml). `claude plugin eval . --runs 2 --scaffold --allow-tools Write` runs evals on demand (billed model runs).

## License

MITNC-1.0
