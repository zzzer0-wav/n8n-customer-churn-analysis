-- NEW REFERENCE QUERIES: reproduce the Pandas contract and tenure analysis.
SELECT
    contract,
    COUNT(*) AS customers,
    COUNT(*) FILTER (WHERE churn = 'Yes') AS churned_customers,
    ROUND(100.0 * COUNT(*) FILTER (WHERE churn = 'Yes')
          / NULLIF(COUNT(*), 0), 2) AS churn_rate,
    COALESCE(SUM(monthly_charges) FILTER (WHERE churn = 'Yes'), 0)
        AS churned_monthly_charges
FROM churn.telco_customers
GROUP BY contract
ORDER BY contract;

-- TenureGroup is not imported; derive the same integer intervals in SQL.
-- Out-of-range values are made visible rather than silently discarded.
WITH grouped AS (
    SELECT *, CASE
        WHEN tenure BETWEEN 0 AND 12 THEN '0-12 months'
        WHEN tenure BETWEEN 13 AND 24 THEN '13-24 months'
        WHEN tenure BETWEEN 25 AND 48 THEN '25-48 months'
        WHEN tenure BETWEEN 49 AND 72 THEN '49-72 months'
        ELSE 'Outside documented range'
    END AS tenure_group
    FROM churn.telco_customers
)
SELECT
    tenure_group,
    COUNT(*) AS customers,
    COUNT(*) FILTER (WHERE churn = 'Yes') AS churned_customers,
    ROUND(100.0 * COUNT(*) FILTER (WHERE churn = 'Yes')
          / NULLIF(COUNT(*), 0), 2) AS churn_rate
FROM grouped
GROUP BY tenure_group
ORDER BY tenure_group;
