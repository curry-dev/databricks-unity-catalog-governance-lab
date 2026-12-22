# Databricks notebook source
# MAGIC %md
# MAGIC # 04 — Repeatable incremental MERGE
# MAGIC I treat order_id as a business key, deduplicate this small fixture, then merge new and changed rows.
# MAGIC In production I would also require an event sequence or reliable source update timestamp.
# COMMAND ----------
from delta.tables import DeltaTable
from pyspark.sql import functions as F, types as T
import re
dbutils.widgets.text("catalog", "uc_lab")
dbutils.widgets.text("schema", "demo")
dbutils.widgets.text("volume", "landing")
catalog, schema, volume = (dbutils.widgets.get(s) for s in ("catalog","schema","volume"))
for name in (catalog,schema,volume):
    assert re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", name)
table = f"{catalog}.{schema}.orders_bronze"
path = f"/Volumes/{catalog}/{schema}/{volume}/orders/orders_incremental.csv"
schema_ = T.StructType([
    T.StructField("order_id", T.StringType()), T.StructField("customer_id",T.StringType()),
    T.StructField("order_ts", T.StringType()), T.StructField("amount",T.StringType()),
    T.StructField("status",T.StringType())])
updates = (spark.read.option("header",True).schema(schema_).csv(path)
    .withColumn("order_ts",F.to_timestamp("order_ts","yyyy-MM-dd'T'HH:mm:ss"))
    .withColumn("amount",F.col("amount").cast("decimal(12,2)")))
assert updates.filter(F.col("order_id").isNull() | F.col("order_ts").isNull() | F.col("amount").isNull()).count() == 0
# Exact repeated rows are removed. Multiple *conflicting* rows for a key are rejected.
updates=updates.dropDuplicates()
assert updates.groupBy('order_id').count().filter('count > 1').count() == 0, 'Conflicting updates need sequence-based deduplication'
# COMMAND ----------
DeltaTable.forName(spark,table).alias("t").merge(updates.alias("s"),"t.order_id = s.order_id")     .whenMatchedUpdateAll().whenNotMatchedInsertAll().execute()
print("Rows after MERGE:", spark.table(table).count())
