# RendiCoop

![Estado: en progreso](https://img.shields.io/badge/Estado-En%20progreso-F2B134?style=flat-square)

**Estado: en desarrollo — análisis funcional consolidado; evaluación de viabilidad técnica en curso.**

Sistema de automatización administrativa para preparar rendiciones de viáticos laborales, orientado al desarrollo backend y a la integración de servicios externos.

## Problema

Los viajes personales y laborales pueden coexistir en una misma cuenta de transporte. Identificar los gastos rendibles, recuperar comprobantes, calcular importes y recordar qué se presentó genera trabajo manual y riesgo de duplicaciones.

## Solución propuesta

- Recuperar viajes de Uber mediante fuentes autorizadas, sujeto a viabilidad técnica, y registrar taxis manualmente.
- Confirmar y clasificar viajes, asociar empresas y organizar comprobantes.
- Calcular gastos pendientes y generar resúmenes y documentos para imprimir.
- Registrar la presentación formal y consultar el historial sin modificar los sistemas institucionales.

En etapas posteriores se contempla el envío documental, recordatorios, conciliación de reintegros y estadísticas.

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
