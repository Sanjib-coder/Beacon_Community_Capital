# Beacon Community Capital Project Instructions

These instructions apply only to `projects/Beacon_Community_Capital/`. The workspace-level
`AGENTS.md` supplies general safety, workflow, and Git rules.

## Source of truth

Read `project_notes.md` and `Rubric Document Detail.txt` before implementation. Use
`analysis_plan.md` to organize the notebook and `test_results.md` to record evidence.

## Scope

Build a logistic-regression first-pass sorter that learns historical approval decisions. It
predicts resemblance to the historical approved class, not repayment or default risk. It never
replaces a loan officer and never rejects an applicant automatically.

Exclude `applicant_id`, `approved`, and any `approved_flag` from model features. Convert
`approved` to a binary target. Use stratification and a fixed random seed.

## Business bands

- `>= 0.80`: expedited-workflow candidate.
- `0.20 to < 0.80`: mandatory human review.
- `< 0.20`: mandatory human review, not automatic rejection.

## Required evidence

Document raw-data inspection, cleaning of text numerics, duplicates, impossible values, blank
FICO scores, EDA charts and five observations, model metrics, feature weights, scaled importance,
probability-band counts, fairness reasoning, limitations, HTML export, README findings, and the
Codex chat trail.

Do not guess unresolved cleaning decisions. Record the evidence and decision in
`project_notes.md` before implementing it.
