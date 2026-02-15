import os
import sys
import pymysql
import pandas as pd
import pickle
from dotenv import load_dotenv

from src.project.exception import CustomException
from src.project.logger import logger
from sklearn.model_selection import GridSearchCV
from sklearn.metrics import r2_score



# Load environment variables
load_dotenv()

host = os.getenv("host")
user = os.getenv("user")
password = os.getenv("password")
database = os.getenv("database")


def read_sql_data():
    try:
        logger.info("Reading data from SQL database")

        mydb = pymysql.connect(
            host=host,
            user=user,
            password=password,
            database=database
        )

        logger.info("Successfully connected to the database")

        df = pd.read_sql("SELECT * FROM raw", mydb)

        logger.info("Data read successfully from the database")

        return df

    except Exception as ex:
        raise CustomException(ex, sys)


def save_object(file_path, obj):
    try:
        dir_path = os.path.dirname(file_path)
        os.makedirs(dir_path, exist_ok=True)

        with open(file_path, "wb") as file_obj:
            pickle.dump(obj, file_obj)


    except Exception as ex:
        raise CustomException(ex, sys)
    
def evaluate_models(X_train, y_train,X_test,y_test,models,param):
    try:
        report = {}

        for i in range(len(list(models))):
            model = list(models.values())[i]
            para = param.get(list(models.keys())[i], {})


            gs = GridSearchCV(model,para,cv=3)
            gs.fit(X_train,y_train)

            model.set_params(**gs.best_params_)
            model.fit(X_train,y_train)

            #model.fit(X_train, y_train)  # Train model

            y_train_pred = model.predict(X_train)

            y_test_pred = model.predict(X_test)

            train_model_score = r2_score(y_train, y_train_pred)

            test_model_score = r2_score(y_test, y_test_pred)

            report[list(models.keys())[i]] = test_model_score

        return report

    except Exception as ex:
        raise CustomException(ex, sys)

      