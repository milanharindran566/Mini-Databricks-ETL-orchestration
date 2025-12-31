import pandas as pd
import os
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROCESSED_PATH = os.path.join(BASE_DIR, "data/processed/clean_order_events.csv")
ANALYTICS_PATH = os.path.join(BASE_DIR, "data/analytics/daily_city_metrics.csv")

def aggregate_data():
    if not os.path.exists(PROCESSED_PATH):
        logger.error("Processed data not found at %s", PROCESSED_PATH)
        raise FileNotFoundError("Processed data not found")

    os.makedirs(os.path.dirname(ANALYTICS_PATH), exist_ok=True)

    df = pd.read_csv(PROCESSED_PATH)
    logger.info("Processed data loaded with %d records", len(df))

    delivered = df[df["event_type"] == "ORDER_DELIVERED"]

    agg_df = (
        delivered
        .groupby(["event_date", "city"])
        .agg(
            total_orders=("order_id", "nunique"),
            total_revenue=("order_value", "sum")
        )
        .reset_index()
    )

    agg_df.to_csv(ANALYTICS_PATH, index=False)
    logger.info("Job 3 completed: Analytics metrics generated")

if __name__ == "__main__":
    aggregate_data()
