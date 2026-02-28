from src.common.spark_session import get_spark
from src.common.logger import get_logger
from src.common.config_reader import read_config
from src.bronze.ingestion import ingest_data
import time

def main():
    spark = get_spark("BronzeIngestion")
    logger = get_logger("Bronze")
    config = read_config("configs/bronze.yaml")
    input_path = config["input_path"]
    output_path = config["output_path"]

    logger.info("Starting Bronze ingestion")
    logger.info(f"Bronze input file is reading from {input_path}")

    read_start = time.time()
    df = ingest_data(spark, input_path)
    read_end = time.time()
    logger.info(f"Bronze ingestion completed in {read_end - read_start:.2f}s")

    write_start = time.time()
    df.write.mode("overwrite").parquet(output_path)
    write_end = time.time()
    logger.info(f"Bronze Parquet write completed in {write_end - write_start:.2f}s")
    logger.info(f"Bronze Parquet file written to {output_path}")

if __name__ == "__main__":
    main()