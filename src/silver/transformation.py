import time
from pyspark.sql import DataFrame
from pyspark.sql.functions import col, upper, to_date
from pyspark.sql.types import IntegerType


# ✅ FIX: Public name used in silver_main.py — was called 'transformed' everywhere else
def transform_data(spark, input_path: str, output_path: str, logger=None, dq_config: dict = None):
    """
    Reads parquet from input_path, applies cleaning + DQ checks, writes to output_path.

    ✅ FIX: 'dq_confg: dict' was a non-default arg placed AFTER the default arg 'logger=None'.
            Python requires non-default args to come before default args.
            Solution: give dq_config a default of None (or swap arg order).
    """
    if dq_config is None:
        dq_config = {}

    if logger:
        logger.info("Starting Silver transformation")

    df = spark.read.parquet(input_path)
    df_clean = df.dropna()

    if "name" in df_clean.columns:
        # ✅ FIX: col("name").upper() does not exist — correct function is upper(col("name"))
        df_clean = df_clean.withColumn("name", upper(col("name")))

    df_standard = standardize_schema(df_clean)
    df_cleaned = apply_dq_checks(df_standard, dq_config, logger)

    if logger:
        logger.info("Transformation + DQ completed")

    write_start = time.time()
    df_cleaned.write.mode("overwrite").parquet(output_path)
    write_end = time.time()

    if logger:
        # ✅ FIX: log message said "Bronze" — corrected to "Silver"
        logger.info(f"Silver Parquet write completed in {write_end - write_start:.2f}s")
        logger.info(f"Silver Parquet file written to {output_path}")


def standardize_schema(df: DataFrame) -> DataFrame:
    """Casts columns to their expected types."""
    df = (df
          .withColumn("transaction_id", col("transaction_id").cast(IntegerType()))
          .withColumn("user_id",        col("user_id").cast(IntegerType()))
          .withColumn("amount",         col("amount").cast(IntegerType()))
          .withColumn("transaction_date", to_date(col("transaction_date"), "yyyy-MM-dd"))
          )
    return df


def apply_dq_checks(df: DataFrame, dq_config: dict, logger=None) -> DataFrame:
    """Applies NOT NULL and UNIQUE (dedup) data quality checks defined in dq_config."""

    if "not_null" in dq_config:
        for column in dq_config["not_null"]:
            # ✅ FIX (dead code): original had 'df = df.filter' with nothing after it
            df = df.filter(col(column).isNotNull())
        if logger:
            logger.info(f"NOT NULL check applied on {dq_config['not_null']}")

    if "unique" in dq_config:
        df = df.dropDuplicates(dq_config["unique"])
        if logger:
            logger.info(f"UNIQUE check applied on {dq_config['unique']}")

    return df
    # ✅ FIX: Removed the dead code block that appeared after the return in the original file:
    #
    #   if "not_null" in dq_confg:
    #       for column in dq_confg["not_null"]:
    #           df = df.filter          <-- incomplete expression, SyntaxError
    #
    #   logger.info(f"... {transform_start_time-transform_end_time}")
    #              ^^^ transform_start_time / transform_end_time were never defined
    #              ^^^ subtraction was also backwards (start - end gives negative)