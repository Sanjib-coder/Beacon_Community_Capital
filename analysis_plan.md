# Beacon Loan Sorter: Analysis Plan

This plan maps the requirements to notebook stages and evidence. No model code should be written
until the relevant plan and pending data decisions are understood.

## Stage 1: Load and inspect

Show:

- File path and dataset shape
- First rows
- Column names and data types
- Null counts
- `describe()` summary statistics
- A missing-values bar chart

Record observations about data quality before cleaning.

## Stage 2: Clean the data

1. Preserve the raw frame for comparison.
2. Convert money and numeric-text columns to numeric values.
3. Identify duplicate rows and document the rule used.
4. Identify impossible values and document treatment.
5. Handle blank FICO scores using a documented, evidence-based decision.
6. Handle missing or invalid target labels.
7. Verify post-cleaning shape, nulls, types, and class counts.

Required evidence: before/after row counts, cleaning decisions, and checks showing that the
target and feature columns are valid.

## Stage 3: Explore the data

Create and interpret:

1. Approved versus rejected count bar chart.
2. FICO distribution histogram.
3. Approval rate by employment status bar chart.
4. FICO-by-decision box plot.
5. Correlation heatmap for the six numeric columns and approval outcome.

Write five observations in your own words, each tied directly to a visible chart or statistic.
Do not claim causation from descriptive plots.

## Stage 4: Train the model

1. Convert `approved` to binary `y`.
2. Build `X` without identifiers or target columns.
3. Encode `employment_status`.
4. Split with stratification and a fixed random seed.
5. Train logistic regression on the training set.
6. Show the model's feature-weight chart.
7. Show a scaled-feature importance chart for fair magnitude comparison.

Record the seed, split sizes, feature names, and preprocessing choices.

## Stage 5: Evaluate and interpret

Report appropriate test-set classification metrics and explain them in plain language. Apply the
business probability thresholds to count:

- Expedited-workflow candidates (`>= 0.80`)
- Borderline human-review cases (`0.20 to < 0.80`)
- Low-probability human-review cases (`< 0.20`)

Explain that the last group is not automatically rejected. Conclude what the model actually
demonstrated, including limitations and possible historical decision bias.

Produce a probability and workflow-band table for every cleaned application. Keep this
all-application scoring output separate from the held-out test-set metrics used for evaluation.

## Stage 6: Package the submission

- Export the notebook to HTML.
- Confirm code, outputs, visualizations, metrics, and explanations are visible in the HTML.
- Complete `README.md` with setup and key findings.
- Export the Codex chat trail with planning and execution prompts.
- Check that no credentials or real applicant data are included.

## Process loop

```mermaid
flowchart LR
    Requirements["Read requirements"] --> Inspect["Inspect raw data"]
    Inspect --> Decide["Record cleaning decisions"]
    Decide --> Implement["Implement one stage"]
    Implement --> Check["Compare expected and actual"]
    Check --> Review["Review charts and assumptions"]
    Review --> Repeat["Rerun earlier checks"]
    Repeat --> Next["Move to next stage"]
```
