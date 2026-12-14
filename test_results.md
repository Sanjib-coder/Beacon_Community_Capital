# Beacon Loan Sorter: Test Results

This log starts before implementation. Each future check must record its question, independent
expectation, observed result, and PASS/FAIL outcome.

## Initial documentation review

| # | Question | Expected | Actual | Result |
|---|---|---|---|---|
| 1 | Are the business goal and non-goals documented? | Yes | Yes, in `project_notes.md` | PASS |
| 2 | Are the target and excluded identifier documented? | Yes | Yes: `approved` target; `applicant_id` excluded | PASS |
| 3 | Are the three business probability bands documented? | Yes | Yes: 0.80 and 0.20 thresholds | PASS |
| 4 | Are data-cleaning decisions documented without guessing? | Evidence and decisions recorded | 12 duplicates, 2 invalid FICO, 2 negative incomes, 2 invalid terms, 2 impossible employment durations, and 10 blank FICO values documented | PASS |
| 5 | Are required charts, metrics, fairness reasoning, and deliverables listed? | Yes | Yes, in `analysis_plan.md` | PASS |

## Data checks

| # | Question | Expected | Actual | Result |
|---|---|---|---|---|
| 6 | Does the raw file load? | 232 rows and 9 columns | 232 rows and 9 columns loaded | PASS |
| 7 | Are shape, types, nulls, and summary statistics shown? | Visible in executed notebook | Shape, first rows, string dtypes, null counts, and `describe()` shown | PASS |
| 8 | Are duplicates, impossible values, text numerics, and blank FICO handled? | Cleaning is explicit and checkable | Numeric conversion, 12 duplicate removals, invalid-to-missing counts, and pipeline median imputation shown | PASS |

## EDA checks

| # | Question | Expected | Actual | Result |
|---|---|---|---|---|
| 9 | Are all required charts created and interpreted? | Five required EDA charts | Decision bar chart, FICO histogram, employment-rate bar chart, FICO box plot, and correlation heatmap shown | PASS |
| 10 | Are five observations tied to visible evidence? | Five descriptive observations | Five chart/statistic-based observations included in notebook | PASS |

## Model and evaluation checks

| # | Question | Expected | Actual | Result |
|---|---|---|---|---|
| 11 | Are target and feature exclusions correct? | Exclude identifier and target leakage | `applicant_id`, `approved`, and `approved_binary` excluded; seven intended inputs used | PASS |
| 12 | Is the split stratified with a recorded seed? | Stratified split and fixed seed | 165/55 split, both 0.600 approval rate, seed 42 recorded | PASS |
| 13 | Are logistic regression metrics and feature weights reported? | Metrics and both coefficient charts | Accuracy 0.800, approved precision 0.824, approved recall 0.848, ROC-AUC 0.912; weight and scaled-importance charts shown | PASS |
| 14 | Are all three probability bands counted and interpreted? | Three counts and human-review rule | 19 expedited candidates, 26 borderline human-review, 10 low-probability human-review | PASS |
| 15 | Are fairness, limitations, and human-review requirements explained? | Plain-language responsible-use discussion | Fairness, historical-bias, limitations, appeal, and human-review explanations included | PASS |
| 16 | Does every cleaned application receive a bounded probability and exactly one workflow band? | 220 scored rows; all probabilities in `[0, 1]`; band counts sum to 220 | 220 scored rows; probability-bound and band-coverage assertions passed; 81 expedited, 99 borderline, and 40 low-probability human-review cases | PASS |
| 17 | Does the chat trail preserve explicit prompts for each required execution stage? | Full prompts for cleaning, EDA, training, evaluation, and packaging | Explicit prompts and verified results are recorded for Stages 1–5 in `codex_chat_trail.md` | PASS |
| 18 | Does the chat trail include the required Stage 0 planning context and learner guide? | Planning prompt includes the business goal, all dataset columns, learner-guide reference, four stages, guardrails, and deliverables | `Learner_Guide_Notebook.ipynb` is present in the project; the Stage 0 prompt and planning result are recorded in `codex_chat_trail.md`, including the `project_notes.md` source-of-truth rule | PASS |
| 19 | Does the README satisfy the rubric and have an explicit generation prompt in the audit trail? | README explains the notebook, four stages, project summary, setup, findings, limitations, and responsible use; chat trail records the README-generation prompt | `README.md` contains the required sections and run command; the explicit README-generation prompt and result are recorded under Stage 5 in `codex_chat_trail.md` | PASS |

## Execution verification

The executed notebook contains eight executed code cells and zero error outputs. The HTML export
was generated after the final rerun, including the all-application probability output and
coverage assertions. The model results above were read from the executed outputs;
they should be rechecked if the data, cleaning rules, or random seed changes.

Do not mark a result PASS merely because code runs. Compare it with an independently defined
expectation and retain the evidence.
