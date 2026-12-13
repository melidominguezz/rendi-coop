# RendiCoop

![Estado: en progreso](https://img.shields.io/badge/Estado-En%20progreso-F2B134?style=flat-square)

**Estado: en desarrollo — análisis funcional consolidado; evaluación de viabilidad técnica en curso.**

Sistema de automatización y gestión de rendiciones de viáticos laborales, desarrollado a partir del análisis de una necesidad operativa real del sector bancario.

El proyecto busca integrar servicios externos, automatizar tareas administrativas y centralizar la información necesaria para la gestión de gastos, aplicando metodologías de ingeniería de software desde el relevamiento de requerimientos hasta la implementación de la solución.

## Problema

La rendición de gastos de movilidad laboral requiere realizar múltiples tareas manuales: identificar los viajes asociados a actividades laborales, recuperar comprobantes, trasladar documentación entre plataformas, consolidar importes y llevar un seguimiento de los gastos presentados y pendientes de reintegro.

La dispersión de la información y la falta de herramientas que integren estas tareas generan una carga administrativa recurrente, aumentan el riesgo de errores, duplicaciones y pérdida de comprobantes, y dificultan la trazabilidad de los gastos.

## Solución propuesta

RendiCoop propone centralizar y automatizar la gestión de viáticos laborales, acompañando al usuario desde la identificación del gasto hasta su reintegro.

La solución contempla:

- Integración con servicios externos para recuperar información de viajes y comprobantes.
- Clasificación de gastos personales y laborales.
- Consolidación y validación de la documentación respaldatoria.
- Generación de resúmenes y documentos de rendición.
- Seguimiento de gastos pendientes, rendiciones presentadas y reintegros recibidos.
- Notificaciones y recordatorios para reducir omisiones y tareas manuales.

El sistema busca optimizar el proceso administrativo sin modificar los circuitos institucionales existentes, manteniendo el control del usuario sobre las operaciones y la privacidad de la información.

## Documentación

- [Especificación de ingeniería de requerimientos v0.2 (PDF)](docs/requirements/requirements-v0.2.pdf)
- [Especificación navegable (Markdown)](docs/requirements/requirements.md)
- [Plan de trabajo](docs/roadmap.md)
- [Historial de cambios](CHANGELOG.md)

La especificación incluye procesos AS-IS y TO-BE, requerimientos, casos de uso, reglas, modelos conceptuales y de estados, criterios de aceptación, prioridades MoSCoW y trazabilidad.

## Estado técnico

Las etapas 1–7 de análisis están elaboradas. Actualmente se desarrolla la etapa 8, dedicada a la evaluación de viabilidad técnica.

| Investigación | Estado | Resultados |
|---|---|---|
| Playwright | Prueba de concepto finalizada | Navegación, interacción HTML, recuperación de PDF y persistencia de sesiones de prueba validadas. [Documentación y scripts](experiments/playwright/) |
| Gmail API | En curso | Autenticación OAuth 2.0, reutilización de tokens, búsqueda de correos y consulta de metadatos validadas. [Rama de investigación](https://github.com/melidominguezz/rendi-coop/tree/spike/gmail-feasibility) |
| Integración con Uber | Pendiente de validación | Acceso automatizado al historial y recuperación de comprobantes sujetos a viabilidad y autorización del proveedor. |

Las pruebas de concepto no constituyen una implementación productiva. La arquitectura y las tecnologías definitivas se definirán después de la evaluación de viabilidad.

## Privacidad

Proyecto personal independiente, sin afiliación institucional. La documentación pública generaliza el escenario de uso. No se publican comprobantes reales, datos de clientes, credenciales ni procedimientos internos específicos. Las reglas de elegibilidad no representan políticas oficiales de ninguna organización.

**Autora:** [Melina Barron Domínguez](https://github.com/melidominguezz).
