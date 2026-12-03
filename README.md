# Customer Churn Analytics & Automated Reporting

A personal analytics project that turns customer data into SQL insights, Metabase dashboards, and automated reports. Built with **Python · Pandas · PostgreSQL (Neon) · Metabase · n8n · Google Gemini · Telegram**.

## What the project does

- Cleans the IBM Telco Customer Churn dataset with Pandas and loads it into Neon PostgreSQL.
- Analyzes churn by contract, tenure, payment method, internet service and customer demographics.
- Presents customer KPIs, risk segments and billing exposure in Metabase.
- Uses n8n to query metrics, assign a risk label, generate a Gemini summary, store reports in Neon and deliver them through Telegram.

```mermaid
flowchart LR
    A[CSV] --> B[Python / Pandas]
    B --> C[(Neon PostgreSQL)]
    C --> D[Metabase]
    C --> E[n8n]
    E --> F[Gemini summary]
    F --> G[Telegram]
    F --> H[(Report history)]
```

## Main dashboard

**7,032 customers · 1,869 churned · 26.58% churn · 73.42% retention**

Month-to-month customers show **42.71%** churn versus **2.85%** for two-year contracts. Churn reaches **47.68%** in the first 12 months of tenure. These sample patterns highlight segments for further retention research.

![Customer KPIs and churn by contract, tenure, payment method and internet service](screenshots/main-dashboard.png)

## Customer risk and demographics

The risk view combines customer segments, ranked contract–tenure groups and **139,130.85** in monthly charges associated with churned customers. This is a descriptive exposure measure; the dashboard's euro formatting does not establish the dataset's currency.

![Customer risk segmentation, ranked groups and revenue exposure](screenshots/customer-risk.png)

Demographic comparisons show higher observed churn among senior customers and customers without partners or dependents. These are associations, not demonstrated causes.

![Churn by senior-citizen, partner and dependents status](screenshots/customer-demographics.png)

## Automated reporting

The reported schedule is **daily at 09:00, Europe/Berlin**. n8n calculates KPIs and a rule-based risk label, then uses Gemini to produce an English analytical report for Telegram and Neon storage.

![Intermediate n8n reporting workflow](screenshots/n8n-workflow-intermediate.png)

This screenshot shows an intermediate workflow: the high-churn branch sends an alert, while the other branch generates and stores an AI report. The final workflow export is not included.

## Data and reproduction

Source: [IBM Telco Customer Churn](https://github.com/IBM/telco-customer-churn-on-icp4d). The original **7,043 records** become **7,032** after excluding 11 blank `TotalCharges` values. All excluded records have zero tenure and no churn, slightly changing the rate from 26.54% to 26.58%.

| Files | Purpose |
| --- | --- |
| [`python/eda.py`](python/eda.py) | Original cleaning, KPI and segment analysis |
| [`python/import_to_neon.py`](python/import_to_neon.py) | Customer-table creation and batch upsert |
| [`sql/`](sql/) | Reference KPI, segment and data-quality queries |
| [`screenshots/`](screenshots/) | Actual Metabase and n8n screenshots |
| [`SETUP.md`](SETUP.md) | Dataset download, configuration, KPI definitions and checks |

**Scope:** this is a static dataset. Daily runs automate reporting; they do not measure new daily churn. No churn-prediction model or measured retention improvement is claimed. Local cleaning and calculations were verified; full hosted reproduction still requires the final n8n export, Metabase definitions, report-history SQL and private service credentials.
