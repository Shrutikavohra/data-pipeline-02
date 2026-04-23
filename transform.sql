DROP TABLE IF EXISTS dim_users;
CREATE TABLE dim_users AS
SELECT DISTINCT user_id, email, country, created_at
FROM raw_users
WHERE user_id IS NOT NULL;

DROP TABLE IF EXISTS dim_accounts;
CREATE TABLE dim_accounts AS
SELECT DISTINCT account_id, user_id, plan_name, status
FROM raw_accounts;

DROP TABLE IF EXISTS fact_events;
CREATE TABLE fact_events AS
SELECT DISTINCT
    event_id,
    user_id,
    event_type,
    CASE 
        WHEN event_time ~ '^\d{4}-\d{2}-\d{2}'
        THEN event_time::timestamp
        ELSE NULL
    END AS event_time
FROM raw_events
WHERE user_id IS NOT NULL
  AND event_type IN ('click', 'view');

DROP TABLE IF EXISTS fact_payments;
CREATE TABLE fact_payments AS
SELECT * FROM raw_payments;

DROP TABLE IF EXISTS agg_daily_product_usage;
CREATE TABLE agg_daily_product_usage AS
SELECT
    DATE(event_time) AS day,
    COUNT(*) AS total_events
FROM fact_events
WHERE event_time IS NOT NULL
GROUP BY day;