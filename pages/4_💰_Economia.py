"""
pages/4_💰_Economia.py — Impacto económico de los errores del chatbot.
"""

import streamlit as st
from agentes import economico

st.set_page_config(page_title="Economía — AgentCheck", page_icon="💰", layout="wide")
st.title("💰 Impacto económico")

df, texto = economico.calcular()

if df.empty:
    st.info("Lanza la evaluación primero.")
else:
    st.metric("💶 Coste total estimado", f"{df['coste_total'].sum():.2f} €")
    st.bar_chart(df.set_index("tipo_error")["coste_total"])
    st.dataframe(df)
    st.markdown(texto)
