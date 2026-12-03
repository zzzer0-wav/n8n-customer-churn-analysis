# n8n workflow artifacts

The project includes evidence of an n8n reporting workflow, but the final workflow JSON has not been supplied. This directory deliberately contains no invented workflow export.

See [workflow documentation](../docs/workflow.md) for the observed intermediate node connections, user-pasted transformation logic, reported daily schedule, and limits of verification. The [intermediate screenshot](../screenshots/n8n-workflow-intermediate.png) must not be treated as proof of the final wiring.

## Required configuration

Recreating the hosted automation requires:

| Configuration | Purpose | Current evidence |
| --- | --- | --- |
| PostgreSQL connection to the project database | Read aggregate customer KPIs and write report history | Customer table is defined by the Python importer; live connection details are excluded. |
| Gemini credential and selected model | Generate an analytical narrative from the supplied KPI JSON | Generated output is available in project history; exact deployed model and final prompt are not. |
| Telegram bot credential and destination | Deliver reports and conditional notifications | Delivery was confirmed by the user; token and destination identifiers are excluded. |
| Schedule and workflow timezone | Start daily reporting | Reported as 09:00 `Europe/Berlin`; live activation is unverified. |
| `churn.analytics_reports` definition and INSERT | Preserve report metrics and AI text | Referenced in the project conversation; final SQL and table DDL are missing. |
| Final IF condition and node connections | Route reporting and notifications correctly | Only an intermediate screenshot is available. |

Configure credentials in the corresponding service credential settings. Do not place PostgreSQL URLs, passwords, Gemini keys, bot tokens, or real Telegram destination IDs in repository files or documentation. The `DATABASE_URL` environment variable used by the Python importer does not automatically configure an n8n credential.

## Adding a reproducible export

When a final export is available, review it before committing it. Remove embedded credentials, authorization headers, private endpoints, real chat identifiers, execution or pinned data, and unrelated account metadata. Check Code and HTTP nodes as well as dedicated credential fields. Preserve the actual workflow logic and replace private configuration with clearly named placeholders that users can configure locally.

Also record the n8n version, node versions, selected Gemini model, sanitized prompt, KPI query, report-history SQL, IF expression, and intended branch behavior. Document how to import the workflow, bind new credentials, run a controlled test, and activate its schedule. Do not mark the automation independently reproducible until the exported configuration and both branches have been checked.
