
--SLA

SELECT 
    ROUND(SUM(CASE WHEN is_late = 0 THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) 
    AS sla_percentage
FROM shipments;

----------------------------------------------------------------------------

--Custo médio por transportadora

SELECT 
    carrier,
    AVG(freight_cost) AS avg_cost
FROM shipments
GROUP BY carrier
ORDER BY avg_cost DESC;

----------------------------------------------------------------------------

--Volume por mês

SELECT 
    strftime('%Y-%m', shipment_date) AS month,
    COUNT(*) AS total_shipments
FROM shipments
GROUP BY month
ORDER BY month;
