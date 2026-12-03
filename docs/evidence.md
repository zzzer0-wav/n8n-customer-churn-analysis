# Evidence and verification record

This document records what was inspected while documenting the project on **3 December 2026**, and distinguishes recoverable artifacts from details that still require an export or a live check.

## Original artifacts inspected

The existing local project contained two Python scripts and two CSV files, with empty `sql`, `reports`, and `powerbi` directories. Existing work was inspected before the documentation package was prepared. An empty `powerbi` directory is not evidence that a Power BI dashboard was implemented; the available dashboard screenshots show Metabase.

| Artifact | What it establishes |
| --- | --- |
| [`python/eda.py`](../python/eda.py) | Implemented Pandas cleaning, descriptive KPIs, contract and tenure analysis, clean CSV export |
| [`python/import_to_neon.py`](../python/import_to_neon.py) | PostgreSQL schema, column mapping, `DATABASE_URL` configuration, Decimal conversion, batch upsert and expected row-count check |
| `data/Telco-Customer-Churn.csv` (local only) | Original sample inspected; obtain it using the [data instructions](../data/README.md) |
| `data/Telco-Customer-Churn-Clean.csv` (local only) | Actual cleaning output and derived tenure groups; regenerate with the original script |
| Project conversation history | User-supplied workflow code, report text, configuration discussion, and confirmation that the workflow worked |
| Original dashboard and workflow screenshots | Historical visual evidence of components and outputs, subject to the specific limits below |

Conversation instructions and proposed code are not automatically proof of final deployed settings. The available user confirmation supports a successful end-to-end demonstration, but does not replace a final workflow export or a fresh execution log.

## Dataset checks performed

The review independently read both CSVs and recomputed the reported metrics without connecting to hosted analytics services. The original cleaning script was also rerun in a separate working copy with Python 3.12.14, Pandas 3.0.1 and NumPy 2.3.5. Its output SHA-256 exactly matched the existing clean CSV. Both preserved Python scripts match their original source bytes.

The local raw CSV's Git blob SHA-1 and byte length match the official IBM file at the pinned commit in [data provenance](../data/README.md). This establishes file identity, not the user's original download route. CSVs are kept local and excluded from publication.

| Check | Result |
| --- | --- |
| Original shape | 7,043 rows × 21 columns |
| Cleaned shape | 7,032 rows × 22 columns |
| Blank original `TotalCharges` | 11; all excluded records have tenure 0 and `Churn = 'No'` |
| Duplicate original customer IDs | 0 |
| Cleaned churn labels | Only `Yes` and `No` |
| Customer reconciliation | `1,869 + 5,163 = 7,032` |
| Churn / retention | 26.58% / 73.42% after rounding |
| Churned monthly-charge total | 139,130.85, calculated with decimal arithmetic |
| Contract / tenure segment counts and rates | Reconciled to the overall customer and churned counts |
| Raw-to-clean comparison | Zero semantic differences across the 21 retained source columns after excluding the 11 blank-charge records; row order preserved |
| Derived tenure groups | Zero mismatches against implemented boundaries |

Numeric serialization differs in some CSV cells, so semantic equality does not imply byte-for-byte equality. See [data and KPI definitions](data-and-kpis.md) for formulas, population effects and exact segment results.

SHA-256 fingerprints of the inspected input and output:

```text
Telco-Customer-Churn.csv
16320C9C1EC72448DB59AA0A26A0B95401046BEF5D02FD3AEB906448E3055E91

Telco-Customer-Churn-Clean.csv
A213AEC3B4989CCEB80D4F2370CF16F8DD79F0F7C4C72D6E987EDF2133C36FE0
```

## Screenshot provenance and interpretation

These are copies of original screenshots captured on **2 December 2026**, not generated mockups. They were visually inspected before copying; the selected images contain no visible passwords, API keys, connection strings or Telegram chat identifiers. Screenshots showing a chat identifier or account/output details were excluded.

| Included image | Original capture time | Verified content | Limit |
| --- | --- | --- | --- |
| [`customer-analysis.png`](../screenshots/customer-analysis.png) | 21:41:38 | Metabase customer dashboard: senior-citizen, partner, dependents and tenure churn charts | Historical visual output; not an editable dashboard export |
| [`customer-demographics.png`](../screenshots/customer-demographics.png) | 21:58:39 | Metabase demographics dashboard with three segment churn charts | Historical visual output |
| [`revenue-analysis.png`](../screenshots/revenue-analysis.png) | 21:55:01 | Metabase revenue dashboard: overall 139,130.85 and contract/payment/internet breakdowns | The euro symbol is display formatting; currency is not verified by the CSV |
| [`n8n-workflow-intermediate.png`](../screenshots/n8n-workflow-intermediate.png) | 19:36:30 | Schedule, PostgreSQL, JavaScript, IF, Gemini AI Agent, Telegram and PostgreSQL report-storage nodes | Intermediate configuration; not proof of the final published topology or schedule |

The intermediate workflow image shows the IF true branch leading to a high-churn Telegram alert. The false branch leads to the Gemini AI Agent, whose output branches to report storage and Telegram. It does not establish that the high-risk branch also generates and stores a full AI report. Do not use this image to claim that every branch was validated.

The revenue screenshot is preserved as captured. Its figure agrees with the CSV calculation, but the displayed `€` must not be used as evidence for a euro-denominated dataset or a measured monetary loss.

## What remains unverified

- **Final n8n export:** no original workflow JSON was found in the inspected project or relevant local artifact locations. Exact node parameters, current connections, IF condition, credential references, activation state and installed n8n version require the final sanitized export or a live inspection.
- **Schedule:** the project history describes daily reporting at 09:00 in `Europe/Berlin`. The final published schedule and successful unattended executions were not independently checked during this documentation review.
- **SQL deployment:** the original local `sql` directory was empty. Existing screenshots and history support SQL analysis, but the full original deployed view definitions and report-table schema were not recovered as standalone files. Any newly supplied reproduction queries should be understood according to their own provenance labels, not as an automatic export of the database.
- **Database runtime:** no new connection or write to Neon was made for these data checks. `DATABASE_URL` was not present in the review process environment. The importer was inspected, but its upload and expected database row-count check were not rerun here.
- **Metabase configuration:** no original dashboard export or application version was found. Screenshots establish the visual output, not a one-click dashboard restore.
- **Gemini configuration:** the final model identifier, model version, full deployed prompt and generation settings require the original workflow configuration. Narrative output can vary between runs even when the underlying KPIs do not change.
- **Dependency versions:** the original project did not include a pinned environment or dependency lock. Dependencies can be identified from imports; the original versions cannot be asserted from those imports alone.
- **Service delivery checks:** fresh Telegram delivery, current credentials, workflow branch behavior, retry handling and unattended execution were not tested by the CSV review.

These gaps define the boundary between reproducing the verified CSV calculations and reproducing the entire hosted reporting workflow. See [documentation validation](validation.md) for the checks on this documentation package and reference SQL.

## Secrets and publication scope

The database loader reads its connection string from `DATABASE_URL`; credentials must be supplied privately. n8n, Gemini and Telegram credentials belong in the relevant private credential stores, not in source files or screenshot examples. Workflow exports should be reviewed for tokens, credential identifiers, chat identifiers, instance URLs and pinned execution data before publication.

The résumé was located separately and was not edited as part of this documentation work. Proposed CV wording should describe the portfolio implementation and verified analytical results without claiming measured business impact.
