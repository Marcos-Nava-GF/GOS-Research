# Proposed architecture · Arquitectura propuesta

[Project / Proyecto](../../README.md) · [Review rules / Reglas de revisión](../methodology/README.md)

## English

A researcher starts a study in Home Lab Mini (HLM) from a terminal. The proposed GOS desktop would reopen the study using its existing identity and history. Its scientific module, GROS, would connect five records.

| Record / Registro | What to preserve / Qué conservar |
|---|---|
| Question / Pregunta | Original wording and author / Texto original y autoría |
| Protocol / Protocolo | Version and decision rule / Versión y regla de decisión |
| Run / Ejecución | Inputs, code version and output / Entradas, versión de código y salida |
| Review / Revisión | Evidence inspected and objections / Evidencia consultada y objeciones |
| Decision / Decisión | Human verdict, rationale and branch / Dictamen humano, justificación y rama |

An assistant could propose an alternative on another branch. A human would decide whether to accept, reject or pursue it separately. A portable export should contain only the records the researcher selected. A missing required file should prevent a favorable verdict.

The [public example](../../examples/review.py) exercises only the rule check. It has no agent integration, storage layer or project migration.

## Español

Una persona inicia un estudio en la terminal con Home Lab Mini (HLM). El escritorio de GOS debería abrirlo con su identidad e historial. GROS, el módulo científico, vincularía los cinco registros de la tabla.

Un asistente podría proponer otra interpretación en una rama. Una persona decidiría si la acepta, la rechaza o la investiga por separado. La exportación portátil debería incluir solo los registros elegidos. Si falta un archivo necesario para decidir, debe impedir un dictamen favorable.

El [ejemplo público](../../examples/review.py) solo comprueba la regla. Aún no integra agentes, almacenamiento ni migración de proyectos.
