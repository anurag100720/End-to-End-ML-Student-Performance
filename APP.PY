import sys
from src.project.logger import logger
from src.project.exception import CustomException
from src.project.components.data_ingestion import DataIngestion
from src.project.components.data_ingestion import DataIngestionConfig
from src.project.components.data_transformation import DataTransformationConfig,DataTransformation
from src.project.components.model_trainer import ModelTrainer,ModelTrainerConfig



if __name__ == "__main__":
    try:
        logger.info("Application started")

        # Data Ingestion
        data_ingestion = DataIngestion()
        train_path, test_path = data_ingestion.initiate_data_ingestion()

        # Data Transformation
        data_transformation = DataTransformation()
        train_arr, test_arr, preprocessor_path = \
            data_transformation.initiate_data_transformation(
                train_path,
                test_path
            )
        ## Model Trainer
        model_trainer = ModelTrainer()
        print(model_trainer.initiate_model_trainer(train_arr, test_arr))
        

        logger.info("Application finished successfully")

    except Exception as e:
        logger.info("Custom Exception")
        raise CustomException(e, sys)

