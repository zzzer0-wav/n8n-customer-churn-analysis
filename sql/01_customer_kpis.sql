-- NEW REFERENCE QUERY: derived from the preserved customer schema and
-- verified CSV calculations; not an export of the original n8n query.
-- Percentages use all rows in the loaded cleaned sample. Empty rates are NULL.
SELECT
    COUNT(*) AS total_customers,
    COUNT(*) FILTER (WHERE churn = 'Yes') AS churned_customers,
    COUNT(*) FILTER (WHERE churn = 'No') AS retained_customers,
    ROUND(100.0 * COUNT(*) FILTER (WHERE churn = 'Yes')
          / NULLIF(COUNT(*), 0), 2) AS churn_rate,
    ROUND(100.0 * COUNT(*) FILTER (WHERE churn = 'No')
          / NULLIF(COUNT(*), 0), 2) AS retention_rate,
    COALESCE(SUM(monthly_charges) FILTER (WHERE churn = 'Yes'), 0)
        AS revenue_at_risk,
    ROUND(AVG(monthly_charges), 2) AS average_monthly_charges,
    ROUND(AVG(tenure), 2) AS average_tenure
FROM churn.telco_customers;
