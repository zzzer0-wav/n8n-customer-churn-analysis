# Customer Churn Analytics & Automated Reporting

A personal data analytics project connecting **Python/Pandas, Neon PostgreSQL, Metabase, n8n, Google Gemini, and Telegram**. It turns a static customer dataset into descriptive churn analysis, dashboards, and automated analytical reports.

The project answers three questions: how many customers are labelled as churned, which contract and tenure segments have higher observed churn, and how much monthly billing is associated with churned customers. Gemini adds a narrative summary to SQL metrics; it does not predict customer churn.

## Results at a glance

| Metric | Verified result |
| --- | ---: |
| Source customer records | 7,043 |
| Customers after cleaning | 7,032 |
| Churned / retained customers | 1,869 / 5,163 |
| Churn / retention rate | 26.58% / 73.42% |
| Monthly charges associated with churned customers | 139,130.85, currency unspecified |
| Overall reporting risk label | MEDIUM, based on project-defined thresholds |

These figures were independently recomputed from the local CSVs. The total includes churned customers. The revenue measure is descriptive billing exposure, not a forecast or a measured business loss.

## Analytical findings

- **Contract:** churn is 42.71% among month-to-month customers, compared with 11.28% for one-year and 2.85% for two-year contracts.
- **Tenure:** churn is 47.68% in the 0–12-month group and 9.51% in the 49–72-month group.
- **Data quality:** 11 records with blank `TotalCharges` were excluded. All 11 were non-churned, zero-tenure customers; the resulting denominator change raises the sample churn rate from 26.54% to 26.58%.

These associations support investigation of early-tenure retention and contract experience. They do not establish causes or demonstrate the effect of a retention campaign. See [data preparation and KPI definitions](docs/data-and-kpis.md) for formulas and denominators.

## Architecture

```mermaid
flowchart LR
    A[Static Telco CSV] --> B[Python / Pandas]
    B --> C[Clean CSV]
    C --> D[(Neon PostgreSQL)]
    D --> E[Metabase dashboards]
    D --> F[n8n SQL and risk rules]
    F --> G[Gemini narrative]
    G --> H[Telegram reporting]
    G --> I[(Neon report history)]
```

This is a conceptual diagram. The [architecture](docs/architecture.md) and [workflow documentation](docs/workflow.md) distinguish source-code evidence, historical screenshots, and the reported final configuration.

The Python loader creates `churn.telco_customers` and uses batched upserts on `customer_id`. The reported n8n setup runs at 09:00 `Europe/Berlin`, queries KPIs, assigns an overall risk label, generates an English Gemini summary, and delivers/stores reports. The available intermediate workflow has a separate high-churn alert branch; final branch wiring and unattended runs have not been independently rechecked.

## Dashboard preview

![Metabase customer analysis dashboard](screenshots/customer-analysis.png)

Actual project screenshot captured on 2 December 2026. Additional [demographics](screenshots/customer-demographics.png), [revenue](screenshots/revenue-analysis.png), and [intermediate n8n workflow](screenshots/n8n-workflow-intermediate.png) screenshots are included. The original revenue dashboard displays a euro symbol, but the inspected dataset does not establish a currency; that formatting is not a currency attribution.

## Reproduce the analysis

1. Follow [data source and file verification](data/README.md) to obtain the source CSV.
2. Install the dependencies in a dedicated Python environment using [the setup guide](docs/setup.md).
3. Run `python eda.py` **from the `python` directory**. The original script uses working-directory-relative paths and writes the clean CSV.
4. Optionally configure a private `DATABASE_URL` and run the existing Neon importer against a dedicated project database.
5. Use the [reference SQL](sql/README.md) to reproduce overall and segment metrics.

CSV files remain local and are excluded from Git. The original Python scripts are preserved unchanged. SQL files in this documentation package are newly written reproduction queries derived from the verified schema and calculations; they are not exports of the original deployed queries.

## Repository guide

| Location | Contents |
| --- | --- |
| `python/` | Original cleaning/EDA and Neon import scripts |
| `data/README.md` | Dataset acquisition, attribution and checksums |
| `sql/` | Labelled reference analysis and validation queries |
| `docs/data-and-kpis.md` | Cleaning decisions, data model, KPI definitions and segment results |
| `docs/architecture.md` | Component roles and data flow |
| `docs/workflow.md` | n8n logic, Gemini, Telegram, persistence and schedule semantics |
| `docs/setup.md` | Reproduction steps and private configuration |
| `docs/evidence.md` | Verification record and missing artifacts |
| `docs/validation.md` | Completed checks and their practical limits |
| `docs/resume-bullets.md` | Truthful English CV wording |
| `n8n/README.md` | Status and requirements for a sanitized workflow export |
| `screenshots/` | Inspected original project screenshots |

## Scope and limitations

**This is static-data analysis with automated reporting.** Daily executions do not represent newly observed churn or live customer changes. Report timestamps track execution, and AI wording can vary while the metrics remain unchanged.

The local cleaning was rerun successfully and reproduced the existing clean CSV exactly. The customer importer was inspected, but no fresh Neon write or Telegram delivery was performed during documentation. End-to-end hosted reproduction still needs the final sanitized n8n workflow, Metabase question/dashboard definitions, report-history DDL/INSERT, and private service credentials. See the [evidence record](docs/evidence.md).

There is no claim of a predictive churn model, production adoption, measured time savings, revenue recovery, or improved retention.
