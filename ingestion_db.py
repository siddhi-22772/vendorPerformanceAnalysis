
import pandas as pd
import os
from sqlalchemy import create_engine
import logging
import time

# create logs folder if not exists
os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/ingestion_db.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filemode="a"
)

engine = create_engine('sqlite:///inventory.db')

def ingest_db(df, table_name, engine):
    """This function will ingest the dataframe into database table"""
    df.to_sql(table_name, con=engine, if_exists='replace', index=False)

def load_raw_data():
    """This function will load the csvs as dataframe and ingest into db"""
    start = time.time()

    for file in os.listdir('data'):
        if file.endswith('.csv'):
            df = pd.read_csv(os.path.join('data', file), low_memory=False)

            logging.info(f'Ingesting {file} into database')
            ingest_db(df, file[:-4], engine)

    end = time.time()
    total_time = (end - start) / 60

    logging.info('----------------- Ingestion complete ----------------')
    logging.info(f'Total time taken: {total_time:.2f} minutes')

if __name__ == "__main__":
    load_raw_data()
