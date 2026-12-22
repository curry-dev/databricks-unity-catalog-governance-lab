-- Databricks notebook source
-- MAGIC %md
-- MAGIC # 05 — Delta history, time travel and table maintenance
-- MAGIC I inspect table history before optimizing files. I do not run VACUUM automatically because it can remove old versions' data files.
-- COMMAND ----------
DESCRIBE HISTORY uc_lab.demo.orders_bronze;
-- COMMAND ----------
SELECT * FROM uc_lab.demo.orders_bronze VERSION AS OF 0;
-- COMMAND ----------
OPTIMIZE uc_lab.demo.orders_bronze;
-- COMMAND ----------
DESCRIBE DETAIL uc_lab.demo.orders_bronze;
-- COMMAND ----------
-- MAGIC %md
-- MAGIC I only use RESTORE / VACUUM after reviewing retention requirements and dependent readers.
-- MAGIC The current version number must be checked with DESCRIBE HISTORY before querying an older version.
