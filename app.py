import streamlit as st
import pandas as pd
import os
from evaluar import evaluar

st.set_page_config(page_title="AgentCheck — La Huerta", page_icon="🌿", layout="wide")
st.title("🌿 AgentCheck — La Huerta")
st.caption("Herramienta de control de calidad para el chatbot del restaurante")

# ── Sección 1: Lanzar evaluación ──────────────────────────────────────────────
st.header("▶ Lanzar evaluación")
if st.button("Evaluar chatbot ahora"):
    with st.spinner("Evaluando 15 preguntas..."):
        try:
            evaluar()
            st.success("Evaluación completada. Consulta los resultados abajo.")
        except SystemExit as e:
            st.error(f"Falta una clave de API en .env: {e}")
        except Exception as e:
            st.error(f"Error durante la evaluación: {e}")

# ── Sección 2: Resultados ─────────────────────────────────────────────────────
st.header("📊 Resultados")
if not os.path.exists("datos/resultados.csv"):
    st.info("Lanza la evaluación primero para ver los resultados.")
else:
    df = pd.read_csv("datos/resultados.csv")

    def color_veredicto(val):
        colors = {
            "correcta":   "background-color: #d4edda",
            "incorrecta": "background-color: #fff3cd",
            "inventada":  "background-color: #f8d7da",
            "error":      "background-color: #e2e3e5",
        }
        return colors.get(val, "")

    styled = df.style.map(color_veredicto, subset=["veredicto"])
    st.dataframe(styled, use_container_width=True)

    col1, col2, col3 = st.columns(3)
    total  = len(df)
    fallos = len(df[df["veredicto"].isin(["incorrecta", "inventada"])])
    coste  = df["coste_euros"].sum()
    col1.metric("Total preguntas",  total)
    col2.metric("Fallos detectados", fallos)
    col3.metric("Coste total", f"{coste:.2f} €")

# ── Sección 3: Revisión humana ────────────────────────────────────────────────
st.header("🔍 Revisión humana")
if not os.path.exists("datos/resultados.csv"):
    st.info("No hay resultados que revisar.")
else:
    df = pd.read_csv("datos/resultados.csv")
    pendientes = df[df["revision_humana"] == "pendiente"]

    if pendientes.empty:
        st.success("No hay casos pendientes de revisión humana.")
    else:
        st.warning(f"{len(pendientes)} casos con confianza baja necesitan revisión.")

        for idx, row in pendientes.iterrows():
            with st.expander(f"Pregunta {row['id']}: {row['pregunta'][:60]}..."):
                st.text_area("Respuesta del chatbot:", value=str(row['respuesta_chatbot']), disabled=True, key=f"ta_{idx}")
                st.write(f"**Veredicto IA:** {row['veredicto']} (confianza: {row['confianza']:.2f})")
                st.write(f"**Motivo:** {row['motivo']}")

                opciones = ["correcta", "incorrecta", "inventada"]
                default  = opciones.index(row["veredicto"]) if row["veredicto"] in opciones else 0
                nueva = st.radio(
                    "Tu valoración:",
                    opciones,
                    key=f"radio_{idx}",
                    index=default,
                )

                if st.button("Guardar", key=f"btn_{idx}"):
                    df.at[idx, "veredicto"] = nueva
                    df.at[idx, "revision_humana"] = "revisada"
                    df.to_csv("datos/resultados.csv", index=False)
                    st.success(f"Guardado: pregunta {row['id']} → {nueva}")
                    st.rerun()
