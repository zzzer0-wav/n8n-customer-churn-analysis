# Setup and reproducibility

The CSV analysis can be reproduced locally. Hosted dashboards and reporting require additional private service access and the missing exports described below. These instructions preserve the original scripts; they do not silently provision services or send Telegram messages.

## 1. Local Python analysis

Use Python 3.12 for the documented verification environment. From the repository root:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

On macOS/Linux, the environment interpreter is `.venv/bin/python`. The original environment was not recorded. This documentation check used Python 3.12.14, Pandas 3.0.1 and NumPy 2.3.5; the PostgreSQL driver range is not a tested historical lock.

Obtain `data/Telco-Customer-Churn.csv` using [the data instructions](../data/README.md), then run:

```powershell
Set-Location python
..\.venv\Scripts\python.exe eda.py
Set-Location ..
```

Expected output: 11 missing `TotalCharges`, 0 duplicate customer IDs, 7,032 cleaned customers, 1,869 churned, 5,163 retained, 26.58% churn, and final shape `(7032, 22)`. The script writes `data/Telco-Customer-Churn-Clean.csv`; preserve any independently edited clean file before rerunning.

The cleaned SHA-256 from the documented run is:

```text
A213AEC3B4989CCEB80D4F2370CF16F8DD79F0F7C4C72D6E987EDF2133C36FE0
```

## 2. Neon customer-table import

Use a dedicated project database and a role allowed to create the `churn` schema/table and insert/update customer records. Obtain its connection string privately from Neon. Keep the provider's SSL parameters enabled; see [Neon's connection guide](https://neon.com/docs/connect/connect-from-any-app).

The importer reads **`DATABASE_URL` from the process environment**. It does not read `.env` automatically. `.env.example` contains placeholders only. Do not paste a real connection string into source control, documentation, screenshots, or shared terminal output.

One PowerShell way to set the environment value without echoing the credential or putting it in command history is:

```powershell
$env:DATABASE_URL = Read-Host -Prompt 'Neon connection string' -MaskInput
.\.venv\Scripts\python.exe python/import_to_neon.py
Remove-Item Env:DATABASE_URL
```

`-MaskInput` requires PowerShell 7.1 or later. Alternatively, supply the variable through your private environment/secret manager. The program itself requires the string in its process environment.

The existing importer:

- Reads the clean CSV relative to the script's location.
- Creates `churn.telco_customers` if it does not exist.
- Converts charge values to `Decimal` and writes batches of 1,000.
- Updates matching `customer_id` values instead of adding duplicate IDs.
- Checks the resulting table has exactly 7,032 rows.

It does not delete extra customers, validate an existing table's entire schema, or load `TenureGroup`. Use an empty project table for the documented result; investigate discrepancies without dropping existing work. No live database import was performed during this documentation review because `DATABASE_URL` was unavailable.

## 3. SQL and Metabase

Run the SELECT-only [reference SQL](../sql/README.md) against the loaded table to inspect overall KPIs and contract/tenure groups. Validate totals before configuring charts. These queries are new reproduction aids, not recovered SQL exports from the original project.

Connect Metabase to the project PostgreSQL database using a role with read access to `churn.telco_customers`. Save the relevant SQL questions and display counts and percentage rates with clear labels. Revenue values should have no currency symbol unless a source establishes the currency. Refer to [Metabase's PostgreSQL connection documentation](https://www.metabase.com/docs/latest/databases/connections/postgresql).

The original screenshots show customer, demographic and revenue analyses. The Metabase application version, saved-question definitions and dashboard exports are unavailable, so an exact one-click reconstruction is not supplied. The reference SQL covers overall, contract and tenure results; it does not pretend to reproduce every screenshot card or customer-risk rule.

## 4. n8n, Gemini and Telegram configuration

Configure these values privately in the appropriate service credentials/settings:

| Component | Required configuration | Availability here |
| --- | --- | --- |
| Neon / PostgreSQL | Host, database, role, password and SSL settings | Not supplied |
| n8n PostgreSQL nodes | Customer-table read access; appropriate separate permission for report-history writes | Node configuration/export missing |
| Gemini model node | Google AI API credential and exact selected model | Credential and model identifier missing |
| Telegram nodes | Bot credential and intended destination chat ID | Not supplied; destination must be configured privately |
| Schedule Trigger | Reported daily 09:00, `Europe/Berlin`; confirm workflow timezone and publish/activation state | Reported in project history; not checked live |
| Report history | Existing `churn.analytics_reports` schema and parameterized INSERT | Original DDL and complete INSERT missing |

Recover the final export first and follow the [workflow handover instructions](../n8n/README.md). The [workflow documentation](workflow.md) explains verified transformation code, the intermediate conditional branches, proposed prompt expressions, and known gaps. n8n's [export/import guide](https://docs.n8n.io/workflows/export-import/) notes that workflow JSON includes credential names and IDs and may contain authentication headers. Review the export before sharing. The [Schedule Trigger guide](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.scheduletrigger/) explains workflow timezone precedence and the need to publish scheduled workflows.

In a chosen test environment, check KPI values, both IF paths, report persistence, Telegram delivery, and the published schedule. Verify that every intended branch stores and delivers the expected report. Use parameterized writes for AI-generated text. Check the report-history uniqueness policy before enabling repeated runs; duplicate prevention and retries have not been established by the available evidence.

## Reproduction status

| Layer | Status in this documentation review |
| --- | --- |
| Source-file inspection and CSV metrics | Verified offline |
| Original Pandas cleaning run | Passed; clean output checksum matches original |
| Python source preservation | Originals copied without changes |
| Customer-table import | Source inspected; no live connection/write |
| Reference SQL | See the validation record; no claim of live Neon execution |
| Metabase UI | Original screenshots inspected; no fresh dashboard query |
| n8n / Gemini / Telegram | Historical evidence and user confirmation; no fresh hosted run |

Daily reporting over this dataset is a repeatable demonstration. It is not a live churn data feed.
