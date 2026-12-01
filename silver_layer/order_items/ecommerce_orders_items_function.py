# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "5"
# ///
from pyspark.sql.functions import (col, to_date, when,current_timestamp)

# COMMAND ----------

def transform_orders_items(df):

    df_silver = (
        df
        .withColumn(
            "ecommerce_order_items_id",
            generate_hash(
                "order_item_id",
                "product_id",
                "_ingestion_timestamp"
            )
        )
        .withColumn(
            "created_at",
            to_date(col("_ingestion_timestamp").cast("DATE"))
        )
        .withColumn(
            "updated_at", 
            to_date(current_timestamp())
        )
        .withColumn(
            "order_item_id",
            col("order_item_id").cast("string")
        )
        .withColumn(
            "ecommerce_order_id",
            col("order_id").cast("string")
        )
        .withColumn(
            "product_id",
            col("product_id").cast("string")
        )
        .withColumn(
            "quantity",
            col("quantity").cast("int")
        )
        .withColumn(
            "unit_price",
            col("unit_price").cast("decimal(10,2)")
        )
        .withColumn(
            "discount_pct",
            col("discount_pct").cast("decimal(10,2)")
        )
        .withColumn(
            "line_total",
            col("line_total").cast("decimal(10,2)")
        )
        .select(
            "ecommerce_order_items_id",
            "order_item_id",
            "ecommerce_order_id",
            "product_id",
            "quantity",
            "unit_price",
            "discount_pct",
            "line_total",
            "created_at",
            "updated_at"
        )
    )

    return df_silver