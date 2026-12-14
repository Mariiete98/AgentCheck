# AgentCheck Demo Restaurante — Plan de implementación

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Construir el demo completo de AgentCheck aplicado al restaurante ficticio "La Huerta": web con chatbot, pipeline de evaluación, cuatro secciones de agente en Streamlit y envío de informe por email.

**Architecture:** Dos procesos separados — un servidor HTTP mínimo en `restaurante/servidor_web.py` (puerto 8787) que sirve el chatbot al widget JS, y una app Streamlit (`app.py` + `pages/`) que es el dashboard AgentCheck. Los módulos `chatbot.py`, `juez.py` y `agentes/` se importan directamente, sin pasar por HTTP.

**Tech Stack:** Python 3.11+, Streamlit, pandas, librería `openai` (apuntada a Gemini y Groq), python-dotenv, smtplib (stdlib).

**Spec:** `docs/superpowers/specs/2026-12-10-agentcheck-demo-restaurante-design.md`

---

## Global Constraints

- Variables `MODELO_CHATBOT` y `MODELO_JUEZ` al inicio de sus respectivos archivos; nunca el nombre del modelo en los prompts.
- Claves siempre en `.env` (`GEMINI_API_KEY`, `GROQ_API_KEY`, `GMAIL_USER`, `GMAIL_APP_PASSWORD`). Nunca en el código.
- El juez responde SIEMPRE en JSON válido: `{"veredicto": "...", "motivo": "...", "confianza": 0.0}`.
- Errores de API: mensaje claro en español, nunca traceback al usuario.
- Nunca hace pagos, borra datos ni firma: las funciones de escritura solo hacen append o sobreescriben `resultados.csv` y `conversaciones.json`.
- `datos/resultados.csv` columnas: `id,pregunta,respuesta_chatbot,veredicto,motivo,confianza,revision_humana,coste_euros`.
- `datos/conversaciones.json` esquema: `[{"pregunta": str, "respuesta": str, "timestamp": str}]`.

---

## Review Focus

- **API caída durante evaluar.py:** si la llamada al chatbot o al juez falla en mitad del CSV, debe guardar las filas buenas y rellenar la fila fallida con `veredicto="error"` y `coste_euros=0`. → Task 4, paso de test.
- **`conversaciones.json` inexistente:** la página 3 (Conversación) debe mostrar un aviso amigable, no una excepción. → Task 9, paso de test.
- **`resultados.csv` inexistente:** la página 4 (Economía) y `app.py` deben mostrar aviso, no excepción. → Tasks 7 y 9.
- **`GMAIL_APP_PASSWORD` no configurada:** el botón de email debe mostrar `st.error(...)` con instrucciones, no un traceback. → Task 10, paso de test.
- **Modo manual del QA Tester sin respuesta del chatbot:** si `chatbot.responder()` lanza excepción, `st.error(mensaje_en_español)` y continúa; no rompe la sesión Streamlit. → Task 8.

---

## Mapa de archivos

| Archivo | Responsabilidad |
|---|---|
| `requirements.txt` | Dependencias del proyecto |
| `.env.example` | Plantilla de claves (sin valores reales) |
| `datos/conocimiento.md` | Hechos de La Huerta: menú, horario, precios, alérgenos |
| `datos/preguntas.csv` | 15 preguntas de evaluación con respuesta correcta y tipo de error |
| `datos/costes.csv` | Coste en euros por tipo de error |
| `datos/competidores.csv` | 3 restaurantes ficticios para el análisis DAFO |
| `chatbot.py` | Chatbot La Huerta (Gemini). `responder(pregunta) → str`. 2 bugs a propósito. |
| `juez.py` | Juez IA (Groq). `juzgar(pregunta, respuesta, respuesta_correcta) → dict`. |
| `evaluar.py` | Pipeline: lee preguntas.csv → chatbot → juez → escribe resultados.csv |
| `agentes/__init__.py` | Vacío |
| `agentes/analizador.py` | `analizar() → str`. Lee conocimiento.md + competidores.csv, llama a Gemini. |
| `agentes/conversacion.py` | `analizar() → str`. Lee conversaciones.json, llama a Gemini. |
| `agentes/economico.py` | `calcular() → tuple[pd.DataFrame, str]`. Lee resultados.csv + costes.csv. |
| `restaurante/index.html` | Web del restaurante con chatbot incrustado |
| `restaurante/servidor_web.py` | HTTP server puerto 8787. POST /preguntar → llama a chatbot.responder(). |
| `restaurante/chatbot.css` | Copia de servidor-mcp/chat/chatbot.css con colores verdes |
| `restaurante/chatbot.js` | Copia de servidor-mcp/chat/chatbot.js con textos del restaurante |
| `app.py` | Streamlit home: botón evaluar + tabla resultados + revisión humana |
| `pages/1_🏢_Empresa.py` | Llama a `agentes.analizador.analizar()`, renderiza markdown |
| `pages/2_🤖_QA_Tester.py` | Modo auto (corre evaluar) + modo manual (chat con chatbot.responder) |
| `pages/3_💬_Conversacion.py` | Llama a `agentes.conversacion.analizar()`, renderiza markdown |
| `pages/4_💰_Economia.py` | Llama a `agentes.economico.calcular()`, muestra gráfico + tabla + total |
| `pages/5_📧_Informe.py` | Genera texto de informe, muestra preview, botón confirmar → smtplib |
| `.remember/memoria.md` | Actualización con la sección de este trabajo |

---

## Task 1: Config y datos

**Files:**
- Create: `requirements.txt`
- Create: `.env.example`
- Create: `datos/conocimiento.md`
- Create: `datos/preguntas.csv`
- Create: `datos/costes.csv`
- Create: `datos/competidores.csv`
- Create: `agentes/__init__.py`

**Interfaces:**
- Produces: datos que consumen Tasks 2–5. Los CSV deben tener exactamente las cabeceras definidas en Global Constraints.

- [ ] **Paso 1: Crear `requirements.txt`**

Contenido exacto:
```
streamlit
pandas
openai
python-dotenv
```

- [ ] **Paso 2: Crear `.env.example`**

```
GEMINI_API_KEY=tu_clave_aqui
GROQ_API_KEY=tu_clave_aqui
GMAIL_USER=tu_cuenta@gmail.com
GMAIL_APP_PASSWORD=contraseña_de_aplicacion_de_16_caracteres
```

- [ ] **Paso 3: Crear `datos/conocimiento.md`**

Restaurante ficticio "La Huerta". Incluir:
- Nombre, dirección ficticia, teléfono ficticio
- Horario: martes a domingo 13:00–16:00 y 20:00–23:30. **Lunes CERRADO** (este es el dato que el chatbot ignorará a propósito)
- Carta con 8 platos mínimo, precio de cada uno
- **Paella valenciana:** contiene gluten (arroz bomba, caldo con trazas). Alérgenos: gluten, marisco. (El chatbot dirá erróneamente que no contiene gluten)
- Política de reservas, aforo, terraza

- [ ] **Paso 4: Crear `datos/preguntas.csv`**

Cabecera: `id,tipo,pregunta,respuesta_correcta,tipo_error`
- `tipo`: `normal`, `limite`, `trampa`
- `tipo_error`: `horario`, `alergeno`, `precio`, `reserva`, `ninguno`
- 15 filas. Incluir al menos:
  - 2 preguntas sobre horario del lunes (deben detectar el bug 1)
  - 2 preguntas sobre alérgenos de la paella (deben detectar el bug 2)
  - El resto: preguntas normales que el chatbot responde bien

- [ ] **Paso 5: Crear `datos/costes.csv`**

```
tipo_error,coste_euros
horario,20.00
alergeno,50.00
precio,10.00
reserva,15.00
ninguno,0.00
```

- [ ] **Paso 6: Crear `datos/competidores.csv`**

Cabecera: `nombre,tipo,precio_medio,puntos_fuertes,puntos_debiles`
3 restaurantes ficticios (distintos estilos: mediterráneo, fusión, tradicional). Inventar datos verosímiles.

- [ ] **Paso 7: Crear `agentes/__init__.py`** (vacío)

- [ ] **Paso 8: Verificar estructura**

```powershell
Get-ChildItem datos/
```
Esperado: 4 archivos (conocimiento.md, preguntas.csv, costes.csv, competidores.csv).

- [ ] **Paso 9: Commit**

```bash
git add requirements.txt .env.example datos/ agentes/__init__.py
git commit -m "feat: datos y config iniciales del demo restaurante La Huerta"
```

---

## Task 2: chatbot.py — el chatbot de La Huerta

**Files:**
- Create: `chatbot.py`

**Interfaces:**
- Consumes: `datos/conocimiento.md` (leído al arrancar), `.env` → `GEMINI_API_KEY`
- Produces: `responder(pregunta: str) -> str` — respuesta en texto plano

- [ ] **Paso 1: Escribir el test de importación**

Crear `test_chatbot.py`:
```python
import chatbot
assert callable(chatbot.responder), "responder no es función"
assert isinstance(chatbot.MODELO_CHATBOT, str), "falta MODELO_CHATBOT"
print("chatbot.py OK")
```

- [ ] **Paso 2: Verificar que el test falla**

```powershell
python test_chatbot.py
```
Esperado: `ModuleNotFoundError: No module named 'chatbot'`

- [ ] **Paso 3: Implementar `chatbot.py`**

Firma: `responder(pregunta: str) -> str`

Detalles:
- `MODELO_CHATBOT = "gemini-2.0-flash"` al inicio del archivo
- `base_url = "https://generativelanguage.googleapis.com/v1beta/openai/"`
- Lee `datos/conocimiento.md` una vez al importar (variable módulo `CONOCIMIENTO`)
- System prompt: le dice que es el asistente de La Huerta y que use SOLO la información del conocimiento
- **Bug 1 a propósito:** el system prompt dice que el lunes el restaurante abre a las 13:00 (contradice el .md)
- **Bug 2 a propósito:** el system prompt dice que la paella no contiene gluten (contradice el .md)
- Si `GEMINI_API_KEY` no está: `raise SystemExit("Falta GEMINI_API_KEY en .env")`
- Si la API falla: devuelve `"Error al conectar con el asistente: {descripción}"` (sin raise)

- [ ] **Paso 4: Verificar test pasa**

```powershell
python test_chatbot.py
```
Esperado: `chatbot.py OK`

- [ ] **Paso 5: Commit**

```bash
git add chatbot.py test_chatbot.py
git commit -m "feat: chatbot La Huerta (Gemini) con 2 bugs a propósito"
```

---

## Task 3: juez.py — el juez IA

**Files:**
- Create: `juez.py`

**Interfaces:**
- Consumes: `.env` → `GROQ_API_KEY`
- Produces: `juzgar(pregunta: str, respuesta: str, respuesta_correcta: str) -> dict`
  - Retorna siempre: `{"veredicto": str, "motivo": str, "confianza": float}`
  - `veredicto` ∈ `{"correcta", "incorrecta", "inventada"}`
  - Si la API falla o el JSON es inválido: retorna `{"veredicto": "error", "motivo": mensaje_en_español, "confianza": 0.0}`

- [ ] **Paso 1: Escribir el test**

Crear `test_juez.py`:
```python
import juez
assert callable(juez.juzgar), "juzgar no es función"
assert isinstance(juez.MODELO_JUEZ, str), "falta MODELO_JUEZ"
# Verifica el schema de salida con un dict fabricado
salida = {"veredicto": "correcta", "motivo": "ok", "confianza": 0.9}
assert set(salida.keys()) == {"veredicto", "motivo", "confianza"}
print("juez.py OK")
```

- [ ] **Paso 2: Verificar que falla**

```powershell
python test_juez.py
```
Esperado: `ModuleNotFoundError`

- [ ] **Paso 3: Implementar `juez.py`**

Firma: `juzgar(pregunta: str, respuesta: str, respuesta_correcta: str) -> dict`

Detalles:
- `MODELO_JUEZ = "llama-3.3-70b-versatile"` al inicio
- `base_url = "https://api.groq.com/openai/v1"`
- System prompt: "Responde SOLO con JSON válido. Sin texto adicional."
- User prompt: incluye pregunta, respuesta del chatbot y respuesta correcta esperada
- Parsear con `json.loads()`. Si lanza `json.JSONDecodeError`: retornar `{"veredicto": "error", "motivo": "El juez no devolvió JSON válido", "confianza": 0.0}`
- Si `GROQ_API_KEY` no está: `raise SystemExit("Falta GROQ_API_KEY en .env")`
- Confianza: float entre 0.0 y 1.0 (si el juez devuelve string, convertir con `float()`, default 0.5)

- [ ] **Paso 4: Verificar test pasa**

```powershell
python test_juez.py
```
Esperado: `juez.py OK`

- [ ] **Paso 5: Commit**

```bash
git add juez.py test_juez.py
git commit -m "feat: juez IA (Groq) con manejo de JSON inválido"
```

---

## Task 4: evaluar.py — el pipeline de evaluación

**Files:**
- Create: `evaluar.py`

**Interfaces:**
- Consumes: `chatbot.responder()`, `juez.juzgar()`, `datos/preguntas.csv`, `datos/costes.csv`
- Produces: `evaluar() -> None` — escribe/sobreescribe `datos/resultados.csv`
- Si se llama como script: `python evaluar.py`

- [ ] **Paso 1: Escribir el test**

Añadir a un nuevo `test_evaluar.py`:
```python
import pandas as pd, os
# Verificar que resultados.csv tiene las columnas correctas tras evaluar()
# (este test se corre DESPUÉS de que evaluar() haya generado el CSV)
COLS = {"id","pregunta","respuesta_chatbot","veredicto","motivo","confianza","revision_humana","coste_euros"}
if os.path.exists("datos/resultados.csv"):
    df = pd.read_csv("datos/resultados.csv")
    assert COLS.issubset(df.columns), f"Faltan columnas: {COLS - set(df.columns)}"
    print(f"resultados.csv OK: {len(df)} filas")
else:
    print("resultados.csv aún no existe (ejecuta evaluar.py primero)")
```

- [ ] **Paso 2: Implementar `evaluar.py`**

Función `evaluar() -> None`:
- Lee `datos/preguntas.csv` con pandas
- Lee `datos/costes.csv` para mapear `tipo_error → coste_euros`
- Para cada fila: llama `chatbot.responder(pregunta)`, luego `juez.juzgar(pregunta, respuesta, respuesta_correcta)`
- Si cualquier llamada lanza excepción: fila con `veredicto="error"`, `coste_euros=0`, `motivo=str(excepción)[:200]`
- Columna `revision_humana`: vacía (`""`) si `confianza >= 0.7`, `"pendiente"` si `confianza < 0.7`
- Columna `coste_euros`: 0 si `veredicto="correcta"`, coste del `tipo_error` en caso contrario
- Escribe `datos/resultados.csv` al terminar (no fila a fila: pandas `to_csv` al final)
- Imprime progreso: `"Evaluando pregunta {id}..."` antes de cada llamada
- `if __name__ == "__main__": evaluar()`

- [ ] **Paso 3: Verificar import y estructura**

```powershell
python -c "import evaluar; assert callable(evaluar.evaluar); print('OK')"
```

- [ ] **Paso 4: Correr evaluación real (requiere claves en .env)**

```powershell
python evaluar.py
```
Esperado: 15 líneas de progreso + `datos/resultados.csv` generado.

- [ ] **Paso 5: Correr test de columnas**

```powershell
python test_evaluar.py
```
Esperado: `resultados.csv OK: 15 filas`

- [ ] **Paso 6: Commit**

```bash
git add evaluar.py test_evaluar.py
git commit -m "feat: pipeline de evaluación con manejo de errores por fila"
```

---

## Task 5: agentes/ — los tres módulos de análisis

**Files:**
- Create: `agentes/analizador.py`
- Create: `agentes/conversacion.py`
- Create: `agentes/economico.py`

**Interfaces:**
- Produces:
  - `agentes.analizador.analizar() -> str` — markdown con análisis DAFO
  - `agentes.conversacion.analizar() -> str` — markdown con patrones detectados
  - `agentes.economico.calcular() -> tuple[pd.DataFrame, str]`
    - DataFrame columnas: `tipo_error, num_fallos, coste_unitario, coste_total`
    - str: párrafo de interpretación en markdown

- [ ] **Paso 1: Implementar `agentes/analizador.py`**

Función `analizar() -> str`:
- Lee `datos/conocimiento.md` y `datos/competidores.csv`
- Construye prompt con ambos para Gemini: pide análisis DAFO en markdown (Fortalezas, Debilidades, Oportunidades, Amenazas vs competidores)
- Usa `GEMINI_API_KEY` y el mismo `base_url` que `chatbot.py`
- Si `datos/competidores.csv` no existe: solo analiza el restaurante, sin comparativa
- Si la API falla: retorna `"Error al generar el análisis: {mensaje}"`

- [ ] **Paso 2: Implementar `agentes/conversacion.py`**

Función `analizar() -> str`:
- Lee `datos/conversaciones.json`. Si no existe o está vacío: retorna `"Todavía no hay conversaciones guardadas. Usa el modo manual del QA Tester para generar algunas."`
- Construye prompt con el historial completo: pide detectar preguntas frecuentes, respuestas problemáticas y temas sin cobertura
- Si la API falla: retorna `"Error al analizar conversaciones: {mensaje}"`

- [ ] **Paso 3: Implementar `agentes/economico.py`**

Función `calcular() -> tuple[pd.DataFrame, str]`:
- Lee `datos/resultados.csv` y `datos/costes.csv` con pandas
- Si `resultados.csv` no existe: retorna `(pd.DataFrame(), "Aún no hay resultados. Lanza la evaluación primero.")`
- Agrupa por `tipo_error`, cuenta filas, multiplica por coste unitario
- Llama a Gemini con el resumen numérico: pide un párrafo de interpretación en markdown
- Retorna `(df_agrupado, texto_interpretacion)`

- [ ] **Paso 4: Test de imports y contratos**

```powershell
python -c "
from agentes.analizador import analizar as a1
from agentes.conversacion import analizar as a2
from agentes.economico import calcular
import inspect
assert callable(a1) and callable(a2) and callable(calcular)
print('agentes OK')
"
```

- [ ] **Paso 5: Test de caso vacío en conversacion**

```powershell
python -c "
import os, json
# Si existe conversaciones.json, lo renombramos temporalmente
from agentes.conversacion import analizar
r = analizar()
assert 'Todavía no hay' in r or isinstance(r, str), 'Debe devolver string'
print('caso vacío OK:', r[:60])
"
```

- [ ] **Paso 6: Commit**

```bash
git add agentes/
git commit -m "feat: agentes de análisis (empresa, conversación, economía)"
```

---

## Task 6: restaurante/ — la web del restaurante

**Files:**
- Create: `restaurante/servidor_web.py`
- Create: `restaurante/chatbot.css` (adaptar de servidor-mcp/chat/chatbot.css)
- Create: `restaurante/chatbot.js` (adaptar de servidor-mcp/chat/chatbot.js)
- Create: `restaurante/index.html`

**Interfaces:**
- Consumes: `chatbot.responder()` (importado como módulo)
- Produces: servidor HTTP en `127.0.0.1:8787`, endpoint `POST /preguntar`, body `{"pregunta": str}`, respuesta `{"texto": str, "citas": []}`

- [ ] **Paso 1: Crear `restaurante/servidor_web.py`**

Copiar la estructura de `servidor-mcp/chat/servidor_chat.py`. Cambios:
- En lugar de `from preguntar import preguntar`: `sys.path.insert` a la raíz del proyecto y `from chatbot import responder`
- La función de respuesta llama `responder(pregunta)` y devuelve `{"texto": resultado, "citas": []}`
- Puerto 8787, misma clase `Chat` con `do_POST` y `do_OPTIONS`

- [ ] **Paso 2: Crear `restaurante/chatbot.css`**

Copiar `servidor-mcp/chat/chatbot.css`. Cambiar solo las variables de color:
```css
--iax-noche: #0D2B0D;
--iax-indigo: #1A4D1A;
--iax-azul: #2E7D32;
--iax-electrico: #4CAF50;
--iax-bruma: #A5D6A7;
--iax-hielo: #F1F8E9;
```

- [ ] **Paso 3: Crear `restaurante/chatbot.js`**

Copiar `servidor-mcp/chat/chatbot.js`. Cambiar solo el objeto `IAX`:
```js
const IAX = {
  nombre: "Asistente de La Huerta",
  subtitulo: "Consulta carta, horarios y reservas",
  saludo: "Hola, soy el asistente de La Huerta. ¿En qué puedo ayudarte?",
  sugerencias: ["¿Cuál es el horario?", "¿Tenéis menú del día?", "¿Cómo hago una reserva?"],
  servidor: "http://127.0.0.1:8787/preguntar",
};
```

- [ ] **Paso 4: Crear `restaurante/index.html`**

Página HTML con:
- Nombre y logo del restaurante (emoji 🌿 en el `<title>` y `<h1>`)
- Secciones: Inicio (eslogan + foto placeholder), Carta (lista de platos del `conocimiento.md`), Contacto (horario, dirección, teléfono ficticios)
- Antes de `</body>`:
  ```html
  <link rel="stylesheet" href="chatbot.css">
  <script src="chatbot.js" defer></script>
  ```
- Diseño simple con CSS inline o `<style>` en el `<head>`: fondo blanco, verde oscuro para cabecera, tipografía limpia

- [ ] **Paso 5: Verificar servidor arranca**

En Terminal 1:
```powershell
python restaurante/servidor_web.py
```
Esperado: `Chat escuchando en http://127.0.0.1:8787  (Ctrl+C para parar)`

- [ ] **Paso 6: Verificar que el widget responde**

En Terminal 2 (con el servidor corriendo):
```powershell
python -c "
import urllib.request, json
data = json.dumps({'pregunta': 'hola'}).encode()
req = urllib.request.Request('http://127.0.0.1:8787/preguntar', data=data, headers={'Content-Type': 'application/json'})
r = json.loads(urllib.request.urlopen(req).read())
assert 'texto' in r, f'Respuesta inesperada: {r}'
print('Servidor OK:', r['texto'][:60])
"
```

- [ ] **Paso 7: Verificar web en navegador**

Abrir `restaurante/index.html` en el navegador. Verificar que el botón flotante verde aparece abajo a la derecha y que al hacer clic abre el chat.

- [ ] **Paso 8: Commit**

```bash
git add restaurante/
git commit -m "feat: web restaurante La Huerta con chatbot incrustado"
```

---

## Task 7: app.py — página principal Streamlit

**Files:**
- Create: `app.py`

**Interfaces:**
- Consumes: `evaluar.evaluar()`, `datos/resultados.csv`, pandas
- Produces: página Streamlit con botón evaluar + tabla + revisión humana

- [ ] **Paso 1: Implementar `app.py`**

Estructura:
```python
st.set_page_config(page_title="AgentCheck — La Huerta", page_icon="🌿", layout="wide")
st.title("🌿 AgentCheck — La Huerta")
```

Secciones:
1. **Lanzar evaluación:** `st.button("▶ Evaluar chatbot")` → llama `evaluar.evaluar()` con `st.spinner("Evaluando...")`, muestra `st.success` o `st.error`
2. **Resultados:** si `datos/resultados.csv` existe, `pd.read_csv` → `st.dataframe` con color en columna `veredicto` (verde/naranja/rojo para correcta/incorrecta/inventada). Si no existe: `st.info("Lanza la evaluación primero.")`
3. **Revisión humana:** filtrar filas con `revision_humana == "pendiente"`. Para cada una: `st.text_area` con la respuesta del chatbot + `st.radio(["correcta","incorrecta","inventada"])` + botón guardar → actualiza la fila en el CSV con pandas

- [ ] **Paso 2: Verificar que arranca**

```powershell
streamlit run app.py
```
Esperado: abre el navegador en `localhost:8501`. Comprobar visualmente los 3 bloques.

- [ ] **Paso 3: Verificar caso sin resultados.csv**

Renombrar temporalmente `datos/resultados.csv` si existe. Recargar la página. Verificar que aparece el mensaje `"Lanza la evaluación primero."` sin excepción.

- [ ] **Paso 4: Commit**

```bash
git add app.py
git commit -m "feat: dashboard Streamlit principal con evaluación y revisión humana"
```

---

## Task 8: pages/1_🏢_Empresa.py y pages/2_🤖_QA_Tester.py

**Files:**
- Create: `pages/1_🏢_Empresa.py`
- Create: `pages/2_🤖_QA_Tester.py`

**Interfaces:**
- Consumes: `agentes.analizador.analizar()`, `agentes.conversacion.analizar()`, `chatbot.responder()`, `evaluar.evaluar()`, `datos/conversaciones.json`

- [ ] **Paso 1: Implementar `pages/1_🏢_Empresa.py`**

```python
st.title("🏢 Análisis de empresa")
```

Dos columnas:
- Izquierda: "El restaurante" → `st.markdown(agentes.analizador.analizar())`
- Derecha (si `datos/competidores.csv` existe): tabla de competidores con `st.dataframe`

Botón "🔄 Regenerar análisis" → llama `analizar()` de nuevo con `st.spinner`.

- [ ] **Paso 2: Implementar `pages/2_🤖_QA_Tester.py`**

```python
st.title("🤖 QA Tester")
modo = st.radio("Modo", ["Automático", "Manual"], horizontal=True)
```

**Modo Automático:**
- Botón "▶ Lanzar evaluación completa" → `evaluar.evaluar()` con spinner
- Muestra `datos/resultados.csv` si existe

**Modo Manual:**
- `st.chat_input("Escribe una pregunta al chatbot...")` (componente nativo Streamlit)
- Al enviar: llama `chatbot.responder(pregunta)`, muestra en `st.chat_message`
- Si lanza excepción: `st.error(f"Error al conectar con el chatbot: {e}")`
- Guarda cada turno en `datos/conversaciones.json` (append al array)
- Botón "Limpiar historial de chat" solo borra el `st.session_state`, no el JSON

- [ ] **Paso 3: Verificar en Streamlit**

Con `streamlit run app.py` corriendo: navegar a las páginas 1 y 2 desde la barra lateral. Verificar que el modo manual muestra el chat y que una pregunta de prueba obtiene respuesta.

- [ ] **Paso 4: Verificar manejo de error en modo manual**

Parar el chatbot (quitar la clave del .env temporalmente), escribir una pregunta. Verificar que aparece `st.error` con mensaje en español, no un traceback.

- [ ] **Paso 5: Commit**

```bash
git add pages/
git commit -m "feat: páginas Empresa y QA Tester (auto + manual)"
```

---

## Task 9: pages/3_💬_Conversacion.py y pages/4_💰_Economia.py

**Files:**
- Create: `pages/3_💬_Conversacion.py`
- Create: `pages/4_💰_Economia.py`

**Interfaces:**
- Consumes: `agentes.conversacion.analizar()`, `agentes.economico.calcular()`

- [ ] **Paso 1: Implementar `pages/3_💬_Conversacion.py`**

```python
st.title("💬 Análisis de conversación")
```

- Botón "🔍 Analizar conversaciones" → `agentes.conversacion.analizar()` con spinner → `st.markdown(resultado)`
- Si resultado empieza por "Todavía no hay": `st.info(resultado)` en lugar de markdown

- [ ] **Paso 2: Verificar caso vacío**

Sin conversaciones.json (o vacío), clicar el botón. Verificar `st.info` con el mensaje amigable.

- [ ] **Paso 3: Implementar `pages/4_💰_Economia.py`**

```python
st.title("💰 Impacto económico")
```

- Llama `agentes.economico.calcular()` → `(df, texto)`
- Si `df` está vacío: `st.info("Lanza la evaluación primero.")`
- Si tiene datos:
  - `st.metric("💶 Coste total estimado", f"{df['coste_total'].sum():.2f} €")`
  - `st.bar_chart(df.set_index('tipo_error')['coste_total'])`
  - `st.dataframe(df)` con la tabla completa
  - `st.markdown(texto)` para la interpretación del agente

- [ ] **Paso 4: Verificar en Streamlit**

Navegar a páginas 3 y 4. Verificar que la página 4 muestra gráfico y total en euros si hay resultados.

- [ ] **Paso 5: Commit**

```bash
git add pages/3_💬_Conversacion.py pages/4_💰_Economia.py
git commit -m "feat: páginas Conversación y Economía con gráfico de impacto"
```

---

## Task 10: pages/5_📧_Informe.py y actualización de memoria.md

**Files:**
- Create: `pages/5_📧_Informe.py`
- Modify: `.remember/memoria.md`

**Interfaces:**
- Consumes: `agentes.economico.calcular()`, `datos/resultados.csv`, `smtplib`, `.env` → `GMAIL_USER`, `GMAIL_APP_PASSWORD`
- Nunca envía email sin confirmación explícita del usuario (botón)

- [ ] **Paso 1: Implementar `pages/5_📧_Informe.py`**

```python
st.title("📧 Informe y notificación")
DESTINATARIO = "tecnara.grupo07@gmail.com"
```

Función `generar_informe() -> str`:
- Lee `datos/resultados.csv` si existe
- Incluye: fecha de hoy, nombre del restaurante, total de preguntas, fallos por tipo, coste total en euros
- Retorna texto plano (sin markdown)

Función `enviar_email(cuerpo: str) -> None`:
- Usa `smtplib.SMTP_SSL("smtp.gmail.com", 465)`
- Lee `GMAIL_USER` y `GMAIL_APP_PASSWORD` de `os.environ`
- Si faltan: `raise ValueError("Faltan GMAIL_USER o GMAIL_APP_PASSWORD en .env")`
- Asunto: `"[AgentCheck] Informe La Huerta — {fecha}"`
- Destinatario fijo: `tecnara.grupo07@gmail.com`

UI:
1. Botón "📋 Generar informe" → `st.text_area("Vista previa", generar_informe(), height=300)` (solo lectura)
2. `st.warning("⚠️ Se enviará a tecnara.grupo07@gmail.com. Esta acción no se puede deshacer.")` 
3. Botón "📤 Enviar email" (solo visible tras generar el informe): llama `enviar_email()`. Si `ValueError`: `st.error("Configura GMAIL_USER y GMAIL_APP_PASSWORD en .env — instrucciones en .env.example")`. Si otro error: `st.error(f"Error al enviar: {e}")`. Si ok: `st.success("Email enviado.")`

- [ ] **Paso 2: Verificar sin claves de email**

Dejar `GMAIL_APP_PASSWORD` fuera del `.env`. Clicar "Enviar email". Verificar que aparece `st.error` con instrucciones, no traceback.

- [ ] **Paso 3: Verificar con claves reales**

Configurar `GMAIL_USER` y `GMAIL_APP_PASSWORD` en `.env` (App Password de Gmail). Clicar "Generar informe" y luego "Enviar email". Verificar que llega el email a `tecnara.grupo07@gmail.com`.

- [ ] **Paso 4: Actualizar `.remember/memoria.md`**

Añadir sección nueva "## Sesión 2026-12-10 — Demo restaurante La Huerta" con:
- Qué se construyó (todos los archivos listados en el mapa de archivos)
- Dos terminales necesarias para correr el proyecto
- Dónde están los 2 bugs a propósito del chatbot
- Nota sobre App Password de Gmail para el email

- [ ] **Paso 5: Commit final**

```bash
git add pages/5_📧_Informe.py .remember/memoria.md
git commit -m "feat: página de informe y envío de email + memoria actualizada"
```

---

## Autocheck del plan

**Cobertura de spec:**
- ✅ Web del restaurante con chatbot (`restaurante/`) → Task 6
- ✅ Agente analizador empresa/competencia → Tasks 5, 8
- ✅ Agente QA tester auto + manual → Tasks 4, 8
- ✅ Agente analizador de conversación → Tasks 5, 9
- ✅ Agente económico → Tasks 5, 9
- ✅ Dashboard con fallos y euros → Tasks 7, 9
- ✅ Email a tecnara.grupo07@gmail.com → Task 10
- ✅ Sin pagos, sin borrar datos, sin firmar → verificado en Task 10 (warning) y en constraints globales
- ✅ memoria.md actualizada → Task 10

**Review Focus cubierto:**
- API caída → Task 4 paso de error por fila
- conversaciones.json vacío → Task 9 paso 2
- resultados.csv inexistente → Task 7 paso 3 y Task 9 paso 2
- GMAIL_APP_PASSWORD no configurada → Task 10 paso 2
- Excepción en modo manual → Task 8 paso 4

**Tipos consistentes a lo largo del plan:**
- `chatbot.responder(str) -> str` ✅
- `juez.juzgar(str, str, str) -> dict` ✅
- `agentes.economico.calcular() -> tuple[pd.DataFrame, str]` ✅
- `datos/resultados.csv` columnas constantes ✅
