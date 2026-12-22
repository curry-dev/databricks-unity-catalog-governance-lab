-- Databricks notebook source
-- MAGIC %md
-- MAGIC # 01 — Managed schemas, Delta tables and views
-- MAGIC I start with managed storage because Databricks handles the data lifecycle and placement.
-- COMMAND ----------
-- Replace uc_lab with the catalog granted to me if needed.
CREATE SCHEMA IF NOT EXISTS uc_lab.demo;
-- COMMAND ----------
CREATE TABLE IF NOT EXISTS uc_lab.demo.status_lookup (
  status STRING NOT NULL,
  description STRING
) USING DELTA;
-- COMMAND ----------
MERGE INTO uc_lab.demo.status_lookup t
USING (SELECT * FROM VALUES
  ('PLACED','Order received'),
  ('SHIPPED','Order dispatched'),
  ('CANCELLED','Order cancelled')
AS s(status,description)) s
ON t.status = s.status
WHEN MATCHED THEN UPDATE SET description=s.description
WHEN NOT MATCHED THEN INSERT (status,description) VALUES(s.status,s.description);
-- COMMAND ----------
CREATE OR REPLACE VIEW uc_lab.demo.v_status AS
SELECT status, description FROM uc_lab.demo.status_lookup;
-- COMMAND ----------
DESCRIBE DETAIL uc_lab.demo.status_lookup;
