# Executive Decision OS

[English](README.md) | [Português (Brasil)](README.pt-BR.md)

[![check](https://github.com/squassina/executive-decision-os/actions/workflows/check.yml/badge.svg)](https://github.com/squassina/executive-decision-os/actions/workflows/check.yml)

**A decision-support plugin for founders and executives. It challenges the case before you commit — and leaves the decision to you.**

Hiring, pricing, contracts, equity, investment, vendors and strategic priorities can have consequences across finance, operations, technology, sales and governance. Executive Decision OS structures that challenge through specialist executive perspectives, explicit disagreements, a Counter-Agent review and a comparison of alternatives.

## What it does

- Frames the decision around facts, objectives, hypotheses and missing evidence.
- Selects the executive roles relevant to the decision: CEO, CTO, CSO, CFO, COO, CRO, CPO and CLO.
- Compares materially different options, including a smaller reversible step or deferral.
- Tests key claims with a Counter-Agent and preserves unresolved dissent.
- Produces a recommendation, conditions, stop criteria and a decision record for human approval.
- Can review a previous decision through the Board Mentor role.

## Example

A fictional company has $400k cash and $50k monthly net burn. It is considering a $15k/month, 12-month vendor contract with no early exit.

The plugin corrects the stated runway from 12 to 8 months, models the additional commitment, identifies missing evidence about the vendor's impact, and can recommend a limited pilot rather than an irreversible contract.

[Read the complete example](docs/example-decision.md).

## Install

Requires [Claude Code](https://docs.anthropic.com/en/docs/claude-code/overview).

In Claude Code:

```text
/plugin marketplace add squassina/executive-decision-os
/plugin install executive-decision-os@squassina
```

## Use

- **Quick council:** ask a material business decision in conversation. The selected roles are analyzed sequentially in the current session.
- **Blind council:** run `/executive-decision-os:executive-decision-os <decision>`. Selected advisors run as separate subagents without seeing one another's conclusions; a Counter-Agent then tests their claims.
- **Single advisor:** use `/executive-decision-os:ceo`, `:cto`, `:cso`, `:cfo`, `:coo`, `:cro`, `:cpo` or `:clo`.
- **Review a past decision:** use `/executive-decision-os:board-mentor <decision record>`.

Provide current figures and their sources when available: cash, net burn, revenue, margin, capacity, commitments and deadlines. With your approval, the plugin can save company context and decision records as plain-text files in `executive-decisions/` in the working directory.

## Important limits

- **Human authority:** the plugin analyzes and recommends. It does not approve, sign, purchase, execute or enforce a decision.
- **Not independent confirmation:** roles and subagents share the same underlying model. Separate contexts reduce direct anchoring; they do not provide statistically or institutionally independent opinions.
- **No enforcement backend:** the repository includes specifications for a possible backend, not a working backend or governance enforcement service.
- **Data and privacy:** saved records are plain text. Claude Code reads files within the permissions you grant and sends model inputs to your configured provider. Do not provide credentials or information you cannot share. Keep `executive-decisions/` out of public repositories.
- **Professional advice:** outputs are not legal, tax or financial advice. Obtain qualified counsel where required.
- **Thresholds:** numeric triggers are configurable starting points, not universal benchmarks.

## Evaluation

The repository contains **17 evaluation cases** covering arithmetic errors, missing or conflicting data, prompt injection in source documents, advisor disagreement, premature scaling, saving records and cases where the correct answer is to proceed. The cases are test scenarios, not proof of production reliability; published aggregate results are not currently provided.

The evaluation runner uses paid model calls. Reports can contain full transcripts and local folder names. Use `--no-publish` to keep a report local. The council trace checker validates execution order and minimum specialist participation, but cannot prove independent reasoning.

See [evaluation instructions and caveats](evals/README.md).

## Documentation

- [Developer guide](docs/DEVELOPMENT.md) · [Guia para desenvolvedores](docs/DEVELOPMENT.pt-BR.md)
- [Example decision](docs/example-decision.md) · [Exemplo de decisão](docs/exemplo-de-decisao.pt-BR.md)
- [Security and data handling](SECURITY.md) · [Segurança e tratamento de dados](SECURITY.pt-BR.md)
- [Evaluation methodology](evals/README.md) · [Metodologia de avaliação](evals/README.pt-BR.md)

## License

[MIT](LICENSE).
