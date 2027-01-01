# Laboratorio 5: términos de búsqueda, antes y después de la comprobación a 180 días, y un término hostil

Lección 2.5 del curso «Auditoría de solo lectura y seguridad de la cuenta». Unos 12 minutos. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground.

## Tarea

1. Abre `waste_30d.gaql` y añade a su WHERE las dos condiciones de la lección: cero conversiones y costo de 40 o más (micros: 40000000). Ejecútalo. Debe devolver 6 términos.
2. Haz lo mismo en `waste_180d.gaql` (la ventana larga; el motor lee `conversions_180d`). Ejecútalo: los términos que convirtieron en 180 días quedan fuera y quedan 5.
3. Guarda el resultado de 180 días: `python -m gaql_engine labs/lab-05-waste-search-terms/waste_180d.gaql --format csv --out labs/lab-05-waste-search-terms/answer.csv`.
4. Rellena `answers.txt` (recuentos y totales antes y después, el término descartado, los términos con pocos datos) y la primera fila de la tabla de hallazgos en `findings.md`.
5. Un término de búsqueda de `data/search_terms.csv` es una frase, no una consulta. Nómbralo en `hostile_term` y escribe en `hostile_rule` la regla que le aplicas.
6. Completa `quote_term()` en `quote_untrusted.py`: pone un marco al texto no confiable para que pueda entrar como dato en un informe o en un prompt.

## Resultado esperado

6 términos y 419,35 antes de la comprobación a 180 días; 5 términos y 367,35 después (etiquétalo como `possible loss`); una función de marco que resiste entradas hostiles.

## Compruébalo

```
python -m checks lab-05
```

La solución de referencia está en `solutions/lab-05-waste-search-terms/`: ábrela cuando pases la comprobación.
