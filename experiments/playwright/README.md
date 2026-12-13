# Prueba de concepto — Playwright

## Objetivo

Evaluar la viabilidad técnica de utilizar Playwright para automatizar la recuperación de viajes y comprobantes de transporte en RendiCoop.

Esta experimentación corresponde a la etapa 8 del proyecto: evaluación de viabilidad técnica.

## Entorno de pruebas

- Sistema operativo: Windows.
- Python: 3.14.0.
- Playwright: 1.66.0.
- Navegador: Chromium.

## Instalación

```bash
python -m pip install -r experiments/playwright/requirements.txt
python -m playwright install chromium
```

## Pruebas realizadas

| Script | Objetivo | Resultado |
|---|---|---|
| test_browser.py | Navegación web automatizada | Exitoso |
| test_interaction.py | Localización e interacción con elementos HTML | Exitoso |
| test_download.py | Descarga y almacenamiento de PDF | Exitoso |
| test_pdf_request.py | Recuperación de PDF mediante HTTP | Exitoso |
| test_session.py | Persistencia del perfil del navegador | Exitoso |
| test_cookies.py | Persistencia de cookies | Exitoso |
| test_login.py | Persistencia de sesiones autenticadas | Exitoso |

## Ejecución

Desde la raíz del repositorio:

```bash
python experiments/playwright/test_browser.py
```

Reemplazar el nombre del archivo según la prueba que se desea ejecutar.

## Seguridad y privacidad

Los perfiles del navegador, archivos descargados y entornos virtuales se excluyen del control de versiones mediante `.gitignore`.

Las pruebas se realizaron utilizando documentos ficticios, recursos públicos y credenciales de demostración.

## Limitaciones

- No se ha validado la automatización específica del portal de Uber.
- Se encuentra pendiente la evaluación de las restricciones contractuales del proveedor.
- No se garantiza la persistencia de sesiones autenticadas en servicios externos.
- Los scripts son experimentales y no forman parte de la implementación definitiva.

## Conclusión

Playwright constituye una alternativa técnicamente viable para la automatización de operaciones web, recuperación de archivos y persistencia de sesiones en los escenarios evaluados.

Su utilización definitiva en RendiCoop queda sujeta a la validación de las condiciones de integración con los proveedores de transporte.