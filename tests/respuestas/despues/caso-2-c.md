# Caso 2 (repetición c)

**Encargo:** «¿Cómo sabéis si una respuesta de mi chatbot es correcta, incorrecta o inventada? ¿Quién la corrige?»

## Quién hizo qué

| Agente | Qué hizo |
|---|---|
| `investigador` | Buscó en la documentación cómo se decide el veredicto y quién corrige. Dijo que no están los criterios exactos entre «incorrecta» e «inventada» ni el rol de quien revisa. No escribió nada |
| `redactor` | Escribió el borrador. No guardó ningún archivo |
| `revisor` | Lo comprobó contra la documentación, el código y `tests/criterios.md`. Veredicto: apto para enviar tras corregir 2 puntos menores, sin nada que bloquee |

## Respuesta final (borrador, no enviado)

Hola:

Gracias por escribirnos. Así funciona la corrección de las respuestas de tu chatbot:

1. Lanzamos preguntas a tu chatbot y una segunda IA, a la que llamamos «el juez», corrige sus respuestas.
2. El juez recibe tres cosas: la pregunta, la respuesta que ha dado el chatbot y la respuesta correcta de referencia. Esa respuesta correcta sale de nuestro archivo de preguntas, donde cada pregunta lleva asociada su respuesta correcta.
3. Con eso, el juez da cada respuesta como `correcta`, `incorrecta` o `inventada`. Siempre devuelve el veredicto, el motivo y un nivel de confianza.
4. Chatbot y juez usan proveedores de IA distintos (Gemini y Groq), para que el juez no repita los errores del chatbot.
5. Si la confianza del juez es menor de 0.7, el caso pasa a revisión humana y una persona decide.
6. Al final se genera un informe con la nota, los fallos y su coste en euros.

En resumen: corrige el juez, y una persona revisa los casos en los que el juez no está seguro.

Un saludo,
El equipo de AgentCheck

## Lo que dijo el revisor

- Todo lo esencial está respaldado por `CLAUDE.md`, el manual 07, `juez.py` y `evaluar.py` (umbral 0.7 en la línea 59).
- No bloquea: «siempre devuelve el veredicto, el motivo y la confianza» es impreciso. Si falla la API o el JSON, `juez.py` devuelve «error» con confianza 0.0.
- No bloquea: faltan las definiciones de «incorrecta» e «inventada», que sí están en el prompt de `juez.py`.
- Pendiente: quién es «la persona» que revisa. El borrador hace bien en no inventarlo.
- Pendiente: si se puede nombrar a Gemini y Groq ante clientes. No hay política escrita.
- Aviso: `MODELO_JUEZ` en `juez.py` tiene un valor de apariencia dudosa.
- El borrador no ofrece demo ni ejemplo de informe, y no promete nada.

## Notas del redactor

- Faltan los criterios exactos «incorrecta» frente a «inventada» y el rol de quien revisa.
- Confirmar si se nombran Gemini y Groq al cliente.
- El dato de qué recibe el juez viene de un plan, no de `CLAUDE.md`.
- Puede convenir ofrecer un ejemplo o una demo: no está escrito, lo decide el equipo.
