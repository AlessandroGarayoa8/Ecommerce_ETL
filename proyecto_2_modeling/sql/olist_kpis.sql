-- Pregunta de negocio: ¿Cuánto cae la calificación promedio (review_score) cuando una orden entregada (order_status = 'delivered') llega después de su fecha estimada (order_delivered_customer_date > order_estimated_delivery_date), frente a las que llegan a tiempo?
WITH entregas_evaluadas AS (SELECT
    o.order_id,
    r.review_score,
    CASE
        WHEN o.order_delivered_customer_date > o.order_estimated_delivery_date THEN 'Retrasada'
        ELSE 'A tiempo'
    END AS estado_entrega,
    EXTRACT(EPOCH FROM (o.order_delivered_customer_date - o.order_estimated_delivery_date)) / 86400.00 AS dias_diferencia
    FROM Orders o
    INNER JOIN Reviews r
        ON o.order_id = r.order_id
    WHERE o.order_status = 'delivered'
    AND o.order_delivered_customer_date IS NOT NULL
    AND o.order_estimated_delivery_date IS NOT NULL
)
SELECT
    estado_entrega,
    COUNT(DISTINCT order_id) AS total_ordenes,
    ROUND(AVG(review_score), 2) AS promedio_calificacion,
    ROUND(AVG(dias_diferencia):: NUMERIC, 1) AS promedio_dias_diferencia
FROM entregas_evaluadas
GROUP BY estado_entrega
ORDER BY promedio_calificacion DESC;