import ollama
from pathlib import Path

ruta_imagen = Path("documentos/Anexo_Escaneado_Referidos.png")

respuesta = ollama.chat(
    model="gemma3:4b",
    messages=[
        {
            "role": "user",
            "content": "Transcribe exactamente todo el texto visible en esta imagen, sin inventar nada ni agregar comentarios.",
            "images": [str(ruta_imagen)],
        }
    ],
)

texto = respuesta["message"]["content"]
print("=== TEXTO EXTRAÍDO POR GEMMA3:4B ===")
print(texto)

salida = ruta_imagen.with_suffix(".txt")
salida.write_text(texto, encoding="utf-8")
print(f"\nGuardado en: {salida}")