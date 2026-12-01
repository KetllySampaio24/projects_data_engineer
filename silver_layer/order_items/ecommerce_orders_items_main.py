# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# MAGIC %run ../../config/parameters

# COMMAND ----------

# MAGIC %run ./ecommerce_orders_items_function

# COMMAND ----------

df_bronze, silver_table = read_bronze("order_items", silver_name="ecommerce_orders_items")

# COMMAND ----------

# Envia os dados da Bronze para a função de transformação
df_silver = transform_orders_items(df_bronze)

# COMMAND ----------

# Grava os dados transformados na tabela Silver
(
    df_silver
    .write
    .format("delta")
    .mode("overwrite")
    .saveAsTable(silver_table)
)