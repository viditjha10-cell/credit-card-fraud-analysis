# Credit Card Fraud Detection: Rule Performance Analysis

A beginner data analysis project that tests a simple rule for catching credit card fraud, measures how well it works, and shows the results in a Power BI dashboard.

## Business problem

Banks need to catch fraudulent card transactions without blocking too many legitimate ones. This project asks:

- How much fraud does a simple "large transaction" rule catch?
- How many false alarms does it create?
- Is fraud more common among large or small transactions?

## Key findings

- The rule flags transactions with `Amount > 1000`.
- It catches **9 of 492** fraud cases (about **1.8%** of all fraud).
- It flags **2,940** transactions in total, so most alerts are false alarms (about **2,931**).
- Fraud is extremely rare in the dataset (about **0.17%** of transactions), so accuracy alone is misleading.

**Conclusion:** A simple amount rule catches very little fraud and creates many false alarms. It is not reliable on its own and should be combined with other signals.

## Dataset

- **Source:** [Credit Card Fraud Detection, Kaggle (ULB Machine Learning Group)](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud)
- **Size:** 284,807 transactions from European cardholders, recorded over two days in September 2013
- **Fraud cases:** 492 (0.17%)
- **Columns:** `Time`, `V1` to `V28` (PCA-transformed features, anonymized for privacy), `Amount`, and `Class` (0 = normal, 1 = fraud)

The data is not included in this repo. Download it from the Kaggle link above and load it into your own environment.

## Tools

- **Databricks** (Spark SQL and Python): loading and querying the data
- **SQL:** business questions and the fraud rule
- **Python (PySpark):** a beginner version of the same analysis
- **Power BI:** the dashboard, connected to a SQL view

## Project structure

```text
credit-card-fraud-analysis/
├── creditcard_fraud.py      # Python/PySpark analysis script
├── v_credicard_fraud.py     # SQL view definition script
├── fraud_dashboard.pbix     # Power BI dashboard file
├── dashboard.png            # Dashboard screenshot
└── README.md
