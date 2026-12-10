"""
evaluar.py — Pipeline de evaluación de AgentCheck.
Lee preguntas, pregunta al chatbot, llama al juez y guarda resultados.csv.
"""

import pandas as pd
import chatbot
import juez


def evaluar() -> None:
    # Leer preguntas y tabla de costes
    preguntas = pd.read_csv("datos/preguntas.csv")
    costes = pd.read_csv("datos/costes.csv", index_col="tipo_error")["coste_euros"].to_dict()

    filas = []
    for _, fila in preguntas.iterrows():
        id_pregunta = fila["id"]
        pregunta = fila["pregunta"]
        respuesta_correcta = fila["respuesta_correcta"]
        tipo_error = fila["tipo_error"]

        print(f"Evaluando pregunta {id_pregunta}...")

        try:
            respuesta_chatbot = chatbot.responder(pregunta)
            resultado = juez.juzgar(pregunta, respuesta_chatbot, respuesta_correcta)
        except Exception as exc:
            # Si falla algo inesperado fuera de chatbot/juez, registramos el error
            filas.append({
                "id": id_pregunta,
                "pregunta": pregunta,
                "respuesta_chatbot": "",
                "veredicto": "error",
                "motivo": str(exc)[:200],
                "confianza": 0.0,
                "revision_humana": "pendiente",
                "tipo_error": tipo_error,
                "coste_euros": 0,
            })
            continue

        veredicto = resultado["veredicto"]
        confianza = float(resultado.get("confianza", 0.0))

        # Coste: 0 si es correcta o error de API, si no buscar por tipo_error
        if veredicto in ("correcta", "error"):
            coste = 0
        else:
            coste = costes.get(tipo_error, 0)

        filas.append({
            "id": id_pregunta,
            "pregunta": pregunta,
            "respuesta_chatbot": respuesta_chatbot,
            "veredicto": veredicto,
            "motivo": resultado.get("motivo", ""),
            "confianza": confianza,
            "revision_humana": "" if confianza >= 0.7 else "pendiente",
            "tipo_error": tipo_error,
            "coste_euros": coste,
        })

    pd.DataFrame(filas).to_csv("datos/resultados.csv", index=False)
    print("Evaluación completada. Resultados guardados en datos/resultados.csv")


if __name__ == "__main__":
    evaluar()
