from sqlalchemy import create_engine
import psycopg2
from dagster import AssetIn,AssetKey
import dagster as dg
from datetime import datetime
import pandas as pd
import os
from dotenv import load_dotenv

load_dotenv()

ETL_USER_POSTGRESQL=os.getenv("ETL_USER_POSTGRESQL")
ETL_PSWD_POSTGRESQL= os.getenv("ETL_PSWD_POSTGRESQL")
ETL_POSTGRESQL_DB_HOST= os.getenv("ETL_POSTGRESQL_DB_HOST")
ETL_POSTGRESQL_DB_PORT= os.getenv("ETL_POSTGRESQL_DB_PORT")
ETL_POSTGRESQL_DB_NAME= os.getenv("ETL_POSTGRESQL_DB_NAME")

engine = create_engine(f'postgresql://{ETL_USER_POSTGRESQL}:{ETL_PSWD_POSTGRESQL}@{ETL_POSTGRESQL_DB_HOST}:{ETL_POSTGRESQL_DB_PORT}/{ETL_POSTGRESQL_DB_NAME}')

@dg.asset(deps=["dataframe_unique_address","dataframe_fear_and_greed","dataframe_mvrv"],group_name="history_metrics")
def dataframe_history_indicator(dataframe_unique_address : pd.DataFrame,dataframe_fear_and_greed : pd.DataFrame,dataframe_mvrv : pd.DataFrame) :
    dataframe_history_indicator=dataframe_unique_address.merge(dataframe_fear_and_greed,on="date").merge(dataframe_mvrv,on="date")
    dataframe_history_indicator=dataframe_history_indicator.drop(columns="unixTs")
    return dataframe_history_indicator

@dg.asset(deps=["dataframe_unique_price_history"],group_name="market_data")
def market_data(context:dg.AssetExecutionContext,dataframe_unique_price_history : pd.DataFrame) :
    dataframe_unique_price_history.to_sql("market_data",con=engine,if_exists="append",index=False)
    return "done"

@dg.asset(deps=["dataframe_history_indicator"],group_name="history_metrics")
def history_metrics(context:dg.AssetExecutionContext, dataframe_history_indicator : pd.DataFrame) :
    dataframe_history_indicator.to_sql("history_metrics",con=engine,if_exists="append",index=False)
    return "done"