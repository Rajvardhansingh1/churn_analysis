use churn_analysis;

SELECT 
preferedordercat,
COUNT(*) AS total_customers,
SUM(churn) AS churned_customers,
ROUND(SUM(churn) / COUNT(*) * 100, 2) AS churn_rate_pct
from data_cleaned
group by preferedordercat
ORDER BY churn_rate_pct DESC;

SELECT
maritalstatus,
count(*) as total_customers,
sum(churn) as churned,
round(sum(churn)/count(*)*100,2) as churn_rate_pct
from data_cleaned
group by maritalstatus
order by churn_rate_pct desc;


select
satisfactionscore,
count(*) as total_customers,
sum(churn) as churned_customers,
round(sum(churn)/count(*)*100,2) as churn_rate_pct
from data_cleaned
group by satisfactionscore
order by satisfactionscore asc;

SELECT
  complain,
  COUNT(*) AS total_customers,
  SUM(churn) AS churned,
  ROUND(SUM(churn) / COUNT(*) * 100, 2) AS churn_rate_pct
FROM data_cleaned
GROUP BY complain;

SELECT
  churn,
  ROUND(AVG(cashbackamount), 2) AS avg_cashback,
  COUNT(*) AS customers
FROM data_cleaned
GROUP BY churn;

SELECT
  CASE
    WHEN daysincelastorder <= 30 THEN '0-30 days'
    WHEN daysincelastorder <= 60 THEN '31-60 days'
    WHEN daysincelastorder <= 90 THEN '61-90 days'
    ELSE '91+ days'
  END AS recency_bucket,
  COUNT(*) AS total_customers,
  SUM(churn) AS churned,
  ROUND(SUM(churn)/COUNT(*) * 100, 2) AS churn_rate_pct
FROM data_cleaned
GROUP BY recency_bucket
ORDER BY recency_bucket;

SELECT
  numberofdeviceregistered,
  COUNT(*) AS total_customers,
  SUM(churn) AS churned,
  ROUND(SUM(churn)/COUNT(*) * 100, 2) AS churn_rate_pct
FROM data_cleaned
GROUP BY numberofdeviceregistered
ORDER BY numberofdeviceregistered;

