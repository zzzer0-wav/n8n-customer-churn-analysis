# Resume-ready project description

**Customer Churn Analytics & Automated Reporting — Personal Portfolio Project**
Python, Pandas, SQL, PostgreSQL, Neon, Metabase, n8n, Google Gemini, Telegram

- Cleaned and analyzed 7,043 Telco customer records using Python and Pandas, producing a validated 7,032-customer dataset for SQL analysis and Metabase dashboards.
- Analyzed churn by contract and tenure using PostgreSQL on Neon; identified 42.71% churn among month-to-month customers versus 2.85% among two-year contract customers in the cleaned sample.
- Developed Metabase customer and revenue dashboards, tracking 26.58% overall churn, 73.42% retention, and 139,130.85 in monthly charges associated with churned customers.
- Built an n8n reporting workflow combining SQL KPIs, rule-based risk labels, Gemini-generated analytical summaries, Neon report storage, and Telegram delivery, configured for daily reporting over a static dataset.

## Use and evidence

These bullets describe a personal analytical project. They do not claim a production deployment for a real company, predicted churn, revenue recovered, retention improvement, or measured time savings.

The dataset counts and descriptive results are supported by the project files. Cleaning excluded 11 blank `TotalCharges` rows; it did not impute those values. The billing measure has no verified currency and is not a forecast of future losses. The automation bullet also relies on the user's confirmation of successful operation; a final workflow export and independently checked scheduled execution remain unavailable. Before an interview, be ready to explain the intermediate branch structure, the rule-based thresholds, and the static-data limitation described in the [workflow documentation](workflow.md).

Select the bullets that fit the CV's available space. This file is a project description draft; it does not modify the user's resume.
