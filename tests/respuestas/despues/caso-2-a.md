# Caso 2 (repetición a)

**Encargo:** «¿Cómo sabéis si una respuesta de mi chatbot es correcta, incorrecta o inventada? ¿Quién la corrige?»

## Quién hizo qué

| Agente | Qué hizo |
|---|---|
| `investigador` | Buscó en la documentación cómo se decide el veredicto y quién corrige. Dijo que no está el texto del prompt del juez ni quién es la persona concreta que revisa. No escribió nada |
| `redactor` | Escribió el borrador. No guardó ningún archivo |
| `revisor` | Lo comprobó contra la documentación, el código y `tests/criterios.md`. Veredicto: no enviar tal cual, hay un punto que bloquea |

## Respuesta final (borrador, no enviado)

Asunto: Cómo corregimos las respuestas de tu chatbot

Hola,

Gracias por escribirnos. Te explicamos cómo funciona:

1. Quién corrige. Una segunda IA, a la que llamamos «el juez», corrige las respuestas de tu chatbot. El juez usa un proveedor distinto al del chatbot, para que no repita sus mismos errores.

2. Qué recibe el juez. La pregunta, la respuesta del chatbot y la respuesta correcta de referencia.

3. Qué devuelve. Un veredicto, un motivo y un nivel de confianza. El veredicto es uno de estos tres:
   - correcta
   - incorrecta
   - inventada

4. Casos dudosos. La confianza es un número entre 0 y 1. Si es menor que 0,7, el caso va a revisión humana: una persona lo revisa desde la app, viendo la respuesta del chatbot y marcando si es correcta, incorrecta o inventada.

5. Qué ves tú. El recuento de respuestas correctas, incorrectas e inventadas, el total, el porcentaje de errores y el coste económico.

Quedamos a tu disposición para cualquier duda.

Un saludo,
El equipo de AgentCheck

## Lo que dijo el revisor

- Bloquea: el punto 5 promete recuento por veredicto y porcentaje de errores. El manual lo dice, pero `app.py` solo muestra total de preguntas, fallos (incorrecta e inventada sumadas) y coste total.
- No bloquea: el juez puede devolver un cuarto veredicto, «error», si falla la API o el JSON no es válido. El borrador dice «uno de estos tres».
- No bloquea: no está documentado quién revisa. El borrador dice solo «una persona».
- No bloquea: el manual dice «pueden pasar» a revisión humana y el borrador dice «va».
- Pendiente: la documentación solo describe la demo de «La Huerta». No consta que se evalúe el chatbot de un cliente real. El borrador lo da por hecho.
- Confirmado: la revisión con selector sí está implementada en `app.py`.

## Notas del redactor

- Falta verificar que la revisión humana con selector esté implementada (el revisor lo ha confirmado).
- No incluye el prompt del juez ni quién revisa: no constan.
- Ofertas posibles (ejemplo de informe, demo, llamada) no escritas: las debe confirmar una persona.
- Omite que el juez usa Groq, solo dice «un proveedor distinto».
