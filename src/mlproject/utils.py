import os 
import sys
from src.mlproject.exception import CustomException
from src.mlproject.logger import logging
import pandas as pd
from dotenv import load_dotenv
import pymysql


load_dotenv()

host=os.getenv("host")
user=os.getenv("user")
password=os.getenv("password")
database=os.getenv("database")

def read_sql_data():
    logging.info("Reading the data from MySQL database")
    try:
       mydb=pymysql.connect( 
        host=host,
        user=user,
        password=password,
        database=database
       )
       logging.info("Connected to MySQL database")
       df=pd.read_sql_query("SELECT * FROM student",mydb)
       print(df.head())

       return df

    except Exception as ex:
        raise CustomException(ex,sys) 