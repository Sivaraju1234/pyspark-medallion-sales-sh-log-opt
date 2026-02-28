from pyspark.sql import DataFrame, SparkSession

def ingest_data(spark: SparkSession, input_path: str) -> DataFrame:
    """Reads a CSV file with header into a Spark DataFrame."""
    df = spark.read.option("header", True).csv(input_path)
    return df