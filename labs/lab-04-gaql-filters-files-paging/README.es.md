# Laboratorio 4: filtros, archivos, paginación y cuota

Lección 2.4 del curso «Auditoría de solo lectura y seguridad de la cuenta». Unos 10 minutos. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground.

## Tarea

1. Ejecuta `python -m gaql_engine queries/q05_search_terms_waste.gaql --format csv --out out/terms.csv` (o abre `data/search_terms.csv`). En código o en una hoja de cálculo conserva los términos con costo de 40 o más y cero conversiones: ¿cuántos son (`before_count`)? ¿Cuántos quedan después de descartar los términos con conversiones en `conversions_180d` (`after_count`)?
2. Suma el costo en dólares (micros / 1.000.000) de las 10 filas más caras (`sum_first10`) y de todas las filas (`sum_all`). ¿Cuánto subestima la suma truncada (`understated_by`)?
3. Para cada condición escribe `WHERE` o `code`: el estado de la campaña; el periodo; cero conversiones y 25+ clics; el umbral de costo de 40.
4. Abre `query_log.csv`. Añade una fila por cada archivo CSV de `data/` (9 archivos): `result_file` = `data/<nombre>.csv`, `rows` = número de filas de datos sin la cabecera.
5. Piensa en una consulta con un segmento que devolvería más de 10.000 filas en una cuenta real. Escribe dos formas de reducirla (`shrink_1`, `shrink_2`) y un comando que guarde un resultado en un archivo con el nombre de la consulta y el periodo (`command`).

## Resultado esperado

6 términos antes de la comprobación a 180 días, 5 después; la suma de los 10 primeros subestima el total; un registro con 9 filas cuyos recuentos coinciden con los archivos.

## Compruébalo

```
python -m checks lab-04
```

La solución de referencia está en `solutions/lab-04-gaql-filters-files-paging/`: ábrela cuando pases la comprobación.
