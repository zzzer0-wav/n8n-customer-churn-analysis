# Architecture

Customer Churn Analytics combines a reproducible static-data analysis with a reported working automation for generating and delivering analytical summaries. The Python source and CSV files provide direct implementation evidence; screenshots and the project conversation provide evidence for the dashboard and automation stages. The live services were not accessed during this documentation review.

## System overview

The diagram shows the roles of the components. It is a conceptual view, not an export of the final n8n node connections.

```mermaid
flowchart LR
    A[Static Telco Customer Churn CSV] --> B[Python / Pandas cleaning and EDA]
    B --> C[Clean CSV]
    C --> D[Python PostgreSQL import]
    D --> E[(Neon PostgreSQL)]
    E --> F[Metabase dashboards]
    E --> G[n8n KPI reporting workflow]
    G --> H[Gemini analytical narrative]
    H --> I[Telegram report delivery]
    H --> J[(Neon report history)]
```

## Components and responsibilities

| Component | Role | Evidence and boundaries |
| --- | --- | --- |
| Python / Pandas | Convert `TotalCharges` to numeric, exclude records without a valid value, calculate descriptive KPIs, compare churn by contract and tenure group, and export a clean CSV | Implemented in [`python/eda.py`](../python/eda.py). The verified input contains 7,043 records; 11 blank `TotalCharges` values are excluded, leaving 7,032 records. |
| Python / psycopg2 | Create the customer schema/table if absent and load the clean data into PostgreSQL | Implemented in [`python/import_to_neon.py`](../python/import_to_neon.py), using parameterized batch insertion and an upsert on `customer_id`. |
| Neon PostgreSQL | Store customer records for analysis and, in the reported automation, preserve generated report history | The importer defines `churn.telco_customers`. The conversation references `churn.analytics_reports`; its deployed DDL and INSERT are not available. |
| Metabase | Present customer, churn, and revenue analysis visually | Existing dashboard screenshots provide visual evidence. Dashboard definitions, saved questions, and connection settings have not been exported. |
| n8n | Query KPIs, transform values, assign a rule-based risk label, and coordinate report delivery | An intermediate workflow screenshot and user-pasted Code node logic are available. The final workflow JSON is missing. |
| Google Gemini | Turn supplied aggregate metrics into an English analytical narrative | The user supplied a generated report containing the project metrics. Exact deployed model and final prompt settings are unavailable. |
| Telegram | Deliver the generated report and provide a separate high-churn notification path in the intermediate workflow | Supported by the intermediate workflow screenshot and the user's final confirmation that the workflow works. No message was sent during documentation checks. |

## Customer data model

The import script maps 21 source fields to snake_case columns in `churn.telco_customers`. `customer_id` is the primary key, `tenure` is an integer, and `monthly_charges` and `total_charges` are `NUMERIC(10,2)`. Source labels such as `Yes` and `No` are retained in the `churn` column.

The cleaned CSV also contains the derived `TenureGroup` field. It is created with the intervals 0–12, 13–24, 25–48, and 49–72 months, but is **not imported** into the 21-column customer table. SQL or dashboard analysis that needs tenure groups must derive them from `tenure`.

The importer updates existing customers and inserts new ones. It does not delete database rows absent from a later CSV. Reproduction should therefore use an empty project table or independently reconcile existing rows. The script checks the resulting total against 7,032 and raises an error if it differs.

## Reporting data flow

The automation reads customer-level data through SQL and passes aggregate metrics to a Code node and Gemini. The report shown in the project history contains:

- 7,032 analyzed customers: 1,869 labelled churned and 5,163 labelled retained.
- Churn and retention percentages of 26.58% and 73.42%.
- `revenue_at_risk` of 139,130.85, defined as monthly charges associated with records labelled churned.
- A `MEDIUM` risk label from demonstration thresholds.

These are descriptive results for the supplied static dataset. The total includes churned customers; it is not an active-customer count. The revenue measure has no currency symbol because the inspected project evidence does not establish one. It is not a forecast of future losses.

The reported setup runs daily at 09:00 in `Europe/Berlin`. The observed Code node builds `report_date` from a UTC ISO timestamp. A report date identifies when a report was generated, not a new observation period in the source data. See the [workflow documentation](workflow.md) for the distinction between the intermediate screenshot and the reported final configuration.

## Reproducibility boundary

The repository supports inspection and reproduction of the CSV cleaning, descriptive calculations, and customer-table import. Reproducing the hosted dashboards and complete automation also requires service access, a sanitized final n8n export, dashboard definitions, and the report-history table definition. Those missing artifacts must not be replaced with invented production configuration.

There is no evidence here of a predictive churn model, a streaming ingestion system, causal inference, or measured commercial retention improvements. The AI component summarizes supplied metrics; its recommendations require human review.
