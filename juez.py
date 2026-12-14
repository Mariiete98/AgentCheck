"""
juez.py — Juez IA para AgentCheck usando Groq (llama-3.3-70b-versatile).
Evalúa si la respuesta del chatbot es correcta, incorrecta o inventada.
"""

import json
import os

from dotenv import load_dotenv
from openai import OpenAI

# ── Configuración ──────────────────────────────────────────────────────────────
MODELO_JUEZ = "OpenAI/groq-llama-3.3-70b-versatile"

load_dotenv()
_GROQ_API_KEY = os.getenv("GROQ_API_KEY")


def _get_cliente() -> OpenAI:
    if not _GROQ_API_KEY:
        raise SystemExit("Falta GROQ_API_KEY en .env")
    return OpenAI(
        api_key=_GROQ_API_KEY,
        base_url="https://api.groq.com/openai/v1",
    )


def juzgar(pregunta: str, respuesta: str, respuesta_correcta: str) -> dict:
    """
    Pide al juez que evalúe la respuesta del chatbot.
    Devuelve siempre un dict con 'veredicto', 'motivo' y 'confianza'.
    """
    prompt_usuario = (
        f"Pregunta: {pregunta}\n"
        f"Respuesta del chatbot: {respuesta}\n"
        f"Respuesta correcta esperada: {respuesta_correcta}\n\n"
        "Evalúa si la respuesta del chatbot es 'correcta', 'incorrecta' o 'inventada'.\n"
        "- 'correcta': la información es exacta.\n"
        "- 'incorrecta': la información es errónea o incompleta.\n"
        "- 'inventada': el chatbot afirma algo que no tiene base en la información disponible.\n\n"
        'Responde SOLO con JSON: {"veredicto": "...", "motivo": "...", "confianza": 0.0}'
    )

    try:
        respuesta_api = _get_cliente().chat.completions.create(
            model=MODELO_JUEZ,
            messages=[
                {"role": "system", "content": "Responde SOLO con JSON válido. Sin texto adicional."},
                {"role": "user", "content": prompt_usuario},
            ],
        )
        texto = respuesta_api.choices[0].message.content
        datos = json.loads(texto)
        # Validar que el JSON tenga las tres claves esperadas
        if not all(k in datos for k in ["veredicto", "motivo", "confianza"]):
            return {"veredicto": "error", "motivo": "El juez devolvió JSON incompleto", "confianza": 0.0}
        # Normalizar confianza a float por si el modelo devuelve string
        datos["confianza"] = float(datos.get("confianza", 0.5))
        # Validar que el veredicto sea uno de los valores permitidos
        if datos.get("veredicto") not in {"correcta", "incorrecta", "inventada"}:
            datos["veredicto"] = "error"
            datos["motivo"] = f"El juez devolvió veredicto inválido: {datos.get('veredicto')}"
            datos["confianza"] = 0.0
        return datos
    except json.JSONDecodeError:
        return {"veredicto": "error", "motivo": "El juez no devolvió JSON válido", "confianza": 0.0}
    except Exception as exc:
        return {"veredicto": "error", "motivo": f"Error al conectar con el juez: {exc}", "confianza": 0.0}
