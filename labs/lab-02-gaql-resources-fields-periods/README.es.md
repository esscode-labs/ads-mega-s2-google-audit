# Laboratorio 2: recursos, campos y periodos

Lección 2.2 del curso «Auditoría de solo lectura y seguridad de la cuenta». Unos 8 minutos. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground.

## Tarea

1. Ejecuta `python -m gaql_engine queries/q03_first_report.gaql` y haz corresponder cada campo del SELECT con una columna de `data/campaigns.csv`.
2. Predice el número de filas si añades `segments.device` con 5 campañas y 3 tipos de dispositivo (`device_rows`), y si añades `segments.date` a lo largo de 30 días (`date_rows`). Confirma el segundo con `python -m gaql_engine queries/q03_daily_trend.gaql`.
3. Ejecuta `python -m gaql_engine labs/lab-02-gaql-resources-fields-periods/my_90d.gaql`. Usa LAST_90_DAYS: lee el texto del error y cópialo en `last_90_days_error`.
4. Corrige `my_90d.gaql` con una ventana BETWEEN explícita de 90 días que termine el `2026-12-24` y vuelve a ejecutarlo. Escribe el filtro en `explicit_90_day_filter`.

## Resultado esperado

15 filas por dispositivo, 150 filas por fecha, y un error para LAST_90_DAYS que lees en lugar de adivinar.

## Compruébalo

```
python -m checks lab-02
```

La solución de referencia está en `solutions/lab-02-gaql-resources-fields-periods/`: ábrela cuando pases la comprobación.
