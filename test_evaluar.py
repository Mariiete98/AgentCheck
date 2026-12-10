"""
test_evaluar.py — Verifica que evaluar.py existe, es importable y que
resultados.csv tiene las columnas correctas si ya existe.
"""

import pandas as pd
import os

# Comprobación de import y callable
import evaluar
assert callable(evaluar.evaluar), "evaluar() no es callable"
print("evaluar.py import OK")

# Comprobación de columnas (solo si el CSV ya existe)
COLS = {"id", "pregunta", "respuesta_chatbot", "veredicto", "motivo", "confianza", "revision_humana", "coste_euros"}
if os.path.exists("datos/resultados.csv"):
    df = pd.read_csv("datos/resultados.csv")
    assert COLS.issubset(df.columns), f"Faltan columnas: {COLS - set(df.columns)}"
    print(f"resultados.csv OK: {len(df)} filas")
else:
    print("resultados.csv aún no existe (ejecuta evaluar.py primero)")
