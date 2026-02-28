from src.common.spark_session import get_spark
from src.common.logger import get_logger
from src.common.config_reader import read_config
from src.silver.transformation import transform_data   # ✅ FIX: was importing non-existent 'transformation' module directly

def main():
    spark = get_spark("SilverTransformation")
    logger = get_logger("Silver")
    config = read_config("configs/silver.yaml")
    input_path = config["input_path"]
    output_path = config["output_path"]
    dq_config = config.get("dq_checks", {})   # ✅ FIX: was undefined — read from config

    logger.info("Starting Silver transformation")
    logger.info(f"Silver layer is reading from {input_path}")

    # ✅ FIX 1: was calling undefined name 'transformed' instead of 'transform_data'
    # ✅ FIX 2: arg order was (spark, input_path, output_path, dq_confg, logger)
    #           but function signature is  (spark, input_path, output_path, logger, dq_config)
    transform_data(spark, input_path, output_path, logger, dq_config)

if __name__ == "__main__":
    main()