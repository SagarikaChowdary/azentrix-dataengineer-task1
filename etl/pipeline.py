import logging
import os

from etl.extract import extract_data
from etl.transform import transform_data
from etl.load import load_data

os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/etl_pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def run_pipeline():

    try:
        df = extract_data()

        df = transform_data(df)

        rows_loaded = load_data(df)

        logging.info(
            f"SUCCESS | Rows Loaded={rows_loaded}"
        )

        print(f"Pipeline completed successfully. Rows Loaded: {rows_loaded}")

    except Exception as e:

        logging.error(
            f"FAILED | Error={str(e)}"
        )

        print("Pipeline failed.")
        print(e)

if __name__ == "__main__":
    run_pipeline()