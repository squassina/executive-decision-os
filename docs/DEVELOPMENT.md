# Developer Guide

[English](DEVELOPMENT.md) | [Português (Brasil)](DEVELOPMENT.pt-BR.md)

This document covers the repository structure, plugin architecture, local validation and evaluation workflow. The visitor-facing overview is in [README.md](../README.md); the Portuguese version is [README.pt-BR.md](../README.pt-BR.md).

## Requirements

- Git
- Python 3
- [uv](https://docs.astral.sh/uv/) for the JSON Schema validation command
- [Claude Code](https://docs.anthropic.com/en/docs/claude-code/overview) for plugin validation and model-based evaluations

The plugin itself is primarily Markdown instructions and reference material. There is no application server, database, telemetry service or runtime package to deploy.

## Repository layout

| Path | Purpose |
| --- | --- |
| `.claude-plugin/plugin.json` | Plugin metadata and version |
| `.claude-plugin/marketplace.json` | Marketplace metadata |
| `skills/` | Main council skill and individual executive advisor skills |
| `skills/executive-decision-os/SKILL.md` | Main workflow and orchestration instructions |
| `skills/executive-decision-os/references/` | Governance, operating rules, methodology, roles, templates and domain references |
| `docs/example-decision.md` | Fictional end-to-end example |
| `evals/` | Scenario prompts, fixtures and graders |
| `scripts/check-refs.py` | Validates local references and configured thresholds |
| `scripts/check-council.py` | Checks council trace structure and includes a self-test |
| `scripts/test-schema.py` | Validates decision-contract examples against JSON Schema |
| `.github/workflows/check.yml` | CI validation workflow |

The files under `skills/executive-decision-os/references/backend/` and `assets/decision-contracts.schema.json` specify a possible enforcement backend. They are design artifacts, not an implemented service.

## Architecture and execution

1. Claude Code loads the plugin and its skill instructions.
2. The main skill frames a material decision, loads the applicable reference files and selects relevant executive roles.
3. A quick council writes role analyses sequentially in the current session. A blind council starts separate subagents, when supported, so each specialist receives the neutral framing rather than the other specialists' conclusions.
4. The Counter-Agent tests specialist claims in the blind-council flow.
5. The main skill synthesizes options, risks, disagreements and stop criteria, then leaves the decision pending for the human.
6. With explicit user approval, the skill can write company context and decision records under `executive-decisions/`.

All roles share the configured underlying model. Separate subagents provide context separation, not independent model validation. The plugin has no backend that enforces approvals or executes decisions.

## Install for local development

Clone the repository and add it as a local marketplace in Claude Code:

```text
/plugin marketplace add .
/plugin install executive-decision-os@squassina
```

For command behavior and installation options, consult the current Claude Code plugin documentation. The root README documents the public marketplace installation path.

## Validation

Run the checks used by CI:

```bash
python3 scripts/check-refs.py
python3 scripts/check-council.py --self-test
uv run --with jsonschema python3 scripts/test-schema.py
claude plugin validate .
```

The CI workflow runs these commands on pushes and pull requests. It installs Claude Code in the GitHub Actions environment before plugin validation.

## Model-based evaluations

Run all evaluation cases with and without the plugin:

```bash
claude plugin eval . --scaffold --allow-tools Write --judge-model sonnet
```

This uses paid model runs. Run a single case with `--case <name>`; use `--ablation none` to skip runs without the plugin. Evaluation reports may include full transcripts and local folder names. Add `--no-publish` to keep the report local.

For repeated council trace checks:

```bash
claude plugin eval . --tag council --runs 5 --ablation none --scaffold --allow-tools Write --judge-model sonnet --keep-temp --no-publish -j 4
python3 scripts/check-council.py evals/results/<run>/aggregate-result.json
```

The checker validates the `blind-council` trace: minimum specialist participation, overlapping specialist execution and the Counter-Agent running last with the specialist answers. It cannot establish that the model's reasoning is independent or correct.

Read [evals/README.md](../evals/README.md) before running evaluations. It documents the cases, grader interpretation, limitations of small samples and release-blocking behavior.

## Data and security

The plugin has no server, hooks or telemetry. Claude Code accesses files under the permissions granted by the user and sends model inputs to the configured provider. Company context and decision records are plain-text files and are only written after user approval.

Do not commit real company context or decision records. Add `executive-decisions/` to the relevant project's `.gitignore`. Do not put credentials, personal identifiers or sensitive information into prompts or context files. See [SECURITY.md](../SECURITY.md) or [SECURITY.pt-BR.md](../SECURITY.pt-BR.md).

## Contribution guidance

- Keep claims in public documentation aligned with the actual skill and reference files.
- Update reference validation or schema fixtures when changing their contracts.
- Add or revise evaluation cases when changing material decision behavior.
- Do not describe role separation as independent confirmation.
- Do not claim backend enforcement, production reliability or evaluation success without evidence.
