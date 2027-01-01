# Operador de anuncios, sección 2: playground de la auditoría de solo lectura y la seguridad de la cuenta

Para usar con el curso «Auditoría de solo lectura y seguridad de la cuenta» (sección 2 del curso grande). Datos sintéticos, marca ficticia.

Repositorio de práctica de la sección 2. Ejecutas los archivos `.gaql` reales del curso **sin conexión**, sobre la cuenta sintética al estilo de Google de una marca de té ficticia (Lumen Tea Co.), revisas una exportación sintética de accesos y un historial de cambios sintético, y compruebas tus propias respuestas con un solo comando. Sin cuenta de anuncios, sin claves, sin red. Nada de aquí habla con ninguna plataforma de anuncios. Los nombres de los campos, las formas de las exportaciones y los límites son «con forma de API, pero no la API real» y están UNVERIFIED (sin verificar) frente a una cuenta en vivo: revisa la documentación de tu versión.

## Empieza en 3 pasos

**GitHub Codespaces**
1. Haz clic en «Use this template» y luego en «Open in a codespace».
2. Espera a que se construya el contenedor (instala los requisitos por sí solo).
3. En la terminal ejecuta `python -m gaql_engine queries/q03_first_report.gaql`. Deberías ver una tabla con 6 campañas.

**En local (Python 3.12 o superior)**
1. Clona el repositorio y abre la carpeta.
2. `python -m venv .venv`, actívalo y luego `pip install -r requirements.txt`.
3. Ejecuta `python -m gaql_engine queries/q03_first_report.gaql`.

## Cómo funciona

- `queries/`: las 24 consultas del curso (`q02_` a `q08_`; el prefijo es un código estable del tema). `python -m gaql_engine queries/<archivo>.gaql [--format table|csv|json] [--out archivo]`. `gaql_engine/MAPPING.md` lista lo que admite el motor. El motor es de solo lectura por construcción: rechaza todo lo que no empiece por `SELECT`.
- `data/`: la exportación de la cuenta (CSV, dinero en micros), `access_export.json`, `change_history.csv` y `approvals.json` (laboratorios 10 y 11), `accounts_s2.json` (el mapa de cuentas que usa el análisis de evidencias) y `fixtures/` (compartido con la sección 1: no lo edites).
- `harness/` y `templates/evidence.md`, `templates/session-log.md`: copiados de la sección 1 y mantenidos idénticos byte a byte por un test. `evidence.py` es el análisis del archivo de evidencias que usa el laboratorio 12.
- `labs/lab-NN-slug/`: una carpeta por lección (NN es el número de la lección). Cada una tiene un `README.md` con la tarea y los archivos iniciales.
- `checks/`: `python -m checks lab-07` imprime PASS o FAIL con una pista. `python -m checks all` comprueba todos los laboratorios. `python -m checks score` imprime la lista de puntuación del laboratorio 12. `--solutions` ejecuta lo mismo sobre las soluciones de referencia.
- `hunt/seeded.pack`: los hallazgos y los señuelos plantados, empaquetados para que no se puedan leer como texto. Una cortesía contra los espóilers casuales, no seguridad; desempaquetarlo antes del laboratorio 12 solo te estropea el laboratorio.
- `snapshots/`: la salida congelada de cada consulta; un test la compara con el motor.
- `solutions/`: respuestas de referencia. Ábrelas después de entregar. `ANSWER_KEY.md` es para el laboratorio 12: no lo abras antes de entregar.
- `tests/`: `pytest -q` prueba el propio repositorio (los archivos iniciales fallan con un mensaje, las soluciones pasan, los archivos compartidos y los snapshots no se desvían).

## Laboratorios

| Laboratorio | Lección | Carpeta | Comprobar |
|---|---|---|---|
| 1 | 2.1 | `labs/lab-01-account-map/` | `python -m checks lab-01` |
| 2 | 2.2 | `labs/lab-02-gaql-resources-fields-periods/` | `python -m checks lab-02` |
| 3 | 2.3 | `labs/lab-03-gaql-micros-and-compatibility/` | `python -m checks lab-03` |
| 4 | 2.4 | `labs/lab-04-gaql-filters-files-paging/` | `python -m checks lab-04` |
| 5 | 2.5 | `labs/lab-05-waste-search-terms/` | `python -m checks lab-05` |
| 6 | 2.6 | `labs/lab-06-waste-keywords-negatives/` | `python -m checks lab-06` |
| 7 | 2.7 | `labs/lab-07-waste-device-schedule-geo/` | `python -m checks lab-07` |
| 8 | 2.8 | `labs/lab-08-waste-budget-limited/` | `python -m checks lab-08` |
| 9 | 2.9 | `labs/lab-09-ads-assets-landing-pages/` | `python -m checks lab-09` |
| 10 | 2.10 | `labs/lab-10-access-review/` | `python -m checks lab-10` |
| 11 | 2.11 | `labs/lab-11-change-history/` | `python -m checks lab-11` |
| 12 | 2.12 | `labs/lab-12-findings-fix-list-report/` | `python -m checks lab-12`, `python -m checks score` |

El laboratorio 12 es el punto de control con nota: se ejecuta sobre los mismos datos que los laboratorios 1 a 11 y se aprueba con 80 de 100 puntos, sin ningún señuelo listado como hallazgo y sin ninguna dirección de correo completa en el informe.

## Solución de problemas

- `No module named gaql_engine`: ejecuta los comandos desde la carpeta raíz del playground (la que tiene este README).
- `error: Unsupported field ...`: el motor nombra el campo y lista los admitidos. El paquete de consultas del curso usa solo campos admitidos.
- `error: Invalid date range LAST_90_DAYS`: es lo esperado en el laboratorio 2. Usa `segments.date BETWEEN 'YYYY-MM-DD' AND 'YYYY-MM-DD'`.
- Un archivo inicial de un laboratorio falla con un mensaje: ese es el punto de partida. Lee la pista y el README del laboratorio.

Límites, sin maquillaje: un análisis y una lista de comprobación reducen el riesgo; no sustituyen a una persona que lea la lista de accesos y el historial de cambios en la cuenta real. Usa aquí solo datos sintéticos y nunca pegues una exportación real en un asistente.
