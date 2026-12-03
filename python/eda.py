import pandas as pd
import numpy as np

df = pd.read_csv("../data/Telco-Customer-Churn.csv")

# Data cleaning
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")

print("\n===== DATA QUALITY AFTER CLEANING =====")
print("Missing TotalCharges:", df["TotalCharges"].isna().sum())
print("Duplicate customers:", df["customerID"].duplicated().sum())

# Keep original dataset and create clean analytical dataset
clean = df.dropna(subset=["TotalCharges"]).copy()

# Churn KPI
churn_rate = (clean["Churn"] == "Yes").mean() * 100

print("\n===== MAIN KPIs =====")
print("Customers:", len(clean))
print("Churned:", (clean["Churn"] == "Yes").sum())
print("Retained:", (clean["Churn"] == "No").sum())
print("Churn Rate:", round(churn_rate, 2), "%")
print("Average Monthly Charges:", round(clean["MonthlyCharges"].mean(), 2))
print("Average Tenure:", round(clean["tenure"].mean(), 2))

# Churn by tenure groups
clean["TenureGroup"] = pd.cut(
    clean["tenure"],
    bins=[-1, 12, 24, 48, 72],
    labels=["0-12 months", "13-24 months", "25-48 months", "49-72 months"]
)

print("\n===== CHURN BY TENURE =====")
print(
    pd.crosstab(
        clean["TenureGroup"],
        clean["Churn"],
        normalize="index"
    ).mul(100).round(2)
)

# Churn by contract
print("\n===== CHURN BY CONTRACT =====")
print(
    pd.crosstab(
        clean["Contract"],
        clean["Churn"],
        normalize="index"
    ).mul(100).round(2)
)

# Export
clean.to_csv("../data/Telco-Customer-Churn-Clean.csv", index=False)

print("\nCLEAN DATASET EXPORTED SUCCESSFULLY")
print("Final shape:", clean.shape)
