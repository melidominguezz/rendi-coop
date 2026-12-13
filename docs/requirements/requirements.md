# RendiCoop — Ingeniería de requerimientos

### Especificación de ingeniería de requerimientos

Versión 0.2 · Edición pública · 13 de diciembre de 2026

Autora: Melina Barron Domínguez · Repositorio: rendi-coop

Proyecto personal e independiente. Uso individual inicial. Sin afiliación institucional.

### Propósito del documento

Consolidar las etapas 1–7 de análisis funcional y servir de base para la etapa 8. No se ha implementado ni verificado ninguna integración. Esta edición generaliza el contexto laboral y conserva los identificadores vigentes.

### Contenido

1. Problema y objetivos
2. Proceso actual (AS-IS)
3. Proceso deseado (TO-BE)
4. Alcance
5. Requerimientos funcionales y no funcionales
6. Modelado funcional: actores, casos de uso, reglas, modelo conceptual y estados
7. Validación, criterios de aceptación, prioridades, MVP y backlog
8. Pendientes y continuación

### Plan general de trabajo

| Etapa | Entregable |
| --- | --- |
| 1 | Visión del producto |
| 2 | Proceso AS-IS |
| 3 | Proceso TO-BE |
| 4 | Alcance y exclusiones |
| 5 | Especificación de requerimientos |
| 6 | Modelo funcional |
| 7 | Validación, MVP y backlog |
| 8 | Viabilidad técnica |
| 9 | Diseño de solución |
| 10 | Planificación del desarrollo |
| 11 | Implementación incremental |
| 12 | Testing y validación |
| 13 | Despliegue |
| 14 | Documentación y portfolio |

Metodología: desarrollo incremental por etapas, validación de decisiones, trazabilidad y evaluación de alternativas.

## 1. Identificación del problema y objetivos

En el escenario de uso, una persona realiza traslados en auto asociados a visitas laborales a empresas. Utiliza principalmente Uber, con viajes personales y laborales en la misma cuenta. Abona los gastos con medios personales y solicita su reintegro posteriormente.

La acumulación de viajes, la clasificación manual, la descarga y reenvío individual de comprobantes por correo o WhatsApp y la dependencia de la memoria para saber qué se rindió generan demoras, omisiones, riesgo de duplicación, desorden y pérdida de tiempo.

Objetivo: centralizar viajes y comprobantes, reducir las tareas repetitivas, preparar rendiciones con importes correctos y mantener trazabilidad de lo rendido y recuperado sin alterar el circuito institucional.

## 2. Proceso actual (AS-IS)

La persona realiza el traslado y lo abona con medios personales. Luego revisa el historial, identifica viajes laborales pendientes, descarga y organiza comprobantes, calcula importes y presenta la documentación según el procedimiento de su organización. Finalmente registra el reintegro recibido.

![Diagrama de la especificación](diagrams/figura-019-1.png)

Figura 1. AS-IS: circuito actual; tramo institucional en amarillo.

## 3. Proceso deseado (TO-BE)

Desde el celular, recuperar viajes de Uber, aprobarlos y clasificarlos obligatoriamente como laborales o personales. Registrar manualmente taxis. Asociar empresa y comprobante, centralizar documentos, seleccionar pendientes y generar un resumen y PDF para imprimir. Confirmar la presentación formal y, posteriormente, controlar reintegros. El registro de visitas se reconstruye retrospectivamente con los datos de los viajes; no se depende de una agenda previa.

![Diagrama de la especificación](diagrams/figura-023-1.png)

Figura 2. TO-BE: flujo propuesto con decisiones posteriores incorporadas.

## 4. Alcance

| Instancia | Alcance |
| --- | --- |
| 1 | Uso individual; Uber automático y taxi manual (aclaración posterior); acceso móvil por Telegram o WhatsApp. |
| 2 | Otros proveedores de movilidad. |
| 3 | Otros tipos de viáticos. |
| 4 | Interfaz propia. |

Fuera del alcance: modificación del proceso institucional, acceso a sistemas internos, completar automáticamente el registro institucional, autorización, órdenes de pago, ejecución de reintegros o transferencias. No se requiere un registro histórico específico de gastos definitivamente irrecuperables por pérdida de comprobantes.

La elección de mensajería, tecnologías y fuentes de datos queda para etapas 8 y 9.

## 5. Especificación de requerimientos

### 5.1. Requerimientos funcionales

| RF | Prioridad | Requerimiento |
| --- | --- | --- |
| RF-01 | M | Recuperar automáticamente viajes de Uber y solicitar aprobación antes de registrarlos. |
| RF-02 | M | Registrar manualmente viajes en taxi. |
| RF-03 | M | Evitar duplicación de viajes. |
| RF-04 | M | Registrar fecha, origen, destino e importe; proveedor en registro manual. |
| RF-05 | M | Clasificar obligatoriamente como laboral o personal antes de finalizar registro. |
| RF-06 | M | Modificar clasificación antes de la rendición formal. |
| RF-07 | M | Asociar viajes laborales con empresa visitada; entre empresas, usar destino en resumen. |
| RF-08 | M | Recuperar comprobantes de viajes de Uber mediante fuentes autorizadas. |
| RF-09 | M | Adjuntar fotos, imágenes o PDF a viajes manuales o automáticos. |
| RF-10 | M | Centralizar, almacenar, consultar y descargar comprobantes. |
| RF-11 | M | Identificar viajes laborales sin comprobantes. |
| RF-12 | M | Consultar gastos laborales pendientes de rendición. |
| RF-13 | M | Seleccionar automáticamente pendientes y permitir excluirlos; preparar aun con faltantes advertidos. |
| RF-14 | M | Calcular el total de los gastos seleccionados. |
| RF-15 | M | Generar resumen con fecha, lugar, empresa, importe individual y total. |
| RF-16 | M | Generar PDF consolidado de comprobantes disponibles, ordenado para impresión. |
| RF-17 | S | Enviar documentación agrupada al correo laboral previa confirmación. |
| RF-18 | M | Marcar gastos rendidos solo tras confirmación del procedimiento institucional. |
| RF-19 | M | Impedir rendiciones duplicadas. |
| RF-20 | M | Consultar historial de rendiciones. |
| RF-21 | S | Notificar viajes detectados pendientes de aprobación. |
| RF-22 | S | Enviar recordatorios semanales de pendientes. |
| RF-23 | M | Acceder desde celular mediante una aplicación de mensajería. |
| RF-24 | S | Sugerir clasificación automática para confirmación o corrección. |
| RF-26 | S | Registrar reintegros recibidos, con detección automática y alternativa manual. |
| RF-27 | S | Conciliar automáticamente reintegros con rendiciones; confirmar ambigüedades. |
| RF-28 | S | Consultar saldo pendiente de recuperar. |
| RF-29 | C | Consultar estadísticas mensuales de viajes laborales e importes. |
| RF-31 | C | Crear, consultar y modificar catálogo de empresas con múltiples direcciones. |
| RF-32 | C | Seleccionar empresa y dirección registradas al asociar viajes. |
| RF-33 | C | Comparar origen/destino con direcciones registradas para sugerir empresa y clasificación. |

RF-25 (reconocimiento de empresas) quedó fuera de la selección original y se retoma mediante RF-33. RF-30 (frecuencia configurable) queda diferido; la frecuencia semanal está aprobada. M = Must, S = Should, C = Could. RF-01 y RF-08 dependen de viabilidad.

### 5.2. Requerimientos no funcionales

| RNF | Categoría | Condición aprobada |
| --- | --- | --- |
| RNF-01 | Seguridad | Solo usuaria autorizada puede consultar y modificar. |
| RNF-02 | Privacidad | Proteger datos, credenciales y documentos; no exponerlos en repositorio ni logs. |
| RNF-03 | Usabilidad | Confirmar y clasificar viaje identificado en máximo tres interacciones. |
| RNF-04 | Confiabilidad | Fallos externos no causan pérdida de información registrada. |
| RNF-05 | Extensibilidad | Agregar proveedores sin cambiar reglas centrales. |
| RNF-06 | Integridad | Cálculos monetarios exactos a dos decimales. |
| RNF-07 | Mantenibilidad | Documentación y pruebas automatizadas de módulos principales. |
| RNF-08 | Recuperabilidad | Copia diaria de datos y comprobantes; restauración verificable. |
| RNF-09 | Rendimiento | Consultas almacenadas en menos de tres segundos en condiciones normales, sin demoras externas. |

## 6. Modelado funcional

### 6.1. Actores

| Actor | Tipo | Responsabilidad |
| --- | --- | --- |
| Usuaria | Primario | Gestionar viajes, documentos, rendiciones y consultas. |
| Uber | Secundario | Proveer datos de viajes y comprobantes si es viable. |
| Correo electrónico | Secundario | Fuente alternativa de documentos y envío laboral. |
| Telegram o WhatsApp | Secundario | Canal de interacción y notificaciones. |

Los responsables de aprobación y pago de la organización son participantes externos, no actores directos de RendiCoop.

### 6.2. Diagramas de casos de uso

![Diagrama de la especificación](diagrams/figura-040-1.png)

Figura 3. Asociaciones de Usuaria con casos de uso (no representan orden ni flujo de datos).

![Diagrama de la especificación](diagrams/figura-042-1.png)

Figura 4. Asociaciones de Uber con casos de uso (no representan orden ni flujo de datos).

![Diagrama de la especificación](diagrams/figura-044-1.png)

Figura 5. Asociaciones de Correo electrónico con casos de uso (no representan orden ni flujo de datos).

![Diagrama de la especificación](diagrams/figura-046-1.png)

Figura 6. Asociaciones de Telegram o WhatsApp con casos de uso (no representan orden ni flujo de datos).

### 6.2.3. Especificación de casos de uso

Pre = precondición; principal = curso normal; alternativo = excepción; post = resultado. Todos los casos de acceso a información presuponen usuaria autorizada. Las ampliaciones del catálogo se incorporan como casos propuestos CU-19–21, sin renumerar los anteriores.

| CU | Caso | Precondición | Flujo principal | Alternativo | Postcondición |
| --- | --- | --- | --- | --- | --- |
| CU-01 | Consultar viajes | Acceso autorizado. | Solicitar y visualizar datos de viajes. | Sin registros: informar. | Consulta realizada. |
| CU-02 | Registrar taxi | Datos disponibles. | Ingresar fecha, origen, destino, proveedor e importe; clasificar. | Datos inválidos o posible duplicado: corregir o confirmar. | Viaje registrado y clasificado. |
| CU-03 | Clasificar viaje | Viaje detectado o en alta. | Confirmar laboral/personal; asociar empresa si laboral. | Corregir sugerencia; posponer aprobación sin finalizar alta. | Clasificación confirmada. |
| CU-04 | Asociar empresa | Viaje laboral. | Indicar empresa; destino si entre empresas. | Ingresar empresa no conocida. | Empresa asociada. |
| CU-05 | Gestionar comprobantes | Viaje registrado. | Adjuntar, consultar o descargar; reemplazar antes de rendir. | Falta, duplicado o error: advertir y reintentar. | Documento asociado o pendiente. |
| CU-06 | Consultar pendientes | Acceso autorizado. | Mostrar gastos laborales no rendidos. | Sin gastos: informar. | Consulta realizada. |
| CU-07 | Preparar rendición | Gastos laborales pendientes. | Seleccionar automáticamente, permitir exclusión, calcular y generar documentos. | Advertir comprobantes faltantes; modificar o cancelar borrador. | Rendición preparada. |
| CU-08 | Enviar documentación | Documentos generados. | Revisar, confirmar y enviar correo agrupado. | Cancelar o informar fallo. | Envío registrado si exitoso. |
| CU-09 | Registrar rendición | Procedimiento institucional realizado. | Confirmar gastos presentados. | Cancelar confirmación; gastos sin comprobante no son rendibles. | Gastos rendidos y bloqueados. |
| CU-10 | Registrar reintegros | Gastos rendidos o ingreso identificable. | Detectar o ingresar reintegro y asociarlo. | Coincidencia ambigua o parcial: revisar. | Saldo actualizado. |
| CU-11 | Consultar historial | Acceso autorizado. | Mostrar rendiciones, fechas, gastos e importes. | Historial vacío. | Consulta realizada. |
| CU-12 | Consultar saldo | Acceso autorizado. | Mostrar rendido, reintegrado y saldo; distinguir pendientes de rendir. | Sin saldo: mostrar cero. | Consulta realizada. |
| CU-13 | Consultar estadísticas | Acceso autorizado. | Seleccionar mes y mostrar cantidad e importe laboral. | Sin registros: mostrar cero. | Consulta realizada. |
| CU-14 | Sincronizar viajes | Fuente autorizada. | Recuperar, validar, deduplicar y solicitar aprobación. | Error externo o duplicado; conservar datos. | Viajes detectados o registrados tras aprobación. |
| CU-15 | Recuperar comprobantes | Fuente disponible. | Recuperar y asociar documento. | No disponible: dejar pendiente. | Documento disponible o pendiente. |
| CU-16 | Consultar correos | Acceso autorizado. | Identificar y procesar correos relevantes. | Datos insuficientes: no inventar. | Información recuperada. |
| CU-17 | Enviar notificaciones | Canal habilitado. | Notificar viaje detectado con datos y opciones. | Fallo de comunicación: mantener pendiente. | Resultado registrado. |
| CU-18 | Enviar recordatorios | Canal habilitado. | Enviar resumen semanal con importes y faltantes. | Sin pendientes: no enviar. | Recordatorio enviado si corresponde. |
| CU-19 | Administrar catálogo (C) | Acceso autorizado. | Crear, consultar o actualizar empresa y direcciones. | Datos incompletos: corregir. | Catálogo actualizado. |
| CU-20 | Seleccionar ubicación (C) | Viaje y catálogo disponible. | Elegir empresa y dirección existente. | Sin coincidencia: ingresar datos. | Asociación guardada. |
| CU-21 | Sugerir empresa (C) | Viaje y direcciones registradas. | Comparar origen/destino y proponer asociación. | Varias coincidencias: confirmar. | Sugerencia o asociación confirmada. |

### 6.3. Reglas de negocio

| ID | Regla relevada |
| --- | --- |
| RN-001 | Los traslados entre lugar de trabajo y visita laboral pueden ser elegibles según la política aplicable. |
| RN-002 | Los traslados entre visitas laborales pueden ser elegibles según la política aplicable. |
| RN-003 | Los traslados desde o hacia una ubicación personal requieren evaluación de elegibilidad. |
| RN-004 | Los desplazamientos habituales no se consideran automáticamente rendibles. |
| RN-005 | Los trayectos con actividades personales requieren evaluación antes de rendir. |
| RN-006 | La elegibilidad depende de la finalidad laboral y las condiciones aplicables. |
| RN-007 | Exigir documentación válida según las condiciones aplicables. |
| RN-008 | Validar el medio de pago según las condiciones aplicables. |
| RN-009 | El reintegro se limita al importe elegible efectivamente pagado, según condiciones aplicables. |
| RN-010 | Respetar los requisitos de autorización y justificación aplicables. |
| RN-011 | Los plazos dependen de las condiciones aplicables; consultar pendientes por período. |
| RN-012 | Los gastos ajenos al alcance definido se excluyen del MVP. |
| RN-013 | Registrar las visitas laborales asociadas a gastos gestionados. |
| RN-014 | La aprobación formal se realiza fuera del sistema, según el procedimiento aplicable. |
| RN-015 | Una visita cancelada requiere evaluar la elegibilidad del traslado efectivamente realizado. |
| RN-016 | Registrar justificación laboral por gasto. |
| RN-017 | Validar titularidad del comprobante cuando corresponda. |
| RN-018 | Conservar originales cuando sean exigidos; una foto auxiliar no los sustituye. |
| RN-019 | Sin documentación válida no se confirma la rendición formal. |
| RN-020 | El sistema permite agrupar gastos de distintos días, empresas, proveedores y medios de pago. |
| RN-021 | El sistema admite gastos de diferentes meses, sujetos a condiciones aplicables. |
| RN-022 | Registrar importes individuales por gasto. |
| RN-023 | Un faltante no impide preparar otros gastos válidos. |
| RN-024 | Una rendición confirmada permanece bloqueada en el sistema. |

Reglas del escenario de diseño, generalizadas para esta edición pública. No representan políticas oficiales de ninguna organización. La elegibilidad y condiciones de reintegro deben validarse según el contexto de uso.

| ID | Regla de integridad |
| --- | --- |
| RI-001 | No contabilizar viaje más de una vez. |
| RI-002 | No incluir gasto simultáneamente en rendiciones activas incompatibles. |
| RI-003 | No volver a rendir gasto formalmente rendido. |
| RI-004 | Cancelar rendición no presentada libera gastos. |
| RI-005 | Pendientes no desaparecen al cambiar de mes. |
| RI-006 | Envío documental no equivale a presentación formal. |
| RI-007 | Presentación formal no equivale a reintegro. |
| RI-008 | Confirmar clasificación antes de finalizar registro. |

![Diagrama de la especificación](diagrams/figura-055-1.png)

Figura 7. Evaluación de elegibilidad según finalidad y condiciones aplicables.

### 6.4. Modelo conceptual

| Entidad | Atributos principales |
| --- | --- |
| Usuario | Identificador, nombre, correo personal y laboral. |
| Viaje | Identificador, fecha, origen, destino, proveedor, clasificación. |
| Empresa | Identificador, nombre. |
| Dirección de empresa | Dirección, referencia de ubicación. |
| Visita laboral | Fecha, empresa, motivo. |
| Gasto | Identificador, importe, moneda, medio de pago. |
| Comprobante | Identificador, tipo, documento, fecha. |
| Rendición | Identificador interno, preparación, presentación, total, estado. |
| Reintegro | Identificador, fecha, importe. |

Empresa y dirección como catálogo reutilizable tienen prioridad Could. Para el MVP, RF-07 permite indicar la empresa sin catálogo. Separar viaje de gasto facilita ampliar tipos de viáticos. Un gasto por viaje es una propuesta inicial, no una restricción futura.

![Diagrama de la especificación](diagrams/figura-060-1.png)

Figura 8. Modelo conceptual consolidado; relación de reintegros admite acumulaciones y pagos parciales. No es un esquema de base de datos.

![Diagrama de la especificación](diagrams/figura-062-1.png)

Figura 9. Dos visitas, tres traslados, $12.800 ficticios. El traslado entre empresas se contabiliza una vez y se informa la empresa de destino.

### 6.5. Modelado de estados

![Diagrama de la especificación](diagrams/figura-065-1.png)

Figura 10. Clasificación obligatoria: no hay viaje confirmado sin clasificar. Descartado no vuelve a solicitarse.

![Diagrama de la especificación](diagrams/figura-067-1.png)

Figura 11. Comprobante: recuperación o carga; fallo mantiene pendiente. Se permite reemplazo antes de rendir.

![Diagrama de la especificación](diagrams/figura-069-1.png)

Figura 12. Estado del gasto; no se revierte una presentación formal.

![Diagrama de la especificación](diagrams/figura-071-1.png)

Figura 13. Estado de rendición; envío de correo es evento independiente.

![Diagrama de la especificación](diagrams/figura-073-1.png)

Figura 14. Estado de reintegro ampliado por CA-32; también se permite pago completo directo.

Ejemplo: viaje de $5.000 detectado → aprobado y laboral → comprobante disponible → preparado → rendido tras confirmación → reintegrado. Cada dimensión se conserva independientemente.

## 7. Validación y priorización

### 7.1. Decisiones aprobadas

| ID | Decisión |
| --- | --- |
| DV-01 | Solicitar aprobación antes de registrar viaje detectado. |
| DV-02 | Sugerir clasificación y esperar confirmación. |
| DV-03 | Entre empresas, informar la de destino. |
| DV-04 | Preparar rendición con comprobantes faltantes y advertencia. |
| DV-05 | Seleccionar automáticamente pendientes y permitir excluirlos. |
| DV-06 | Marcar rendido solo tras confirmación del procedimiento institucional. |
| DV-07 | Incorporar conciliación automática (Should). |
| DV-08 | Recordatorios semanales. |

Aclaraciones posteriores: clasificación obligatoria antes del alta definitiva; Uber automático y solo taxi manual; empresas con múltiples direcciones; catálogo completo Could.

### 7.2. Criterios de aceptación

Los criterios CA-01–52 constituyen especificaciones de pruebas futuras, no resultados de pruebas ejecutadas. Los criterios adicionales del catálogo son propuestas derivadas del modelo de múltiples direcciones.

#### Módulo 1. Registro y clasificación

| CA | Escenario | Resultado esperado |
| --- | --- | --- |
| CA-01 | Nuevo viaje detectado | Mostrar datos y esperar aprobación antes de registrar. |
| CA-02 | Viaje rechazado | No incorporar ni volver a solicitar aprobación. |
| CA-03 | Registro manual | Registrar taxi con fecha, origen, destino, proveedor e importe; admitir comprobante adjunto. |
| CA-04 | Posible duplicado | Detectar coincidencia entre registro manual e importado; solicitar confirmación ante dudas. |
| CA-05 | Clasificación obligatoria | Indicar laboral o personal antes de finalizar registro. |
| CA-06 | Corrección | Modificar datos y clasificación antes de rendición formal. |
| CA-07 | Viaje personal | Conservar registro; excluir de rendiciones y totales laborales. |
| CA-08 | Empresa desconocida | Indicar nombre y dirección al clasificar; alta en catálogo cuando esté disponible. |

#### Módulo 2. Comprobantes

| CA | Escenario | Resultado esperado |
| --- | --- | --- |
| CA-09 | Recuperación automática | Recuperar comprobantes disponibles y asociarlos al viaje. |
| CA-10 | Carga manual | Adjuntar foto, imagen o PDF a viajes manuales o importados. |
| CA-11 | Carga posterior | Adjuntar después de registrar viaje. |
| CA-12 | Duplicados | Advertir si comprobante ya registrado. |
| CA-13 | Correcciones | Eliminar o reemplazar antes de rendición formal. |
| CA-14 | Error de carga | Conservar viaje y permitir reintento. |
| CA-15 | Consulta | Visualizar y descargar comprobantes. |
| CA-16 | Faltante | Advertir viajes laborales sin comprobante. |

#### Módulo 3. Preparación de rendiciones

| CA | Escenario | Resultado esperado |
| --- | --- | --- |
| CA-17 | Selección automática | Seleccionar todos los gastos laborales pendientes y permitir exclusión. |
| CA-18 | Faltantes | Preparar rendición con advertencia e identificar afectados. |
| CA-19 | Períodos | Admitir gastos de distintos días y meses. |
| CA-20 | Cálculo | Recalcular total al incluir o excluir gastos. |
| CA-21 | Resumen | Generar fecha, lugar, empresa, importe individual y total. |
| CA-22 | PDF | Consolidar comprobantes digitales disponibles en orden cronológico, listos para imprimir. |
| CA-23 | Modificación | Modificar rendición preparada y regenerar documentos antes de presentar. |
| CA-24 | Cancelación | Liberar gastos si se cancela rendición no presentada. |
| CA-25 | Envío | Enviar resumen y comprobantes agrupados a correo laboral previa confirmación. |

#### Módulo 4. Seguimiento y reintegros

| CA | Escenario | Resultado esperado |
| --- | --- | --- |
| CA-26 | Confirmación | Marcar rendidos únicamente tras confirmación de procedimiento institucional. |
| CA-27 | Bloqueo | No modificar ni volver a rendir gastos presentados. |
| CA-28 | Historial | Consultar rendiciones, gastos, importes y fechas. |
| CA-29 | Detección | Identificar posibles reintegros automáticamente mediante fuente autorizada. |
| CA-30 | Conciliación | Comparar importes recibidos con gastos rendidos. |
| CA-31 | Acumulados | Una transferencia puede cubrir varias rendiciones. |
| CA-32 | Parciales | Registrar pagos parciales y actualizar saldo. |
| CA-33 | Ambigüedad | Solicitar confirmación ante varias asociaciones posibles. |
| CA-34 | Manual | Registrar reintegro manualmente si falla detección. |
| CA-35 | Saldo | Mostrar gastado, pendiente de rendir, rendido, recuperado y pendiente de cobrar por separado. |
| CA-36 | Estadísticas | Mostrar cantidad de viajes laborales y gasto total mensual. |

#### Módulo 5. Notificaciones y acceso

| CA | Escenario | Resultado esperado |
| --- | --- | --- |
| CA-37 | Nuevo viaje | Notificar datos y opciones de aprobar o descartar. |
| CA-38 | Sin aprobar | Mantener disponibles para revisión posterior. |
| CA-39 | Semanal | Enviar resumen de gastos pendientes e importe total. |
| CA-40 | Faltantes | Identificar comprobantes faltantes en resumen. |
| CA-41 | Sin pendientes | No enviar recordatorio si no hay gastos ni viajes por aprobar. |
| CA-42 | Celular | Operar mediante Telegram o WhatsApp según integración seleccionada. |
| CA-43 | Bajo demanda | Consultar viajes, comprobantes, rendiciones y saldos sin esperar notificación. |

#### Módulo 6. No funcionales

| CA | Escenario | Resultado esperado |
| --- | --- | --- |
| CA-44 | Seguridad | Solo usuaria autorizada consulta y modifica. |
| CA-45 | Privacidad | Sin credenciales, comprobantes reales ni datos sensibles en repositorio público o logs. |
| CA-46 | Usabilidad | Máximo tres interacciones para confirmar y clasificar viaje con datos y empresa identificados. |
| CA-47 | Confiabilidad | Fallos externos no provocan pérdida de datos registrados. |
| CA-48 | Extensibilidad | Agregar proveedores sin modificar reglas centrales. |
| CA-49 | Precisión | Dos decimales en cálculos monetarios. |
| CA-50 | Mantenibilidad | Documentación y pruebas automatizadas de módulos principales. |
| CA-51 | Copias | Copia diaria de datos y documentos; restauración verificable. |
| CA-52 | Rendimiento | Consultas almacenadas en menos de tres segundos en uso normal, excluyendo demoras externas. |

#### Ampliaciones del catálogo (Could)

| CA | Resultado esperado |
| --- | --- |
| CA-08.1 | Registrar empresa sin viaje existente. |
| CA-08.2 | Consultar y actualizar empresas. |
| CA-08.3 | Sugerir empresa si coincide dirección. |
| CA-08.4 | Registrar múltiples direcciones por empresa. |
| CA-08.5 | Considerar todas las direcciones al comparar. |
| CA-08.6 | Confirmar empresa si hay varias coincidencias. |

Criterio complementario propuesto: seleccionar explícitamente una empresa y dirección previamente registradas (RF-32); falta formalizar su identificador. También precisar prueba de sugerencia automática RF-24 y de consulta bajo demanda CA-43.

#### Escenario integrador PA-01

Registrar taxi ficticio de $5.000; clasificar como laboral; asociar empresa y foto del comprobante; preparar rendición; verificar total y documentos; confirmar presentación; verificar bloqueo; registrar o conciliar reintegro (ampliación Should); comprobar saldo cero. Conservar ticket físico original.

### 7.3. Priorización MoSCoW

M: imprescindible; S: importante; C: deseable; W: excluido de la versión. Los 31 RF vigentes tienen prioridad aprobada según tabla 5.1.

![Diagrama de la especificación](diagrams/figura-101-1.png)

Figura 15. Distribución de prioridades aprobadas: 20 M, 7 S, 4 C, 0 W.

### 7.4. MVP

Aplicación individual móvil para recuperar viajes de Uber con aprobación, cargar taxis manualmente, clasificar y asociar empresa, centralizar comprobantes, preparar resumen y PDF, confirmar gastos rendidos y consultar historial. El éxito consiste en preparar una rendición sin revisar individualmente todos los viajes de Uber, descargar comprobantes uno a uno ni calcular manualmente importes.

Fuera de la entrega mínima: sugerencias de clasificación, correo agrupado, conciliación y saldo, recordatorios, estadísticas y catálogo reutilizable. La asociación manual de empresa sigue siendo Must. Importación y recuperación automática son Must y siguen condicionadas a viabilidad; si no se satisfacen habrá que revisar el MVP expresamente, no sustituirlas silenciosamente por carga manual de Uber.

### 7.5. Backlog del producto

| Épica | Nombre | Prioridad |
| --- | --- | --- |
| EP-01 | Seguridad y acceso | M |
| EP-02 | Importación y registro de viajes | M |
| EP-03 | Clasificación de viajes | M |
| EP-04 | Gestión de comprobantes | M |
| EP-05 | Preparación de rendiciones | M |
| EP-06 | Seguimiento e historial | M |
| EP-07 | Clasificación sugerida | S |
| EP-08 | Envío al correo laboral | S |
| EP-09 | Conciliación de reintegros | S |
| EP-10 | Notificaciones y recordatorios | S |
| EP-11 | Estadísticas | C |
| EP-12 | Catálogo de empresas y direcciones | C |

#### Historias de usuario y trazabilidad

Todas las historias se leen desde la perspectiva «Como usuaria, quiero…». La agrupación y los vínculos son una propuesta de trabajo; las prioridades proceden de la aprobación MoSCoW.

| HU | P | Historia | RF (n.º) | CA (n.º) |
| --- | --- | --- | --- | --- |
| HU-01 | M | Acceder de forma segura desde el celular. | 23 | 42,44 |
| HU-02 | M | Recuperar y aprobar viajes Uber. | 01,04 | 01,02,38 |
| HU-03 | M | Registrar viajes en taxi. | 02,04 | 03 |
| HU-04 | M | Evitar duplicados. | 03 | 04 |
| HU-05 | M | Clasificar y corregir viajes. | 05,06 | 05,06,07 |
| HU-06 | M | Indicar empresa asociada. | 07 | 08 |
| HU-07 | M | Recuperar comprobantes Uber. | 08 | 09 |
| HU-08 | M | Adjuntar fotos o PDF. | 09 | 10,11,12,13,14 |
| HU-09 | M | Consultar y descargar comprobantes. | 10 | 15 |
| HU-10 | M | Identificar viajes sin comprobantes. | 11 | 16 |
| HU-11 | M | Consultar y seleccionar pendientes. | 12,13 | 17,18,19 |
| HU-12 | M | Calcular importe total. | 14 | 20 |
| HU-13 | M | Generar resumen y PDF consolidado. | 15,16 | 21,22 |
| HU-14 | M | Modificar o cancelar rendición. | 13,15,16 | 23,24 |
| HU-15 | M | Registrar rendidos y evitar duplicarlos. | 18,19 | 26,27 |
| HU-16 | M | Consultar historial. | 20 | 28 |
| HU-17 | S | Recibir sugerencias de clasificación. | 24 | 05; específico pendiente |
| HU-18 | S | Enviar documentación agrupada. | 17 | 25 |
| HU-19 | S | Registrar reintegros. | 26 | 29,34 |
| HU-20 | S | Conciliar reintegros automáticamente. | 27 | 30,31,32,33 |
| HU-21 | S | Conocer saldo pendiente. | 28 | 35 |
| HU-22 | S | Recibir notificaciones de viajes. | 21 | 37,38 |
| HU-23 | S | Recibir recordatorios semanales. | 22 | 39,40,41 |
| HU-24 | C | Consultar estadísticas mensuales. | 29 | 36 |
| HU-25 | C | Administrar catálogo de empresas. | 31 | 08.1,08.2,08.4 |
| HU-26 | C | Seleccionar empresa y dirección registradas. | 32 | 08.3; específico pendiente |
| HU-27 | C | Reconocer empresas por dirección. | 33 | 08.3,08.5,08.6 |

CA-43 es transversal a las consultas bajo demanda; CA-44–52 se aplican transversalmente a RNF-01–09. Los casos de uso CU-19–21 se añadieron como propuesta de trazabilidad para el catálogo; los 18 casos originales conservan sus identificadores.

## 8. Pendientes y continuación

Etapas 1–7 elaboradas; línea base funcional aprobada en sus decisiones principales. No hay implementación ni validación técnica real.

| Paso siguiente | Investigación prevista |
| --- | --- |
| 8.1 | Extracción automática de viajes de Uber para cuenta personal en Argentina. |
| 8.2 | Recuperación automática de comprobantes originales, incluyendo correo como fuente alternativa. |
| 8.3 | Comparar Telegram y WhatsApp. |
| 8.4 | Integración autorizada con correo electrónico. |
| 8.5 | Detección y conciliación de reintegros mediante fuentes autorizadas. |
| 8.6 | Costos, permisos, seguridad y restricciones. |
| 8.7 | Ajustar MVP según resultados. |

Bloqueos y puntos abiertos: acceso efectivo a Uber; disponibilidad de correos y comprobantes; criterios de presentación formal; política de conservación y autorización de datos; fuente de reintegros; horario de recordatorios; criterios de sugerencias y selección de empresas. Falta precisar cómo confirmar únicamente los gastos válidos de una rendición incompleta.

La arquitectura, tecnologías, modelo físico, despliegue y plan de implementación se decidirán posteriormente. Las propuestas técnicas de la versión anterior no se consideran aprobadas.

### Fuentes y control de cambios

v0.1: especificación inicial y propuestas de alcance. v0.2: consolidación de etapas 1–7, modelo funcional, criterios de aceptación y backlog. Edición pública v0.2: generalización del contexto y reglas institucionales, sin alterar identificadores ni prioridades. Los ejemplos monetarios son ficticios.
