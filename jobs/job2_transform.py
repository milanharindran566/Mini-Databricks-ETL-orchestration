import pandas as pd
import os
import logging

# added logging capabilities
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# fixing PATH issues
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
RAW_PATH = os.path.join(BASE_DIR, "data", "raw", "order_events.csv")
PROCESSED_PATH = os.path.join(BASE_DIR, "data", "processed", "clean_order_events.csv")

def transform_data():
    logger.info("BASE_DIR resolved as: %s", BASE_DIR)
    logger.info("Looking for raw data at: %s", RAW_PATH)

    # list directory contents
    raw_dir = os.path.dirname(RAW_PATH)
    if os.path.exists(raw_dir):
        logger.info("Contents of data/raw: %s", os.listdir(raw_dir))
    else:
        logger.error("data/raw directory does not exist")

    if not os.path.exists(RAW_PATH):
        logger.error("Raw data not found at %s", RAW_PATH)
        raise FileNotFoundError("Raw data not found")

    os.makedirs(os.path.dirname(PROCESSED_PATH), exist_ok=True)

    df = pd.read_csv(RAW_PATH)
    logger.info("Loaded %d raw records", len(df))

    df = df[df["order_value"] > 0]
    df["event_ts"] = pd.to_datetime(df["event_ts"])
    df["event_date"] = df["event_ts"].dt.date

    df.columns = [c.lower() for c in df.columns]
    df["event_type"] = df["event_type"].str.upper()

    df.to_csv(PROCESSED_PATH, index=False)
    logger.info("Clean data written to: %s", PROCESSED_PATH)
    logger.info("Job 2 completed successfully")

if __name__ == "__main__":
    transform_data()
