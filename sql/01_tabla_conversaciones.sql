-- Tabla de conversaciones anonimizada para el asistente Alejandra
DROP TABLE IF EXISTS conversaciones;

CREATE TABLE conversaciones (
    id SERIAL PRIMARY KEY,
    fecha_hora TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    codigo_anonimo VARCHAR(16) NOT NULL,
    pregunta TEXT NOT NULL,
    respuesta TEXT NOT NULL,
    documento_citado VARCHAR(255),
    distancia NUMERIC(5, 4),
    respondida BOOLEAN NOT NULL,
    segundos NUMERIC(6, 2) NOT NULL
);
