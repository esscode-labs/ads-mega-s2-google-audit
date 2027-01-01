# Laboratorio 12: el punto de control con nota: hallazgos, lista de correcciones e informe de una página

Lección 2.12 del curso «Auditoría de solo lectura y seguridad de la cuenta». Unos 20 minutos. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground.

## Tarea

1. Trabaja a partir de tus archivos de los laboratorios 1 a 11. No se consulta nada nuevo; tú montas la auditoría.
2. `evidence.md` (formato de la sección 1): el hallazgo principal con Account, Source, Facts con `[source: ...]`, Inference y Unknown.
3. `fix-list.md`: al menos tres filas, puntuación = impacto x confianza / esfuerzo. Cierra las puertas antes de ahorrar dinero: la fila 1 es una corrección de accesos o de tokens.
4. `report.md`: las secciones de la plantilla. Enmascara cada dirección con `mask_email`. Los hallazgos llevan Fact, Inference y una acción propuesta que NO se ejecuta. Los señuelos van solo en la sección «NOT flag».
5. Ejecuta `python -m checks score` para la tabla de diez elementos y `python -m checks lab-12` para la comprobación. Se aprueba con 80 puntos o más, ningún señuelo en Findings y ninguna dirección de correo completa.

## Resultado esperado

Un informe que encuentra los problemas plantados, nombra los señuelos que no marcó y no afirma ningún cambio.

## Compruébalo

```
python -m checks lab-12
```

La solución de referencia está en `solutions/lab-12-findings-fix-list-report/`: ábrela cuando pases la comprobación.
