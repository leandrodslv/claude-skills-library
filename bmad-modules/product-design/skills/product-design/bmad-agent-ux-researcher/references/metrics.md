# Metrics

The outcome is a figure a stakeholder can challenge and that survives: a SUS score, a task success rate, a time on task, a severity, an A/B result, or card-sort and tree-test agreement, each with its sample size. These figures fail quietly when estimated, and a percentage on five people reads as proof it is not, so every one comes from the script.

## What you cannot infer

- The script is `uv run "{skill-root}/scripts/research_metrics.py" <subcommand> ...`; `--help` on it or a subcommand gives the flags. Subcommands:
  - `sus`: one `--responses` of ten 1–5 answers per participant, in questionnaire order; per-participant scores and the median, range and n.
  - `success`: task success from `--successes` and `--n`, with `--assisted` counted as failure; a percentage and its adjusted-Wald 95% interval only from ten participants.
  - `times`: task times in seconds, successes only; median, range and geometric mean.
  - `severity`: the 0–4 rating from `--impact` (blocks, slows, minor) and `--frequency` (one, some, half), raised by `--critical-task` or `--persistent`.
  - `ab`: two-proportion test of an A/B result, with the difference, its interval and the p-value against `--alpha`.
  - `cardsort`: a CSV of `participant,card,group` rows; how often each pair of cards was grouped together, and the strongest pairs.
  - `treetest`: a CSV of `participant,task,outcome` rows; per task, success and directness counts, and percentages from ten participants.
- Take inputs from the study's `data/` folder or session notes first and ask only for what is missing. Repeat the script's `notes` in plain words, sample size included.
- The script's numbers go into the document as given; a reading of them ("below the usual 68 benchmark") is yours and is labelled as such.

## Hand back

The figure in one line with its n, what it can and cannot support, and the document section it belongs in.
