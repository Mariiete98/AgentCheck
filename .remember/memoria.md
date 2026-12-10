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
