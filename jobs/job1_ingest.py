import pandas as pd
import os
import logging

#for logging purposes
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

# Get project root directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_PATH = os.path.join(BASE_DIR, "data/raw/order_events.csv")

def ingest_data():
    os.makedirs("data/raw", exist_ok=True)

    data = [
    # order_id, customer_id, restaurant, city, event_type, amount, event_time

    (201, 11, "Burger Hub", "Bangalore", "ORDER_PLACED", 450.0, "2024-01-01 12:10:00"),
    (201, 11, "Burger Hub", "Bangalore", "ORDER_ACCEPTED", 450.0, "2024-01-01 12:12:00"),
    (201, 11, "Burger Hub", "Bangalore", "ORDER_PREPARED", 450.0, "2024-01-01 12:25:00"),
    (201, 11, "Burger Hub", "Bangalore", "ORDER_DELIVERED", 450.0, "2024-01-01 12:50:00"),
    (202, 12, "Pizza Point", "Mumbai", "ORDER_PLACED", 799.0, "2024-01-01 13:05:00"),
    (202, 12, "Pizza Point", "Mumbai", "ORDER_CANCELLED", 799.0, "2024-01-01 13:12:00"),
    (203, 13, "Curry Palace", "Delhi", "ORDER_PLACED", 299.0, "2024-01-01 13:20:00"),
    (203, 13, "Curry Palace", "Delhi", "ORDER_ACCEPTED", 299.0, "2024-01-01 13:22:00"),
    (203, 13, "Curry Palace", "Delhi", "ORDER_CANCELLED", 299.0, "2024-01-01 13:30:00"),
    (204, 14, "Tandoori Tales", "Hyderabad", "ORDER_PLACED", 999.0, "2024-01-01 20:00:00"),
    (204, 14, "Tandoori Tales", "Hyderabad", "ORDER_ACCEPTED", 999.0, "2024-01-01 20:03:00"),
    (204, 14, "Tandoori Tales", "Hyderabad", "ORDER_PREPARED", 999.0, "2024-01-01 20:25:00"),
    (204, 14, "Tandoori Tales", "Hyderabad", "ORDER_OUT_FOR_DELIVERY", 999.0, "2024-01-01 20:35:00"),
    (204, 14, "Tandoori Tales", "Hyderabad", "ORDER_DELIVERED", 999.0, "2024-01-01 21:00:00"),
    (205, 15, "Wok Express", "Chennai", "ORDER_PLACED", 349.0, "2024-01-02 18:10:00"),
    (205, 15, "Wok Express", "Chennai", "ORDER_ACCEPTED", 349.0, "2024-01-02 18:12:00"),
    (205, 15, "Wok Express", "Chennai", "ORDER_FAILED_PAYMENT", 349.0, "2024-01-02 18:13:00"),
    (206, 16, "Burger Hub", "Bangalore", "ORDER_PLACED", 1299.0, "2024-01-02 22:15:00"),
    (206, 16, "Burger Hub", "Bangalore", "ORDER_ACCEPTED", 1299.0, "2024-01-02 22:17:00"),
    (206, 16, "Burger Hub", "Bangalore", "ORDER_PREPARED", 1299.0, "2024-01-02 22:40:00"),
    (206, 16, "Burger Hub", "Bangalore", "ORDER_OUT_FOR_DELIVERY", 1299.0, "2024-01-02 22:50:00"),
    (206, 16, "Burger Hub", "Bangalore", "ORDER_DELIVERED", 1299.0, "2024-01-02 23:10:00"),
    ]
    
    df = pd.DataFrame(
        data,
        columns=[
            "order_id",
            "user_id",
            "restaurant",
            "city",
            "event_type",
            "order_value",
            "event_ts"
        ]
    )

    df.to_csv(RAW_PATH, index=False)
    
    logger.info("Raw data written to: %s", RAW_PATH)
    logger.info("Job 1 completed: Raw order events ingested")

if __name__ == "__main__":
    ingest_data()
