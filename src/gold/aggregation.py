import time
from pyspark.sql.functions import sum as spark_sum   # ✅ avoid shadowing Python built-in 'sum'

def aggregate_data(spark, input_path: str, output_path: str, logger=None):
    """Aggregates silver data by user_id, summing the amount column."""

    if logger:
        logger.info(f"Gold layer reading from {input_path}")

    read_start = time.time()
    df = spark.read.parquet(input_path)
    read_end = time.time()
    read_time = read_end - read_start

    if logger:
        logger.info(f"Gold layer read completed in {read_time:.2f}s")
        logger.info("Aggregation started")

    # ✅ FIX: groupBy("amount") groups on the metric itself — makes no sense.
    #         Correct: group by a dimension (e.g. user_id) and sum the measure (amount).
    df_agg = (df
              .groupBy("user_id")
              .agg(spark_sum("amount").alias("total_amount")))

    write_start = time.time()
    df_agg.write.mode("overwrite").parquet(output_path)
    write_end = time.time()
    write_time = write_end - write_start

    if logger:
        # ✅ FIX: original logged read_time + write_time but labelled it "Aggregation completed"
        #         which is misleading. Log each phase separately for clarity.
        logger.info(f"Gold Parquet write completed in {write_time:.2f}s")
        logger.info(f"Total Gold layer time (read + write): {read_time + write_time:.2f}s")
        logger.info(f"Gold Parquet file written to {output_path}")