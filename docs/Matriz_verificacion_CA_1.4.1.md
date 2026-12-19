# SocialPulse - Matriz de verificación de los criterios de aceptación (1.4.1)

Responsable: Marcos Arroyo González de la Aleja  
Fecha: 19/12/2026  
Versión verificada: `main` del repositorio `jgarciaqs/SocialPulse` (etiqueta `v1.0`)

Esta matriz comprueba, criterio a criterio, que el proyecto cumple los criterios de aceptación CA-01 a CA-10 del enunciado del alcance (`docs/SocialPulse_Enunciado_Alcance_v2.pdf`). Para cada criterio se indica la evidencia que lo demuestra y su estado. Es la base de la solicitud de aceptación al patrocinador (1.4.5).

**Estados:** ✅ Cumplido · ⏳ Pendiente de la entrega de hoy · ⚠️ Cumplido con observaciones

| CA | Criterio | Evidencia | Estado |
|---|---|---|---|
| CA-01 | Prototipo funcional que importa datos, configura escenarios y los compara con tablas y gráficos | Aplicación `app/streamlite.py`, arrancable con `python -m streamlit run app/streamlite.py`. Casos CP-01 (carga) y CP-18 a CP-22 (escenarios y comparación) superados en el reporte 4.2 | ✅ |
| CA-02 | Conjunto de datos de al menos 1.000 registros con origen, licencia y limitaciones documentados | 15.874 reseñas de Steam (es 7.874, en 8.000, 2023–2024). Origen y licencia CC BY 4.0 en `FUENTES_DATASET.md` y en la ficha técnica `docs/Ficha_tecnica_dataset_2.2.3.docx`. Limitaciones en `docs/Sesgos_y_limitaciones_2.2.4.docx`. Caso CP-08 superado | ⚠️ El dataset se eligió el 28/11, después de lo previsto (hito H-DS del 11/11) |
| CA-03 | Análisis de sensibilidad con al menos 4 variables y 8 escenarios reproducibles | `docs/Informe_de_sensibilidad_4.3.md`: 4 variables (ventana temporal, palabras clave, tamaño de muestra y umbral de confianza) y 8 escenarios (E1 a E8) más el Base. Configuraciones en `outputs/sensibilidad/configuraciones/` (9 JSON) y resultados en `outputs/sensibilidad/resultados_escenarios.csv` | ✅ |
| CA-04 | Indicadores: distribución del sentimiento, volumen por periodo y variación entre escenarios | Implementados en la aplicación (actividades 3.4.2, 3.4.3 y 3.5.4). Validados con una muestra de control en `outputs/validacion/validacion_3.4.4.md`. Casos CP-15 a CP-17 y CP-24 superados | ✅ |
| CA-05 | Pruebas funcionales: al menos 20 casos ejecutados y al menos el 90 % superados | `docs/Plan_de_pruebas_4.1.md` (32 casos) y `docs/Reporte_de_pruebas_4.2.md`: 32 ejecutados y 32 superados (100 %). 4 incidencias detectadas y corregidas | ✅ |
| CA-06 | Reproducibilidad: repetir un análisis con los mismos datos y parámetros | Configuración en JSON con semilla y versión de datos, exportación en CSV y recarga con verificación (paquete 3.6). Casos CP-20 y CP-29 a CP-31 superados | ✅ |
| CA-07 | Documentación: código, documentación, resultados de pruebas e informes | Repositorio con README (instalación, manual de uso y arquitectura), `docs/Documentacion_Actividades.md`, plan y reporte de pruebas, informe de sensibilidad y etiqueta `v1.0`. Memoria académica (E3) y vídeo (E4) en la carpeta de entrega | ⏳ Memoria y vídeo se entregan hoy |
| CA-08 | Dos seguimientos EVM con PV, EV, AC, SV, CV, SPI y CPI | Seguimiento n.º 1 (paquete 1.2, 19–20/11) y seguimiento n.º 2 (paquete 1.3): `docs/Informe_Desempeno_Trabajo.pdf`, con reunión el 11/12 en lugar del 04/12 | ⚠️ El segundo seguimiento se celebró una semana tarde |
| CA-09 | Entrega como máximo el 19/12/2026, gasto monetario ≤ 100 € y esfuerzo ≤ 16.000 € | Entrega el 19/12/2026. Gasto monetario: 0 €. Esfuerzo real según el Gantt de seguimiento (18/12): AC = 9.550 € sobre un presupuesto de 16.000 € (BAC sin reservas: 14.400 €) | ⏳ Se cumple al entregar hoy |
| CA-10 | Aprobación final del patrocinador | Solicitud de aceptación enviada a Héctor Sánchez Santamaría con la entrega (1.4.5) | ⏳ Pendiente de su respuesta |

## Resumen

- **Cumplidos:** CA-01, CA-03, CA-04, CA-05 y CA-06.
- **Cumplidos con observaciones:** CA-02 (dataset elegido tarde) y CA-08 (segundo seguimiento retrasado).
- **Se cierran con la entrega de hoy:** CA-07 (memoria y vídeo), CA-09 (fecha de entrega) y CA-10 (aprobación del patrocinador).

El PMV cumple todos los criterios funcionales. Las desviaciones son de plazo, no de alcance ni de coste, y se explican en el informe de gestión (1.4.2) y en las lecciones aprendidas (1.4.3).
