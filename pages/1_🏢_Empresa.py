"""
pages/1_🏢_Empresa.py — Análisis de empresa: DAFO del restaurante y tabla de competidores.
"""

import os
import streamlit as st
import pandas as pd
from agentes import analizador

st.set_page_config(page_title="Empresa — AgentCheck", page_icon="🏢", layout="wide")
st.title("🏢 Análisis de empresa")

col_izq, col_der = st.columns(2)

with col_izq:
    st.subheader("El restaurante")
    if "analisis_dafo" not in st.session_state:
        with st.spinner("Generando análisis DAFO..."):
            st.session_state["analisis_dafo"] = analizador.analizar()
    if st.button("🔄 Regenerar análisis"):
        with st.spinner("Regenerando análisis DAFO..."):
            st.session_state["analisis_dafo"] = analizador.analizar()
    st.markdown(st.session_state["analisis_dafo"])

with col_der:
    if os.path.exists("datos/competidores.csv"):
        st.subheader("Competidores")
        df_comp = pd.read_csv("datos/competidores.csv")
        st.dataframe(df_comp, use_container_width=True)
