import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()


def obtener_conexion():
    return psycopg2.connect(
        host=os.getenv("PG_HOST", "localhost"),
        port=os.getenv("PG_PORT", "5432"),
        dbname=os.getenv("PG_DB", "constructora_horizonte"),
        user=os.getenv("PG_USER", "postgres"),
        password=os.getenv("PG_PASSWORD", "admin123"),
    )


def guardar_conversacion(codigo_anonimo, pregunta, respuesta, documento_citado, distancia, respondida, segundos):
    conn = obtener_conexion()
    cur = conn.cursor()
    cur.execute(
        """
        INSERT INTO conversaciones
            (codigo_anonimo, pregunta, respuesta, documento_citado, distancia, respondida, segundos)
        VALUES (%s, %s, %s, %s, %s, %s, %s);
        """,
        (codigo_anonimo, pregunta, respuesta, documento_citado, distancia, respondida, segundos),
    )
    conn.commit()
    cur.close()
    conn.close()
