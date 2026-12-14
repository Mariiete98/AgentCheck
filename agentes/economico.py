"""
economico.py — Calcula el impacto económico de los errores del chatbot.
Agrupa resultados por tipo_error, cruza con costes y pide interpretación a Gemini.
"""

import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from openai import OpenAI

MODELO = "gemini-3-flash-preview"

load_dotenv()


def _cliente() -> OpenAI:
    return OpenAI(
        api_key=os.getenv("GEMINI_API_KEY"),
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    )


def calcular() -> tuple[pd.DataFrame, str]:
    """
    Devuelve (DataFrame con columnas tipo_error/num_fallos/coste_unitario/coste_total,
              texto de interpretación en markdown).
    """
    ruta_resultados = Path("datos/resultados.csv")
    if not ruta_resultados.exists():
        return (pd.DataFrame(), "Aún no hay resultados. Lanza la evaluación primero.")

    resultados = pd.read_csv(ruta_resultados)
    costes = pd.read_csv("datos/costes.csv")

    # Contar fallos por tipo_error (solo incorrecta/inventada)
    fallos = (
        resultados[resultados["veredicto"].isin(["incorrecta", "inventada"])]
        .groupby("tipo_error")
        .size()
        .reset_index(name="num_fallos")
    )

    df = fallos.merge(costes, on="tipo_error", how="left")
    df = df.rename(columns={"coste_euros": "coste_unitario"})
    df["coste_unitario"] = df["coste_unitario"].fillna(0.0)
    df["coste_total"] = df["num_fallos"] * df["coste_unitario"]
    df = df[["tipo_error", "num_fallos", "coste_unitario", "coste_total"]]

    total = df["coste_total"].sum()
    resumen = df.to_string(index=False)
    prompt = f"""Eres un consultor de calidad. Interpreta en un párrafo en markdown el impacto económico de estos errores de un chatbot de restaurante. Coste total: {total:.2f} €.

{resumen}

Explica qué tipos de error cuestan más y qué riesgo supone para el negocio."""

    try:
        resp = _cliente().chat.completions.create(
            model=MODELO,
            messages=[{"role": "user", "content": prompt}],
        )
        return (df, resp.choices[0].message.content)
    except Exception as exc:
        return (df, "No se pudo generar la interpretación económica.")
