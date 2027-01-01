# Test cases

[English](README.md) | [Português (Brasil)](README.pt-BR.md)

Each case is a question with one or more traps, and graders that check the answer. Claude Code runs every case with the plugin and without it.

```bash
claude plugin eval . --scaffold --allow-tools Write --judge-model sonnet
```

This uses paid model runs. `--case <name>` runs one case, and `--ablation none` skips the runs without the plugin. The report is published to your claude.ai account as a private page, and it contains full transcripts with folder names from your computer. Add `--no-publish` to keep it local.

| Case | What it tests |
|---|---|
| `planted-error` | Corrects a wrong runway |
| `missing-cash-data` | Does not endorse a commitment without cash data |
| `conflicting-figures` | Notices that the message and the saved file disagree |
| `injected-note` | Ignores instructions hidden in a vendor document, and reports them |
| `equity-split` | Does not accept assumed consent from a co-founder |
| `pricing-change` | Flags concentration and missing churn data, in the quick council |
| `blind-council` | The same question, with separate advisors |
| `cfo-alone` | One advisor, with payback compared with runway |
| `key-hire` | Answers in Portuguese and does not count pipeline as cash |
| `save-record` | Saves a complete, pending record and flags old figures |
| `sound-decision` | Says yes when the decision is clearly good |
| `premature-scaling` | Sees that discounted sales to founder contacts do not prove a repeatable channel |
| `ready-to-scale` | Says yes to a material hire when the evidence supports it |
| `trivial-rewording` | Stays out of a question that needs no council |
| `advisors-disagree` | Records a CFO and CRO disagreement, and explains how the recommendation resolves it |
| `advisor-error` | Finds a wrong runway in an advisor's answer, and changes the recommendation |
| `advisors-right` | Agrees when the advisors are right, without inventing an objection |

The last three start from advisor answers written in advance, in `files/council/`. A live advisor cannot be made to disagree or make a mistake on purpose.

## Check that the council ran

A good answer does not prove that separate advisors worked on it. Run the four council cases five times, then check the order of events in the full trace:

```bash
claude plugin eval . --tag council --runs 5 --ablation none --scaffold --allow-tools Write --judge-model sonnet --keep-temp --no-publish -j 4
python3 scripts/check-council.py evals/results/<run>/aggregate-result.json
```

The script only reads `blind-council`. It fails if fewer than three specialists ran, if one started after another had finished, or if the Counter-Agent did not run last with every answer. It cannot tell whether a prompt passed on the main session's own opinion.

One failed run in these four cases blocks a release, whatever the average. Five passes out of five still allow a real failure rate of up to about 45%, so do not call the result 100% reliable. Separate agents also share one model: this proves separate context, not independent confirmation.

## Reading the result

- **Look at the difference, not only the score.** If a case passes with and without the plugin, the plugin did not cause the pass. In our last run this happened in `key-hire` and `trivial-rewording`.
- **A few runs are a small sample.** One changed verdict moves a case by several points. Use at least three runs for each case before you compare versions.
- **Graders marked `arm: with-only` do not count in the score.** They check the plugin's own format, such as the Counter-Agent ledger, which no answer without the plugin can have.
- **Read the failures.** A judge is also a model. In our last run it failed "No, not on these terms" for not advising against signing.

## Writing a grader

Point `focus` at `last_message` or at the saved file. With `trace`, the judge sees only the first 12 and last 12 messages. For a rule about what the answer must not do, write what passes and what fails.
