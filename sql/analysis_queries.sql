SELECT COUNT(*) AS total_jobs
FROM placement_data;
SELECT location,
       COUNT(*) AS jobs
FROM placement_data
GROUP BY location
ORDER BY jobs DESC
LIMIT 10;


SELECT industry,
       COUNT(*) AS jobs
FROM placement_data
GROUP BY industry
ORDER BY jobs DESC
LIMIT 10;


SELECT role,
       ROUND(AVG(salary),2) AS avg_salary
FROM placement_data
GROUP BY role
ORDER BY avg_salary DESC;


SELECT
SUM(python) AS python_jobs,
SUM(sql) AS sql_jobs,
SUM(tableau) AS tableau_jobs,
SUM(excel) AS excel_jobs,
SUM("power bi") AS power_bi_jobs
FROM placement_data;
