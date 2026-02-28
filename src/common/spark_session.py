from pyspark.sql import SparkSession

def get_spark(app_name="MedallionETL"):
    """ Returns SparkSession object """
    spark = (SparkSession.builder
             .appName(app_name)
             .master("local[*]")
             .getOrCreate()   # ✅ FIX: was missing () — this was a property reference, not a call
             )
    return spark