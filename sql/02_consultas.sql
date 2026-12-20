-- 1. ¿Qué documentos se citan más?
SELECT documento_citado, COUNT(*) AS total_citas
FROM conversaciones
WHERE documento_citado IS NOT NULL AND documento_citado <> ''
GROUP BY documento_citado
ORDER BY total_citas DESC;

-- 2. ¿Qué porcentaje de preguntas quedó sin respuesta cada día?
SELECT
    DATE(fecha_hora) AS dia,
    COUNT(*) AS total_preguntas,
    SUM(CASE WHEN respondida = FALSE THEN 1 ELSE 0 END) AS sin_respuesta,
    ROUND(100.0 * SUM(CASE WHEN respondida = FALSE THEN 1 ELSE 0 END) / COUNT(*), 2) AS porcentaje_sin_respuesta
FROM conversaciones
GROUP BY DATE(fecha_hora)
ORDER BY dia DESC;

-- 3. ¿Cuáles preguntas quedaron sin respuesta?
SELECT fecha_hora, codigo_anonimo, pregunta, distancia
FROM conversaciones
WHERE respondida = FALSE
ORDER BY fecha_hora DESC;
