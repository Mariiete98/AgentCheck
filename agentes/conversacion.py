"""
conversacion.py — Analiza las conversaciones guardadas del QA manual usando Gemini.
"""

import json
import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

MODELO = "gemini-3-flash-preview"

load_dotenv()

_MSG_VACIO = (
    "Todavía no hay conversaciones guardadas. "
    "Usa el modo manual del QA Tester para generar algunas."
)


def _cliente() -> OpenAI:
    return OpenAI(
        api_key=os.getenv("GEMINI_API_KEY"),
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    )


def analizar() -> str:
    """Devuelve análisis de patrones en las conversaciones en markdown."""
    ruta = Path("datos/conversaciones.json")
    if not ruta.exists():
        return _MSG_VACIO

    conversaciones = json.loads(ruta.read_text(encoding="utf-8"))
    if not conversaciones:
        return _MSG_VACIO

    texto = json.dumps(conversaciones, ensure_ascii=False, indent=2)
    prompt = f"""Analiza estas conversaciones de un chatbot de restaurante y detecta en markdown:
- **Preguntas frecuentes**: qué pregunta más la gente
- **Respuestas problemáticas**: respuestas incorrectas, confusas o incompletas
- **Temas sin cobertura**: preguntas que el chatbot no supo responder bien

CONVERSACIONES:
{texto}"""

    try:
        resp = _cliente().chat.completions.create(
            model=MODELO,
            messages=[{"role": "user", "content": prompt}],
        )
        return resp.choices[0].message.content
    except Exception as exc:
        return f"Error al analizar conversaciones: {exc}"
