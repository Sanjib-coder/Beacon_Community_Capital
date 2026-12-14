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

## Stage 0 — planning prompt

The learner guide is now included in this project as
`Learner_Guide_Notebook.ipynb`. The planning prompt below is the Stage 0 planning record. The
learner guide is the instructional reference; `project_notes.md` remains the project source of
truth when the guide and the agreed implementation decisions differ.

> Read `project requirement details.txt`, `Rubric Document Detail.txt`,
> `Learner_Guide_Notebook.ipynb`, and `project_notes.md`. The business goal is to build a
> logistic-regression first-pass sorter for Beacon Community Capital using historical loan
> applications. The model must learn the historical `approved` decision, not repayment or
> default, and must preserve human accountability for every final lending decision. The dataset
> columns are `applicant_id`, `fico_score`, `annual_income`, `loan_amount`,
> `loan_term_months`, `employment_status`, `years_employed`, `savings_balance`, and `approved`;
> `approved` is the target and `applicant_id` is an identifier. Exclude `applicant_id`,
> `approved`, and any `approved_flag` from model features. The four build stages are loading and
> cleaning, exploratory/business analysis, logistic-regression training, and evaluation. The
> deliverables are a reproducible HTML notebook, README, and complete Codex prompt trail.
> Include data-quality evidence, the required charts and five observations, classification
> metrics, feature-weight charts, fairness reasoning, limitations, and the probability bands:
> `>=0.80` expedited-workflow candidate, `0.20 to <0.80` mandatory human review, and `<0.20`
> mandatory human review—not automatic rejection. First propose a step-by-step build plan and
> identify unresolved cleaning decisions; do not write code until the plan is explicit. Do not
> ask for or paste the full CSV. Where the learner guide and `project_notes.md` differ, follow
> the documented decisions in `project_notes.md` and explain the difference.

**Planning result:** The plan established the documentation-first workflow, the four analysis
stages, the fairness and human-review guardrails, the fixed-seed model evaluation, the HTML and
README deliverables, and the requirement to record expected versus actual checks. The agreed
cleaning decisions in `project_notes.md` were then used for implementation.

## Execution prompts

Add each actual prompt and result under the relevant stage. Keep the prompt text, the files
changed, the checks run, and the verified outcome together.

### Stage 1 — load and clean data

**Prompt used:**

> Load `loan_applications.csv` and complete the Beacon Stage 1 data-inspection and cleaning
> workflow. Show the shape, first rows, column names and types, null counts, `describe()`
> statistics, and a missing-values bar chart. Treat numeric and money fields as text on input,
> convert them explicitly to numeric values, and report conversion failures. Identify and
> document exact duplicate rows, impossible FICO, income, loan-term, and employment-duration
> values, blank FICO scores, and missing or invalid target labels. Follow the decisions in
> `project_notes.md`: remove exact duplicates; convert impossible values to missing rather than
> clipping; retain blank-FICO applications for median imputation inside the training pipeline;
> and exclude rows only when the target is unusable. Show before-and-after row counts, cleaned
> types, missingness, and class counts. Do not train the model yet, and do not paste the full
> CSV into the prompt.

**Expected evidence:** shape, first rows, types, nulls, `describe()`, missing-value chart,
duplicate handling, impossible-value handling, numeric conversion, blank-FICO treatment, and
before/after row counts.

**Result:** Inspected the raw CSV and recorded cleaning decisions in `project_notes.md`.
The file has 232 rows; 12 exact duplicates were removed. Two FICO values, two incomes, two
loan terms, and two employment durations were impossible and were converted to missing. Ten
blank FICO values were retained for training-pipeline median imputation. No target labels were
invalid or missing. The learner guide's instructional example removes impossible-value rows,
but the project-level decision in `project_notes.md` retains those applications after
converting impossible values to missing; this produces the documented 220-row modeling frame.

### Stage 2 — exploratory analysis

**Prompt used:**

> Using the cleaned Beacon loan-application frame, perform the required exploratory analysis.
> Create and display an approved-versus-rejected count bar chart, a FICO distribution
> histogram, approval rate by employment status, a FICO-by-decision box plot, and a
> correlation heatmap containing the six numeric application fields and the binary approval
> outcome. Then write five observations tied directly to visible chart or statistic evidence.
> Keep the observations descriptive rather than causal, and include the charts and explanations
> in the notebook.

**Expected evidence:** approved/rejected counts, FICO histogram, approval rate by employment,
FICO-by-decision box plot, numeric correlation heatmap, and five chart-based observations.

**Result:** Added the approved/rejected bar chart, FICO histogram, approval-rate-by-employment
chart, FICO-by-decision box plot, correlation heatmap, and five evidence-based observations.

### Stage 3 — model training

**Prompt used:**

> Train the Beacon first-pass logistic-regression classifier on the cleaned loan-application
> data. Map `approved` to a binary target, exclude `applicant_id`, `approved`, and any
> `approved_flag` or derived target from `X`, one-hot encode `employment_status`, and use a
> stratified train/test split with a fixed random seed. Fit imputation and scaling inside the
> training pipeline to prevent leakage. Report the split sizes and input features, and create a
> signed feature-weight chart plus a scaled absolute-importance chart.

**Expected evidence:** binary target, correct feature exclusions, categorical encoding,
stratified split, fixed seed, logistic regression, feature weights, and scaled importance.

**Result:** Trained a logistic regression pipeline using a stratified 75/25 split and fixed seed
42. Excluded `applicant_id`, `approved`, and the derived target; encoded employment status;
imputed and scaled numeric features; and produced coefficient and scaled-importance charts.

### Stage 4 — evaluation and interpretation

**Prompt used:**

> Evaluate the trained Beacon classifier on the held-out test set using accuracy, approved-class
> precision and recall, ROC-AUC, a classification report, and a confusion matrix. Produce
> predicted approval probabilities and apply the predefined business bands: `>= 0.80` for an
> expedited-workflow candidate, `0.20 to < 0.80` for borderline human review, and `< 0.20`
> for likely rejection with mandatory human review. Count every band and state clearly that no
> band is an automatic rejection. Also add a probability and workflow-band output for every
> cleaned application, with checks that probabilities are between 0 and 1 and that every row is
> assigned exactly one band. Explain fairness risks, historical-label limitations, and why
> borderline cases require a human officer.

**Expected evidence:** classification metrics, three probability-band counts, model conclusion,
fairness reasoning, historical-bias limitations, and explanation of human review.

**Result:** Test accuracy was 0.800, approved precision 0.824, approved recall 0.848, and
ROC-AUC 0.912. The 55 test applications produced 19 expedited-workflow candidates, 26
borderline human-review cases, and 10 low-probability human-review cases. No band is an
automatic rejection. The final notebook also scored all 220 cleaned applications and assigned
each one exactly one band: 81 expedited-workflow candidates, 99 borderline human-review cases,
and 40 low-probability human-review cases. Probability bounds and complete band coverage were
verified with notebook assertions.

### Stage 5 — packaging

**Prompt used:**

> Complete the Beacon project submission package. Execute the notebook from the project
> directory and export it to `beacon_loan_sorter.html` so the HTML contains the code, outputs,
> visualizations, metrics, probability results, explanations, fairness discussion, limitations,
> and conclusion. Update `README.md` with setup instructions and key findings, keep
> `codex_chat_trail.md` with the planning and execution prompts, and record expected results,
> actual results, and PASS/FAIL outcomes in `test_results.md`. Confirm that no credentials or
> real applicant information are included.

**README-generation prompt used:**

> Generate or update `README.md` for the Beacon Community Capital project. Summarize what the
> `beacon_loan_sorter.ipynb` notebook does, describe its four broad stages—data loading and
> cleaning, exploratory/business analysis, logistic-regression model training, and evaluation—
> and provide a concise project summary covering the business goal, dataset, historical-decision
> target, responsible-use limits, setup/run command, key findings, metrics, workflow-band
> counts, limitations, and required submission files. Make clear that the model does not predict
> repayment or default, does not automatically reject applicants, and does not replace loan
> officers.

**README result:** `README.md` contains the notebook purpose, all four workflow stages, project
summary, setup command, verified findings, metrics, workflow-band counts, limitations, and
responsible-use rules. The README-generation requirement is therefore represented by both the
explicit prompt above and the completed file.

**Expected evidence:** HTML notebook export, README setup and findings, complete chat trail, and
confirmation that no secrets or real applicant data are included.

**Result:** Executed `beacon_loan_sorter.ipynb` with zero error outputs and exported
`beacon_loan_sorter.html`. Updated the README and test-results evidence; no credentials or real
patient data were added.

## Verification rule

Do not mark a task complete because code runs. Record the independently expected result, the
observed result, and the PASS/FAIL decision in `test_results.md`.
