-- Databricks notebook source
-- MAGIC %md
-- MAGIC # 08 — Unity Catalog visibility and grants (safe inspection)
-- MAGIC I inspect accessible securables first. GRANT examples are intentionally commented because they require administrator review.
-- COMMAND ----------
SHOW CATALOGS;
-- COMMAND ----------
SHOW SCHEMAS IN uc_lab;
-- COMMAND ----------
SHOW TABLES IN uc_lab.demo;
-- COMMAND ----------
SHOW GRANTS ON SCHEMA uc_lab.demo;
-- COMMAND ----------
-- Example least-privilege grant; replace with an existing account group:
-- GRANT USE CATALOG ON CATALOG uc_lab TO `data_engineers`;
-- GRANT USE SCHEMA ON SCHEMA uc_lab.demo TO `data_engineers`;
-- GRANT SELECT ON VIEW uc_lab.demo.v_order_revenue TO `data_analysts`;
