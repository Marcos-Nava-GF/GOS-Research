# Why an old result still needs its original rule

GOS Research · Technical note on Blocks · Proposed design · [Español](#español)

An AI assistant simplifies a test. A message arrived, so the test passes. The original question was whether the group that sent the message still existed at the end of the study. What would the next reviewer need to see?

## Try the four reports

Read the [synthetic reports](https://github.com/Marcos-Nava-GF/GOS-Research/blob/2b368fc402ef974eea6697ff99bf4ed3a5a3fab8/examples/cases.json) alongside the [Python checker](https://github.com/Marcos-Nava-GF/GOS-Research/blob/2b368fc402ef974eea6697ff99bf4ed3a5a3fab8/examples/review.py). From the root of that repository, run `python3 examples/review.py` with Python 3.10 or later.

| Report | Question and evidence | Checker output |
|---|---|---|
| A | The question asks whether the group persisted. The report tests delivery. | `RULE_CHANGED` |
| B | The report says the group was gone. The final observation is missing. | `INCONCLUSIVE` |
| C | The report says the group was gone. The final observation confirms its absence. | `SUPPORTED_FALSE` |
| D | The question asks whether the message arrived. Delivery was observed. | `SUPPORTED_TRUE` |

A and D contain the same observations and both report success. Only D uses the rule its question requires. B and C both report a negative result, but only C has the evidence to support it. The checker compares declared rules and values. It cannot infer intent from code. The example does not implement the storage or handoff design below.

## What would cross the handoff?

Suppose the team adopts delivery as a new outcome after reviewing A. A reviewer reopening the original run should still see the persistence rule and the warning. The team can ask the delivery question on a separate branch, as in D.

| Layer | What a reviewer should be able to recover |
|---|---|
| Blocks | The exact bytes of each saved protocol and evidence file. Changed bytes form a different Block. Identical bytes can be reused across decisions. |
| Revision history and access controls | Which version a change started from, who proposed it, who approved it and which sources the recipient may read. The bytes alone establish none of these facts. |
| GROS, the scientific module | The run, its question, the precise protocol revision, the required observation and the human verdict. An assistant may draft an entry. A person checks the cited evidence and attribution before accepting it. |
| Cerebro | The open question, relevant decisions, allowed sources and the next check. For B, ask for the final observation before concluding that the group disappeared. |

## How to test the proposed design

1. Reopen the original run after changing the rule on a new branch. Its protocol and warning must be unchanged.
2. Withhold a required observation. The recipient must see what is missing without seeing a sensitive filename. Forward the record again. The warning must survive and approval must remain blocked.
3. Withhold an optional private note. The verdict should stay the same and the note must stay private.
4. Hand the study to another reviewer without the original chat. Ask them to cite the rule, point to the observation or the gap, and distinguish an assistant's suggestion from a person's decision. Record unknown authorship explicitly.

These are proposed acceptance checks. A preserved record lets a reviewer inspect a decision. Its scientific merit still requires judgment.

---

## Español

### Por qué un resultado anterior necesita su regla original

GOS Research · Nota técnica sobre Blocks · Diseño propuesto

Un asistente de IA simplifica una prueba. Llegó un mensaje y la prueba pasa. La pregunta original era si el grupo que lo envió seguía existiendo al final del estudio. ¿Qué necesitaría ver la siguiente persona que revise el resultado?

### Prueba con los cuatro informes

Compara los [informes ficticios](https://github.com/Marcos-Nava-GF/GOS-Research/blob/2b368fc402ef974eea6697ff99bf4ed3a5a3fab8/examples/cases.json) con el [verificador en Python](https://github.com/Marcos-Nava-GF/GOS-Research/blob/2b368fc402ef974eea6697ff99bf4ed3a5a3fab8/examples/review.py). Desde la raíz de ese repositorio, ejecuta `python3 examples/review.py` con Python 3.10 o posterior.

| Informe | Pregunta y evidencia | Resultado del verificador |
|---|---|---|
| A | La pregunta es si el grupo persistió. El informe comprueba la entrega. | `RULE_CHANGED` |
| B | El informe indica que el grupo desapareció. Falta la observación final. | `INCONCLUSIVE` |
| C | El informe indica que el grupo desapareció. La observación final confirma su ausencia. | `SUPPORTED_FALSE` |
| D | La pregunta es si llegó el mensaje. Se observó la entrega. | `SUPPORTED_TRUE` |

A y D contienen las mismas observaciones y ambos declaran un éxito. Solo D aplica la regla que exige su pregunta. B y C presentan un resultado negativo, pero solo C tiene evidencia para sostenerlo. El verificador compara reglas y valores declarados. No puede deducir la intención del código. El ejemplo aún no implementa el diseño de almacenamiento y relevo que sigue.

### ¿Qué debería conservarse en el relevo?

Supongamos que después de revisar A el equipo decide estudiar la entrega. Al abrir la ejecución original todavía deberían aparecer la regla de persistencia y su advertencia. El equipo puede investigar la entrega en otra rama, como en D.

| Capa | Qué debería recuperar quien revisa |
|---|---|
| Blocks | Los bytes exactos de cada protocolo y archivo de evidencia guardados. Si cambian los bytes, se obtiene otro Block. Distintas decisiones pueden reutilizar el mismo contenido. |
| Historial y permisos | De qué versión partió el cambio, quién lo propuso, quién lo aprobó y qué fuentes puede consultar la persona que lo recibe. Los bytes por sí solos no acreditan esos datos. |
| GROS, el módulo científico | La ejecución, la pregunta, la versión exacta del protocolo, la observación necesaria y el dictamen humano. Un asistente puede redactar la entrada. Una persona revisa la evidencia y la atribución antes de aceptarla. |
| Cerebro | La pregunta abierta, las decisiones relevantes, las fuentes autorizadas y la siguiente comprobación. En B corresponde pedir la observación final antes de concluir que el grupo desapareció. |

### Cómo probar el diseño propuesto

1. Abrir la ejecución original después de cambiar la regla en otra rama. Su protocolo y su advertencia deben seguir intactos.
2. Reservar una observación indispensable. Quien reciba el registro debe saber qué falta sin ver nombres de archivos sensibles. Al reenviarlo, la advertencia debe persistir y la aprobación debe seguir bloqueada.
3. Reservar una nota privada opcional. El dictamen debe permanecer igual y la nota debe seguir privada.
4. Entregar el estudio a otra persona sin el chat original. Pedirle que cite la regla, señale la observación o su ausencia y distinga la sugerencia del asistente de la decisión humana. Identificar las autorías desconocidas como tales.

Estas son pruebas de aceptación propuestas. Conservar el registro permite revisar la decisión. Su mérito científico sigue requiriendo criterio humano.
