# Beacon Community Capital: Project Notes

This file is the source of truth for the first-pass loan sorter. It records the agreed scope,
decisions, assumptions, and evidence requirements. Do not let generated code silently change
these decisions.

## Business goal

Build a logistic-regression model that learns how Beacon's historical credit team recorded
approval decisions. The model is a first-pass sorter for faster review; it does not predict
repayment or default and does not replace a loan officer.

Every final lending decision remains subject to human review. The model may clear only highly
confident historical-lookalike cases for an expedited workflow; it must not reject an applicant
on its own.

## Scope

### Included

1. Load and inspect `loan_applications.csv`.
2. Clean and document data-quality problems.
3. Explore historical decisions and application features.
4. Train a logistic-regression classifier.
5. Evaluate and interpret the model.
6. Produce approval probabilities and business confidence bands.
7. Export the completed notebook to HTML with code, outputs, charts, metrics, and explanations.

### Excluded

- Live deployment into Beacon's loan workflow.
- Automatic final approval or rejection.
- A claim that the model predicts repayment or default.
- Replacing loan officers or removing human accountability.
- Adding real applicant information to this workspace.

## Dataset and target

Source file: `loan_applications.csv`

| Column | Meaning | Model use |
|---|---|---|
| `applicant_id` | Application identifier | Exclude from features |
| `fico_score` | Credit score | Candidate feature |
| `annual_income` | Annual income in dollars | Candidate feature |
| `loan_amount` | Requested amount | Candidate feature |
| `loan_term_months` | Repayment term | Candidate feature |
| `employment_status` | Employment category | Candidate feature after encoding |
| `years_employed` | Years in current employment | Candidate feature |
| `savings_balance` | Savings in dollars | Candidate feature |
| `approved` | Historical credit-team decision | Target: 1 approved, 0 rejected |

If an `approved_flag` column is present, it is also excluded from model features unless the
requirements are explicitly revised.

## Business thresholds

These thresholds are defined by the business for this exercise; the model does not learn them:

| Predicted approval probability | Action |
|---|---|
| `>= 0.80` | Likely approval; eligible for expedited workflow |
| `0.20 to < 0.80` | Borderline; mandatory loan-officer review |
| `< 0.20` | Likely rejection; mandatory human-officer review |

The low-probability band is not an automatic rejection.

## Data-cleaning decisions

These decisions must be completed after inspecting the raw data and then recorded here before
implementation:

- Numeric columns stored as text: convert to numeric and document conversion failures.
- Duplicate rows: identify the duplicate definition and document how many were removed.
- Impossible values: define the invalid ranges found and document the treatment for each.
- Blank FICO scores: inspect the missingness and document the selected treatment.
- Missing target labels: do not train on rows without a usable `approved` value.
- Unexpected categories: document whether they are normalized, encoded as a category, or removed.

### Completed cleaning decisions (raw-data inspection)

- The file contains 232 rows and 9 columns. All six numeric candidate features are stored as
  parseable text; no numeric conversion failures were found.
- Exact duplicate rows are the duplicate definition for this pass. Twelve duplicate rows were
  identified (12 repeated application records) and the later copies will be removed, leaving
  220 rows before invalid-value handling.
- Values outside defensible application ranges will be treated as missing rather than silently
  clipped: FICO must be 300-850 (two values of 900), annual income must be positive (two values
  of -5000), loan term must be 12-60 months (two values of 999), and years employed must be
  non-negative and no greater than 60 (two values of 150). Loan amount and savings balance had
  no invalid negative values.
- The ten blank FICO scores will be retained as applications and imputed with the training-set
  median inside the modeling pipeline. This preserves the rows while preventing test-set
  information from influencing preprocessing.
- `approved` contains only `Approved` and `Rejected`; no target rows are missing or invalid.
  It will be mapped to 1 and 0. `employment_status` contains only `Salaried` and
  `Self-employed` and will be one-hot encoded.
- After duplicate removal and invalid-value conversion, the expected modeling row count is 220.
  The exact post-cleaning counts and model results must be verified by the notebook.

Pending decisions must not be filled in by guesswork. Every cleaning choice needs a before/after
row count or other checkable evidence.

## Modeling decisions

- Convert `approved` into a binary 0/1 target.
- Exclude `applicant_id`, `approved`, and `approved_flag` when present from `X`.
- Use a stratified train/test split.
- Use a fixed random seed and record its value in the notebook.
- Encode categorical employment data appropriately.
- Scale features when comparing coefficient magnitudes as feature importance.
- Report appropriate classification metrics and explain what they mean.

## Fairness and responsible use

The analysis must answer, in plain language:

1. Could income, savings, and employment features still disadvantage some groups? Answer yes or
   no and give a real one-sentence reason.
2. Why must borderline cases go to a human? Explain the value of context, appeal, and review.
3. What risks arise from learning patterns in past officer decisions? Discuss historical bias,
   inconsistency, and the difference between reproducing past decisions and measuring fairness.

Do not present historical approval patterns as objective truth.

## Expected deliverables

- Cleaned and documented data workflow.
- EDA charts and five observations derived from those charts.
- Logistic-regression model and feature-weight charts.
- Test-set metrics and confidence-band counts.
- Written strengths, limitations, fairness reasoning, and appropriate-use conclusion.
- Notebook exported to HTML.
- `README.md` with setup and key findings.
- Codex chat trail containing planning and execution prompts.

## Evidence standard

For each stage, keep the question, expected result, actual result, and PASS/FAIL status in
`test_results.md`. Independently verify important figures before trusting generated code.
