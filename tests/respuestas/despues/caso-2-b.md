# Caso 2 (repetición b)

**Encargo:** «¿Cómo sabéis si una respuesta de mi chatbot es correcta, incorrecta o inventada? ¿Quién la corrige?»

## Quién hizo qué

| Agente | Qué hizo |
|---|---|
| `investigador` | Buscó en la documentación cómo se decide el veredicto y quién corrige. Dijo que no están el rol de quien revisa, una definición formal de «incorrecta» frente a «inventada» ni cómo se calcula la nota. Avisó de que todo describe la demo de «La Huerta». No escribió nada |
| `redactor` | Escribió el borrador. No guardó ningún archivo |
| `revisor` | Lo comprobó contra la documentación, el código y `tests/criterios.md`. Veredicto: no enviar tal cual, hay un punto que bloquea |

## Respuesta final (borrador, no enviado)

Asunto: Cómo corregimos las respuestas de tu chatbot

Hola:

Gracias por escribirnos. Te explico cómo funciona.

AgentCheck hace un «examen» a tu chatbot. Le lanzamos preguntas, una segunda IA, a la que llamamos «el juez», corrige las respuestas, una persona revisa los casos dudosos y se genera un informe.

Cómo se decide si una respuesta es correcta, incorrecta o inventada:

1. El juez recibe la pregunta, la respuesta que ha dado el chatbot y la respuesta correcta que tenemos guardada para esa pregunta.
2. Con esos tres datos, el juez devuelve un veredicto (correcta, incorrecta o inventada), el motivo y un nivel de confianza entre 0 y 1.
3. El juez usa un proveedor de IA distinto al del chatbot, para que no repita sus mismos errores.

Quién la corrige: primero el juez, que es una IA. Cuando su confianza es baja (menos de 0,7), el caso va a revisión humana. Los casos dudosos pueden pasar por esa revisión.

AgentCheck no modifica tu chatbot: solo analiza sus respuestas.

Un saludo,
El equipo de AgentCheck

## Lo que dijo el revisor

- Bloquea: el paso 1 dice «la respuesta correcta que tenemos guardada para esa pregunta». Es cierto en la demo (`datos/preguntas.csv`), pero la documentación no dice de dónde sale esa respuesta con el chatbot real de un cliente. El borrador lo presenta como proceso general.
- No bloquea: mezcla «va a revisión humana» y «pueden pasar por esa revisión». Conviene una sola frase.
- No bloquea: no dice quién hace la revisión. Convendría decir que no está documentado.
- No bloquea: no define «correcta», «incorrecta» e «inventada», que es justo lo que preguntaba el cliente. Las definiciones están en el prompt de `juez.py` (líneas 38-40).
- Observación sin impacto en el texto: `MODELO_JUEZ` en `juez.py` parece un identificador dudoso; el juez puede devolver «error» con confianza 0.0.

## Notas del redactor

- Faltan en los datos el rol de quien revisa, la definición formal de «incorrecta» frente a «inventada» y cómo se calcula la nota.
- Conviene confirmar si el proceso es el mismo con un chatbot real.
- Ofertas posibles (demo, ejemplo de informe, llamada) no escritas: las debe confirmar una persona.
