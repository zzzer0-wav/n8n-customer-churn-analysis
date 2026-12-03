import os
import csv
from pathlib import Path
from decimal import Decimal

import psycopg2
from psycopg2.extras import execute_values

BASE_DIR = Path(__file__).resolve().parent.parent
CSV_PATH = BASE_DIR / "data" / "Telco-Customer-Churn-Clean.csv"

DATABASE_URL = os.environ["DATABASE_URL"]

columns = [
    "customer_id", "gender", "senior_citizen", "partner",
    "dependents", "tenure", "phone_service", "multiple_lines",
    "internet_service", "online_security", "online_backup",
    "device_protection", "tech_support", "streaming_tv",
    "streaming_movies", "contract", "paperless_billing",
    "payment_method", "monthly_charges", "total_charges", "churn"
]

source_columns = [
    "customerID", "gender", "SeniorCitizen", "Partner",
    "Dependents", "tenure", "PhoneService", "MultipleLines",
    "InternetService", "OnlineSecurity", "OnlineBackup",
    "DeviceProtection", "TechSupport", "StreamingTV",
    "StreamingMovies", "Contract", "PaperlessBilling",
    "PaymentMethod", "MonthlyCharges", "TotalCharges", "Churn"
]

def convert(row):
    values = [row[c] for c in source_columns]

    values[2] = int(values[2])
    values[5] = int(values[5])
    values[18] = Decimal(values[18])
    values[19] = Decimal(values[19])

    return tuple(values)

print("Reading CSV...")

with open(CSV_PATH, encoding="utf-8-sig", newline="") as file:
    rows = [convert(row) for row in csv.DictReader(file)]

print(f"Loaded {len(rows)} customers.")

create_table = """
CREATE SCHEMA IF NOT EXISTS churn;

CREATE TABLE IF NOT EXISTS churn.telco_customers (
    customer_id VARCHAR(20) PRIMARY KEY,
    gender VARCHAR(10),
    senior_citizen SMALLINT,
    partner VARCHAR(5),
    dependents VARCHAR(5),
    tenure INTEGER,
    phone_service VARCHAR(5),
    multiple_lines VARCHAR(30),
    internet_service VARCHAR(30),
    online_security VARCHAR(30),
    online_backup VARCHAR(30),
    device_protection VARCHAR(30),
    tech_support VARCHAR(30),
    streaming_tv VARCHAR(30),
    streaming_movies VARCHAR(30),
    contract VARCHAR(30),
    paperless_billing VARCHAR(5),
    payment_method VARCHAR(50),
    monthly_charges NUMERIC(10,2),
    total_charges NUMERIC(10,2),
    churn VARCHAR(3)
);
"""

column_sql = ", ".join(columns)
placeholders = ", ".join(["%s"] * len(columns))

updates = ", ".join(
    f"{column} = EXCLUDED.{column}"
    for column in columns if column != "customer_id"
)

query = f"""
INSERT INTO churn.telco_customers ({column_sql})
VALUES %s
ON CONFLICT (customer_id)
DO UPDATE SET {updates}
"""

print("Connecting to Neon...")

with psycopg2.connect(
    DATABASE_URL,
    connect_timeout=15,
    options="-c statement_timeout=120000"
) as conn:

    with conn.cursor() as cur:

        cur.execute(create_table)

        print("Uploading customers in batches...")

        execute_values(
            cur,
            query,
            rows,
            page_size=1000
        )

        cur.execute("""
            SELECT
                COUNT(*),
                COUNT(*) FILTER (WHERE churn = 'Yes'),
                COUNT(*) FILTER (WHERE churn = 'No')
            FROM churn.telco_customers
        """)

        total, churned, retained = cur.fetchone()

        print("\n===== NEON IMPORT RESULTS =====")
        print("Total customers:", total)
        print("Churned:", churned)
        print("Retained:", retained)

        if total:
            print("Churn Rate:", round(churned / total * 100, 2), "%")

        if total != 7032:
            raise RuntimeError(
                f"Expected 7032 customers, found {total}"
            )

print("\nIMPORT SUCCESSFUL!")
