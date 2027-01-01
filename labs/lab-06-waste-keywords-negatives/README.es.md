# Laboratorio 6: palabras clave y negativas

Lección 2.6 del curso «Auditoría de solo lectura y seguridad de la cuenta». Unos 8 minutos. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground.

## Tarea

1. Abre `waste_keywords.gaql` y añade las condiciones al WHERE: cero conversiones y costo de 100 o más (micros: 100000000). Ejecútalo y guarda las filas: `python -m gaql_engine labs/lab-06-waste-keywords-negatives/waste_keywords.gaql --format csv --out labs/lab-06-waste-keywords-negatives/answer.csv`.
2. En `data/keywords.csv` busca una palabra clave con nivel de calidad bajo que no sea desperdicio y una con nivel de calidad vacío que no sea desperdicio. Escribe ambas en `answers.txt` con el motivo.
3. ¿De qué tipo de concordancia son las palabras clave con desperdicio y cómo se conectan con los cinco términos del laboratorio 5? Ejecuta `python -m gaql_engine queries/q05_existing_negatives.gaql` para ver qué está ya bloqueado.
4. Escribe en `negative.md` una propuesta de palabra clave negativa: la palabra, el tipo de concordancia, cómo la comprobaste a 180 días. Márcala como una propuesta.

## Resultado esperado

La consulta devuelve 2 palabras clave: cheap tea y tea, ambas BROAD; una propuesta que no es una acción.

## Compruébalo

```
python -m checks lab-06
```

La solución de referencia está en `solutions/lab-06-waste-keywords-negatives/`: ábrela cuando pases la comprobación.
