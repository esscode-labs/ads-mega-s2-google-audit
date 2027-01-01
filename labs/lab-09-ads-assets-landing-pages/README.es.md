# Laboratorio 9: anuncios, assets y páginas de destino

Lección 2.9 del curso «Auditoría de solo lectura y seguridad de la cuenta». Unos 10 minutos. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground.

## Tarea

1. Ejecuta `python -m gaql_engine queries/q07_disapproved_ads.gaql`, `queries/q07_ad_strength.gaql`, `queries/q07_ad_urls.gaql` y `queries/q07_campaign_assets.gaql`, y abre `data/ads.csv` (la columna `final_url_http_status_checked_by_you` representa tu propia comprobación).
2. En `answer.csv` lista cada anuncio con un problema de estado o de efectividad (limitado, rechazado, POOR): `ad_id`, `problem`, `what_to_check_next`.
3. Para cada grupo de anuncios comprueba que queda al menos un anuncio totalmente aprobado (`ad_groups_without_approved_ad`). Nombra el anuncio de efectividad baja que merece una propuesta de reescritura y los datos que necesitas para decidir (`rewrite_candidate`, `data_needed`).
4. En `pages.csv` lista los anuncios cuya URL final no devolvió 200 o aterriza en la página de inicio aunque el grupo de anuncios sea específico. Para cada uno, escribe dos frases en `why` y rellena `money_or_opportunity`. Escribe la regla en `money_rule`.

## Resultado esperado

4 anuncios con problemas de estado o de efectividad; 3 anuncios con problemas de página; el dinero gastado y la oportunidad perdida en columnas separadas.

## Compruébalo

```
python -m checks lab-09
```

La solución de referencia está en `solutions/lab-09-ads-assets-landing-pages/`: ábrela cuando pases la comprobación.
