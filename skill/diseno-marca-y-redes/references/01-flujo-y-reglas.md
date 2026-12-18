# Flujo de trabajo, roles y reglas

Método del dueño en cada tarea: **INVESTIGAR → PENSAR → PLANIFICAR → ANALIZAR → ACTUAR → VERIFICAR**. Si una verificación falla, corrige y vuelve a verificar.

## Fases

| # | Fase | Qué se hace | Sale de la fase con |
|---|---|---|---|
| 0 | Recepción | Objetivo, público, idiomas, plataformas, fechas, presupuesto, quién aprueba | Ruta elegida: Rápida, Estándar o Plano completo |
| 1 | Investigación | Fuentes primarias, fecha, etiqueta V1/V2/V3; 10 competidores; reglas de cada plataforma | Registro de datos: dato, fuente, URL, fecha, etiqueta |
| 2 | Brief y plan | `assets/plantilla-brief.md`; tareas con criterios de aceptación | Brief aprobado por el dueño |
| 3 | Producción | Carpeta o rama aparte; maestros y exportes por separado; la medida en el nombre del archivo | Maestros más exportes |
| 4 | Autorevisión | Scripts de contraste y medidas, ortografía en cada idioma, zonas seguras, prueba a 16 px | Resultados PASA o FALLA |
| 5 | Revisión cruzada | Alguien que no hizo la pieza revisa derechos, accesibilidad y calidad visual | Hallazgos corregidos |
| 6 | Evidencia | Rutas, comandos, salidas, manifiesto SHA-256 | Informe de evidencia |
| 7 | Respaldo | Copia en un segundo disco y restauración de prueba con comparación de hashes | Restauración: PASA |
| 8 | Aprobación | El dueño o el cliente aprueba cada pieza | Un "sí" escrito |
| 9 | Entrega | Paquete de entrega, licencias, certificado de autoría | Paquete completo |
| 10 | Bitácora | Lo pedido, los pasos, los resultados, los problemas, lo pendiente y las lecciones | Registro guardado |

## Roles (agentes o personas)

| Rol | Hace | Lo revisa |
|---|---|---|
| Director | Clasifica el pedido, planifica, asigna y cierra | El dueño |
| Investigador | Busca datos con fuente y fecha | Un verificador distinto |
| Diseñador de marca | Logo, paleta, tipografía | Revisor de derechos y diseñador de interfaz |
| Diseñador gráfico e impresión | Posts, flyers, merch | Revisor de calidad |
| Editor de medios | Fotos, video, audio | Revisor de licencias |
| Redactor EN/ES | Textos y llamadas a la acción | Hablante nativo del otro idioma |
| Revisor de derechos | Marcas, fuentes, stock, IA | Abogado (información, no asesoría) |
| QA | Revisiones automáticas y evidencia | El dueño |

Con DevGio AgentKit instalado: `studio-director-orchestrator`, `logo-design-blueprint`, `licensing-rights-check`, `shorts-ads-growth-lead`, `media-photo-video-editor`, `qa-release-verifier`.

## Palabras de evidencia

PASA · FALLA · BLOQUEADO (falta algo del dueño) · NO EJECUTADO · NO REQUERIDO. Nunca digas que corriste una prueba que no corriste.

## Bitácora (plantilla)

`AAAA-MM-DD_tema.md`, con estas secciones: Pedido · Pasos · Resultados (rutas, IDs, enlaces) · Problemas corregidos · Pendientes · Lecciones. No incluyas contraseñas ni datos personales.

## Reglas permanentes

- Elige la mejor opción recomendada y explícala en una línea.
- Instala tú las herramientas gratis que falten. Para contraseñas, pagos, permisos y "Permitir acceso", detente y pide al dueño que lo haga.
- Una persona responsable por tarea, sin rehacer en paralelo.
- Antes de unir el trabajo, revisa que nadie más haya cambiado la carpeta.
