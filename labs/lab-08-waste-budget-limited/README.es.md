# Laboratorio 8: presupuesto y «limitado por presupuesto»

Lección 2.8 del curso «Auditoría de solo lectura y seguridad de la cuenta». Unos 8 minutos. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground.

## Tarea

1. Ejecuta `python -m gaql_engine queries/q06_budget_limited.gaql`. Calcula el costo por conversión de cada campaña de búsqueda (cost_micros / 1.000.000 / conversions).
2. Rellena `answer.csv` (una fila por campaña de búsqueda): `budget_limited` = `yes` cuando una parte grande de las impresiones se pierde por presupuesto (aquí, el 10% o más), y `no` en caso contrario.
3. Para el grupo que no está limitado escribe una frase: por qué más presupuesto no arregla una pérdida por ranking (`rank_sentence`).
4. Añade la salvedad de que el costo por conversión no es definitivo hasta que se compruebe el seguimiento (`caveat`).

## Resultado esperado

Una campaña está limitada por presupuesto; la campaña con el peor costo por conversión pierde por ranking, no por presupuesto.

## Compruébalo

```
python -m checks lab-08
```

La solución de referencia está en `solutions/lab-08-waste-budget-limited/`: ábrela cuando pases la comprobación.
