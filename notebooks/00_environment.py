# Databricks notebook source
# MAGIC %md
# MAGIC # 00 — Environment and configuration
# MAGIC I parameterize all workspace-specific names. This notebook deliberately creates no privileged infrastructure.
# COMMAND ----------
dbutils.widgets.text("catalog", "uc_lab")
dbutils.widgets.text("schema", "demo")
dbutils.widgets.text("volume", "landing")
dbutils.widgets.text("source_subdir", "orders")
catalog = dbutils.widgets.get("catalog")
schema = dbutils.widgets.get("schema")
volume = dbutils.widgets.get("volume")
source_subdir = dbutils.widgets.get("source_subdir")
import re
for v in (catalog, schema, volume):
    assert re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", v), f"Invalid SQL identifier: {v}"
assert re.fullmatch(r"[A-Za-z0-9_/-]+", source_subdir), "Unsafe source path"
full_schema = f"`{catalog}`.`{schema}`"
volume_path = f"/Volumes/{catalog}/{schema}/{volume}/{source_subdir}"
print("Using schema:", full_schema)
print("Landing path:", volume_path)
# COMMAND ----------
# MAGIC %md
# MAGIC **Prerequisites**: A Unity Catalog-enabled workspace; permissions to use the catalog/schema;
# MAGIC and a volume populated with the example CSV files. See `docs/SETUP_AZURE.md`.
