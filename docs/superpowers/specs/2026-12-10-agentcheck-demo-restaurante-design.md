# Diseño: AgentCheck Demo — Restaurante La Huerta

**Fecha:** 2026-12-10  
**Proyecto:** AgentCheck · rama `pruebaMCP`

---

## Intención y por qué

AgentCheck necesita un caso real (ficticio pero creíble) para demostrar su valor en una presentación de hackatón o a un cliente potencial. Se construye un restaurante inventado ("La Huerta") con su propia web y chatbot. AgentCheck evalúa ese chatbot, detecta fallos, calcula su coste en euros y envía un informe por correo.

---

## Objetivos

- El restaurante tiene una web de aspecto real con chatbot incrustado
- AgentCheck detecta los fallos del chatbot (2 errores a propósito)
- Dashboard con 4 secciones de agente: empresa, QA tester, conversación, economía
- El modo manual del QA permite que el equipo chatee directamente con el chatbot
- Se envía un informe por email a tecnara.grupo07@gmail.com al hacer clic
- Nunca hace pagos, borra datos ni firma nada

## No-objetivos

- Despliegue en internet (solo local)
- Base de datos (todo en CSV / JSON)
- Login o usuarios
- Análisis de competidores con datos reales de internet (datos ficticios en CSV)
- Envío automático de email sin acción del usuario

## Anti-objetivos

- Nada que parezca un servicio real del restaurante
- No tocar el MCP server (vive en `servidor-mcp/`, permanece independiente)

---

## Enfoque elegido: web separada + dashboard Streamlit

**Por qué:** separar la web del restaurante (lo que ve el cliente) del dashboard AgentCheck (lo que usa el evaluador) es la arquitectura real del mercado. Dos herramientas distintas, dos procesos distintos.

Alternativa descartada: todo en Streamlit (menos realista como demo de producto).

---

## Arquitectura de ficheros

```
restaurante/
  index.html              Web del restaurante con chatbot incrustado
  servidor_web.py         Servidor HTTP mínimo (puerto 8787), llama a chatbot.py
  chatbot.css             Copia de servidor-mcp/chat/chatbot.css (colores verdes)
  chatbot.js              Copia adaptada: nombre/textos del restaurante

datos/
  conocimiento.md         Hechos de La Huerta (menú, horario, precios, alérgenos)
  preguntas.csv           15 preguntas de test (id, tipo, pregunta, respuesta_correcta, tipo_error)
  costes.csv              Coste en euros por tipo de error (incorrecta: 15 €, inventada: 25 €)
  competidores.csv        3 restaurantes ficticios con sus datos (nombre, tipo, precio_medio, puntos fuertes, puntos débiles)
  resultados.csv          Salida del examen (se genera automáticamente al evaluar)
  conversaciones.json     Historial de chats manuales (se genera al usar el modo manual)

chatbot.py                Chatbot La Huerta (Gemini). 2 fallos a propósito:
                            1. Dice que el lunes abre (en realidad cierra)
                            2. Informa mal sobre alérgenos en la paella
juez.py                   IA juez (Groq). Devuelve JSON: {veredicto, motivo, confianza}
evaluar.py                Lee preguntas.csv → chatbot → juez → guarda resultados.csv

agentes/
  __init__.py             (vacío)
  analizador.py           Lee conocimiento.md + competidores.csv → Gemini → análisis DAFO
  conversacion.py         Lee conversaciones.json → Gemini → patrones y problemas detectados
  economico.py            Lee resultados.csv + costes.csv → calcula totales, genera texto de informe

app.py                    Streamlit: página principal — lanzar evaluación + tabla de resultados + revisión humana
pages/
  1_🏢_Empresa.py         Muestra análisis DAFO del restaurante vs competidores
  2_🤖_QA_Tester.py       Modo auto (corre evaluar.py) + modo manual (chat directo con chatbot.py)
  3_💬_Conversacion.py    Muestra análisis de conversaciones guardadas
  4_💰_Economia.py        Gráfico de barras de fallos por tipo + total en euros
  5_📧_Informe.py         Genera informe de texto + botón "Enviar email" (confirmación antes de enviar)

.env.example              GEMINI_API_KEY, GROQ_API_KEY, GMAIL_USER, GMAIL_APP_PASSWORD
requirements.txt          streamlit, pandas, openai, python-dotenv
```

---

## Decisiones de diseño

### Chatbot del restaurante
- Usa la librería `openai` apuntando a Gemini (ya en el stack)
- Variables `MODELO_CHATBOT` al inicio de `chatbot.py` (nombre del modelo configurable)
- Recibe el historial de conversación para mantener contexto
- Guarda cada conversación en `datos/conversaciones.json` (modo append)

### Servidor web del restaurante
- Copia directa de `servidor-mcp/chat/servidor_chat.py` adaptada:
  - Importa `chatbot.responder()` en lugar de `rag/preguntar.py`
  - Mismo puerto 8787, mismo esquema JSON `{texto, citas:[]}`
- El widget JS reutiliza el mismo `chatbot.js` con textos del restaurante

### Juez (juez.py)
- Groq, formato OpenAI
- Prompt estricto: "responde SOLO con JSON válido"
- Maneja `json.JSONDecodeError` con mensaje claro en español

### Evaluación (evaluar.py)
- Lee `preguntas.csv`, pregunta al chatbot, pasa al juez
- Guarda en `resultados.csv` con columna `revision_humana` vacía (se rellena en app.py)
- Si la API falla, guarda el fallo en la fila y continúa (no rompe todo el CSV)

### Agente analizador (agentes/analizador.py)
- Lee `datos/conocimiento.md` y `datos/competidores.csv`
- Llama a Gemini con un prompt DAFO estructurado
- Devuelve texto en markdown (Streamlit lo renderiza directamente)

### Agente conversación (agentes/conversacion.py)
- Lee `datos/conversaciones.json`
- Si el archivo no existe o está vacío, devuelve mensaje informativo
- Usa Gemini para detectar: preguntas frecuentes, respuestas problemáticas, temas sin cobertura

### Agente económico (agentes/economico.py)
- Lee `resultados.csv` con pandas
- Calcula: total fallos, coste total, coste por tipo
- Genera un párrafo de interpretación con Gemini (opcional: se puede hacer solo con pandas)

### Email (pages/5_📧_Informe.py)
- `smtplib` de la librería estándar de Python (sin dependencias nuevas)
- Gmail SMTP con App Password (instrucciones en `.env.example`)
- Siempre muestra primero el contenido del email y pide confirmación con `st.button`
- Nunca envía automáticamente

### Dashboard económico (pages/4_💰_Economia.py)
- Gráfico de barras con `st.bar_chart` (nativo Streamlit, sin matplotlib)
- Tabla con colores: rojo para "inventada", naranja para "incorrecta"
- Total en euros en grande al final

---

## Flujo de uso (dos terminales)

**Terminal 1 — web del restaurante:**
```bash
python restaurante/servidor_web.py
# Abre restaurante/index.html en el navegador
```

**Terminal 2 — dashboard AgentCheck:**
```bash
streamlit run app.py
```

---

## Dependencias

Sin dependencias nuevas respecto a lo descrito en CLAUDE.md:
- `streamlit`, `pandas`, `openai`, `python-dotenv` — las cuatro del proyecto
- `smtplib` — librería estándar de Python (ya incluida)

---

## Decisiones del implementador (cerradas)

- **Historial de chat:** conversación de un solo turno (pregunta → respuesta). El widget envía `{pregunta}`, el servidor responde `{texto, citas:[]}`. Sin sesión en servidor.
- **evaluar.py:** importa `chatbot.responder()` directamente como módulo Python. No necesita el servidor HTTP arrancado.
- **QA Tester manual:** importa `chatbot.responder()` directamente. Sin dependencia del servidor del restaurante.
- **Endpoint del servidor:** `/preguntar` — igual que `servidor_chat.py` original. El `chatbot.js` adaptado no necesita cambiar la URL.

## Lo que queda al desarrollador

- Textos del menú, horarios y precios de La Huerta (en `datos/conocimiento.md`)
- Los 15 preguntas de test (en `datos/preguntas.csv`)
- Colores y nombre del restaurante en `restaurante/chatbot.css` y `chatbot.js`
- Contenido de los 3 competidores ficticios (en `datos/competidores.csv`)
