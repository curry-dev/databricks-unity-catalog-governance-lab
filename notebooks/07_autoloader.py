# Databricks notebook source
# MAGIC %md
# MAGIC # 07 — Auto Loader incremental ingestion
# MAGIC I load CSV files that land under a governed volume. The checkpoint preserves discovery progress across reruns.
# MAGIC Use this as an **alternative ingestion path** to notebook 03 (a separate sink table).
# COMMAND ----------
from pyspark.sql import functions as F, types as T
import re
dbutils.widgets.text("catalog","uc_lab")
dbutils.widgets.text("schema","demo")
dbutils.widgets.text("volume","landing")
cat, sch, vol = (dbutils.widgets.get(s) for s in ("catalog","schema","volume"))
for n in (cat,sch,vol):
    assert re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", n)
# Keep input files and checkpoint directories separate.
input_dir=f"/Volumes/{cat}/{sch}/{vol}/stream_orders"
state_dir=f"/Volumes/{cat}/{sch}/{vol}/_state"
target=f"{cat}.{sch}.orders_autoloader"
order_schema=T.StructType([
    T.StructField("order_id",T.StringType()),T.StructField("customer_id",T.StringType()),
    T.StructField("order_ts",T.StringType()),T.StructField("amount",T.StringType()),
    T.StructField("status",T.StringType())])
stream=(spark.readStream.format("cloudFiles")
    .option("cloudFiles.format","csv")
    .option("header","true")
    .schema(order_schema)
    .load(input_dir)
    .withColumn("ingested_at",F.current_timestamp())
    .withColumn("source_file",F.col("_metadata.file_path")))
# COMMAND ----------
query=(stream.writeStream
    .option("checkpointLocation",state_dir+"/orders_autoloader")
    .trigger(availableNow=True)
    .toTable(target))
query.awaitTermination()
print("AvailableNow ingestion finished. New files can be processed on the next run.")
# MAGIC %md
# MAGIC This append-only bronze table is intentionally not deduplicated. A separate silver MERGE
# MAGIC would apply business-key rules, late-arrival handling and schema validation.
