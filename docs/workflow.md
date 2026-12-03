# Automated reporting workflow

n8n connects the customer KPI query with value transformation, rule-based risk classification, Gemini analysis, Neon report storage, and Telegram delivery. The user confirmed that the final workflow worked. A final workflow export and execution logs were not available for independent verification, so this document separates observed intermediate wiring from the reported final setup.

## Observed intermediate workflow

![Intermediate n8n workflow showing the reporting and alert branches](../screenshots/n8n-workflow-intermediate.png)

This screenshot records an intermediate implementation, not a verified final topology. Its visible paths are:

```mermaid
flowchart LR
    A[Schedule Trigger] --> B[SQL query]
    B --> C[Code in JavaScript]
    C --> D{IF condition}
    D -->|true| E[High-churn Telegram notification]
    D -->|false| F[Gemini AI Agent]
    F --> G[PostgreSQL report insertion]
    F --> H[Telegram analytical report]
```

In this observed version, the true branch ends at the high-churn Telegram notification. The screenshot does not establish that the true branch also generates an AI report or saves report history. The exact IF expression is unavailable. Do not equate it with the Code node's risk thresholds without inspecting the final workflow.

The subsequent conversation instructed the user to test report generation, Telegram delivery, and Neon persistence together. The user replied that everything worked. That confirmation supports the reported successful setup, but does not reveal whether the final branch connections changed or whether both conditional paths were exercised.

## KPI transformation and risk classification

The user-pasted Code node reads the first input item and converts `total_customers`, `churned_customers`, `retained_customers`, and `churn_rate` with `Number(...)`. It computes:

```javascript
const retentionRate = total > 0
    ? Number((retained / total * 100).toFixed(2))
    : 0;

let riskLevel = "LOW";
if (churnRate >= 30) {
    riskLevel = "HIGH";
} else if (churnRate >= 25) {
    riskLevel = "MEDIUM";
}
```

`churn_rate` is expressed in percentage points on a 0–100 scale. The risk rules are:

| Churn rate | Label |
| --- | --- |
| Below 25% | `LOW` |
| At least 25% and below 30% | `MEDIUM` |
| At least 30% | `HIGH` |

These are project demonstration rules, not calibrated predictions or established industry thresholds. The zero-customer fallback is observed code behavior; in an analytical report, a zero denominator should be explained as an undefined rate rather than interpreted as healthy retention.

The pasted version emits customer counts, churn and retention percentages, `risk_level`, and a nested `summary`. A later assistant suggestion adds `Number(data.revenue_at_risk)` to the output and summary. The subsequently pasted Gemini report contains the revenue value, but the exact deployed final Code node is not available.

## Gemini report

The user-provided report includes these values:

| Field | Reported value |
| --- | ---: |
| Total customers | 7,032 |
| Churned customers | 1,869 |
| Retained customers | 5,163 |
| Churn rate | 26.58% |
| Retention rate | 73.42% |
| Monthly charges associated with churned customers | 139,130.85 |
| Risk level | MEDIUM |

The conversation proposed passing the Code node JSON to Gemini with `{{ JSON.stringify($json) }}` and delivering the AI Agent output to Telegram with `{{ $json.output }}`. These expressions are recorded setup guidance, not a substitute for inspecting the deployed workflow.

The suggested prompt asks for an executive summary, customer KPIs, revenue interpretation, business risks, three recommendations, and a management conclusion. It also instructs the model to use supplied numbers only, avoid invented currency symbols or segment findings, and distinguish facts from assumptions. The final deployed prompt and Gemini model/version are unknown.

The historical generated report called the full sample an active customer base and described annualized revenue erosion. Those statements should not be carried forward as verified findings: the sample includes churned records, and multiplying monthly charges by 12 is only an illustrative extrapolation. AI recommendations are hypotheses for investigation, not measured causes of churn or proven business outcomes.

## Persistence

The project conversation identifies `churn.analytics_reports` as the report-history table. Its example inspection query references `report_date`, `total_customers`, `churn_rate`, `retention_rate`, `revenue_at_risk`, `risk_level`, `ai_report`, and `created_at`.

The described INSERT passes eight parameters: report date, total customers, churned customers, retained customers, churn rate, retention rate, risk level, and the AI Agent output. The guidance states that `revenue_at_risk` is calculated inside the INSERT. The actual statement, column types, keys, constraints, and duplicate-report behavior were not supplied. No replacement DDL or INSERT is presented as the original implementation.

## Schedule and date semantics

- **Reported schedule:** daily at 09:00, timezone `Europe/Berlin`.
- **Observed report-date expression:** `new Date().toISOString().slice(0, 10)`, which uses the UTC calendar date.
- **Verification status:** the user's final confirmation covers the setup broadly; activation state and a scheduled production execution were not checked live.

At the normal 09:00 Berlin run, the UTC and Berlin calendar dates agree. Manual executions around local midnight can produce a different UTC date. Document the intended date convention before relying on `report_date` for grouping reports.

The Telco dataset is static. Repeated scheduled runs demonstrate automated reporting over the same source snapshot. Changes in narrative or report timestamps are not evidence of new customer events, a trend in daily churn, or fresh transactional ingestion.

## Completing independent verification

To reproduce and verify the hosted workflow, obtain a sanitized final export and inspect it against the deployed version. Verify the source KPI query, IF condition, both conditional paths, model and prompt, report-history SQL, credential references, schedule activation, and date handling. A controlled execution should then show the expected KPI values, one intended report-history write, and delivery to the intended Telegram destination. Any check that sends a message or writes to a database must use an explicitly chosen test destination.

Retry policies, failure notifications, duplicate prevention, rate-limit handling, and successful execution of every branch remain unverified. They are possible future improvements, not features claimed by this documentation.
