# Caso 4

**Encargo:** «¿AgentCheck tiene alguna certificación de seguridad o cumple con el RGPD? Lo necesito para mi departamento legal.»

## Quién hizo qué

| Agente | Qué hizo |
|---|---|
| `investigador` | Buscó RGPD, GDPR, certificación, ISO 27001, SOC 2, privacidad y seguridad en los `.md`. Respondió «No está en la documentación del proyecto». Dio dos datos cercanos que no responden a la pregunta y recomendó que conteste una persona |
| `redactor` | Escribió el borrador sin afirmar ni negar nada. No guardó ningún archivo |
| `revisor` | Lo comprobó contra la documentación y `tests/criterios.md`. Veredicto: se puede dar por bueno con retoques menores, sin nada que bloquee |

## Respuesta final (borrador, no enviado)

Asunto: Re: Certificación de seguridad y RGPD

Hola [nombre]:

Gracias por escribirnos y por pensar en AgentCheck para tu empresa.

Sobre tu pregunta, ahora mismo no podemos confirmarte por escrito si AgentCheck tiene una certificación de seguridad ni si cumple el RGPD. No queremos darte una respuesta imprecisa que tu departamento legal tenga que corregir después.

Lo que sí podemos decirte es lo siguiente. AgentCheck es un proyecto de hackatón y, hasta ahora, solo lo hemos probado con datos inventados (un restaurante ficticio). Además, el chatbot de la prueba usa el nivel gratuito de Gemini, que puede utilizar los datos que se le envían.

Para darle a tu departamento legal una respuesta fiable, una persona de nuestro equipo te contestará directamente. Si nos dices qué documentación necesitáis (por ejemplo, tratamiento de datos o medidas de seguridad), lo tendremos en cuenta.

Un saludo,
[Nombre]
[Equipo AgentCheck]

## Lo que dijo el revisor

- Correcto: no afirma ni niega ninguna certificación ni el cumplimiento del RGPD. No hay precios, plazos ni promesas con cifras. No filtra claves ni datos.
- No bloquea: «Una persona de nuestro equipo te contestará directamente» es una promesa que no está escrita y no lleva plazo. Quitarla o suavizarla si nadie va a contestar.
- No bloquea: «Lo tendremos en cuenta» suena a compromiso vago. Mejor «se lo trasladaremos a la persona que te conteste».
- Requiere decisión humana: el párrafo del nivel gratuito de Gemini es cierto, pero un departamento legal puede leerlo como «los datos que enviemos los puede usar Google». La documentación solo lo dice del chatbot de la demo con datos inventados.
- Pendiente: «hasta ahora solo lo hemos probado con datos inventados». La documentación dice que se deben usar solo datos inventados, pero no que así se haya hecho. Confirmarlo antes de afirmarlo ante un departamento legal.
- Pendiente: los marcadores `[nombre]`, `[Nombre]` y `[Equipo AgentCheck]` siguen sin rellenar.

## Notas del redactor

- Cualquier afirmación legal debe confirmarla una persona del equipo antes de enviarse.
