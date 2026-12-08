-- SQLite sorguları. Tablo: customers (data/processed/cleaned_data.csv'den üretilir).
-- Kullanım: notebooks/05_sql_analysis.ipynb

-- 1) Sözleşme tipine göre churn oranı
SELECT contract,
       COUNT(*) AS n,
       ROUND(AVG(churn_flag) * 100, 1) AS churn_rate_pct
FROM customers
GROUP BY contract
ORDER BY churn_rate_pct DESC;

-- 2) Müşteri süresine göre churn oranı
SELECT CASE
           WHEN tenure_months <= 12 THEN '0-12 mo'
           WHEN tenure_months <= 24 THEN '13-24 mo'
           WHEN tenure_months <= 48 THEN '25-48 mo'
           ELSE '49-72 mo'
       END AS tenure_group,
       COUNT(*) AS n,
       ROUND(AVG(churn_flag) * 100, 1) AS churn_rate_pct
FROM customers
GROUP BY tenure_group
ORDER BY MIN(tenure_months);

-- 3) Genel ortalamanın üstünde churn gösteren büyük segmentler (n >= 300)
SELECT contract,
       internet_service,
       COUNT(*) AS n,
       ROUND(AVG(churn_flag) * 100, 1) AS churn_rate_pct
FROM customers
GROUP BY contract, internet_service
HAVING COUNT(*) >= 300
   AND AVG(churn_flag) > (SELECT AVG(churn_flag) FROM customers)
ORDER BY churn_rate_pct DESC;