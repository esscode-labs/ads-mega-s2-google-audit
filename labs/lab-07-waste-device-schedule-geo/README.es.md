# Laboratorio 7: dispositivo, horario y geografía

Lección 2.7 del curso «Auditoría de solo lectura y seguridad de la cuenta». Unos 8 minutos. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground.

## Tarea

1. Abre `zero_conv_segments.gaql`, añade la condición de cero conversiones, ejecútalo y guarda: `python -m gaql_engine labs/lab-07-waste-device-schedule-geo/zero_conv_segments.gaql --format csv --out labs/lab-07-waste-device-schedule-geo/answer.csv`.
2. Para cada segmento decide: ¿desperdicio real o ruido? Criterios: clics y parte del gasto (compara con `data/devices.csv`). Rellena `noise_segment`, `watch_segment` y `why`.
3. Ejecuta también `python -m gaql_engine queries/q06_hour_of_day.gaql` y `queries/q06_day_of_week.gaql`. Escribe una frase para el informe sobre la diferencia entre la zona horaria de la cuenta y la del cliente y lo que provoca en los datos por hora (`time_zone_sentence`).

## Resultado esperado

2 segmentos sin conversiones: Tea Subscriptions / TABLET es ruido, Generic Broad / SEARCH_PARTNERS es uno para vigilar.

## Compruébalo

```
python -m checks lab-07
```

La solución de referencia está en `solutions/lab-07-waste-device-schedule-geo/`: ábrela cuando pases la comprobación.
