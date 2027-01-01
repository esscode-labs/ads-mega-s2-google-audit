# Laboratorio 11: el historial de cambios frente a las aprobaciones

Lección 2.11 del curso «Auditoría de solo lectura y seguridad de la cuenta». Unos 12 minutos. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground.

## Tarea

1. Abre `data/change_history.csv` (14 cambios) y `data/approvals.json` (10 aprobaciones). Las horas están en UTC.
2. Completa `classify()` en `diff_history.py`: para cada cambio devuelve `OK`, `EXPIRED`, `VALUE_MISMATCH` o `NO_APPROVAL`. Una aprobación cubre un cambio.
3. Ejecuta `python -m checks lab-11`.
4. Rellena `answers.txt`: el cambio que podría costar más, a quién preguntas primero y una frase sobre la zona horaria.

## Resultado esperado

8 cambios están OK; 6 no: un valor distinto, uno vencido, cuatro sin aprobación.

## Compruébalo

```
python -m checks lab-11
```

La solución de referencia está en `solutions/lab-11-change-history/`: ábrela cuando pases la comprobación.
