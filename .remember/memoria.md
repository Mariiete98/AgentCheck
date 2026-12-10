# Memoria del proyecto AgentCheck

> Este archivo lo actualiza Claude al final de cada sesión significativa.
> No es un resumen técnico del código (eso está en CLAUDE.md): aquí van las
> decisiones tomadas, los problemas encontrados y el estado real del trabajo.

---

## Estado actual · 2026-12-10

**Rama activa:** `pruebaMCP`

### Qué hay construido

| Pieza | Estado | Dónde |
|---|---|---|
| Servidor MCP | Funciona | `servidor-mcp/servidor.py` |
| Tools MCP | 4 tools activas: `ver_bandeja`, `clasificar`, `guardar_respuesta`, `buscar_docs` | `servidor.py` |
| Cliente MCP | Funciona con Anthropic | `servidor-mcp/` (cliente.py en rama) |
| RAG — trocear | Implementado | `rag/indexar.py · trocear()` |
| RAG — búsqueda híbrida | Implementado (BM25 + vectores + RRF) | `rag/buscar.py` |
| Índice vectorial | Generado con Gemini embeddings | `servidor-mcp/indice.json` |
| Tool buscar_docs | Implementada y con test | `servidor.py` + `test_servidor.py` |
| Manual RAG | 7 archivos indexados | `servidor-mcp/manual/` |
| Chat web | Scaffold presente, no adaptado | `servidor-mcp/chat/` |

### Qué falta (conocido)

- `cliente.py` propio del equipo (el de referencia está en `ejemplo/cliente_referencia.py`).
- El chat web (`chat/`) aún no está conectado al servidor MCP real.
- No hay rama `main` actualizada con los cambios de `pruebaMCP`.

---

## Decisiones importantes

### 2026-12-01 — Estructura inicial
- Se integró el scaffold `servidor-mcp/` del curso tal cual, sin adaptarlo todavía.
- Se añadió `@servidor-mcp/CLAUDE.md` al CLAUDE.md raíz.

### 2026-12-05 ~ 2026-12-08 — Prácticas RAG
- `trocear()` se implementó paso a paso con el equipo (práctica 2).
- `rrf()` combina BM25 y vectores por posición (Reciprocal Rank Fusion).
- Se eligió Gemini para embeddings porque ya está en el stack del proyecto.
- El índice (`indice.json`) se genera con `uv run rag/indexar.py` dentro de `servidor-mcp/`.

### 2026-12-09 — Tool buscar_docs
- Se añadió `buscar_docs` a `servidor.py` para que Claude pueda consultar el manual via RAG.
- Devuelve fragmentos con cita en formato `archivo#encabezado`.
- Si no existe `indice.json`, devuelve error claro en lugar de romper.

---

## Problemas encontrados y cómo se resolvieron

| Problema | Solución |
|---|---|
| `rrf()` estaba vacía | Implementada en la práctica: suma de 1/(k+posición) por documento |
| `trocear()` no detectaba secciones vacías | Añadida comprobación de texto limpio antes de guardar el trozo |
| Tests no incluían `buscar_docs` | Añadida la tool a la lista en `test_servidor.py` |

---

## Próxima sesión

- [ ] Conectar el chat web al servidor MCP.
- [ ] Escribir `cliente.py` propio (o adaptar `cliente_referencia.py`).
- [ ] Hacer merge de `pruebaMCP` → `main` cuando el equipo lo valide.

---

## Sesión 2026-12-10 — Demo restaurante La Huerta

### Qué se construyó

| Archivo | Propósito |
|---|---|
| `requirements.txt`, `.env.example` | Config y dependencias |
| `datos/conocimiento.md` | Hechos reales del restaurante La Huerta |
| `datos/preguntas.csv` (15 filas) | Preguntas de evaluación |
| `datos/costes.csv` | Coste en euros por tipo de error |
| `datos/competidores.csv` | 3 restaurantes ficticios para DAFO |
| `chatbot.py` | Chatbot La Huerta (Gemini). **Bug 1:** dice lunes abierto (cerrado). **Bug 2:** dice paella sin gluten (tiene gluten+marisco). |
| `juez.py` | Juez IA (Groq). Devuelve JSON: {veredicto, motivo, confianza}. |
| `evaluar.py` | Pipeline: preguntas.csv → chatbot → juez → resultados.csv |
| `agentes/analizador.py` | DAFO con Gemini: conocimiento.md + competidores.csv |
| `agentes/conversacion.py` | Análisis de conversaciones guardadas |
| `agentes/economico.py` | Impacto en euros: lee resultados.csv + costes.csv |
| `restaurante/index.html` | Web del restaurante con chatbot incrustado |
| `restaurante/servidor_web.py` | Servidor HTTP puerto 8787 |
| `app.py` | Dashboard principal: evaluar + resultados + revisión humana |
| `pages/1_🏢_Empresa.py` | DAFO + tabla de competidores |
| `pages/2_🤖_QA_Tester.py` | QA auto (evaluar) + manual (chat directo) |
| `pages/3_💬_Conversacion.py` | Análisis de conversaciones |
| `pages/4_💰_Economia.py` | Gráfico de fallos + coste total en euros |
| `pages/5_📧_Informe.py` | Preview + envío de email a tecnara.grupo07@gmail.com |

### Para arrancar el proyecto (dos terminales)

**Terminal 1 — web del restaurante:**
```bash
python restaurante/servidor_web.py
# luego abrir restaurante/index.html en el navegador
```

**Terminal 2 — dashboard AgentCheck:**
```bash
streamlit run app.py
```

### Dónde están los bugs del chatbot

Ambos en `chatbot.py`, en el system prompt:
- **Bug 1 (horario):** le dice que el lunes abre a las 13:00. Realidad: CERRADO.
- **Bug 2 (alérgenos):** le dice que la Paella Valenciana no contiene gluten. Realidad: sí contiene gluten y marisco.

### Email (pages/5_📧_Informe.py)

Requiere Gmail App Password (no la contraseña normal de Gmail):
1. Activar verificación en 2 pasos en la cuenta Gmail.
2. Ir a: Cuenta Google → Seguridad → Contraseñas de aplicación.
3. Crear una para "Correo" → copiar la clave de 16 caracteres.
4. Añadir al `.env`: `GMAIL_USER=tucuenta@gmail.com` y `GMAIL_APP_PASSWORD=xxxxxxxxxxxxxxxx`

---

## Sesión 2026-12-10 — Puesta en marcha y explicación de uso

### Claves de API caducadas — cómo renovarlas gratis

Las claves de prueba del hackatón caducan. Se pueden crear nuevas sin coste:

- **Gemini** → aistudio.google.com → "Get API key" → "Create API key" → pegar en `.env` como `GEMINI_API_KEY=...`
- **Groq** → console.groq.com → registrarse → "API Keys" → "Create API Key" → pegar como `GROQ_API_KEY=...`
- **Gmail App Password** → opcional para la demo; si no está, el botón de email muestra un aviso en español sin romper nada.

El `.env` va en la raíz del proyecto (`AgentCheck/.env`), NO dentro de `servidor-mcp/`. Son entornos separados.

### Problema del entorno virtual de servidor-mcp

El venv de `servidor-mcp/` NO tiene las librerías del dashboard (`openai`, `streamlit`, etc.).
Si el prompt muestra `(servidor-mcp)`, hay que salir con `deactivate` antes de arrancar cualquier cosa del dashboard.

Síntoma: `ModuleNotFoundError: No module named 'openai'` al ejecutar `servidor_web.py` o `app.py`.
Solución: `deactivate` → `pip install -r requirements.txt` → volver a ejecutar.

### Cómo instalar las dependencias (una sola vez)

En una terminal sin el venv activado (sin `(servidor-mcp)` en el prompt), desde la raíz:
```
pip install -r requirements.txt
```

### Streamlit pide email al arrancar por primera vez

Es un aviso de bienvenida opcional. Pulsar Enter sin escribir nada para continuar.

### Cómo usar el chatbot del restaurante (vista del cliente)

1. Terminal 1: `python restaurante/servidor_web.py` (dejarlo corriendo)
2. Abrir `restaurante/index.html` en el navegador (doble clic o arrastrar al navegador)
3. Aparece la web de La Huerta con un botón verde flotante abajo a la derecha
4. Al hacer clic se abre el chat — el cliente escribe y el chatbot responde
5. Preguntas para ver los bugs a propósito: "¿Abrís el lunes?" y "¿La paella tiene gluten?"

Esto simula lo que vería un cliente real del restaurante.

### Cómo usar el dashboard AgentCheck (vista del evaluador / startup)

Terminal 2: `streamlit run app.py` → se abre en http://localhost:8501

| Sección | Qué hace el evaluador |
|---|---|
| **Inicio** | Pulsa "▶ Evaluar chatbot" → AgentCheck lanza las 15 preguntas al chatbot, el juez las corrige y aparece la tabla coloreada (verde=bien, naranja=fallo, rojo=inventado). Las filas con baja confianza bajan a "Revisión humana" para que una persona decida. |
| **🏢 Empresa** | Ver el análisis DAFO del restaurante vs competidores. Pulsa "🔄 Regenerar" para refrescarlo. |
| **🤖 QA Tester** | Modo Automático: mismo botón de evaluar. Modo Manual: el evaluador chatea directamente con el chatbot para probar casos concretos que no están en el CSV. Las conversaciones se guardan. |
| **💬 Conversación** | Después de chatear en modo manual, pulsa "🔍 Analizar" → Gemini detecta patrones, preguntas frecuentes y puntos débiles del chatbot. |
| **💰 Economía** | Se carga sola. Muestra cuánto cuestan los fallos detectados en euros, con gráfico de barras por tipo de error. |
| **📧 Informe** | Genera un resumen de texto → lo puedes revisar → pulsa "Enviar email" para mandarlo a tecnara.grupo07@gmail.com (requiere App Password configurado). |

### Flujo completo de demo (5 minutos)

1. Terminal 1: arrancar servidor del restaurante
2. Abrir `restaurante/index.html` → mostrar el chatbot del restaurante al público
3. Terminal 2: `streamlit run app.py`
4. Dashboard → Inicio → "▶ Evaluar chatbot" → mostrar los fallos detectados
5. Dashboard → 💰 Economía → mostrar el coste en euros de los errores
6. Dashboard → 🤖 QA Tester → Modo Manual → preguntar "¿Abrís el lunes?" → ver el bug en directo
7. Dashboard → 📧 Informe → generar y (opcionalmente) enviar el email

---

## Sesión 2026-12-10 — Oficina interactiva y correcciones finales

### `pages/0_🏠_Oficina.py` — reescritura completa

Sustituye la versión anterior (3 robots en escritorios separados) por una **sala de oficina literal vista de frente** con interacción entre robots al detectar un reporte.

**Sala:** paredes oscuras, ventanas con ciudad iluminada, suelo cuadriculado, 3 luces de techo con haces, zócalo.

**3 robots en sus mesas (idle: bobbing suave):**

| Robot | Color | Mesa |
|---|---|---|
| Analizador | Verde | Monitor con cuadrícula DAFO (F/D/O/A) |
| Conversación | Cian | Monitor con fragmentos de chat |
| Económico | Rojo | Monitor con `€{coste_total}` leído de `resultados.csv` |

**Secuencia de animación cuando llega un reporte** (se activa con botón o automáticamente si existe `datos/resultados.csv`, y se repite cada 8 s):

1. Señal roja "NUEVO REPORTE" vuela por la sala de derecha a izquierda
2. Globos de diálogo aparecen en los 3 robots
3. Los robots caminan al centro (animación walking con vaivén)
4. Se enciende proyector holográfico central con `€X · N fallos`
5. Robot 3 (Económico) entra en modo **stressed**: tiembla, suelta vapor, ojos rápidos, barras del pecho parpadean
6. Los robots señalan el holograma con los brazos
7. Tras ~10 segundos vuelven a sus mesas y el ciclo se reinicia

**Implementación:** HTML/CSS/JS puro incrustado con `st.components.v1.html(HTML, height=560)`. Python lee `resultados.csv` antes de generar el HTML e inyecta `coste_total` y `num_fallos` con f-string.

### Corrección `datos/preguntas.csv`

Línea 9 tenía `€18,00.` sin comillas → pandas lo leía como 6 campos y lanzaba `Error tokenizing data`. Corregido a `"€18,00."`.

### Modelos de API actualizados (claves caducadas)

| Archivo | Variable | Valor actual |
|---|---|---|
| `chatbot.py` | `MODELO_CHATBOT` | `gemini-3-flash-preview` |
| `juez.py` | `MODELO_JUEZ` | `openai/gpt-oss-120b` |
| `agentes/*.py` | `MODELO` | `gemini-3-flash-preview` |

Los modelos anteriores (`gemini-2.0-flash`, `llama-3.3-70b-versatile`) devolvían 404 con las claves gratuitas actuales de este equipo.
