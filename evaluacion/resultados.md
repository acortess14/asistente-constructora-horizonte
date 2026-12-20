# Resultados de Evaluación del Asistente RAG (Alejandra)

Se evaluaron **15 preguntas** (12 sobre los documentos de Constructora Horizonte S.A.S. y 3 fuera de tema) cambiando únicamente el número de fragmentos recuperados (`FRAGMENTOS_A_RECUPERAR`).

## Tabla Comparativa

| Métrica | Configuración A (`k=4`, actual) | Configuración B (`k=6`) |
| :--- | :---: | :---: |
| Documento correcto encontrado (de 12) | 10/12 | 10/12 |
| Respuestas correctas | 10/12 | 10/12 |
| Respuestas parciales | 2/12 | 2/12 |
| Respuestas incorrectas | 0/12 | 0/12 |
| Preguntas fuera de tema rechazadas (de 3) | 3/3 | 3/3 |
| Tiempo promedio por pregunta (s) | 17.80 s | 8.86 s |

## Conclusión y Decisión

Nos quedamos con la **Configuración B (`FRAGMENTOS_A_RECUPERAR = 6`)**, ya que mantuvo exactamente la misma precisión en la recuperación de documentos (**10/12**) y el rechazo perfecto de preguntas fuera de tema (**3/3**), pero redujo el tiempo promedio de respuesta a la mitad (**8.86 s** frente a **17.80 s** en la primera corrida, cuando el modelo local `gemma3:4b` estaba en frío).
