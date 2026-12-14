"""
analizador.py — Análisis DAFO del restaurante usando Gemini.
Compara con competidores si existe datos/competidores.csv.
"""

import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

MODELO = "gemini-3-flash-preview"

load_dotenv()


def _cliente() -> OpenAI:
    return OpenAI(
        api_key=os.getenv("GEMINI_API_KEY"),
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    )


def analizar() -> str:
    """Devuelve análisis DAFO en markdown."""
    conocimiento = Path("datos/conocimiento.md").read_text(encoding="utf-8")

    competidores_path = Path("datos/competidores.csv")
    if competidores_path.exists():
        competidores = competidores_path.read_text(encoding="utf-8")
        contexto_comp = f"\n\nCOMPETIDORES (CSV):\n{competidores}"
        instruccion_comp = " comparando con los competidores proporcionados"
    else:
        contexto_comp = ""
        instruccion_comp = ""

    prompt = f"""Eres un consultor de restauración. Analiza el restaurante siguiente{instruccion_comp} y genera un análisis DAFO en markdown con exactamente estas secciones: ## Fortalezas, ## Debilidades, ## Oportunidades, ## Amenazas. Sé concreto y usa los datos reales del restaurante.

RESTAURANTE:
{conocimiento}{contexto_comp}"""

    try:
        resp = _cliente().chat.completions.create(
            model=MODELO,
            messages=[{"role": "user", "content": prompt}],
        )
        return resp.choices[0].message.content
    except Exception as exc:
        return f"Error al generar el análisis: {exc}"
