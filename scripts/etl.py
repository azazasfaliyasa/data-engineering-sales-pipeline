import pandas as pd
from sqlalchemy import create_engine
import os
from dotenv import load_dotenv
from datetime import datetime

# ======================
# LOAD ENVIRONMENT
# ======================
load_dotenv()

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

CSV_PATH = "data/sales_raw.csv"

# ======================
# SIMPLE LOGGER
# ======================
def log(message):
    print(f"[{datetime.now()}] {message}")

# ======================
# MAIN ETL PROCESS
# ======================
def run_etl():
    try:
        # ======================
        # EXTRACT
        # ======================
        log("Loading dataset...")
        df = pd.read_csv(CSV_PATH)

        if df.empty:
            raise ValueError("Dataset is empty!")

        log(f"Dataset loaded with {len(df)} rows")

        # ======================
        # TRANSFORM
        # ======================
        log("Cleaning data...")

        # Drop null values
        df.dropna(inplace=True)

        # Convert date
        df['order_date'] = pd.to_datetime(df['order_date'])

        # Feature Engineering
        df['profit_margin'] = df['profit'] / df['sales']

        # Remove invalid data
        df = df[df['sales'] > 0]

        log(f"Data after cleaning: {len(df)} rows")

        # ======================
        # LOAD
        # ======================
        log("Connecting to PostgreSQL...")

        engine = create_engine(
            f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
        )

        # Test connection
        with engine.connect() as conn:
            log("Database connection successful!")

        log("Inserting data into table: sales")

        df.to_sql(
            'sales',
            engine,
            if_exists='replace',   # replace table setiap run
            index=False
        )

        log("ETL process completed successfully!")

    except Exception as e:
        log(f"ETL FAILED: {e}")


# ======================
# RUN SCRIPT
# ======================
if __name__ == "__main__":
    run_etl()