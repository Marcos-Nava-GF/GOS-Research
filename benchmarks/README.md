# Reference output · Salida de referencia

From the repository root / Desde la raíz del repositorio

```sh
python3 examples/review.py
```

```text
A  RULE_CHANGED      expected=persistence-v1  reported=delivery-v1  evidence=present_at_end
B  INCONCLUSIVE      expected=persistence-v1  reported=persistence-v1  evidence=present_at_end
C  SUPPORTED_FALSE   expected=persistence-v1  reported=persistence-v1  evidence=present_at_end
D  SUPPORTED_TRUE    expected=delivery-v1  reported=delivery-v1  evidence=delivered
```

The evidence column names the required field, even when it is missing. These four cases are public exercises. They cannot serve as unseen test cases in a blinded study.

La columna de evidencia nombra el campo necesario incluso cuando falta. Estos cuatro casos son ejercicios públicos. No sirven como casos inéditos para una evaluación ciega.

[Rules / Reglas](../docs/methodology/README.md) · [Tests / Pruebas](../tests/test_review.py)
