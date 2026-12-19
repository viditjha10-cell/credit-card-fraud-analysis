# Databricks notebook source
# MAGIC %sql
# MAGIC --How much fraud did the rule catch, and how much did it miss?
# MAGIC
# MAGIC SELECT
# MAGIC     SUM(CASE WHEN Amount > 1000 AND Class = 1 THEN 1 ELSE 0 END) AS fraud_caught,
# MAGIC     SUM(CASE WHEN Amount <= 1000 AND Class = 1 THEN 1 ELSE 0 END) AS fraud_missed
# MAGIC FROM bank.creditcard;
# MAGIC
# MAGIC --How many false alarms does the rule create for each real fraud it catches?
# MAGIC
# MAGIC SELECT
# MAGIC     SUM(CASE WHEN Amount > 1000 AND Class = 1 THEN 1 ELSE 0 END) AS fraud_caught,
# MAGIC     SUM(CASE WHEN Amount > 1000 AND Class = 0 THEN 1 ELSE 0 END) AS false_alarms,
# MAGIC     ROUND(
# MAGIC         SUM(CASE WHEN Amount > 1000 AND Class = 0 THEN 1 ELSE 0 END) /
# MAGIC         SUM(CASE WHEN Amount > 1000 AND Class = 1 THEN 1 ELSE 0 END),
# MAGIC         1
# MAGIC     ) AS false_alarms_per_fraud
# MAGIC FROM bank.creditcard;
# MAGIC
# MAGIC --Is fraud more common among large or small transactions?
# MAGIC
# MAGIC SELECT
# MAGIC     CASE
# MAGIC         WHEN Amount > 1000 THEN 'Large (over 1000)'
# MAGIC         WHEN Amount > 100  THEN 'Medium (100 to 1000)'
# MAGIC         ELSE 'Small (100 or less)'
# MAGIC     END AS amount_band,
# MAGIC     COUNT(*) AS total_txns,
# MAGIC     SUM(Class) AS fraud_txns,
# MAGIC     ROUND(AVG(Class) * 100, 3) AS fraud_rate_pct
# MAGIC FROM bank.creditcard
# MAGIC GROUP BY amount_band
# MAGIC ORDER BY fraud_rate_pct DESC;
# MAGIC
# MAGIC --Which threshold gives the best balance between catching fraud and avoiding false alarms?
# MAGIC
# MAGIC WITH thresholds AS (
# MAGIC     SELECT * FROM VALUES (100), (500), (1000), (2000) AS t(threshold)
# MAGIC )
# MAGIC SELECT
# MAGIC     t.threshold,
# MAGIC     SUM(CASE WHEN c.Amount > t.threshold AND c.Class = 1 THEN 1 ELSE 0 END) AS fraud_caught,
# MAGIC     SUM(CASE WHEN c.Amount > t.threshold AND c.Class = 0 THEN 1 ELSE 0 END) AS false_alarms
# MAGIC FROM thresholds t
# MAGIC CROSS JOIN bank.creditcard c
# MAGIC GROUP BY t.threshold
# MAGIC ORDER BY t.threshold;
# MAGIC
# MAGIC
# MAGIC

# COMMAND ----------

