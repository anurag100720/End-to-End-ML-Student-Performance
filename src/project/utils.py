import os
import sys
from src.project.exception import CustomException
from src.project.logger import logger
import pandas as pd
from dotenv import load_dotenv
import pymysql

load_dotenv()

host = os.getenv("host")
user = os.getenv("user")
password = os.getenv("password") 
database = os.getenv("database")

def read_sql_data():
    logger.info("Reading data from SQL database")
    try:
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
        raise CustomException(ex,sys)
