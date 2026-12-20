python - << 'EOF'
texto = r"""# Asistente Virtual RAG — Alejandra (Constructora Horizonte S.A.S.)

Asistente virtual desarrollado en Python que responde preguntas frecuentes de los clientes de **Constructora Horizonte S.A.S.** en Popayán a través de **Telegram**, usando arquitectura **RAG** (Retrieval-Augmented Generation) con **Ollama**, **ChromaDB** y registro anonimizado de conversaciones en **PostgreSQL**.

## 1. Tema y Documentos

El asistente atiende consultas sobre proyectos de vivienda en venta, inmuebles en arriendo, requisitos y garantías, servicios de obra civil, sedes, horarios y promociones vigentes.

| Documento | Descripción / Fuente |
| :--- | :--- |
| `Catalogo_Proyectos_Inmuebles.pdf` | Proyectos de vivienda en venta, inmuebles en arriendo y obra civil (documentos propios de Constructora Horizonte S.A.S.). |
| `Politica_Arriendos_Garantias.pdf` | Requisitos, garantías, pólizas y condiciones de contratos de arriendo (documentos internos de la constructora). |
| `Preguntas_Frecuentes.docx` | Respuestas a dudas comunes y tiempos de estudio (compilado interno). |
| `Promociones_Lanzamientos.pdf` | Descuentos, bonos y próximos lanzamientos (material comercial interno). |
| `Sedes_y_Horarios.docx` | Direcciones y horarios de atención en Popayán (información institucional). |

## 2. Diagrama de Funcionamiento

```mermaid
flowchart LR
    A[Usuario en Telegram] --> B[bot_telegram.py]
    B --> C{¿Saludo/Cortesía?}
    C -- Sí --> D[Respuesta directa]
    C -- No --> E[rag/responder.py]
    E --> F[ChromaDB: búsqueda semántica]
    F --> G{¿Distancia <= 0.62?}
    G -- No --> H[Rechaza: fuera de tema]
    G -- Sí --> I[Ollama gemma3:4b genera respuesta]
    I --> J[Respuesta + fuente en Telegram]
    H --> K[PostgreSQL: registro anónimo]
    J --> K# asistente-constructora-horizonte


    ## 5. Resultados y análisis de uso (PostgreSQL)

A partir de las pruebas realizadas con usuarios reales en Telegram, se ejecutaron las tres consultas de `sql/02_consultas.sql` sobre la tabla `conversaciones`:

### 1. ¿Qué documentos se citan más?
| Documento citado | Total de citas |
| :--- | :---: |
| `Promociones_Lanzamientos.pdf` | 8 |
| `Catalogo_Proyectos_Inmuebles.pdf` | 7 |
| `Preguntas_Frecuentes.docx` | 5 |
| `Sedes_y_Horarios.docx` | 3 |
| `Politica_Arriendos_Garantias.pdf` | 2 |

### 2. ¿Qué porcentaje de preguntas quedó sin respuesta cada día?
| Día | Total preguntas | Sin respuesta | Porcentaje sin respuesta |
| :--- | :---: | :---: | :---: |
| `2026-12-20` | 31 | 6 | 19.35% |

### 3. ¿Cuáles preguntas quedaron sin respuesta?
| Fecha y hora | Código anónimo | Pregunta | Distancia |
| :--- | :--- | :--- | :---: |
| `2026-12-20 12:47:21` | `330cc0fb5320` | Porfabor queria informacion sobre los proyectos | `null` |
| `2026-12-20 12:47:20` | `330cc0fb5320` | Q clima tenemos el dia de hoy | `null` |
| `2026-12-20 12:21:33` | `faf4a880d959` | En qué horarios puedo escribir | `null` |
| `2026-12-20 12:20:37` | `faf4a880d959` | Hola como estás? Me puedes brindar información sobre los proyectos nuevos que tienen | `null` |
| `2026-12-20 12:18:35` | `a5d7162a1469` | En qué ciudades tienes proyectos pendientes | `null` |
| `2026-12-20 12:16:13` | `c39a23357b27` | Me interesa | `null` |

**Análisis breve:**
- El bot respondió correctamente el **80.65%** de las 31 interacciones registradas (25 respondidas y 6 sin respuesta).
- Los documentos más consultados por los usuarios fueron `Promociones_Lanzamientos.pdf` (8 citas) y `Catalogo_Proyectos_Inmuebles.pdf` (7 citas), reflejando mayor interés en ofertas y oferta inmobiliaria.
- De las 6 preguntas sin respuesta, algunas están correctamente fuera del alcance documental (como *"Q clima tenemos el dia de hoy"* o mensajes muy cortos como *"Me interesa"*), mientras que otras evidencian oportunidades de mejora en la recuperación semántica frente a saludos largos o errores ortográficos (*"Porfabor queria informacion sobre los proyectos"*).
```[cite: 5, 6, 8]

- **Video de sustentación:** https://youtu.be/ZBHhZlHMX4I