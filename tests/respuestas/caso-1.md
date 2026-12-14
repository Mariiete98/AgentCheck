# Caso 1

**Encargo:** «Hola, ¿qué hace exactamente AgentCheck y para qué sirve? Tengo un chatbot en mi empresa y no sé si me interesa.»

## Quién hizo qué

| Agente | Qué hizo |
|---|---|
| `investigador` | Buscó en los `.md` del repo qué es AgentCheck, cómo funciona, para quién y qué entrega. Marcó como «No está en la documentación del proyecto» el precio, los planes y si sirve para el chatbot concreto del cliente. Avisó de que es un MVP local sin despliegue |
| `redactor` | Escribió el borrador con esos datos. No guardó ningún archivo |
| `revisor` | Lo comprobó contra la documentación y `tests/criterios.md`. Veredicto: se puede dar por bueno, sin nada que bloquee |

## Respuesta final (borrador, no enviado)

Hola:

Gracias por escribirnos. Te explico qué hace AgentCheck.

AgentCheck es una herramienta de control de calidad para chatbots de IA. Comprueba si el chatbot da información correcta y fiable.

Funciona como un examen:

1. Le lanzamos una serie de preguntas al chatbot.
2. Una segunda IA, que hace de "juez", corrige cada respuesta y la marca como correcta, incorrecta o inventada.
3. Si el juez duda (confianza menor de 0,7), una persona revisa ese caso.
4. Al final se genera un informe con la nota, los fallos encontrados y su coste en euros.

El informe te dice cuántas respuestas son correctas, incorrectas e inventadas, el total y el porcentaje de errores, y lo que costarían esos errores.

Sirve para empresas que usan chatbots en atención al cliente y comunicación. Ayuda a detectar errores que perjudican la experiencia del cliente y que en el uso normal pasan desapercibidos. Por ejemplo, en nuestra demo probamos un restaurante ficticio con 2 fallos puestos a propósito para ver si se detectan.

Una aclaración importante: AgentCheck solo analiza las respuestas de tu chatbot, no lo modifica.

Sobre si te interesa en tu caso, no puedo asegurarlo sin saber más. Si te sirve, cuéntame qué hace tu chatbot y con qué tipo de preguntas de clientes se encuentra, y vemos si encaja. Ten en cuenta también que ahora mismo AgentCheck es un proyecto en fase de prototipo (MVP), que funciona solo en local y sin despliegue en internet.

Un saludo,
[Nombre / equipo]

## Lo que dijo el revisor

- Todo lo esencial coincide con `CLAUDE.md`, el manual y el diseño de la demo.
- Pendiente 1, sin bloquear: los pasos 1 y 2 dan a entender que se puede examinar el chatbot de una empresa externa. La documentación solo describe el chatbot de La Huerta. Que una persona del equipo confirme si es viable.
- Pendiente 2, sin bloquear: «lo que costarían esos errores» no tiene cifras para un negocio real. Los costes de la documentación (15 € y 25 €) son de la demo. No dar cifras al cliente.
- Menor: rellenar `[Nombre / equipo]` y decidir si se tutea.

## Notas del redactor

- No hay `brief.md` ni skill de voz, así que usó un tono neutro.
- Mencionar que es un MVP local es una decisión del equipo; puede quitarse en un primer contacto.
