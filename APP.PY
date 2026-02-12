import sys
from src.project.logger import logger
from src.project.exception import CustomException
from src.project.components.data_ingestion import DataIngestion
from src.project.components.data_ingestion import DataIngestionConfig



if __name__ == "__main__":
    logger.info("Application started")
    # Your application code here
    logger.info("Application finished")

    try:
        data_ingestion = DataIngestion()
        data_ingestion.initiate_data_ingestion()
    except Exception as e:
        logger.info("Custom Exception")
        raise CustomException(e, sys)