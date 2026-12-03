-- NEW READ-ONLY VALIDATION QUERY. Expected values are for the documented CSV.
SELECT
    COUNT(*) AS total_rows, -- 7032
    COUNT(DISTINCT customer_id) AS distinct_customer_ids, -- 7032
    COUNT(*) FILTER (WHERE customer_id IS NULL) AS null_customer_ids, -- 0
    COUNT(*) FILTER (WHERE total_charges IS NULL) AS null_total_charges, -- 0
    COUNT(*) FILTER (WHERE monthly_charges IS NULL) AS null_monthly_charges, -- 0
    COUNT(*) FILTER (WHERE churn IS NULL OR churn NOT IN ('Yes', 'No'))
        AS invalid_churn_labels, -- 0
    COUNT(*) FILTER (WHERE tenure IS NULL OR tenure < 0 OR tenure > 72)
        AS invalid_tenure, -- 0
    MIN(tenure) AS min_tenure, -- 1
    MAX(tenure) AS max_tenure -- 72
FROM churn.telco_customers;
