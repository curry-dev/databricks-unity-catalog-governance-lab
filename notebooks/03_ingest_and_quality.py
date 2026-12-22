# Databricks notebook source
# MAGIC %md
# MAGIC # 03 — Ingest synthetic orders to managed Delta
# MAGIC I read a sample CSV through a Unity Catalog volume, validate business keys, and write a managed Delta table.
# COMMAND ----------
from pyspark.sql import functions as F, types as T
import re
dbutils.widgets.text("catalog", "uc_lab")
dbutils.widgets.text("schema", "demo")
dbutils.widgets.text("volume", "landing")
catalog, schema, volume = [dbutils.widgets.get(x) for x in ("catalog","schema","volume")]
for name in (catalog,schema,volume):
    assert re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", name)
source = f"/Volumes/{catalog}/{schema}/{volume}/orders/orders_initial.csv"
target = f"`{catalog}`.`{schema}`.`orders_bronze`"
raw = (spark.read.option("header",True).schema(T.StructType([
    T.StructField("order_id", T.StringType()), T.StructField("customer_id", T.StringType()),
    T.StructField("order_ts", T.StringType()), T.StructField("amount", T.StringType()),
    T.StructField("status", T.StringType())
])).csv(source))
# COMMAND ----------
valid = (raw.withColumn("order_time", F.to_timestamp("order_ts", "yyyy-MM-dd'T'HH:mm:ss"))
           .withColumn("amount_decimal", F.col("amount").cast("decimal(12,2)"))
           .drop("order_ts", "amount")
           .withColumnRenamed("order_time", "order_ts")
           .withColumnRenamed("amount_decimal", "amount"))
assert valid.filter(F.col("order_id").isNull() | F.col("customer_id").isNull() | F.col("order_ts").isNull() | F.col("amount").isNull() | (F.col("amount") < 0)).count() == 0
assert valid.groupBy("order_id").count().filter("count > 1").count() == 0
# COMMAND ----------
spark.sql(f"CREATE SCHEMA IF NOT EXISTS `{catalog}`.`{schema}`")
(valid.write.format("delta").mode("overwrite").option("overwriteSchema", "true").saveAsTable(target))
print(f"Wrote {valid.count()} synthetic records to {target}")
