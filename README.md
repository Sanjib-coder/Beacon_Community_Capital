# Beacon Community Capital - First-Pass Loan Sorter

This project builds a logistic-regression first-pass sorter from Beacon's historical loan
application decisions. It predicts resemblance to the historical approved class; it does not
predict repayment or default and does not replace a loan officer.

## Documentation

- [`project_notes.md`](project_notes.md) — scope, decisions, thresholds, and evidence rules.
- [`analysis_plan.md`](analysis_plan.md) — notebook stages and required analysis.
- [`test_results.md`](test_results.md) — expected, actual, and PASS/FAIL tracking.
- `loan_applications.csv` — the supplied dataset, when added to this project.

## Required workflow

1. Load and clean the data.
2. Explore decisions and application features.
3. Train a logistic-regression classifier.
4. Evaluate and interpret the model.

The final submission must include an HTML-exported notebook, charts, outputs, explanations, key
findings, and a Codex chat trail.

## High-level project requirements

Build a first-pass loan application sorter using Beacon's historical loan records and a
logistic-regression classifier. The project must inspect and clean the data, explore historical
decisions, train and evaluate the model, explain its limitations, and document the work in an
HTML-exported notebook.

The model predicts the historical approval decision recorded by Beacon's credit team. It does
not predict repayment or default, and it must not make a final approval or rejection without a
loan officer.

## Project summary

Beacon Community Capital is a Treasury-certified CDFI serving borrowers who may be underserved by
traditional lenders. The project aims to make first-pass review faster and more consistent while
preserving human accountability and fair-lending review.

The dataset contains application identifiers, FICO scores, income, loan details, employment,
years employed, savings, and the historical `approved` outcome. The identifier and target must
not be used as model features.

## Current process

Five loan officers currently review every application manually and use professional judgment to
approve or reject it. The reasoning is not always documented consistently. Beacon previously
tried a single FICO cutoff of 660, but that rule ignored other relevant information such as
income stability and savings.

## Current challenges

- Monthly applications increased from approximately 500 to 1,800.
- The number of loan officers stayed at five.
- Average decisions now take 3–4 business days.
- Applicants may accept faster offers from competing lenders.
- An internal review found about one in five decisions differed when independently reviewed.
- Historical decisions are not consistently documented for audit or training.
- The data contains text-formatted numbers, missing FICO values, impossible values, and duplicates.

## Future solution and requirements

The proposed workflow will clean the historical data, show exploratory patterns, train a
logistic-regression model, and evaluate its test-set performance. Each application will receive
an approval probability and a business workflow band:

- `>= 0.80`: likely approval; eligible for expedited workflow.
- `0.20 to < 0.80`: borderline; mandatory loan-officer review.
- `< 0.20`: likely rejection; mandatory human review, not automatic rejection.

The solution must include data-cleaning evidence, required visualizations, five chart-based
observations, classification metrics, feature-weight and scaled-importance charts, fairness
reasoning, limitations, an HTML notebook, a README with findings, and the Codex chat trail.

Deployment into Beacon's live loan workflow is outside this project's scope.

## Responsible use

The model must not reject applicants automatically. Applications in every confidence band remain
subject to the defined human-review process. Historical decisions may contain bias, so model
performance and fairness limitations must be explained.

Use only the supplied or otherwise approved data. Never add real applicant information or
credentials to this workspace.
