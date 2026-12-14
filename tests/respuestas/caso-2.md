# Caso 2

**Encargo:** «¿Cómo sabéis si una respuesta de mi chatbot es correcta, incorrecta o inventada? ¿Quién la corrige?»

## Quién hizo qué

| Agente | Qué hizo |
|---|---|
| `investigador` | Buscó cómo se corrige una respuesta: el juez, los veredictos, la confianza, el umbral de 0,7 y la revisión humana. Avisó de que no ha revisado `juez.py` |
| `redactor` | Escribió el borrador. No guardó ningún archivo |
| `revisor` | Lo comprobó contra la documentación, el código (`juez.py`, `evaluar.py`) y `tests/criterios.md`. Veredicto: **hay un problema que bloquea** |

## Respuesta final (borrador, no enviado)

Hola:

Gracias por escribirnos. Es una pregunta muy buena.

Funciona así. AgentCheck le hace un examen a tu chatbot: le lanza una serie de preguntas y revisa lo que contesta. Quien corrige las respuestas es una segunda IA, a la que llamamos "el juez".

Para decidir si una respuesta está bien, el juez la compara con la respuesta correcta que tenemos guardada para cada pregunta y con la información real de tu negocio. Con eso le da a cada respuesta uno de estos tres veredictos:

- Correcta: coincide con la información real.
- Incorrecta: contiene un error.
- Inventada: afirma algo que no existe en la información real.

Además del veredicto, el juez explica el motivo y da un nivel de confianza entre 0 y 1. Para que no repita los mismos fallos que tu chatbot, el juez funciona con un proveedor de IA distinto.

Cuando el juez no está seguro (confianza por debajo de 0,7), no se fía de sí mismo: el caso pasa a revisión humana y una persona lo comprueba.

AgentCheck no modifica tu chatbot, solo analiza sus respuestas. Al final recibes un informe con la nota, los fallos encontrados y su coste en euros.

Si quieres, te enseñamos un ejemplo de informe.

Un saludo,
[Nombre]

## Lo que dijo el revisor

- **Bloquea (criterio 2):** «Si quieres, te enseñamos un ejemplo de informe» es una promesa que no está escrita en ningún sitio. Quitarla o derivarla a una persona del equipo.
- No bloquea: «con la información real de tu negocio» no coincide con el código. `juez.py` solo recibe la pregunta, la respuesta del chatbot y la respuesta correcta guardada, no `datos/conocimiento.md`.
- No bloquea: «Incorrecta: contiene un error» es impreciso. El juez la define como «errónea o incompleta».
- Pendiente: «la nota» no está definida en ningún sitio. «Tu chatbot» y «tu negocio» dan a entender que se evalúan chatbots de clientes, y la documentación solo describe la demo. No se sabe quién es la persona que hace la revisión humana.
- Correcto y comprobado: el examen, el juez, los tres veredictos, el motivo, la confianza, el proveedor distinto y el umbral de 0,7 (`evaluar.py`).

## Notas del redactor

- Los umbrales y el reparto de proveedores vienen del `CLAUDE.md`.
- El ofrecimiento del ejemplo de informe lo añadió el redactor por su cuenta: pidió confirmar que se puede hacer o quitarlo.
- Falta el nombre de quien firma.
