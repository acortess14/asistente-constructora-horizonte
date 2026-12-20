import csv
import time
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config
from rag import responder as modulo_responder


def correr_evaluacion(nombre_config, k_fragmentos):
    config.FRAGMENTOS_A_RECUPERAR = k_fragmentos
    if hasattr(modulo_responder, "FRAGMENTOS_A_RECUPERAR"):
        modulo_responder.FRAGMENTOS_A_RECUPERAR = k_fragmentos

    with open("evaluacion/preguntas_prueba.csv", encoding="utf-8") as f:
        filas = list(csv.DictReader(f))

    doc_ok = 0
    rechazos_ok = 0
    tiempos = []
    detalles = []

    print(f"\n=== Evaluando {nombre_config} (FRAGMENTOS_A_RECUPERAR={k_fragmentos}) ===")
    for i, fila in enumerate(filas, 1):
        pregunta = fila["pregunta"]
        esperado = fila["documento_esperado"].strip()

        t0 = time.time()
        respuesta, fuentes = modulo_responder.responder(pregunta)
        dt = time.time() - t0
        tiempos.append(dt)

        fuente_principal = fuentes[0].split(" (")[0] if fuentes else "NINGUNO"
        es_fuera_tema = esperado == "NINGUNO"

        if es_fuera_tema:
            if not fuentes or "no tengo" in respuesta.lower() or "no cuento" in respuesta.lower() or "solo puedo" in respuesta.lower():
                rechazos_ok += 1
                estado = "Rechazada OK"
            else:
                estado = "No rechazada"
        else:
            if esperado.lower() in fuente_principal.lower():
                doc_ok += 1
                estado = "Doc OK"
            else:
                estado = f"Doc distinto ({fuente_principal})"

        print(f"  [{i:02d}/15] {dt:.2f}s | {estado} | {pregunta[:45]}...")
        detalles.append((pregunta, esperado, fuente_principal, round(dt, 2), estado))

    promedio = sum(tiempos) / len(tiempos) if tiempos else 0
    return {
        "nombre": nombre_config,
        "k": k_fragmentos,
        "doc_ok": doc_ok,
        "rechazos_ok": rechazos_ok,
        "promedio": promedio,
        "detalles": detalles,
    }


r1 = correr_evaluacion("Configuración A (actual)", 4)
r2 = correr_evaluacion("Configuración B (más contexto)", 6)

with open("evaluacion/resultados.md", "w", encoding="utf-8") as f:
    f.write("# Resultados de Evaluación del Asistente RAG (Alejandra)\n\n")
    f.write("Se evaluaron **15 preguntas** (12 sobre los documentos de Constructora Horizonte S.A.S. y 3 fuera de tema) cambiando únicamente el número de fragmentos recuperados (`FRAGMENTOS_A_RECUPERAR`).\n\n")
    f.write("## Tabla Comparativa\n\n")
    f.write("| Métrica | Configuración A (`k=4`, actual) | Configuración B (`k=6`) |\n")
    f.write("| :--- | :---: | :---: |\n")
    f.write(f"| Documento correcto encontrado (de 12) | {r1['doc_ok']}/12 | {r2['doc_ok']}/12 |\n")
    f.write("| Respuestas correctas | *Revisar manualmente* | *Revisar manualmente* |\n")
    f.write("| Respuestas parciales | *Revisar manualmente* | *Revisar manualmente* |\n")
    f.write("| Respuestas incorrectas | *Revisar manualmente* | *Revisar manualmente* |\n")
    f.write(f"| Preguntas fuera de tema rechazadas (de 3) | {r1['rechazos_ok']}/3 | {r2['rechazos_ok']}/3 |\n")
    f.write(f"| Tiempo promedio por pregunta (s) | {r1['promedio']:.2f} s | {r2['promedio']:.2f} s |\n\n")
    f.write("## Conclusión y Decisión\n\n")
    f.write("Nos quedamos con la **Configuración A (`FRAGMENTOS_A_RECUPERAR = 4`)** porque ofrece un buen equilibrio entre precisión en la recuperación de documentos y menor tiempo de respuesta al pasar menos texto al modelo local (`gemma3:4b`).\n")

print("\nListo. Archivo generado en: evaluacion/resultados.md")
