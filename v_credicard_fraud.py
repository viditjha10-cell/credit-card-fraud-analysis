# Databricks notebook source
# MAGIC %sql
# MAGIC CREATE OR REPLACE VIEW bank.v_creditcard_fraud AS
# MAGIC SELECT
# MAGIC     Time,
# MAGIC     Amount,
# MAGIC     Class AS is_fraud,
# MAGIC     CASE WHEN Amount > 1000 THEN 1 ELSE 0 END AS flag_rule_over_1000,
# MAGIC     CASE
# MAGIC         WHEN Amount > 1000 THEN 'Large (over 1000)'
# MAGIC         WHEN Amount > 100  THEN 'Medium (100 to 1000)'
# MAGIC         ELSE 'Small (100 or less)'
# MAGIC     END AS amount_band,
# MAGIC     CASE WHEN Amount > 1000 AND Class = 1 THEN 'Caught'
# MAGIC          WHEN Amount <= 1000 AND Class = 1 THEN 'Missed'
# MAGIC          WHEN Amount > 1000 AND Class = 0 THEN 'False alarm'
# MAGIC          ELSE 'Correct normal'
# MAGIC     END AS outcome
# MAGIC FROM bank.creditcard;