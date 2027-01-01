# Laboratorio 10: revisa la exportación de accesos

Lección 2.10 del curso «Auditoría de solo lectura y seguridad de la cuenta». Unos 12 minutos. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground.

## Tarea

1. Abre `data/access_export.json`: usuarios con roles, marcas de 2FA y últimos inicios de sesión, y tokens de API con alcance y finalidad. Es sintético; los nombres de los campos están inventados para el curso.
2. Abre `access_review.py`. El docstring lista las reglas. Completa `mask_email`, `review` y `render`.
3. Ejecuta `python -m checks lab-10`. Compara tus hallazgos con los plantados: un hallazgo que falta y una falsa alarma suspenden por igual.
4. Imprime tu informe con `python -c "import json, access_review as a; print(a.render(a.review(json.load(open('../../data/access_export.json')))))"` desde esta carpeta y léelo como lo haría el dueño: sin direcciones completas, con los tokens nombrados por su id.

## Resultado esperado

11 hallazgos: un 2FA desconocido se reporta como desconocido, nunca como faltante; ninguna dirección de correo completa en el informe impreso.

## Compruébalo

```
python -m checks lab-10
```

La solución de referencia está en `solutions/lab-10-access-review/`: ábrela cuando pases la comprobación.
