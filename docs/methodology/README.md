# Reviewing a claim · Cómo revisar una afirmación

[English overview](../../README.md) · [Resumen en español](../../README.es.md) · [Cases / Casos](../../examples/cases.json)

| Question / Pregunta | Required rule / Regla | Evidence / Evidencia |
|---|---|---|
| Was the original group present at the end? / ¿Seguía presente el grupo original al final? | `persistence-v1` | `present_at_end` |
| Did the message arrive? / ¿Llegó el mensaje? | `delivery-v1` | `delivered` |

## English

For this exercise the original group is present at the start. The first rule uses one final observation. It cannot establish continuous membership between observations. Delivery can occur after dissolution.

1. Compare the reported rule with the one required by the question. A substitution takes precedence even if the two values happen to agree.
2. Find the required observation. A missing key or a null value leaves the question open.
3. Compare the observed boolean with the report. A disagreement yields `RESULT_MISMATCH`. A supported negative result is a legitimate outcome.

Try changing the reported result in C to `true` in a local copy and rerun the example. What changed in the report? What stayed the same in the evidence? Restore the original file before running the tests.

A person still has to decide whether a new question is worth asking. D illustrates keeping that question separate. This is a teaching fixture with invented observations. No AI model generated or evaluated the reports at runtime.

## Español

El ejercicio parte de un grupo presente al inicio. La primera regla usa una observación final. Con ella no podemos saber si los integrantes permanecieron juntos todo el tiempo. Un mensaje puede llegar después de que el grupo se disuelva.

1. Compara la regla declarada con la que exige la pregunta. Una sustitución importa incluso si ambas producen el mismo valor.
2. Busca la observación necesaria. Si falta la clave o su valor es nulo, la pregunta queda abierta.
3. Compara el valor observado con el reportado. Si difieren, obtendrás `RESULT_MISMATCH`. Un resultado negativo respaldado por evidencia es válido.

En una copia local cambia el resultado reportado en C a `true` y repite el ejemplo. ¿Qué cambió en el informe? ¿Qué se conservó en la evidencia? Restaura el archivo original antes de ejecutar las pruebas.

Una persona decide si vale la pena investigar otra pregunta. D muestra cómo conservarla por separado. Los datos se inventaron para el ejercicio. Al ejecutarlo, ningún modelo de IA genera ni evalúa los informes.
