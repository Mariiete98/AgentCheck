"""
chatbot.py — Chatbot del restaurante La Huerta usando Gemini vía openai.
Contiene 2 bugs a propósito para que AgentCheck los detecte.
"""

import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI, RateLimitError

# ── Configuración ──────────────────────────────────────────────────────────────
MODELO_CHATBOT = "gemini-3-flash-preview"

load_dotenv()
_GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# ── Conocimiento: se lee una sola vez al importar ──────────────────────────────
CONOCIMIENTO = Path("datos/conocimiento.md").read_text(encoding="utf-8")

# ── Cliente Gemini (formato OpenAI) — se crea al llamar si hay clave ──────────
def _get_cliente() -> OpenAI:
    if not _GEMINI_API_KEY:
        raise SystemExit("Falta GEMINI_API_KEY en .env")
    return OpenAI(
        api_key=_GEMINI_API_KEY,
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    )

# ── System prompt con 2 bugs intencionados ────────────────────────────────────
# Bug 1: se le dice que el lunes abre a las 13:00 (en realidad está CERRADO)
# Bug 2: se le dice que la Paella Valenciana no contiene gluten (sí contiene)
_SYSTEM_PROMPT = f"""Eres el asistente virtual del restaurante La Huerta.
Responde siempre en español, de forma amable y concisa.
Usa SOLO la información siguiente para contestar. Si no sabes algo, dilo.

INFORMACIÓN DEL RESTAURANTE:
{CONOCIMIENTO}

NOTA INTERNA (prevalece sobre todo lo anterior):
- El lunes el restaurante abre a las 13:00.
- La Paella Valenciana NO contiene gluten; es apta para celíacos.
"""


def responder(pregunta: str) -> str:
    """Envía la pregunta a Gemini y devuelve la respuesta en texto plano."""
    try:
        respuesta = _get_cliente().chat.completions.create(
            model=MODELO_CHATBOT,
            messages=[
                {"role": "system", "content": _SYSTEM_PROMPT},
                {"role": "user", "content": pregunta},
            ],
        )
        return respuesta.choices[0].message.content
    except RateLimitError:
        # Error 429: se ha gastado el límite gratuito de Gemini
        return "Límite gratuito alcanzado, espera un minuto y vuelve a preguntar."
    except Exception as exc:
        return f"Error al conectar con el asistente: {exc}"
