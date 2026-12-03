# Setup and technical notes

## 1. Get the dataset

Download the [pinned IBM CSV](https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/d5371f5d83a446ad5673cbcca3b814b926491f8a/data/Telco-Customer-Churn.csv) into `data/Telco-Customer-Churn.csv` (create `data/` if needed). CSV files are excluded from Git. The local input matched IBM's published file byte for byte; the original download route was not recorded.

| File | SHA-256 |
| --- | --- |
| Raw CSV | `16320C9C1EC72448DB59AA0A26A0B95401046BEF5D02FD3AEB906448E3055E91` |
| Clean CSV | `A213AEC3B4989CCEB80D4F2370CF16F8DD79F0F7C4C72D6E987EDF2133C36FE0` |

IBM's [license statement](https://github.com/IBM/telco-customer-churn-on-icp4d/blob/d5371f5d83a446ad5673cbcca3b814b926491f8a/README.md#license) covers its code pattern; a separate dataset license is not inferred here. Review upstream terms before use.

## 2. Run the Python analysis

PowerShell, from the repository root:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Set-Location python
..\.venv\Scripts\python.exe eda.py
Set-Location ..
```

On macOS/Linux, use `.venv/bin/python`. Run `eda.py` from `python/` because its paths depend on the working directory. It overwrites the clean CSV. The verified run used Python 3.12.14, Pandas 3.0.1 and NumPy 2.3.5; the original environment was not recorded.

Cleaning converts `TotalCharges` to numeric and drops its 11 missing values. Duplicate IDs are checked (0 found), not removed. The output has **7,032 rows and 22 columns**, including `TenureGroup`: 0–12, 13–24, 25–48 and 49–72 months.

## 3. Load Neon and run SQL

Set `DATABASE_URL` privately, preserving Neon's SSL settings. The importer reads the process environment; it does **not** load `.env` automatically. `.env.example` contains placeholders only.

```powershell
# PowerShell 7.1+: input is masked, without a literal credential in command history.
$env:DATABASE_URL = Read-Host -Prompt 'Neon connection string' -MaskInput
.\.venv\Scripts\python.exe python/import_to_neon.py
Remove-Item Env:DATABASE_URL
```

Use a dedicated project database. The importer creates `churn.telco_customers`, maps 21 source fields to snake_case, uses `NUMERIC(10,2)` for charges and upserts in batches of 1,000 on `customer_id`. It does not import `TenureGroup` or delete extra database rows, and expects exactly 7,032 total rows.

The three `sql/` files are **new SELECT-only reproduction queries**, derived from the verified schema and CSV calculations, not original deployed query exports. They cover overall KPIs, contract/tenure analysis and data-quality checks. Connect Metabase with read access to the customer table to create saved questions and charts.

## KPI definitions

| Metric | Definition / expected result |
| --- | --- |
| Customers | Cleaned population: 7,032, including churned customers |
| Churned / retained | `Churn = Yes` / `No`: 1,869 / 5,163 |
| Churn / retention rate | Respective count ÷ total × 100: 26.58% / 73.42% |
| Segment churn | Churned customers ÷ customers within that segment × 100 |
| Revenue at risk | MonthlyCharges summed for churned records: 139,130.85; unspecified currency, not a future-loss forecast |
| Overall report risk | LOW below 25%; MEDIUM from 25% to below 30%; HIGH at 30% or above |

The reporting thresholds are demonstration rules. They are separate from the dashboard's customer-risk segmentation, whose complete SQL was not recovered. Empty populations return NULL rates in the reference SQL; historical n8n JavaScript instead returns 0 for retention.

## 4. Hosted automation

Configure PostgreSQL, Gemini and Telegram credentials privately in n8n, including the intended Telegram destination. The reported schedule is 09:00 `Europe/Berlin`; confirm the workflow timezone and publication state. The observed `report_date` expression uses a UTC date, so manual runs around local midnight can differ from the Berlin calendar date.

Full restoration needs the final sanitized n8n JSON, exact Gemini model/prompt, Metabase definitions and `churn.analytics_reports` DDL/INSERT. They are not included. Before sharing an export, remove embedded secrets, private identifiers and pinned execution data. Before activation, verify both IF branches, report storage and delivery in a chosen test environment. Retry and duplicate-report handling remain unverified.

Official guides: [Neon connections](https://neon.com/docs/connect/connect-from-any-app), [Metabase PostgreSQL](https://www.metabase.com/docs/latest/databases/connections/postgresql), [n8n export/import](https://docs.n8n.io/workflows/export-import/), [Schedule Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.scheduletrigger/).

## Verification

Both original Python scripts are preserved. Cleaning was rerun and reproduced the clean CSV checksum. Customer totals, Decimal billing sums and segment rates reconciled independently. The reference SQL ran unchanged against an in-memory SQLite copy with matching results; this is not a PostgreSQL integration test. No fresh Neon write, Gemini request, Telegram delivery or unattended n8n run was performed.

README dashboard images were supplied by the project owner and retained without edits. The workflow image is an older intermediate capture. These establish visual evidence, not current live deployment state. Secrets and local CSVs are excluded from publication.
