from src.common.spark_session import get_spark
from src.common.logger import get_logger
from src.common.config_reader import read_config
from src.gold.aggregation import aggregate_data

def main():
    spark = get_spark("GoldAggregation")
    logger = get_logger("Gold")
    config = read_config("configs/gold.yaml")
    input_path = config["input_path"]
    output_path = config["output_path"]

    logger.info("Starting Gold aggregation")
    aggregate_data(spark, input_path, output_path, logger)
    logger.info("Gold aggregation pipeline finished")

if __name__ == "__main__":
    main()