# SocialPulse - Informe de análisis de sensibilidad (4.3)

**Equipo:** 4<br>
**Elaborado por:** Eduardo Casillas Dávila<br>
**Fecha:** 18/12/2026<br>
**Versión de los datos:** steam_v2_2026-11-28

## 1. Introducción

En este apartado hemos realizado un análisis de sensibilidad para comprobar cómo cambian los resultados del prototipo SocialPulse al modificar diferentes parámetros del análisis.

Nuestro objetivo es identificar qué variables tienen una mayor influencia sobre la distribución del sentimiento de las reseñas y comprobar hasta qué punto se mantienen las conclusiones iniciales al cambiar la configuración.

Para ello, hemos utilizado el corpus de 15.874 reseñas de Steam y hemos definido ocho escenarios diferentes, además de un escenario base que utilizamos como referencia.

## 2. Definición de los escenarios (4.3.1)

Hemos seleccionado cuatro variables metodológicas:

- Ventana temporal.
- Palabras clave.
- Tamaño de la muestra.
- Umbral de confianza del modelo de sentimiento.

Para cada variable hemos definido dos escenarios. En cada uno modificamos únicamente la variable que queremos estudiar y mantenemos el resto de parámetros del escenario base.

### 2.1. Escenario base

El escenario base tiene la siguiente configuración:

| Parámetro | Valor |
|---|---|
| Fecha de inicio | 01/01/2023 |
| Fecha de fin | 04/12/2024 |
| Tamaño de la muestra | 15.874 reseñas |
| Palabras clave | Sin filtro |
| Umbral de confianza | 0,00 |
| Semilla | 42 |
| Versión de los datos | steam_v2_2026-11-28 |

### 2.2. Escenarios definidos

| ID | Nombre | Variable modificada | Configuración |
|---|---|---|---|
| E1 | Año 2023 | Ventana temporal | 01/01/2023 - 31/12/2023 |
| E2 | Año 2024 | Ventana temporal | 01/01/2024 - 04/12/2024 |
| E3 | Errores | Palabras clave | bug, crash |
| E4 | Elogios | Palabras clave | masterpiece, obra maestra |
| E5 | Muestra 1000 | Tamaño de muestra | 1.000 reseñas |
| E6 | Muestra 5000 | Tamaño de muestra | 5.000 reseñas |
| E7 | Umbral 045 | Umbral de confianza | 0,45 |
| E8 | Umbral 090 | Umbral de confianza | 0,90 |

## 3. Ejecución y exportación de los escenarios (4.3.2)

Para ejecutar los escenarios hemos utilizado el apartado de análisis de escenarios de nuestro prototipo desarrollado con Streamlit.

Primero hemos guardado el escenario base y después hemos ido modificando los parámetros correspondientes a cada escenario. Una vez ejecutados, hemos guardado sus configuraciones y utilizado las tablas y gráficas comparativas de la aplicación.

También hemos exportado las configuraciones en formato JSON y los resultados en formato CSV para poder consultar y reproducir los experimentos posteriormente.

### 3.1. Resultados obtenidos

| Escenario | Reseñas | Negativo (%) | Neutro (%) | Positivo (%) |
|---|---:|---:|---:|---:|
| Base | 15.874 | 32,75 | 9,30 | 57,95 |
| E1 | 7.897 | 28,87 | 9,28 | 61,85 |
| E2 | 7.977 | 36,58 | 9,33 | 54,09 |
| E3 | 985 | 70,36 | 6,29 | 23,35 |
| E4 | 160 | 8,75 | 10,00 | 81,25 |
| E5 | 1.000 | 34,60 | 10,10 | 55,30 |
| E6 | 5.000 | 32,82 | 9,00 | 58,18 |
| E7 | 14.602 | 32,80 | 6,88 | 60,31 |
| E8 | 4.870 | 36,92 | 0,02 | 63,06 |

### 3.2. Reproducibilidad

Hemos utilizado una semilla fija de valor 42 para que los experimentos relacionados con el tamaño de la muestra puedan repetirse obteniendo los mismos resultados.

Durante las pruebas funcionales también hemos comprobado que, al importar nuevamente la configuración del escenario E5, se obtienen las mismas 1.000 reseñas y los mismos porcentajes de sentimiento.

Los archivos JSON contienen los parámetros utilizados, la semilla y la versión de los datos.

## 4. Comparación y análisis de los resultados (4.3.3)

Para comparar los escenarios hemos calculado la diferencia entre los porcentajes de sentimiento de cada escenario y los del escenario base.

Las diferencias de sentimiento están expresadas en puntos porcentuales, mientras que la variación del número de reseñas está expresada en porcentaje respecto al escenario base.

| Escenario | Variación reseñas (%) | Negativo (pp) | Neutro (pp) | Positivo (pp) |
|---|---:|---:|---:|---:|
| E1 | -50,25 | -3,88 | -0,02 | +3,90 |
| E2 | -49,75 | +3,83 | +0,03 | -3,86 |
| E3 | -93,80 | +37,61 | -3,01 | -34,60 |
| E4 | -98,99 | -24,00 | +0,70 | +23,30 |
| E5 | -93,70 | +1,85 | +0,80 | -2,65 |
| E6 | -68,50 | +0,07 | -0,30 | +0,23 |
| E7 | -8,01 | +0,05 | -2,42 | +2,36 |
| E8 | -69,32 | +4,17 | -9,28 | +5,11 |

### 4.1. Ventana temporal

Al comparar los años 2023 y 2024 podemos observar que en 2023 el porcentaje de sentimiento positivo es mayor.

En 2023 obtenemos un 61,85 % de sentimiento positivo, mientras que en 2024 obtenemos un 54,09 %. Esto supone una diferencia de 7,76 puntos porcentuales entre ambos años.

Aunque existe una diferencia, en los dos escenarios sigue predominando el sentimiento positivo.

No podemos determinar la causa de este cambio únicamente con los datos disponibles, ya que pueden influir los juegos analizados, sus actualizaciones o el tipo de usuarios que han publicado las reseñas.

### 4.2. Palabras clave

Esta es la variable que ha producido los mayores cambios en los resultados.

En el escenario E3, al buscar palabras relacionadas con errores como bug y crash, el porcentaje de sentimiento negativo aumenta hasta el 70,36 %.

Por otro lado, en el escenario E4, al buscar palabras relacionadas con elogios, el sentimiento positivo aumenta hasta el 81,25 %.

Estos resultados muestran que la selección de palabras clave puede cambiar considerablemente las conclusiones del análisis.

También debemos tener en cuenta que estamos seleccionando grupos de reseñas con características concretas. Por tanto, estos resultados no representan necesariamente al conjunto completo de usuarios.

### 4.3. Tamaño de la muestra

En el escenario E5 hemos utilizado una muestra de 1.000 reseñas y en E6 una muestra de 5.000.

Con 1.000 reseñas obtenemos un porcentaje positivo del 55,30 %, mientras que con 5.000 obtenemos un 58,18 %.

El escenario E6 es el que más se aproxima al escenario base en la distribución del sentimiento. La diferencia en el porcentaje positivo es de solamente 0,23 puntos porcentuales.

En los experimentos realizados, la muestra de mayor tamaño ha obtenido resultados más parecidos a los del corpus completo. Sin embargo, sería necesario probar más semillas para comprobar si esto se mantiene en otras muestras.

### 4.4. Umbral de confianza

Al aumentar el umbral de confianza se reduce el número de reseñas que se tienen en cuenta en el análisis.

Con un umbral de 0,45 obtenemos 14.602 reseñas, mientras que con un umbral de 0,90 solamente obtenemos 4.870.

En este último escenario destaca la reducción del sentimiento neutro, que pasa del 9,30 % del escenario base al 0,02 %.

Esto indica que utilizar un umbral demasiado alto puede modificar la distribución del sentimiento al excluir una parte importante del corpus.

Un umbral mayor no garantiza por sí solo que los resultados sean más correctos o representativos.

### 4.5. Variables con mayor impacto

Para ordenar las variables hemos utilizado como referencia la mayor diferencia absoluta del porcentaje de sentimiento positivo respecto al escenario base.

| Orden | Variable | Mayor diferencia (pp) |
|---|---|---:|
| 1 | Palabras clave | 34,60 |
| 2 | Umbral de confianza | 5,11 |
| 3 | Ventana temporal | 3,90 |
| 4 | Tamaño de muestra | 2,65 |

Las palabras clave son claramente la variable con mayor impacto entre los escenarios estudiados.

El tamaño de la muestra es la variable que menos modifica el porcentaje de sentimiento positivo en los experimentos realizados.

## 5. Interpretación y limitaciones (4.3.4)

### 5.1. Interpretación general

Después de realizar los ocho experimentos hemos comprobado que los resultados del análisis de sentimiento dependen de la configuración utilizada.

En siete de los ocho escenarios predomina el sentimiento positivo. La principal excepción es el escenario relacionado con errores, en el que predomina el sentimiento negativo.

Esto nos permite observar que la conclusión general del escenario base se mantiene en la mayoría de los experimentos, pero puede cambiar considerablemente cuando seleccionamos reseñas mediante determinadas palabras clave.

Por este motivo, consideramos importante mostrar siempre los parámetros utilizados junto con los resultados obtenidos.

### 5.2. Limitaciones y posibles sesgos

Durante el análisis hemos identificado las siguientes limitaciones:

- Los datos proceden únicamente de Steam y no representan a todos los usuarios de videojuegos.
- El corpus contiene reseñas de ocho videojuegos y no incluye todos los juegos existentes.
- Solo se han utilizado reseñas en español e inglés.
- Las palabras clave pueden seleccionar opiniones con una tendencia positiva o negativa determinada.
- Algunas configuraciones reducen considerablemente el número de reseñas, como ocurre en el escenario E4.
- El modelo de sentimiento puede cometer errores al interpretar expresiones irónicas, sarcasmos o comentarios ambiguos.
- Un umbral de confianza alto puede excluir reseñas válidas y modificar la distribución del sentimiento.
- Hemos utilizado una única semilla para los experimentos de tamaño de muestra.
- Hemos modificado las variables de forma individual, por lo que no hemos estudiado las posibles interacciones entre ellas.

Estas limitaciones deben tenerse en cuenta junto con el documento de sesgos y limitaciones del corpus correspondiente a la actividad 2.2.4.

Los resultados obtenidos permiten estudiar la sensibilidad del prototipo, pero no establecer relaciones de causalidad ni afirmar que las conclusiones sean representativas de toda la población.

## 6. Evidencias y archivos generados

Las configuraciones y los resultados se encuentran en la carpeta `outputs/sensibilidad/` del repositorio.

| Archivo | Contenido |
|---|---|
| configuraciones/Base.json | Configuración base |
| configuraciones/E1 Año 2023.json | Escenario E1 |
| configuraciones/E2 Año 2024.json | Escenario E2 |
| configuraciones/E3 Errores.json | Escenario E3 |
| configuraciones/E4 Elogios.json | Escenario E4 |
| configuraciones/E5 Muestra 1000.json | Escenario E5 |
| configuraciones/E6 Muestra 5000.json | Escenario E6 |
| configuraciones/E7 Umbral 045.json | Escenario E7 |
| configuraciones/E8 Umbral 090.json | Escenario E8 |
| resultados_escenarios.csv | Resultados comparativos |

También se pueden consultar los resultados de las pruebas relacionadas con los escenarios y la reproducibilidad en el documento `docs/Reporte_de_pruebas_4.2.md`.

## 7. Comprobación del criterio de aceptación CA-03

| Requisito | Resultado |
|---|---|
| Analizar al menos cuatro variables | Cumplido: cuatro variables |
| Ejecutar al menos ocho escenarios | Cumplido: ocho escenarios más el base |
| Guardar configuraciones reproducibles | Cumplido: nueve archivos JSON |
| Comparar los resultados | Cumplido |
| Identificar las variables con mayor impacto | Cumplido |
| Documentar limitaciones y sesgos | Cumplido |

## 8. Conclusión

Con este análisis hemos podido comprobar cómo afectan diferentes decisiones metodológicas a los resultados de SocialPulse.

La variable que más influye en los experimentos realizados es la selección de palabras clave, mientras que el tamaño de la muestra presenta diferencias menores.

También hemos comprobado la importancia de utilizar una configuración reproducible y de interpretar los resultados teniendo en cuenta las limitaciones del corpus.

Consideramos que se cumplen los requisitos técnicos y documentales del criterio de aceptación CA-03 y del paquete 4.3, quedando pendiente su validación formal por parte del patrocinador.
