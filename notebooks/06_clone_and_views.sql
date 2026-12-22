-- Databricks notebook source
-- MAGIC %md
-- MAGIC # 06 — Clones and serving views
-- MAGIC I use separate scratch schemas for clone exercises so the production-like table is untouched.
-- COMMAND ----------
CREATE SCHEMA IF NOT EXISTS uc_lab.scratch;
-- COMMAND ----------
CREATE OR REPLACE TABLE uc_lab.scratch.orders_deep_clone
DEEP CLONE uc_lab.demo.orders_bronze;
-- COMMAND ----------
CREATE OR REPLACE TABLE uc_lab.scratch.orders_shallow_clone
SHALLOW CLONE uc_lab.demo.orders_bronze;
-- COMMAND ----------
CREATE OR REPLACE VIEW uc_lab.demo.v_order_revenue AS
SELECT status, COUNT(*) order_count, SUM(amount) total_amount
FROM uc_lab.demo.orders_bronze GROUP BY status;
-- COMMAND ----------
-- MAGIC %md
-- MAGIC A deep clone copies underlying data; a shallow clone initially references existing source files.
-- MAGIC I avoid assuming that a shallow clone is a standalone backup.
