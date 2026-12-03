# Data preparation and KPI definitions

## Analytical population

The project analyses a fixed Telco Customer Churn CSV. Each row represents one customer in the supplied sample. The `Churn` field contains `Yes` or `No`; the file does not provide a dated sequence of customer events that could support daily churn measurement.

| Dataset | Rows | Columns | Purpose |
| --- | ---: | ---: | --- |
| `data/Telco-Customer-Churn.csv` | 7,043 | 21 | Original input preserved unchanged |
| `data/Telco-Customer-Churn-Clean.csv` | 7,032 | 22 | Analytical extract, including derived `TenureGroup` |
| `churn.telco_customers` | 7,032 expected | 21 | PostgreSQL table populated by the import script |

The database row count is the importer’s expected result, not a fresh database measurement made during this documentation review. The CSV counts and calculations below were independently checked on the local files.

## Cleaning implemented in Python

[`eda.py`](../python/eda.py) uses Pandas to:

1. Read the original CSV.
2. Convert `TotalCharges` to numeric with `errors="coerce"`.
3. Print the number of missing `TotalCharges` and duplicate customer IDs.
4. Remove rows with missing `TotalCharges`, preserving the original input file.
5. Calculate overall and segment churn metrics.
6. Add `TenureGroup` and export the clean CSV without an index.

There are **11 blank `TotalCharges` values** and **no duplicate customer IDs** in the input. All 11 excluded records have `tenure = 0` and `Churn = 'No'`. Duplicate detection is a check; the script does not perform deduplication.

Removing these retained customers changes the denominator: the raw sample churn rate is approximately **26.54%** (`1,869 / 7,043`), while the cleaned sample rate is **26.58%** (`1,869 / 7,032`). The difference is about **0.0415 percentage points** before rounding. This cleaning choice is part of the implemented project, not evidence that the excluded customers were invalid in the original source. Conclusions and comparisons must state which population is used.

The clean extract was compared with the raw file after applying the documented exclusions. All **7,032 rows and 21 original columns match semantically**, in the same row order, when numeric fields are compared numerically. CSV serialization changes numeric text formatting in 391 `MonthlyCharges` cells and 324 `TotalCharges` cells without changing their values. All 7,032 derived tenure labels match the implemented boundaries.

## Database representation

[`import_to_neon.py`](../python/import_to_neon.py) maps the 21 original columns to snake_case names in `churn.telco_customers`. It does **not** import the extra `TenureGroup` column; database analyses must derive tenure groups from `tenure`.

| Source CSV column(s) | PostgreSQL column(s) | Storage |
| --- | --- | --- |
| `customerID` | `customer_id` | `VARCHAR(20)` primary key |
| `SeniorCitizen` | `senior_citizen` | `SMALLINT` |
| `tenure` | `tenure` | `INTEGER`, months |
| `MonthlyCharges`, `TotalCharges` | `monthly_charges`, `total_charges` | `NUMERIC(10,2)` |
| `gender`, `Partner`, `Dependents` | `gender`, `partner`, `dependents` | Categorical text |
| `PhoneService`, `MultipleLines`, `InternetService` | `phone_service`, `multiple_lines`, `internet_service` | Categorical text |
| `OnlineSecurity`, `OnlineBackup`, `DeviceProtection`, `TechSupport` | `online_security`, `online_backup`, `device_protection`, `tech_support` | Categorical text |
| `StreamingTV`, `StreamingMovies` | `streaming_tv`, `streaming_movies` | Categorical text |
| `Contract`, `PaperlessBilling`, `PaymentMethod` | `contract`, `paperless_billing`, `payment_method` | Categorical text |
| `Churn` | `churn` | `VARCHAR(3)`, observed values `Yes` / `No` |

The loader converts charges to Python `Decimal`, creates the schema/table if absent, and upserts in batches of 1,000 using `customer_id`. Re-importing updates matching IDs. It does not delete database rows absent from the source; a database containing extra IDs can fail its expected total-row check. The table definition does not enforce every domain or nullability assumption, so successful loading alone is not comprehensive data validation.

## Overall metrics

All percentages below use the **cleaned sample**, with both churned and retained customers in the denominator.

| KPI | Definition | Verified CSV result |
| --- | --- | ---: |
| Total customers | Count of cleaned customer rows | 7,032 |
| Churned customers | Count where `Churn = 'Yes'` | 1,869 |
| Retained customers | Count where `Churn = 'No'` | 5,163 |
| Churn rate | `100 × churned customers / total customers` | 26.58% |
| Retention rate | `100 × retained customers / total customers` | 73.42% |
| Average monthly charges | Mean `MonthlyCharges` across cleaned customers | 64.80 |
| Average tenure | Mean `tenure` across cleaned customers | 32.42 months |
| Monthly charges associated with churned customers | Sum `MonthlyCharges` where `Churn = 'Yes'` | 139,130.85 |

The last measure is labelled **revenue at risk** in the project. Its precise meaning is the sum of monthly charges attached to customers already labelled as churned in this static sample. It is not a forecast of future revenue loss, a measured daily loss, or a realized saving. The inspected CSV does not specify a currency. A euro symbol visible in the original revenue dashboard is a display-format setting and does not establish that the data are denominated in euros.

`7,032` is the total analytical population, not the number of active or retained customers. No annual loss estimate is presented: multiplying the monthly-charge sum by 12 would be a hypothetical extrapolation, not a validated financial forecast.

## Segment analysis

Segment churn rates use the customers within each segment as the denominator. The results describe associations in the sample; they do not establish that a contract type, tenure band, or demographic attribute causes churn.

| Contract | Customers | Churned | Churn rate |
| --- | ---: | ---: | ---: |
| Month-to-month | 3,875 | 1,655 | 42.71% |
| One year | 1,472 | 166 | 11.28% |
| Two year | 1,685 | 48 | 2.85% |

The Python tenure grouping uses `pd.cut` with boundaries `[-1, 12, 24, 48, 72]` and right-closed intervals. The cleaned sample contains tenures from 1 to 72 months; the first label retains the implemented name `0-12 months`.

| Tenure label | Included integer tenures | Customers | Churned | Churn rate |
| --- | --- | ---: | ---: | ---: |
| 0-12 months | 0–12 | 2,175 | 1,037 | 47.68% |
| 13-24 months | 13–24 | 1,024 | 294 | 28.71% |
| 25-48 months | 25–48 | 1,594 | 325 | 20.39% |
| 49-72 months | 49–72 | 2,239 | 213 | 9.51% |

Within this sample, month-to-month customers and customers in the first tenure band have higher observed churn rates than the longer-contract and longer-tenure groups. These differences support investigation and retention hypotheses; the project does not measure the effect of an intervention.

## Reporting risk classification

The n8n JavaScript supplied in the project history classifies the overall churn percentage as follows:

| Churn rate, in percentage units | Report risk level |
| --- | --- |
| Below 25 | `LOW` |
| At least 25 and below 30 | `MEDIUM` |
| At least 30 | `HIGH` |

For `26.58`, the resulting label is `MEDIUM`. These are project-defined rules, not learned probabilities, validated industry thresholds, or individual customer predictions. They should not be confused with the separate customer-risk segmentation shown in dashboard screenshots; the complete original SQL definition of that segmentation was not present in the local project files.

## Time and interpretation limits

- Daily n8n executions recalculate and report on the same static dataset unless the source table is explicitly updated. A new report date is a new execution date, not a new customer observation period.
- Stored report history tracks reporting activity. Repeated unchanged KPI values do not demonstrate live customer monitoring or changes in churn over time.
- The sample is suitable for descriptive portfolio analysis. Its results cannot be assumed to represent another company or population.
- No predictive model performance, experiment, churn reduction, revenue recovery, or business adoption is measured here.
- Gemini produces narrative interpretation from supplied metrics. Its text must be checked against the calculated values and must not introduce unsupported causes, currencies, forecasts, or segment findings.
