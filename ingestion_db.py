import pandas as pd
import os
from sqlalchemy import create_engine
import logging
import time

# ---------------- LOGGING CONFIG ----------------
logging.basicConfig(
    filename="logs/ingestion_db.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filemode="a"
)

# ---------------- DATABASE ENGINE ----------------
engine = create_engine('sqlite:///inventory.db')

# ---------------- FUNCTION: INGEST INTO DB ----------------
def ingest_db(df, table_name, engine):
    df.to_sql(
        table_name,
        con=engine,
        if_exists='replace',
        index=False
    )

# ---------------- FUNCTION: LOAD RAW DATA ----------------
def load_raw_data():
    """
    This function loads CSV files as DataFrames
    and ingests them into the SQLite database.
    """
    start = time.time()

    for file in os.listdir('data'):
        if file.endswith('.csv'):
            df = pd.read_csv(f'data/{file}')
            logging.info(f'Ingesting {file} into database')
            ingest_db(df, file[:-4], engine)

    end = time.time()
    total_time = (end - start) / 60

    logging.info('Ingestion complete')
    logging.info(f'Total Time Taken: {total_time:.2f} minutes')

# ---------------- RUN ----------------
if __name__ == "__main__":
    load_raw_data()
