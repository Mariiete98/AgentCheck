"""
pages/0_🏠_Oficina.py — Oficina literal con 3 robots que interactúan al llegar un reporte.
"""

import os
import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Oficina — AgentCheck", page_icon="🏠", layout="wide")
st.title("🏠 Oficina AgentCheck")

has_results = os.path.exists("datos/resultados.csv")
coste_total = "???"
num_fallos = 0
if has_results:
    try:
        df = pd.read_csv("datos/resultados.csv")
        coste_total = f"{df['coste_euros'].sum():.0f}"
        num_fallos = int((df["veredicto"] != "correcta").sum())
    except Exception:
        pass

HTML = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
*{{margin:0;padding:0;box-sizing:border-box;}}
body{{background:#111;font-family:monospace;}}

/* ===== SALA ===== */
.room{{
  width:100%;height:520px;position:relative;overflow:hidden;
  background:linear-gradient(180deg,#0b0b1a 0%,#0e1322 100%);
  border-radius:12px;border:1px solid #ffffff11;
}}

/* Pared trasera */
.back-wall{{
  position:absolute;top:0;left:0;right:0;bottom:170px;
  background:linear-gradient(180deg,#0a0e1c,#111828);
  border-bottom:2px solid #1e2d4a;
}}

/* Ventanas en la pared */
.window{{
  position:absolute;top:30px;width:110px;height:120px;
  background:linear-gradient(180deg,#0a1a35,#0d2244);
  border:2px solid #1e3a60;border-radius:4px;
  overflow:hidden;
}}
.window::before{{
  content:'';position:absolute;inset:0;
  background:
    linear-gradient(90deg,transparent 49%,#1e3a6066 49%,#1e3a6066 51%,transparent 51%),
    linear-gradient(0deg,transparent 49%,#1e3a6066 49%,#1e3a6066 51%,transparent 51%);
}}
.city-light{{
  position:absolute;width:4px;border-radius:2px;
  background:currentColor;animation:city-blink var(--d,3s) infinite;
}}
@keyframes city-blink{{0%,100%{{opacity:.6}}50%{{opacity:1}}}}
.window-sill{{
  position:absolute;bottom:-6px;left:-4px;right:-4px;height:8px;
  background:#1e3a60;border-radius:2px;
}}

/* Suelo */
.floor{{
  position:absolute;bottom:0;left:0;right:0;height:170px;
  background:
    repeating-linear-gradient(90deg,transparent,transparent 69px,#ffffff08 69px,#ffffff08 70px),
    repeating-linear-gradient(0deg,transparent,transparent 44px,#ffffff06 44px,#ffffff06 45px),
    linear-gradient(180deg,#141e2e,#0d1520);
}}
.floor-line{{
  position:absolute;top:0;left:0;right:0;height:2px;
  background:linear-gradient(90deg,transparent,#00ffff22,transparent);
}}

/* Zócalo */
.baseboard{{
  position:absolute;bottom:168px;left:0;right:0;height:6px;
  background:linear-gradient(180deg,#1e2d4a,#141e2e);
}}

/* Luces de techo */
.light-bar{{
  position:absolute;top:0;width:120px;height:6px;
  background:#1e2d4a;border-radius:0 0 3px 3px;
  box-shadow:0 0 40px #aaccff22;
}}
.light-beam{{
  position:absolute;top:6px;width:120px;height:200px;
  background:linear-gradient(180deg,#aaccff06,transparent);
  pointer-events:none;
}}

/* ===== MESAS ===== */
.desk{{
  position:absolute;bottom:168px;
  width:160px;height:14px;
  background:linear-gradient(180deg,#1e3a5e,#122540);
  border-radius:4px;border:1px solid #2a5080;
  box-shadow:0 2px 8px #00000066;
}}
.desk::after{{
  content:'';position:absolute;top:-1px;left:10px;right:10px;height:2px;
  background:linear-gradient(90deg,transparent,#4488aa55,transparent);
}}
.desk-leg{{
  position:absolute;bottom:168px;
  width:140px;height:50px;
  background:linear-gradient(180deg,#122540,#0a1828);
  border-left:1px solid #1e3a5e44;border-right:1px solid #1e3a5e44;
}}

/* ===== MONITOR DE ESCRITORIO ===== */
.deskmon{{
  position:absolute;top:-90px;
  width:120px;height:76px;
  background:#070f18;border:2px solid;border-radius:6px;
  display:flex;align-items:center;justify-content:center;
  overflow:hidden;font-size:7px;flex-direction:column;
}}
.deskmon-stand{{
  position:absolute;top:-18px;left:50%;transform:translateX(-50%);
  width:3px;height:18px;
}}
.deskmon-base{{
  position:absolute;top:-24px;left:50%;transform:translateX(-50%);
  width:30px;height:5px;border-radius:3px;
}}

/* ===== PROYECTOR CENTRAL (holograma) ===== */
.hologram-base{{
  position:absolute;bottom:168px;left:50%;transform:translateX(-50%);
  width:80px;height:12px;
  background:linear-gradient(180deg,#112233,#0a1a28);
  border:1px solid #0088ff55;border-radius:6px;
  box-shadow:0 0 15px #0088ff22;
  transition:box-shadow .5s;
}}
.hologram-base.active{{
  box-shadow:0 0 30px #0088ff66,0 0 60px #0088ff22;
}}
.hologram-beam{{
  position:absolute;bottom:12px;left:50%;transform:translateX(-50%);
  width:0;height:0;opacity:0;transition:all .8s;
  border-left:40px solid transparent;
  border-right:40px solid transparent;
  border-bottom:120px solid #0088ff08;
}}
.hologram-beam.active{{
  opacity:1;
  border-bottom-color:#0088ff11;
}}
.hologram-screen{{
  position:absolute;bottom:132px;left:50%;transform:translateX(-50%);
  width:200px;height:0;opacity:0;
  border:2px solid #0088ffaa;border-radius:8px;
  background:#010a14;
  transition:all .8s .3s;
  overflow:hidden;
  display:flex;flex-direction:column;align-items:center;justify-content:center;
}}
.hologram-screen.active{{
  height:100px;opacity:1;
  box-shadow:0 0 25px #0088ff44,inset 0 0 20px #0088ff0a;
}}
.holo-title{{color:#00aaff;font-size:8px;letter-spacing:2px;margin-bottom:6px;}}
.holo-stat{{color:#00ffff;font-size:11px;font-weight:bold;}}
.holo-sub{{color:#ff4444;font-size:9px;margin-top:3px;animation:flash .5s infinite;}}
@keyframes flash{{0%,100%{{opacity:1}}50%{{opacity:.3}}}}

/* Señal de alerta volando */
.alert-msg{{
  position:absolute;top:160px;
  width:120px;height:40px;
  background:#0a1828;border:2px solid #ff4444;border-radius:8px;
  display:flex;align-items:center;justify-content:center;
  font-size:9px;color:#ff6644;letter-spacing:1px;
  box-shadow:0 0 20px #ff444444;
  opacity:0;
  transition:left 1s ease,opacity .3s;
  z-index:20;
  white-space:nowrap;padding:0 8px;
}}

/* ===== ROBOTS ===== */
.robot{{
  position:absolute;bottom:182px;
  display:flex;flex-direction:column;align-items:center;
  transition:left 1.2s cubic-bezier(.4,0,.2,1), bottom .3s;
  z-index:10;
}}

/* Animación idle: bobbing suave */
.robot.idle{{animation:bob 2.5s ease-in-out infinite;}}
@keyframes bob{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-5px)}}}}

/* Caminar: bob más rápido */
.robot.walking{{animation:walk .4s ease-in-out infinite;}}
@keyframes walk{{
  0%{{transform:translateY(0) rotate(0deg)}}
  25%{{transform:translateY(-4px) rotate(.8deg)}}
  75%{{transform:translateY(-4px) rotate(-.8deg)}}
  100%{{transform:translateY(0) rotate(0deg)}}
}}

/* Reunión: leve swaying */
.robot.meeting{{animation:sway 1.5s ease-in-out infinite;}}
@keyframes sway{{0%,100%{{transform:rotate(0deg)}}33%{{transform:rotate(1.5deg)}}66%{{transform:rotate(-1.5deg)}}}}

/* Estresado */
.robot.stressed{{animation:shake .1s infinite;}}
@keyframes shake{{
  0%{{transform:translate(-2px,-1px)rotate(-.8deg)}}
  33%{{transform:translate(2px,1px)rotate(.8deg)}}
  66%{{transform:translate(-1px,2px)rotate(-.4deg)}}
  100%{{transform:translate(1px,-2px)rotate(.4deg)}}
}}

/* Cabeza */
.head{{
  width:44px;height:38px;border-radius:10px 10px 6px 6px;
  border:2px solid;position:relative;
  display:flex;align-items:center;justify-content:center;
}}
.ant{{position:absolute;top:-18px;left:50%;transform:translateX(-50%);width:3px;height:14px;border-radius:2px;}}
.ant-top{{
  position:absolute;top:-26px;left:50%;transform:translateX(-50%);
  width:9px;height:9px;border-radius:50%;
  animation:ant-glow 1s infinite alternate;
}}
@keyframes ant-glow{{from{{box-shadow:0 0 4px currentColor;opacity:.8;}}to{{box-shadow:0 0 14px currentColor;opacity:1;}}}}
.eyes{{display:flex;gap:9px;position:absolute;top:9px;}}
.eye{{width:10px;height:10px;border-radius:50%;animation:blink 4s infinite;}}
@keyframes blink{{0%,88%,100%{{transform:scaleY(1)}}93%{{transform:scaleY(.1)}}}}
.mouth{{position:absolute;bottom:7px;width:20px;height:4px;border-radius:2px;}}

/* Torso */
.torso{{
  width:54px;height:58px;border-radius:8px 8px 4px 4px;
  border:2px solid;margin-top:2px;position:relative;
  display:flex;align-items:center;justify-content:center;
}}
.chest-panel{{
  width:32px;height:34px;border-radius:4px;border:1px solid;
  display:flex;flex-direction:column;align-items:center;
  justify-content:space-around;padding:4px;
}}
.cbar{{width:100%;height:3px;border-radius:2px;opacity:.8;}}
.arm{{position:absolute;top:8px;width:12px;height:42px;border-radius:6px;border:2px solid;}}
.arm-l{{left:-14px;transition:transform .4s;transform-origin:top center;}}
.arm-r{{right:-14px;transition:transform .4s;transform-origin:top center;}}
.legs{{display:flex;gap:8px;margin-top:2px;}}
.leg{{width:16px;height:28px;border-radius:4px 4px 7px 7px;border:2px solid;}}

/* Vapor robot estresado */
.steam{{
  position:absolute;font-size:14px;top:-40px;
  animation:steam-up var(--d,.9s) ease-out infinite;opacity:0;
}}
@keyframes steam-up{{0%{{opacity:0;transform:translateY(0)scale(.5)}}20%{{opacity:1}}100%{{opacity:0;transform:translateY(-45px)scale(1.3)}}}}

/* Globo de diálogo */
.bubble{{
  position:absolute;top:-58px;
  background:#0a1828;border:1px solid;border-radius:10px;
  font-size:8px;padding:4px 8px;white-space:nowrap;
  opacity:0;transition:opacity .4s;pointer-events:none;
}}
.bubble::after{{
  content:'';position:absolute;bottom:-7px;left:50%;transform:translateX(-50%);
  border-left:6px solid transparent;border-right:6px solid transparent;
  border-top:7px solid;
}}

/* Etiquetas de robots */
.rlabel{{
  position:absolute;bottom:168px;
  font-size:8px;letter-spacing:2px;padding:2px 8px;
  border-radius:10px;border:1px solid;text-align:center;
  pointer-events:none;transition:left 1.2s cubic-bezier(.4,0,.2,1);
}}

/* Botón dentro del HTML */
.btn{{
  position:absolute;bottom:12px;left:50%;transform:translateX(-50%);
  background:#0a1828;border:1px solid #0088ff88;color:#0088ff;
  font-family:monospace;font-size:11px;letter-spacing:2px;
  padding:7px 20px;border-radius:8px;cursor:pointer;
  transition:all .2s;
}}
.btn:hover{{background:#0d2040;border-color:#00aaff;box-shadow:0 0 14px #0088ff44;}}
.btn:active{{transform:translateX(-50%) scale(.96);}}

/* Estado: modo reporte activo */
.status-dot{{
  position:absolute;top:14px;right:18px;
  width:8px;height:8px;border-radius:50%;background:#00ff88;
  animation:dot-idle 2s infinite;
}}
.status-dot.alert{{background:#ff4444;animation:dot-flash .4s infinite;}}
@keyframes dot-idle{{0%,100%{{box-shadow:0 0 4px #00ff88}}50%{{box-shadow:0 0 10px #00ff88}}}}
@keyframes dot-flash{{0%,100%{{opacity:1;box-shadow:0 0 10px #ff4444}}50%{{opacity:.2;box-shadow:none}}}}

.hq-label{{
  position:absolute;top:14px;left:50%;transform:translateX(-50%);
  color:#ffffff44;font-size:11px;letter-spacing:4px;white-space:nowrap;
}}
</style>
</head>
<body>
<div class="room" id="room">

  <!-- Fondo -->
  <div class="hq-label">▸ AGENTCHECK HQ ◂</div>
  <div class="status-dot" id="sdot"></div>
  <div class="back-wall"></div>

  <!-- Luces de techo -->
  <div class="light-bar" style="left:12%;"></div>
  <div class="light-beam" style="left:12%;"></div>
  <div class="light-bar" style="left:50%;transform:translateX(-50%);"></div>
  <div class="light-beam" style="left:50%;transform:translateX(-50%);"></div>
  <div class="light-bar" style="right:12%;"></div>
  <div class="light-beam" style="right:12%;"></div>

  <!-- Ventanas -->
  <div class="window" style="left:4%;">
    <div class="city-light" style="bottom:30px;left:20px;height:30px;color:#ffd;--d:2s;"></div>
    <div class="city-light" style="bottom:50px;left:40px;height:50px;color:#88f;--d:3s;"></div>
    <div class="city-light" style="bottom:20px;left:60px;height:40px;color:#ffd;--d:1.5s;"></div>
    <div class="city-light" style="bottom:60px;left:80px;height:30px;color:#f88;--d:2.5s;"></div>
    <div class="window-sill"></div>
  </div>
  <div class="window" style="right:4%;">
    <div class="city-light" style="bottom:40px;left:15px;height:45px;color:#88f;--d:2.2s;"></div>
    <div class="city-light" style="bottom:20px;left:35px;height:35px;color:#ffd;--d:3.2s;"></div>
    <div class="city-light" style="bottom:55px;left:60px;height:55px;color:#f88;--d:1.8s;"></div>
    <div class="city-light" style="bottom:30px;left:80px;height:28px;color:#ffd;--d:2.8s;"></div>
    <div class="window-sill"></div>
  </div>

  <!-- Suelo -->
  <div class="floor"><div class="floor-line"></div></div>
  <div class="baseboard"></div>

  <!-- Proyector holográfico central -->
  <div class="hologram-base" id="hbase"></div>
  <div class="hologram-beam" id="hbeam"></div>
  <div class="hologram-screen" id="hscreen">
    <div class="holo-title">▸ REPORTE QA ◂</div>
    <div class="holo-stat" id="hstat">€{coste_total} · {num_fallos} fallos</div>
    <div class="holo-sub" id="hsub">⚠ REVISIÓN REQUERIDA</div>
  </div>

  <!-- Señal de alerta volando -->
  <div class="alert-msg" id="amsg">📋 NUEVO REPORTE</div>

  <!-- ===== MESA 1: ANALIZADOR (izquierda) ===== -->
  <div class="desk" id="desk1" style="left:calc(14% - 80px);">
    <div class="deskmon" style="left:20px;border-color:#00ff88;box-shadow:0 0 10px #00ff8822;">
      <div class="deskmon-stand" style="background:#00ff8833;"></div>
      <div class="deskmon-base" style="background:#00ff8855;"></div>
      <div style="color:#00ff88;font-size:7px;margin-bottom:3px;">▸ DAFO</div>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:2px;width:80%;height:50%;">
        <div style="background:#00ff88;border-radius:2px;display:flex;align-items:center;justify-content:center;font-size:7px;color:#000;font-weight:bold;">F</div>
        <div style="background:#33aaff;border-radius:2px;display:flex;align-items:center;justify-content:center;font-size:7px;color:#000;font-weight:bold;">D</div>
        <div style="background:#ffaa00;border-radius:2px;display:flex;align-items:center;justify-content:center;font-size:7px;color:#000;font-weight:bold;">O</div>
        <div style="background:#ff4477;border-radius:2px;display:flex;align-items:center;justify-content:center;font-size:7px;color:#000;font-weight:bold;">A</div>
      </div>
    </div>
  </div>
  <div class="desk-leg" style="left:calc(14% - 60px);"></div>

  <!-- ===== MESA 2: CONVERSACIÓN (centro-izq) ===== -->
  <div class="desk" id="desk2" style="left:calc(38% - 80px);">
    <div class="deskmon" style="left:20px;border-color:#00ffff;box-shadow:0 0 10px #00ffff22;">
      <div class="deskmon-stand" style="background:#00ffff33;"></div>
      <div class="deskmon-base" style="background:#00ffff55;"></div>
      <div style="color:#00ffff;font-size:7px;margin-bottom:2px;">▸ CHAT</div>
      <div style="color:#99ffff;font-size:7px;line-height:1.6;">¿Lunes?<br/>¿Paella?<br/>Ok ✓</div>
    </div>
  </div>
  <div class="desk-leg" style="left:calc(38% - 60px);"></div>

  <!-- ===== MESA 3: ECONÓMICO (derecha) ===== -->
  <div class="desk" id="desk3" style="left:calc(76% - 80px);">
    <div class="deskmon" style="left:20px;border-color:#ff4444;box-shadow:0 0 10px #ff444422;">
      <div class="deskmon-stand" style="background:#ff444433;"></div>
      <div class="deskmon-base" style="background:#ff444455;"></div>
      <div style="color:#ff4444;font-size:7px;margin-bottom:2px;">▸ €€€</div>
      <div style="color:#ff8866;font-size:9px;font-weight:bold;">€{coste_total}</div>
    </div>
  </div>
  <div class="desk-leg" style="left:calc(76% - 60px);"></div>

  <!-- ===== ROBOT 1: ANALIZADOR (verde) ===== -->
  <div class="robot idle" id="r1" style="left:14%;">
    <div style="position:relative;display:flex;flex-direction:column;align-items:center;">
      <div class="ant-top" style="color:#00ff88;background:#00ff88;"></div>
      <div class="ant" style="background:#00ff88;"></div>
      <div class="head" style="background:#081808;border-color:#00ff88;box-shadow:0 0 12px #00ff8844;">
        <div class="eyes">
          <div class="eye" style="background:#00ff88;box-shadow:0 0 5px #00ff88;"></div>
          <div class="eye" style="background:#00ff88;box-shadow:0 0 5px #00ff88;animation-delay:.5s;"></div>
        </div>
        <div class="mouth" style="background:#00ff88;"></div>
      </div>
    </div>
    <div class="torso" id="r1t" style="background:#081808;border-color:#00ff88;box-shadow:0 0 10px #00ff8822;">
      <div class="arm arm-l" id="r1al" style="background:#081808;border-color:#00ff88;"></div>
      <div class="arm arm-r" id="r1ar" style="background:#081808;border-color:#00ff88;"></div>
      <div class="chest-panel" style="background:#050e05;border-color:#00ff8855;">
        <div class="cbar" style="background:#00ff88;"></div>
        <div class="cbar" style="background:#00ff88;width:70%;"></div>
        <div class="cbar" style="background:#00ff88;"></div>
        <div class="cbar" style="background:#00ff88;width:50%;"></div>
      </div>
    </div>
    <div class="legs">
      <div class="leg" style="background:#081808;border-color:#00ff8877;"></div>
      <div class="leg" style="background:#081808;border-color:#00ff8877;"></div>
    </div>
    <div class="bubble" id="b1" style="border-color:#00ff88;color:#00ff88;">🔍 Analizando...</div>
  </div>

  <!-- ===== ROBOT 2: CONVERSACIÓN (cian) ===== -->
  <div class="robot idle" id="r2" style="left:38%;">
    <div style="position:relative;display:flex;flex-direction:column;align-items:center;">
      <div class="ant-top" style="color:#00ffff;background:#00ffff;animation-delay:.4s;"></div>
      <div class="ant" style="background:#00ffff;"></div>
      <div class="head" style="background:#08181f;border-color:#00ffff;box-shadow:0 0 12px #00ffff44;">
        <div class="eyes">
          <div class="eye" style="background:#00ffff;box-shadow:0 0 5px #00ffff;"></div>
          <div class="eye" style="background:#00ffff;box-shadow:0 0 5px #00ffff;animation-delay:.3s;"></div>
        </div>
        <div class="mouth" style="background:#00ffff;"></div>
      </div>
    </div>
    <div class="torso" style="background:#08181f;border-color:#00ffff;box-shadow:0 0 10px #00ffff22;">
      <div class="arm arm-l" id="r2al" style="background:#08181f;border-color:#00ffff;"></div>
      <div class="arm arm-r" id="r2ar" style="background:#08181f;border-color:#00ffff;"></div>
      <div class="chest-panel" style="background:#050e14;border-color:#00ffff55;">
        <div class="cbar" style="background:#00ffff;"></div>
        <div class="cbar" style="background:#00ffff;width:70%;"></div>
        <div class="cbar" style="background:#00ffff;"></div>
        <div class="cbar" style="background:#00ffff;width:50%;"></div>
      </div>
    </div>
    <div class="legs">
      <div class="leg" style="background:#08181f;border-color:#00ffff77;"></div>
      <div class="leg" style="background:#08181f;border-color:#00ffff77;"></div>
    </div>
    <div class="bubble" id="b2" style="border-color:#00ffff;color:#00ffff;">📡 Monitorizando...</div>
  </div>

  <!-- ===== ROBOT 3: ECONÓMICO (rojo) ===== -->
  <div class="robot idle" id="r3" style="left:76%;">
    <!-- Vapor (oculto en idle) -->
    <div class="steam" id="s1" style="left:4px;--d:.8s;display:none;">💨</div>
    <div class="steam" id="s2" style="right:4px;--d:1.1s;animation-delay:.35s;display:none;">💨</div>
    <div class="steam" id="s3" style="left:16px;--d:.65s;animation-delay:.6s;display:none;">⚡</div>
    <div style="position:relative;display:flex;flex-direction:column;align-items:center;">
      <div class="ant-top" id="r3ant" style="color:#ff4444;background:#ff4444;animation-delay:.2s;"></div>
      <div class="ant" style="background:#ff4444;"></div>
      <div class="head" id="r3h" style="background:#1a0606;border-color:#ff4444;box-shadow:0 0 12px #ff444433;">
        <div class="eyes">
          <div class="eye" id="r3e1" style="background:#ff4444;box-shadow:0 0 5px #ff4444;animation-duration:4s;"></div>
          <div class="eye" id="r3e2" style="background:#ff4444;box-shadow:0 0 5px #ff4444;animation-delay:.4s;animation-duration:4s;"></div>
        </div>
        <div class="mouth" id="r3m" style="background:#ff4444;"></div>
      </div>
    </div>
    <div class="torso" style="background:#1a0606;border-color:#ff4444;box-shadow:0 0 10px #ff444422;">
      <div class="arm arm-l" id="r3al" style="background:#1a0606;border-color:#ff4444;"></div>
      <div class="arm arm-r" id="r3ar" style="background:#1a0606;border-color:#ff4444;"></div>
      <div class="chest-panel" style="background:#110303;border-color:#ff444455;">
        <div class="cbar" id="r3c1" style="background:#ff4444;"></div>
        <div class="cbar" id="r3c2" style="background:#ff6600;width:70%;"></div>
        <div class="cbar" id="r3c3" style="background:#ff4444;"></div>
        <div class="cbar" id="r3c4" style="background:#ff6600;width:50%;"></div>
      </div>
    </div>
    <div class="legs">
      <div class="leg" style="background:#1a0606;border-color:#ff444477;"></div>
      <div class="leg" style="background:#1a0606;border-color:#ff444477;"></div>
    </div>
    <div class="bubble" id="b3" style="border-color:#ff4444;color:#ff4444;">💶 Calculando...</div>
  </div>

  <!-- Botón de trigger -->
  <button class="btn" id="trigBtn" onclick="startReport()">
    ▶ SIMULAR LLEGADA DE REPORTE
  </button>

</div>

<script>
const HAS_RESULTS = {'true' if has_results else 'false'};
const COSTE = "{coste_total}";

// Posiciones idle de cada robot (left en %)
const POS_IDLE = {{ r1: '14%', r2: '38%', r3: '76%' }};
// Posiciones en reunión (alrededor del centro 50%)
const POS_MEET = {{ r1: '36%', r2: '48%', r3: '60%' }};

let state = 'idle';
let timer = null;

function setClass(el, cls) {{
  el.classList.remove('idle','walking','meeting','stressed');
  el.classList.add(cls);
}}

function showBubble(id, text, duration) {{
  const b = document.getElementById(id);
  b.textContent = text;
  b.style.opacity = '1';
  setTimeout(() => b.style.opacity = '0', duration);
}}

function activateStress(on) {{
  ['s1','s2','s3'].forEach(id => document.getElementById(id).style.display = on ? 'block' : 'none');
  const r3 = document.getElementById('r3');
  if (on) {{
    // Ojos más frenéticos
    document.getElementById('r3e1').style.animationDuration = '.4s';
    document.getElementById('r3e2').style.animationDuration = '.4s';
    document.getElementById('r3ant').style.animationDuration = '.25s';
    document.getElementById('r3h').style.boxShadow = '0 0 20px #ff444466';
    ['r3c1','r3c2','r3c3','r3c4'].forEach((id,i) => {{
      const el = document.getElementById(id);
      el.style.animation = `cbar-flash .25s infinite alternate`;
      el.style.animationDelay = i * 0.06 + 's';
    }});
  }} else {{
    document.getElementById('r3e1').style.animationDuration = '4s';
    document.getElementById('r3e2').style.animationDuration = '4s';
    document.getElementById('r3ant').style.animationDuration = '1s';
    document.getElementById('r3h').style.boxShadow = '0 0 12px #ff444433';
    ['r3c1','r3c2','r3c3','r3c4'].forEach(id => {{
      const el = document.getElementById(id);
      el.style.animation = '';
    }});
  }}
}}

function activateHologram(on) {{
  document.getElementById('hbase').classList.toggle('active', on);
  document.getElementById('hbeam').classList.toggle('active', on);
  document.getElementById('hscreen').classList.toggle('active', on);
}}

function moveTo(robotId, pos) {{
  document.getElementById(robotId).style.left = pos;
}}

function startReport() {{
  if (state !== 'idle') return;
  state = 'report';
  document.getElementById('trigBtn').style.opacity = '.4';
  document.getElementById('trigBtn').style.pointerEvents = 'none';
  document.getElementById('sdot').classList.add('alert');

  // 1. Señal de alerta vuela de derecha a izquierda
  const msg = document.getElementById('amsg');
  msg.style.left = '85%';
  msg.style.opacity = '1';
  setTimeout(() => {{ msg.style.left = '5%'; }}, 100);

  // 2. Robots miran (burbujas)
  setTimeout(() => {{
    showBubble('b1', '⚠️ Reporte recibido', 4000);
    showBubble('b2', '📋 Procesando datos...', 4000);
    showBubble('b3', '💀 ¿Cuánto cuesta?!', 4000);
  }}, 1200);

  // 3. Señal desaparece y robots caminan al centro
  setTimeout(() => {{
    msg.style.opacity = '0';
    setClass(document.getElementById('r1'), 'walking');
    setClass(document.getElementById('r2'), 'walking');
    setClass(document.getElementById('r3'), 'walking');
    moveTo('r1', POS_MEET.r1);
    moveTo('r2', POS_MEET.r2);
    moveTo('r3', POS_MEET.r3);
  }}, 2200);

  // 4. Llegan al centro — activar holograma
  setTimeout(() => {{
    setClass(document.getElementById('r1'), 'meeting');
    setClass(document.getElementById('r2'), 'meeting');
    activateHologram(true);
    // R2 señala con brazo
    document.getElementById('r2ar').style.transform = 'rotate(-45deg)';
    // R1 señala con brazo
    document.getElementById('r1ar').style.transform = 'rotate(-30deg)';
    // R3 estresado
    setClass(document.getElementById('r3'), 'stressed');
    activateStress(true);
    showBubble('b1', '🔍 Detectados ' + {num_fallos} + ' fallos', 5000);
    showBubble('b3', '💸 €' + COSTE + ' perdidos!', 5000);
  }}, 3600);

  // 5. R2 habla
  setTimeout(() => {{
    showBubble('b2', '📡 Enviando informe...', 3000);
    document.getElementById('r2al').style.transform = 'rotate(20deg)';
  }}, 5500);

  // 6. Vuelta a las mesas
  setTimeout(() => {{
    activateHologram(false);
    activateStress(false);
    document.getElementById('r1ar').style.transform = '';
    document.getElementById('r1al').style.transform = '';
    document.getElementById('r2ar').style.transform = '';
    document.getElementById('r2al').style.transform = '';
    setClass(document.getElementById('r1'), 'walking');
    setClass(document.getElementById('r2'), 'walking');
    setClass(document.getElementById('r3'), 'walking');
    moveTo('r1', POS_IDLE.r1);
    moveTo('r2', POS_IDLE.r2);
    moveTo('r3', POS_IDLE.r3);
  }}, 9500);

  // 7. Idle de nuevo
  setTimeout(() => {{
    setClass(document.getElementById('r1'), 'idle');
    setClass(document.getElementById('r2'), 'idle');
    setClass(document.getElementById('r3'), 'idle');
    document.getElementById('sdot').classList.remove('alert');
    document.getElementById('trigBtn').style.opacity = '1';
    document.getElementById('trigBtn').style.pointerEvents = 'auto';
    state = 'idle';
    // Loop automático si hay resultados
    if (HAS_RESULTS) {{
      timer = setTimeout(startReport, 8000);
    }}
  }}, 11200);
}}

// Añadir keyframe para las barras del pecho del robot 3
const style = document.createElement('style');
style.textContent = `@keyframes cbar-flash {{ from {{ opacity:1 }} to {{ opacity:.15 }} }}`;
document.head.appendChild(style);

// Auto-arrancar si hay resultados
if (HAS_RESULTS) {{
  setTimeout(startReport, 3000);
}}
</script>
</body>
</html>"""

components.html(HTML, height=560, scrolling=False)

if not has_results:
    st.info("Lanza la evaluación desde la página principal para ver a los agentes en acción.")
else:
    st.caption(f"Los agentes se reúnen automáticamente al detectar el reporte · {num_fallos} fallos · €{coste_total} de impacto estimado")
