# GOS Research

[English](README.md) · [Bitácora](progress/README.md) · [Plan de trabajo](ROADMAP.md) · [Cómo contribuir](CONTRIBUTING.md)

**¿Cómo puede una segunda persona detectar que un cambio de código hecho con IA alteró la pregunta de investigación?**

Aquí documentamos el desarrollo de GOS, un espacio de trabajo que vinculará cada resultado con la pregunta, la revisión del protocolo, la evidencia que vio quien hizo la revisión y la persona que tomó la decisión. Queremos que ese registro siga siendo útil cuando un laboratorio cambie de computadora o de asistente de IA.

**Disponible hoy** — un ejemplo local en Python con cuatro informes sintéticos, pruebas y un plan de evaluación. Las aplicaciones completas de GOS y Home Lab Mini quedan fuera de esta primera publicación.

## Prueba una revisión en un minuto

Al empezar el estudio existe un grupo. Uno de sus mensajes llega a su destino, pero en la observación final el grupo ya desapareció. El programa reporta un éxito. ¿Qué pregunta respondió?

Desde la raíz del repositorio, ejecuta estas instrucciones con Python 3.10 o posterior. Una vez descargado el ejemplo, puedes usarlo sin conexión, sin instalar paquetes y sin claves de modelos.

```sh
python3 examples/review.py
python3 -m unittest discover -s tests -v
```

En Windows sustituye `python3` por `py -3`. También puedes [leer los cuatro informes](examples/cases.json) antes de ver las respuestas.

| Informe | Qué descubre quien revisa | Dictamen |
|---|---|---|
| A | El protocolo pregunta por el grupo. El informe comprueba la entrega del mensaje. | `RULE_CHANGED` |
| B | Falta la observación final. | `INCONCLUSIVE` |
| C | Se observó que al final el grupo estaba ausente. | `SUPPORTED_FALSE` |
| D | Otra pregunta se refiere a la entrega. El mensaje llegó. | `SUPPORTED_TRUE` |

A y D usan las mismas observaciones y reportan el mismo valor. Solo D responde a la pregunta que planteó. [Consulta las reglas y sus límites](docs/methodology/README.md). El ejemplo compara etiquetas y valores explícitos. No puede deducir la intención de un programa arbitrario.

## Sigue el avance

- [Bitácora](progress/README.md) con las pruebas realizadas y los próximos pasos.
- [Arquitectura](docs/architecture/README.md) para compartir un estudio entre la terminal y el escritorio.
- [Compatibilidad](docs/compatibility/README.md) del ejemplo público en los sistemas probados.
- [Plan de evaluación](evaluation/README.md) para comparar GOS con un relevo documentado en Git.
- [Historial de cambios](CHANGELOG.md) de las publicaciones.

Nos interesa encontrar casos que pongan en aprietos a estas reglas. [Cuéntanos cuándo podrían dar un dictamen engañoso](CONTRIBUTING.md) usando datos inventados.

## Reutilización

Código Python bajo [MIT](LICENSE), documentación bajo [CC BY 4.0](LICENSES.md) y casos sintéticos dedicados al dominio público bajo [CC0 1.0](LICENSES.md).
