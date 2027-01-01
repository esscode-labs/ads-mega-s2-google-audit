# Laboratorio 1: construye el mapa de la cuenta

Lección 2.1 del curso «Auditoría de solo lectura y seguridad de la cuenta». Unos 8 minutos. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground.

## Tarea

1. Ejecuta `python -m gaql_engine queries/q02_account_info.gaql` y `python -m gaql_engine queries/q02_campaign_map.gaql`. Abre `data/account_info.csv` para ver la zona horaria del cliente.
2. Escribe en `answers.txt` la moneda, la zona horaria de la cuenta y la zona horaria del cliente.
3. Cuenta las campañas que entran en la auditoría, nombra las excluidas y el motivo, y escribe la estrategia de puja de cada campaña.
4. Escribe en `report_first_lines` las primeras líneas de tu futuro informe.

## Resultado esperado

Cuatro campañas en la auditoría; dos excluidas (Local Services y Winter Promo, en pausa); la zona de la cuenta es distinta de la zona del cliente.

## Compruébalo

```
python -m checks lab-01
```

La solución de referencia está en `solutions/lab-01-account-map/`: ábrela cuando pases la comprobación.
