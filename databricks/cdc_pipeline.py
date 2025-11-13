from pyspark.sql import SparkSession
from pyspark.sql.functions import current_timestamp
import json

# Load config from file
with open("/dbfs/FileStore/config/config.json") as f:
    config = json.load(f)

spark = SparkSession.builder.appName("CDC_Pipeline").getOrCreate()

# Example: Read source data (simulate CDC with a file or DB)
source_path = config["source_path"]  # e.g. "/mnt/data/customer_updates/"
target_path = config["target_path"]  # e.g. "/mnt/data/customer_master/"

# Read incremental changes (CSV/JSON etc)
df_changes = spark.read.option("header", True).csv(source_path)

# Add processing timestamp
df_changes = df_changes.withColumn("ProcessedDate", current_timestamp())

# Merge logic: Upsert into target Delta table (simulate CDC)c

from delta.tables import DeltaTable

if DeltaTable.isDeltaTable(spark, target_path):
    deltaTable = DeltaTable.forPath(spark, target_path)

    (deltaTable.alias("target")
     .merge(df_changes.alias("source"),
            "target.CustomerID = source.CustomerID")
     .whenMatchedUpdateAll()
     .whenNotMatchedInsertAll()
     .execute())
else:
    df_changes.write.format("delta").save(target_path)

spark.stop()