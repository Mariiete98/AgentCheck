"""
pages/5_📧_Informe.py — Genera un informe de texto y lo envía por email.
"""

import datetime
import os
import smtplib
from email.mime.text import MIMEText
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

from agentes import economico

load_dotenv()

st.set_page_config(page_title="Informe — AgentCheck", page_icon="📧", layout="wide")
st.title("📧 Informe y notificación")

DESTINATARIO = "tecnara.grupo07@gmail.com"


def generar_informe() -> str:
    """Devuelve el informe en texto plano. Lanza st.info y retorna '' si no hay datos."""
    df, _ = economico.calcular()
    if df.empty:
        return ""

    import pandas as pd

    ruta = Path("datos/resultados.csv")
    resultados = pd.read_csv(ruta)
    total_preguntas = len(resultados)
    fallos = resultados[resultados["veredicto"] != "correcta"]
    fallos_por_tipo = fallos.groupby("veredicto").size()
    coste_total = df["coste_total"].sum()

    lineas = [
        "INFORME DE CALIDAD — LA HUERTA",
        f"Fecha: {datetime.date.today().isoformat()}",
        "",
        f"Total de preguntas evaluadas: {total_preguntas}",
        "",
        "Fallos por tipo de veredicto:",
    ]
    for veredicto, cantidad in fallos_por_tipo.items():
        lineas.append(f"  - {veredicto}: {cantidad}")

    lineas += [
        "",
        f"Coste total estimado: {coste_total:.2f} EUR",
    ]
    return "\n".join(lineas)


def enviar_email(cuerpo: str) -> None:
    """Envía el informe por email usando Gmail SMTP SSL."""
    usuario = os.environ.get("GMAIL_USER")
    contrasena = os.environ.get("GMAIL_APP_PASSWORD")
    if not usuario or not contrasena:
        raise ValueError("Faltan GMAIL_USER o GMAIL_APP_PASSWORD en .env")

    asunto = f"[AgentCheck] Informe La Huerta — {datetime.date.today().isoformat()}"
    msg = MIMEText(cuerpo, "plain", "utf-8")
    msg["Subject"] = asunto
    msg["From"] = usuario
    msg["To"] = DESTINATARIO

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(usuario, contrasena)
        smtp.sendmail(usuario, DESTINATARIO, msg.as_string())


# --- UI ---

if st.button("📋 Generar informe"):
    informe = generar_informe()
    if not informe:
        st.info("Lanza la evaluación primero para generar el informe.")
    else:
        st.session_state["informe"] = informe

if "informe" in st.session_state:
    st.text_area("Vista previa", st.session_state["informe"], height=300, disabled=True)
    st.warning("⚠️ Se enviará a tecnara.grupo07@gmail.com. Esta acción no se puede deshacer.")

    if st.button("📤 Enviar email"):
        try:
            enviar_email(st.session_state["informe"])
            st.success("Email enviado.")
        except ValueError:
            st.error("Configura GMAIL_USER y GMAIL_APP_PASSWORD en .env — instrucciones en .env.example")
        except Exception as e:
            st.error(f"Error al enviar: {e}")
