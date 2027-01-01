# Security

[English](SECURITY.md) | [Português (Brasil)](SECURITY.pt-BR.md)

## Report a problem

Use [private vulnerability reporting](https://github.com/squassina/executive-decision-os/security/advisories/new). Do not open a public issue. Only the latest version gets fixes.

## What this plugin can reach

The plugin is text: instructions, references and test cases. It has no server, hooks or telemetry. Claude Code reads your files under the permissions you give it, and sends what it reads to the model provider you use.

## Your company's data

- Decision records and company context are saved as plain text in `executive-decisions/`, and only after you agree. Add that folder to `.gitignore`.
- Instructions ask Claude to leave out credentials, personal IDs and named salaries. That is an instruction, not a barrier: do not paste what you cannot share.
