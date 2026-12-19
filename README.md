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

- `creditcard_fraud.py` — Python/PySpark analysis script
- `v_credicard_fraud.py` — SQL view definition script
- `fraud_dashboard.pbix` — Power BI dashboard file
- `dashboard.png` — Dashboard screenshot
- `README.md` — Project overview and findings

## How it works

1. **Load the data** into a Databricks table called `creditcard`.
2. **Explore** the class balance and the amount distribution.
3. **Create a rule:** flag any transaction with `Amount > 1000`.
4. **Measure the rule** by comparing flags with the true `Class` labels to count fraud caught, fraud missed, and false alarms.
5. **Create a SQL view** (`v_creditcard_fraud`) with the flag, amount band, and outcome columns.
6. **Build a dashboard** in Power BI from the view.

## Business questions answered

1. How much fraud did the rule catch, and how much did it miss?
2. How many false alarms does it create for each real fraud caught?
3. Is fraud more common among large or small transactions?
4. Which amount threshold gives the best balance between catching fraud and avoiding false alarms?

## Dashboard

![Dashboard screenshot](./dashboard.png)

The dashboard shows the total transactions, fraud count, fraud rate, fraud by amount band, and the outcome of the rule (fraud caught, fraud missed, false alarm, correct normal).

## Limitations

- The dataset is from 2013 and only covers two days, so it may not reflect current fraud patterns.
- The `V1` to `V28` features are anonymized, so the analysis cannot explain why individual transactions are fraudulent.
- The rule is simple and was tested on one threshold family. A real system would use more features and a model.

## Next steps

- Test other thresholds and compare them on precision and recall.
- Add time-based features, such as transactions per hour.
- Train a machine learning model (for example, LightGBM) and compare it with the simple rule.

## Author

**Vidit Jha**  
[LinkedIn](https://linkedin.com/in/vidit-jha-704aa2219) · [GitHub](https://github.com/viditjha10-cell)
