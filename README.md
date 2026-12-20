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