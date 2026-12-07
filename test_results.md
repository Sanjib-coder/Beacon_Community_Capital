# Beacon Loan Sorter: Test Results

This log starts before implementation. Each future check must record its question, independent
expectation, observed result, and PASS/FAIL outcome.

## Initial documentation review

| # | Question | Expected | Actual | Result |
|---|---|---|---|---|
| 1 | Are the business goal and non-goals documented? | Yes | Yes, in `project_notes.md` | PASS |
| 2 | Are the target and excluded identifier documented? | Yes | Yes: `approved` target; `applicant_id` excluded | PASS |
| 3 | Are the three business probability bands documented? | Yes | Yes: 0.80 and 0.20 thresholds | PASS |
| 4 | Are data-cleaning decisions documented without guessing? | Pending inspection | Pending | PENDING |
| 5 | Are required charts, metrics, fairness reasoning, and deliverables listed? | Yes | Yes, in `analysis_plan.md` | PASS |

## Data checks

| # | Question | Expected | Actual | Result |
|---|---|---|---|---|
| 6 | Does the raw file load? | Pending implementation | Not run | PENDING |
| 7 | Are shape, types, nulls, and summary statistics shown? | Pending implementation | Not run | PENDING |
| 8 | Are duplicates, impossible values, text numerics, and blank FICO handled? | Pending inspection | Not run | PENDING |

## EDA checks

| # | Question | Expected | Actual | Result |
|---|---|---|---|---|
| 9 | Are all required charts created and interpreted? | Pending implementation | Not run | PENDING |
| 10 | Are five observations tied to visible evidence? | Pending implementation | Not run | PENDING |

## Model and evaluation checks

| # | Question | Expected | Actual | Result |
|---|---|---|---|---|
| 11 | Are target and feature exclusions correct? | Pending implementation | Not run | PENDING |
| 12 | Is the split stratified with a recorded seed? | Pending implementation | Not run | PENDING |
| 13 | Are logistic regression metrics and feature weights reported? | Pending implementation | Not run | PENDING |
| 14 | Are all three probability bands counted and interpreted? | Pending implementation | Not run | PENDING |
| 15 | Are fairness, limitations, and human-review requirements explained? | Pending implementation | Not run | PENDING |

Do not mark a result PASS merely because code runs. Compare it with an independently defined
expectation and retain the evidence.
