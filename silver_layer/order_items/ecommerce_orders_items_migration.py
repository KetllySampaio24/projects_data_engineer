# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# ///
# MAGIC %run ../../config/parameters

# COMMAND ----------

# Define o ambiente que será utilizado
dbutils.widgets.dropdown("env","hom",["hom", "prd"])
env = dbutils.widgets.get("env")

# COMMAND ----------

silver_schema = "silver"

spark.sql(f"""
    CREATE SCHEMA IF NOT EXISTS {catalog}.{silver_schema}
    COMMENT 'Schema da camada Silver do e-commerce'
""")

# COMMAND ----------

# MAGIC %sql
# MAGIC
# MAGIC describe ecommerce_hom.bronze.order_items

# COMMAND ----------

spark.sql(f"""
    CREATE TABLE IF NOT EXISTS {catalog}.silver.ecommerce_orders_items (

        ecommerce_order_items_id STRING COMMENT 'Identificador único do registro do item do pedido',

        order_item_id STRING COMMENT 'Identificador do item dentro do pedido',

        ecommerce_order_id STRING COMMENT 'Identificador único do pedido ao qual o item pertence',

        product_id STRING COMMENT 'Identificador único do produto associado ao item',

        quantity INT COMMENT 'Quantidade de unidades do produto no item do pedido',

        unit_price DECIMAL(10,2) COMMENT 'Preço unitário do produto no momento da compra',

        discount_pct DECIMAL(10,2) COMMENT 'Percentual de desconto aplicado ao item do pedido',

        line_total DECIMAL(10,2) COMMENT 'Valor total do item considerando quantidade, preço e desconto',

        created_at DATE COMMENT 'Data de criação do registro',

        updated_at DATE COMMENT 'Data da última atualização do registro'

    )
    USING DELTA
    COMMENT 'Tabela de itens dos pedidos de e-commerce, contendo produtos, quantidades, preços e descontos na camada Silver'
""")