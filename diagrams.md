# Beacon Community Capital diagrams

These diagrams describe the first-pass, notebook-based loan sorter. The model estimates
resemblance to historical approval decisions; it does not predict repayment or default, and it
does not make a final lending decision.

## Process diagram

```mermaid
flowchart LR
    Req["Requirements and responsible-use rules"] --> Raw["Load loan_applications.csv"]
    Raw --> Audit["Inspect shape, types, missing values, duplicates"]
    Audit --> Clean["Clean and document data\nparse numerics, handle invalid values,\nimpute FICO in training pipeline"]
    Clean --> EDA["Explore historical decisions\nand application features"]
    EDA --> Split["Stratified train/test split\nfixed seed"]
    Split --> Train["Train logistic-regression classifier\nencode categories and scale for comparison"]
    Train --> Eval["Evaluate test metrics\nand interpret coefficients"]
    Eval --> Score["Score cleaned applications\nwith approval probabilities"]
    Score --> Band{"Business confidence band"}
    Band -->|">= 0.80"| Expedite["Eligible for expedited workflow"]
    Band -->|"0.20 to < 0.80"| Human["Mandatory loan-officer review"]
    Band -->|"< 0.20"| Human
    Expedite --> HumanDecision["Human review and final lending decision"]
    Human --> HumanDecision
```

## Architecture diagram

```mermaid
flowchart TD
    subgraph Inputs["Synthetic project inputs"]
        CSV["loan_applications.csv"]
        Notes["project_notes.md\nand analysis_plan.md"]
    end
    subgraph Notebook["Reproducible analysis notebook"]
        Load["Load and raw-data audit"]
        Clean["Cleaning and validation"]
        EDA["EDA charts and observations"]
        Prep["Training-only preprocessing\nmedian imputation, encoding, scaling"]
        LR["Logistic regression"]
        Metrics["Metrics, coefficients,\nprobability bands"]
    end
    CSV --> Load --> Clean --> EDA --> Prep --> LR --> Metrics
    Notes -. "constrains scope, thresholds,\nand evidence" .-> Notebook
    Metrics --> HTML["Exported HTML report"]
    Metrics --> README["README findings and limitations"]
    Metrics --> Review["Loan officer review\nrequired for final decision"]
    Human["Human accountability"] -. "no automatic rejection" .-> Review
```

The notebook is an analysis artifact, not a live lending deployment. All applicant decisions
remain with authorized human reviewers.
