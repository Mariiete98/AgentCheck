# AgentCheck

Herramienta de control de calidad para chatbots de IA, creada para un hackatón (equipo de 3, 10 horas en total).
AgentCheck hace un "examen" a un chatbot: le lanza preguntas, una segunda IA (el juez) corrige las respuestas,
una persona revisa los casos dudosos y se genera un informe con la nota, los fallos y su coste en euros.

## Contexto del equipo

- Somos principiantes en programación. Explica el código paso a paso, comenta las partes importantes en español
  y no des por sabidos los conceptos básicos.
- Prioriza código simple y legible antes que código "elegante". Mejor 20 líneas claras que 5 ingeniosas.
- Tenemos solo 10 horas: si una petición se sale del alcance del MVP, avísanos antes de implementarla.

## Stack (todo gratuito)

- Python 3.11 o superior
- Streamlit: interfaz web
- pandas: leer y escribir CSV y calcular resultados
- Librería `openai` para hablar con las dos IA (ambas usan el formato de OpenAI):
  - Chatbot: Google Gemini (nivel gratuito) → `base_url="https://generativelanguage.googleapis.com/v1beta/openai/"`
  - Juez: Groq (nivel gratuito) → `base_url="https://api.groq.com/openai/v1"`
- python-dotenv: leer las claves desde `.env`
- Datos en archivos CSV (no usamos base de datos)

## Comandos

```bash
pip install -r requirements.txt   # instalar dependencias
python evaluar.py                 # lanzar el examen desde la terminal
streamlit run app.py              # abrir la app en el navegador
```

## Estructura del proyecto

```
app.py                # interfaz en Streamlit: botón "Evaluar", tabla de resultados, revisión humana, informe
chatbot.py            # chatbot del restaurante (Gemini) con 2 fallos a propósito
juez.py               # IA juez (Groq): devuelve veredicto, motivo y confianza en JSON
evaluar.py            # lee preguntas.csv, pregunta al chatbot, llama al juez y guarda resultados.csv
datos/
  conocimiento.md     # la "verdad" del restaurante: horarios, menú, precios, normas
  preguntas.csv       # 15 preguntas con su respuesta correcta
  costes.csv          # coste en euros de cada tipo de error
  resultados.csv      # salida del examen (se genera automáticamente)
.env                  # claves de API (NUNCA se sube a GitHub)
.env.example          # plantilla de .env sin claves reales
```

## Formato de los datos

- `preguntas.csv`: `id,tipo,pregunta,respuesta_correcta,tipo_error`
  - `tipo`: `normal`, `limite` o `trampa`
- `costes.csv`: `tipo_error,coste_euros`
- `resultados.csv`: `id,pregunta,respuesta_chatbot,veredicto,motivo,confianza,revision_humana,coste_euros`
  - `veredicto`: `correcta`, `incorrecta` o `inventada`
  - `confianza`: número entre 0 y 1; si es menor que 0.7, el caso va a revisión humana

El juez debe responder SIEMPRE en JSON válido, por ejemplo:

```json
{"veredicto": "inventada", "motivo": "Confirma mesa el lunes y el restaurante cierra", "confianza": 0.92}
```

## Reglas de subagentes

- En las definiciones de subagentes, cita siempre el nombre exacto de la variable, función o sección del fichero al que haces referencia — nunca solo el nombre del fichero.

## Reglas importantes

- Las claves van en `.env` (`GEMINI_API_KEY` y `GROQ_API_KEY`). Nunca escribas claves en el código.
- `.env` debe estar en `.gitignore`.
- Usa solo datos inventados (el restaurante "La Huerta" es ficticio). El nivel gratuito de Gemini puede usar lo que enviamos.
- Chatbot y juez deben usar proveedores distintos, para que el juez no repita los errores del chatbot.
- Guarda siempre las respuestas en `resultados.csv`: si la API falla en la demo, mostramos los resultados guardados.
- Los nombres de los modelos cambian: no los inventes; deja una variable `MODELO_CHATBOT` y `MODELO_JUEZ` al inicio de cada archivo.
- Maneja los errores de la API con mensajes claros en español (por ejemplo, "Límite gratuito alcanzado, espera un minuto").

## Fuera del alcance (no implementar salvo que lo pidamos)

- Generador automático de preguntas
- Base de datos (SQLite u otra)
- Usuarios, login o despliegue en internet
- Integración con CI/CD

## Roles del equipo

- A. IA: `chatbot.py` y `juez.py`
- B. Datos y QA: `datos/`, `evaluar.py` y comprobar al juez
- C. Interfaz y presentación: `app.py` y diapositivas

@servidor-mcp/CLAUDE.md
