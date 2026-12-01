# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "5"
# ///
# Ambiente atual da execução
dbutils.widgets.dropdown(
    "env",
    "hom",
    ["hom", "prd"],
    "Ambiente"
)

env = dbutils.widgets.get("env")

# COMMAND ----------

ENV_CONFIG = {
    "hom": {
        "catalog": "ecommerce_hom",
        "volume_path": "/Volumes/ecommerce/default/bronze"
    },
    "prd": {
        "catalog": "ecommerce_prd",
        "volume_path": "/Volumes/ecommerce/default/bronze"
    }
}


# COMMAND ----------

config = ENV_CONFIG[env]

catalog = config["catalog"]
volume_path = config["volume_path"]

bronze_schema = "bronze"
silver_schema = "silver"
gold_schema = "gold"


# COMMAND ----------

# MAGIC %md
# MAGIC # HASH

# COMMAND ----------

from pyspark.sql.functions import (col, concat_ws, hash, hex, to_date, trim, when, pmod, lpad, lit)

# COMMAND ----------

def generate_hash(*columns):

    hash_value = hash(
        concat_ws(
            "||",
            *[col(column) for column in columns]
        )
    )

    return lpad(
        hex(
            pmod(
                hash_value.cast("long"),
                lit(4294967296)
            )
        ),
        8,
        "0"
    )

# COMMAND ----------

# MAGIC %md
# MAGIC # TABELAS
# MAGIC Parâmetros gerais, válidos para todas as tabelas. Não é preciso alterar nada ao criar uma tabela nova:
# MAGIC - `bronze_table`: `{catalog}.{bronze_schema}.<nome>`
# MAGIC - `silver_table`: `{catalog}.{silver_schema}.ecommerce_<nome>`
# MAGIC
# MAGIC Uso: `cfg = get_table_config("orders_items")`.
# MAGIC O hash é gerado na função de transformação de cada tabela.

# COMMAND ----------

# Prefixo aplicado a todas as tabelas da Silver
SILVER_PREFIX = "ecommerce_"

# COMMAND ----------

def read_bronze(table_name, silver_name=None):
    """Lê a tabela da Bronze e devolve também o nome da tabela de destino na Silver.

    Funciona para qualquer tabela, conforme o ambiente (env):
      bronze = {catalog}.{bronze_schema}.<table_name>
      silver = {catalog}.{silver_schema}.<SILVER_PREFIX><table_name>
    Se a Silver precisar de outro nome, passe silver_name.

    Uso:
      df_bronze, silver_table = read_bronze("orders_items")
    """
    silver_name = silver_name or f"{SILVER_PREFIX}{table_name}"

    df_bronze = spark.table(f"{catalog}.{bronze_schema}.{table_name}")
    silver_table = f"{catalog}.{silver_schema}.{silver_name}"

    return df_bronze, silver_table