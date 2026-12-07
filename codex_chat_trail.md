# Codex Chat Trail

This file records the prompts, decisions, checks, and results used to build the Beacon
Community Capital First-Pass Loan Sorter. Add each future user prompt and the corresponding
verified result as the project progresses. Do not record secrets or real applicant information.

## Project context

The project builds a logistic-regression classifier from Beacon's historical loan decisions. It
predicts resemblance to the historical approved class, not repayment or default risk. It must
never make a final loan decision without a human officer.

Dataset columns:

`applicant_id`, `fico_score`, `annual_income`, `loan_amount`, `loan_term_months`,
`employment_status`, `years_employed`, `savings_balance`, and `approved`.

`approved` is the target. `applicant_id` and any `approved_flag` column must not be model inputs.

Business probability bands:

- `>= 0.80`: likely approval; eligible for expedited workflow
- `0.20 to < 0.80`: borderline; mandatory loan-officer review
- `< 0.20`: likely rejection; mandatory human review, not automatic rejection

## Planning prompts completed

### Prompt 1 — documentation-first planning

**User prompt:**

> how do you suggest to start documentation first

**Result:** Planned `project_notes.md` as the source of truth, `analysis_plan.md` as the notebook
roadmap, and `test_results.md` as the verification log. Identified pending decisions for missing
FICO values, impossible values, duplicates, metrics, random seed, and categorical encoding.

### Prompt 2 — prepare the documentation

**User prompt:**

> correct. lets plan it and prepare the documents

**Result:** Created `project_notes.md`, `analysis_plan.md`, `test_results.md`, and `README.md`.
The original requirement and rubric files were preserved. No model code was written.

### Prompt 3 — check for prompts

**User prompt:**

> do you see any promts

**Result:** Confirmed that no dedicated prompt file existed and that the requirement documents
called for a Codex chat trail.

### Prompt 4 — create this trail

**User prompt:**

> lets add the codex_chat_trail.md file

**Result:** Created this living chat-trail file. Future execution prompts and verified outputs
must be added below.

## Required planning prompt template

This prompt is prepared for the first implementation session. It has not been run yet because
the learner-guide notebook and dataset have not been added to this folder.

> Read `project requirement details.txt`, `Rubric Document Detail.txt`, the learner guide
> notebook, and `project_notes.md`. The business goal is to build a logistic-regression
> first-pass sorter for Beacon Community Capital using historical loan applications. The target
> is the historical `approved` decision, not repayment or default. The dataset columns are
> `applicant_id`, `fico_score`, `annual_income`, `loan_amount`, `loan_term_months`,
> `employment_status`, `years_employed`, `savings_balance`, and `approved`. Exclude
> `applicant_id`, `approved`, and any `approved_flag` from model features. First propose a
> build plan covering data inspection and cleaning, EDA, logistic-regression training,
> evaluation, fairness reasoning, HTML export, README, and the Codex chat trail. Do not write
> code until the plan and all unresolved data-cleaning decisions are explicit. The business
> bands are >=0.80 expedited candidate, 0.20 to <0.80 mandatory human review, and <0.20
> mandatory human review; the model must never reject an applicant automatically.

## Execution prompts

Add each actual prompt and result under the relevant stage. Keep the prompt text, the files
changed, the checks run, and the verified outcome together.

### Stage 1 — load and clean data

**Prompt:** _To be added when executed._

**Expected evidence:** shape, first rows, types, nulls, `describe()`, missing-value chart,
duplicate handling, impossible-value handling, numeric conversion, blank-FICO treatment, and
before/after row counts.

**Result:** _Pending._

### Stage 2 — exploratory analysis

**Prompt:** _To be added when executed._

**Expected evidence:** approved/rejected counts, FICO histogram, approval rate by employment,
FICO-by-decision box plot, numeric correlation heatmap, and five chart-based observations.

**Result:** _Pending._

### Stage 3 — model training

**Prompt:** _To be added when executed._

**Expected evidence:** binary target, correct feature exclusions, categorical encoding,
stratified split, fixed seed, logistic regression, feature weights, and scaled importance.

**Result:** _Pending._

### Stage 4 — evaluation and interpretation

**Prompt:** _To be added when executed._

**Expected evidence:** classification metrics, three probability-band counts, model conclusion,
fairness reasoning, historical-bias limitations, and explanation of human review.

**Result:** _Pending._

### Stage 5 — packaging

**Prompt:** _To be added when executed._

**Expected evidence:** HTML notebook export, README setup and findings, complete chat trail, and
confirmation that no secrets or real applicant data are included.

**Result:** _Pending._

## Verification rule

Do not mark a task complete because code runs. Record the independently expected result, the
observed result, and the PASS/FAIL decision in `test_results.md`.
