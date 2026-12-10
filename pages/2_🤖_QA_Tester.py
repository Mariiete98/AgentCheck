"""
pages/2_🤖_QA_Tester.py — QA Tester: evaluación automática y chat manual con el chatbot.
"""

import os
import json
from datetime import datetime

import streamlit as st
import pandas as pd

import chatbot
from evaluar import evaluar

st.set_page_config(page_title="QA Tester — AgentCheck", page_icon="🤖", layout="wide")
st.title("🤖 QA Tester")

modo = st.radio("Modo", ["Automático", "Manual"], horizontal=True)

# ── Modo Automático ────────────────────────────────────────────────────────────
if modo == "Automático":
    if st.button("▶ Lanzar evaluación completa"):
        with st.spinner("Evaluando todas las preguntas..."):
            try:
                evaluar()
                st.success("Evaluación completada.")
            except SystemExit as e:
                st.error(f"Falta una clave de API en .env: {e}")
            except Exception as e:
                st.error(f"Error durante la evaluación: {e}")

    if os.path.exists("datos/resultados.csv"):
        st.subheader("Resultados")
        st.dataframe(pd.read_csv("datos/resultados.csv"), use_container_width=True)
    else:
        st.info("Lanza la evaluación primero para ver los resultados.")

# ── Modo Manual ────────────────────────────────────────────────────────────────
else:
    if "messages" not in st.session_state:
        st.session_state["messages"] = []

    # Mostrar historial
    for msg in st.session_state["messages"]:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

    # Entrada de nueva pregunta
    pregunta = st.chat_input("Escribe una pregunta al chatbot...")
    if pregunta:
        # Mostrar y guardar mensaje del usuario
        with st.chat_message("user"):
            st.write(pregunta)
        st.session_state["messages"].append({"role": "user", "content": pregunta})

        # Obtener respuesta del chatbot
        try:
            respuesta = chatbot.responder(pregunta)
        except Exception as e:
            st.error(f"Error al conectar con el chatbot: {e}")
            respuesta = None

        if respuesta is not None:
            with st.chat_message("assistant"):
                st.write(respuesta)
            st.session_state["messages"].append({"role": "assistant", "content": respuesta})

            # Guardar turno en datos/conversaciones.json (append al array)
            ruta_json = "datos/conversaciones.json"
            if os.path.exists(ruta_json):
                with open(ruta_json, encoding="utf-8") as f:
                    conversaciones = json.load(f)
            else:
                conversaciones = []

            conversaciones.append({
                "pregunta": pregunta,
                "respuesta": respuesta,
                "timestamp": datetime.now().isoformat(),
            })

            with open(ruta_json, "w", encoding="utf-8") as f:
                json.dump(conversaciones, f, ensure_ascii=False, indent=2)

    # Botón para limpiar el historial de chat (solo session_state, no el JSON)
    if st.session_state["messages"]:
        if st.button("Limpiar historial de chat"):
            st.session_state["messages"] = []
            st.rerun()
