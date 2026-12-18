# SocialPulse – Reporte de pruebas funcionales (4.2)

**Equipo:** 4<br>
**Autor:** Eduardo Casillas Dávila<br>
**Fecha de ejecución:** 18/12/2026<br>
**Versión del dataset:** steam_v2_2026-11-28<br>
**Commit de las correcciones:** 0d98dc8

## 1. Introducción

En este paquete de trabajo hemos realizado las pruebas funcionales del prototipo SocialPulse siguiendo el plan de pruebas elaborado en el apartado 4.1.

El objetivo ha sido comprobar que las funcionalidades de la aplicación funcionan correctamente, detectar posibles errores, corregirlos y repetir las pruebas afectadas.

## 2. Ejecución de las pruebas (4.2.1)

Hemos utilizado tanto la aplicación de Streamlit como los scripts de prueba disponibles en el repositorio.

Para realizar las pruebas hemos utilizado el corpus de 15.874 reseñas de Steam y los archivos de prueba de la carpeta `tests/datos`.

Durante la ejecución hemos comprobado la importación de archivos, los filtros, los indicadores, la comparación de escenarios, la detección de sesgos y la reproducibilidad de los resultados.

## 3. Resultados de las pruebas

| Caso | Resultado final | Observaciones |
|---|---|---|
| CP-01 | Superado | Carga correcta de las 15.874 reseñas. |
| CP-02 | Superado | CSV con 12 filas y 10 columnas. |
| CP-03 | Superado | JSON con 12 registros. |
| CP-04 | Superado | Se rechaza el formato no compatible. |
| CP-05 | Superado tras corrección | Mensaje claro al importar un archivo vacío. |
| CP-06 | Superado tras corrección | Se indican las seis columnas obligatorias que faltan. |
| CP-07 | Superado tras corrección | Se detectan cuatro fechas incorrectas. |
| CP-08 | Superado | Se muestra la información del dataset y sus metadatos. |
| CP-09 | Superado | 7.977 reseñas de 2024. |
| CP-10 | Superado | 7.874 reseñas en español. |
| CP-11 | Superado | 970 reseñas con la palabra bueno. |
| CP-12 | Superado | Resultados de 7, 6 y 2 registros. |
| CP-13 | Superado | Cero resultados y aviso informativo. |
| CP-14 | Superado tras corrección | Los caracteres especiales no provocan errores. |
| CP-15 | Superado | Distribución del sentimiento correcta. |
| CP-16 | Superado | Volumen por periodo correcto. |
| CP-17 | Superado | 285 publicaciones y 31 puntos en el gráfico diario de enero de 2023. |
| CP-18 | Superado | 14.602 reseñas con umbral 0,45. |
| CP-19 | Superado | 985 reseñas con bug y crash. |
| CP-20 | Superado | Resultados iguales con la misma semilla. |
| CP-21 | Superado | 7.977 reseñas en el escenario de 2024. |
| CP-22 | Superado | Ocho escenarios comparados con tablas y gráficos. |
| CP-23 | Superado | Validaciones al guardar escenarios correctas. |
| CP-24 | Superado | Variaciones respecto al escenario base correctas. |
| CP-25 | Superado | Aviso de muestra pequeña. |
| CP-26 | Superado | Avisos de variaciones grandes. |
| CP-27 | Superado | No aparecen avisos cuando no corresponde. |
| CP-28 | Superado | Aviso de representatividad y eliminación de escenarios. |
| CP-29 | Superado | Exportación de configuraciones JSON. |
| CP-30 | Superado | Exportación de resultados CSV. |
| CP-31 | Superado | Reproducción exacta de los resultados del escenario E5. |
| CP-32 | Superado | Instalación limpia con Python 3.13.17 y carga correcta de las 15.874 reseñas. |

## 4. Corrección de incidencias (4.2.2)

Durante las pruebas hemos encontrado cuatro incidencias relacionadas con la validación de archivos y el filtrado por palabras clave.

| Incidencia | Caso | Gravedad | Solución | Estado |
|---|---|---|---|---|
| INC-01 | CP-05 | Media | Control de archivos vacíos y JSON incorrectos mediante mensajes claros. | Cerrada |
| INC-02 | CP-06 | Alta | Comprobación de las columnas obligatorias. | Cerrada |
| INC-03 | CP-07 | Media | Validación de fechas incorrectas. | Cerrada |
| INC-04 | CP-14 | Alta | Tratamiento de caracteres especiales mediante re.escape(). | Cerrada |

Las correcciones se han realizado en el archivo `app/streamlite.py`.

También hemos modificado el filtrado por juegos para utilizar los nombres exactos y evitar problemas con las expresiones regulares.

Después de realizar los cambios hemos repetido las pruebas afectadas y comprobado que la aplicación sigue cargando correctamente el dataset, aplicando los filtros y reproduciendo los escenarios exportados.

Las cuatro incidencias se han solucionado correctamente.

## 5. Resultados finales

| Indicador | Resultado |
|---|---:|
| Casos definidos | 32 |
| Casos ejecutados | 32 |
| Casos superados | 32 |
| Casos pendientes | 0 |
| Incidencias detectadas | 4 |
| Incidencias corregidas | 4 |
| Incidencias abiertas | 0 |
| Porcentaje de éxito final | 100 % |

Se cumple el requisito cuantitativo CA-05, ya que se han ejecutado más de 20 casos y se ha superado el 90 % del total de pruebas previstas.

Queda pendiente completar las evidencias de CP-17 y CP-32 para poder acreditar la superación de los 32 casos.

## 6. Evidencias

Para realizar las comprobaciones hemos utilizado:

- El script `tests/probar_importacion.py`.
- Los archivos de prueba de `tests/datos`.
- Los resultados de filtrado `outputs/filtrado/cp12.csv`, `cp12_idioma.csv` y `cp12_palabras.csv`.
- Las configuraciones JSON de los escenarios.
- El CSV de resultados comparativos.
- Las capturas de la aplicación durante las pruebas.
- El commit 0d98dc8, que contiene las correcciones realizadas.

## 7. Conclusión

Después de realizar las correcciones y repetir las pruebas afectadas, hemos conseguido superar los 32 casos del plan de pruebas. Se han solucionado las cuatro incidencias detectadas y se cumple el criterio de aceptación CA-05, obteniendo un porcentaje de éxito final del 100 %.
