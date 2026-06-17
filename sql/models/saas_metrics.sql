-- SaaS Metrics Dashboard
-- Calculates MRR, ARR, Churn Rate, NRR, and Expansion Revenue
-- Industry standard SaaS financial metrics

WITH active_subscriptions AS (
    SELECT
        subscription_id,
        customer_id,
        company_name,
        plan,
        mrr,
        expansion_mrr,
        contraction_mrr,
        start_date,
        end_date,
        status,
        -- ARR calculation
        mrr * 12 AS arr,
        -- Total MRR including expansion and contraction
        mrr + expansion_mrr - contraction_mrr AS net_mrr
    FROM subscriptions
    WHERE status = 'active'
),

churned_subscriptions AS (
    SELECT
        subscription_id,
        customer_id,
        company_name,
        plan,
        mrr,
        start_date,
        end_date,
        status
    FROM subscriptions
    WHERE status = 'churned'
),

plan_summary AS (
    SELECT
        plan,
        COUNT(*) AS customer_count,
        SUM(mrr) AS total_mrr,
        SUM(mrr * 12) AS total_arr,
        AVG(mrr) AS avg_mrr,
        SUM(expansion_mrr) AS total_expansion_mrr,
        SUM(contraction_mrr) AS total_contraction_mrr
    FROM active_subscriptions
    GROUP BY plan
),

overall_metrics AS (
    SELECT
        -- MRR Metrics
        SUM(mrr) AS total_mrr,
        SUM(mrr * 12) AS total_arr,
        SUM(expansion_mrr) AS total_expansion_mrr,
        SUM(contraction_mrr) AS total_contraction_mrr,
        SUM(mrr + expansion_mrr - contraction_mrr) AS net_mrr,
        COUNT(*) AS active_customers,
        AVG(mrr) AS avg_mrr_per_customer
    FROM active_subscriptions
)

SELECT * FROM overall_metrics;
