# SQL analysis and provenance

The original project's local `sql` folder was empty. These **new, SELECT-only reference queries** reproduce calculations from the preserved Python scripts and verified CSV, using the schema declared in `python/import_to_neon.py`. They are not represented as the original deployed n8n or Metabase SQL.

| File | Purpose |
| --- | --- |
| [01_customer_kpis.sql](01_customer_kpis.sql) | Overall customer counts, churn/retention, monthly billing exposure and averages |
| [02_segment_analysis.sql](02_segment_analysis.sql) | Contract and tenure-group counts and churn rates |
| [03_data_checks.sql](03_data_checks.sql) | Population, uniqueness, null, label and tenure checks |

Use PostgreSQL against `churn.telco_customers` after loading the clean CSV. Percentages use the cleaned sample, with each segment using its own denominator. Empty populations return NULL rates; this is explicitly different from the historical JavaScript retention fallback of 0. `revenue_at_risk` is the sum of monthly charges for `churn = 'Yes'`, with no currency or future-loss claim.

Expected outputs and interpretation are in [data and KPIs](../docs/data-and-kpis.md). PostgreSQL stores the two charge columns as `NUMERIC(10,2)`. Keep that type for exact monetary arithmetic. Run the data checks before using KPIs on a different source.

The complete original report-history table DDL, report INSERT, saved Metabase queries and customer-risk segmentation were not recovered. No replacement is presented as an authentic export. See [workflow evidence](../docs/workflow.md).
