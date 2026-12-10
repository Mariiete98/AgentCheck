"""
pages/3_💬_Conversacion.py — Análisis de patrones en conversaciones del QA manual.
"""

import streamlit as st
from agentes import conversacion

st.set_page_config(page_title="Conversación — AgentCheck", page_icon="💬", layout="wide")
st.title("💬 Análisis de conversación")

if st.button("🔍 Analizar conversaciones"):
    with st.spinner("Analizando conversaciones..."):
        resultado = conversacion.analizar()
    if resultado.startswith("Todavía no hay"):
        st.info(resultado)
    else:
        st.markdown(resultado)
