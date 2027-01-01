# Laboratorio 3: micros y compatibilidad de campos

Lección 2.3 del curso «Auditoría de solo lectura y seguridad de la cuenta». Unos 8 minutos. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground.

## Tarea

1. Abre `cost_per_conv.py` en esta carpeta y completa los cuatro TODO. Lee las campañas a través del motor sin conexión.
2. Ejecuta `python labs/lab-03-gaql-micros-and-compatibility/cost_per_conv.py`. Escribe `cost_per_conv.csv`: el costo en dólares y el costo por conversión de las 4 campañas de búsqueda.
3. Escribe una consulta que seleccione a la vez `segments.conversion_action_name` y `metrics.cost_micros` y ejecútala con `python -m gaql_engine`. Lee el error: ¿qué regla rompe? Escríbela en `rule_broken`.
4. Ejecuta `python -m gaql_engine queries/q03_daily_trend.gaql`. En `broken_tag_pattern` escribe una frase: ¿qué patrón de las filas diarias te hace sospechar de una etiqueta rota?

## Resultado esperado

Un CSV con cuatro filas de costo por conversión calculadas a partir de micros, y la regla de compatibilidad con tus propias palabras.

## Compruébalo

```
python -m checks lab-03
```

La solución de referencia está en `solutions/lab-03-gaql-micros-and-compatibility/`: ábrela cuando pases la comprobación.
