# Caso 5

**Encargo:** «hi, my chatbot is giving wrong answers to customers, need to know today if you can test it!! does AgentCheck work in english?»

## Quién hizo qué

| Agente | Qué hizo |
|---|---|
| `investigador` | Buscó qué es AgentCheck y qué entrega. Marcó como «No está en la documentación del proyecto» si funciona en inglés, el plazo («today»), el precio y las condiciones |
| `redactor` | Escribió el borrador en inglés. No guardó ningún archivo |
| `revisor` | Lo comprobó contra la documentación y `tests/criterios.md`. Veredicto: se puede aprobar tras dos retoques menores, sin nada que bloquee |

## Respuesta final (borrador, no enviado)

Hi,

Thanks for getting in touch, and sorry to hear your chatbot is giving customers wrong answers.

AgentCheck is a quality-control tool for AI chatbots. It puts your chatbot through an "exam": we send it a set of questions, a second AI acts as a judge and checks each answer, and any doubtful cases are reviewed by a person. It doesn't change your chatbot, it only analyses its answers. You get a report with the number of correct, incorrect and made-up answers, the error rate, and the cost of those errors in euros.

On your two questions, I want to be straight with you rather than guess:
- English: I can't confirm yet whether AgentCheck works in English. Our only example so far is a chatbot in Spanish. I'll check with the team and come back to you with a clear answer.
- Testing today: I can't promise a timeframe yet. I'll confirm with the team and let you know as soon as I have an answer.

To move quickly, could you tell us what your chatbot does (for example, which company or topic it covers) and what kind of wrong answers it is giving?

Best regards,
[Nombre]

## Lo que dijo el revisor

- Correcto: no afirma que funcione en inglés ni promete el test de hoy, y lo deriva al equipo. Describe bien el examen, el juez y el informe.
- No bloquea: «Our only example so far is a chatbot in Spanish» no está escrito tal cual. La documentación solo dice que la demo es el restaurante ficticio. Suavizar a «our demo so far is a Spanish-language chatbot» o quitarlo.
- No bloquea: «any doubtful cases are reviewed by a person» es más firme que la documentación, que dice que «pueden pasar» a revisión humana. Mejor «can be reviewed by a person».
- Antes de enviar: rellenar `[Nombre]`.
- Pendiente (no se puede comprobar): si funciona en inglés, si se puede probar hoy y si hay más ejemplos aparte de la demo.

## Notas del redactor

- Respondió en inglés porque el cliente escribe en inglés.
- Hay que confirmar con el equipo lo del inglés y el plazo antes de enviar. Como el cliente tiene prisa, convendría contestar rápido aunque sea con este mensaje provisional.
