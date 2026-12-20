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
        password=os.getenv("PG_PASSWORD", ""),
    )


def guardar_conversacion(chat_id, usuario, pregunta, respuesta, fuentes):
    """Guarda cada interacción del usuario con Alejandra en PostgreSQL."""
    fuentes_texto = ", ".join(fuentes) if fuentes else "ninguna"
    try:
        with obtener_conexion() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    """
                    INSERT INTO conversaciones (chat_id, usuario, pregunta, respuesta, fuentes)
                    VALUES (%s, %s, %s, %s, %s)
                    """,
                    (chat_id, usuario, pregunta, respuesta, fuentes_texto),
                )
            conn.commit()
    except Exception as e:
        print(f"Error al guardar en PostgreSQL: {e}")
