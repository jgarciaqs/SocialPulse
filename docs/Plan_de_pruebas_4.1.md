# SocialPulse - Plan de pruebas funcionales (paquete 4.1)

Autor: Marcos Arroyo González de la Aleja  
Equipo: 4  
Fecha: 11/12/2026  
Versión del código probada: `main` a 11/12/2026 (commit 7687df6)  
Versión de los datos: `steam_v2_2026-11-28` (15.874 reseñas)

## Introducción

Este documento es el plan de pruebas del prototipo SocialPulse. Recoge las cuatro actividades del paquete 4.1:

| Actividad | Contenido | Apartado |
|---|---|---|
| 4.1.1 | Matriz de requisitos y criterios a probar | 1 |
| 4.1.2 | Casos de prueba (32 casos) | 2 |
| 4.1.3 | Datos de prueba y criterios de paso | 3 y 4 |
| 4.1.4 | Revisión y aprobación del plan | 6 |

El plan lo ejecuta el paquete 4.2: quien lo ejecute rellena las columnas **Resultado** y **Observaciones** de la tabla de casos y registra las incidencias en el apartado 5. Así se cumple el criterio de aceptación **CA-05**: ejecutar al menos 20 casos y superar el 90 %.

Los resultados esperados de los casos con datos reales se han calculado con el dataset y el código de `main` a 11/12/2026. Los de CP-01, CP-09, CP-14, CP-18, CP-20, CP-24 y CP-25 se han comprobado además ejecutando la aplicación.

## 1. Matriz de requisitos y criterios a probar (4.1.1)

### Requisitos funcionales y no funcionales

| Requisito | Descripción (diccionario de la EDT) | Casos |
|---|---|---|
| RF-01 | Importar ficheros CSV o JSON y validar el esquema (campos obligatorios y formato de fecha) con mensajes de error claros | CP-01 a CP-08 |
| RF-02 | Filtrar por rango de fechas, idioma, palabras clave y fuente | CP-09 a CP-14 |
| RF-03 | Calcular la distribución del sentimiento y el volumen de publicaciones por periodo | CP-15 a CP-17 |
| RF-04 | Definir un escenario base y variar al menos 4 parámetros metodológicos | CP-18 a CP-23 |
| RF-05 | Comparar escenarios con tablas y gráficos, calcular la variación y avisar de sesgos | CP-22, CP-24 a CP-28 |
| RF-06 | Guardar la configuración en JSON, exportar resultados en CSV y recargar una configuración reproduciendo el resultado | CP-20, CP-29 a CP-31 |
| RNF-04 | Instalación y ejecución siguiendo solo el README | CP-32 |

### Criterios de aceptación del enunciado del alcance

| Criterio | Qué se comprueba | Casos o verificación |
|---|---|---|
| CA-01 Prototipo funcional | Importar datos, configurar escenarios y comparar con tablas y gráficos | CP-01, CP-18 a CP-22 |
| CA-02 Conjunto de datos | ≥ 1.000 registros con origen, licencia y limitaciones documentados | CP-01, CP-08 y revisión de la ficha técnica 2.2.3 (documental) |
| CA-03 Análisis de sensibilidad | ≥ 4 variables y ≥ 8 escenarios reproducibles | CP-18 a CP-22, CP-29 a CP-31 e informe 4.3 (documental) |
| CA-04 Indicadores | Distribución del sentimiento, volumen por periodo y variación entre escenarios | CP-15 a CP-17, CP-24 |
| CA-05 Pruebas funcionales | ≥ 20 casos ejecutados y ≥ 90 % superados | Este plan y el reporte 4.2 |
| CA-06 Reproducibilidad | Repetir un análisis con los mismos datos y parámetros | CP-20, CP-29 a CP-31 |
| CA-07 Documentación | Código, documentación, resultados de pruebas e informes | CP-32 y revisión documental en 1.4.1 |
| CA-08 Seguimiento EVM | Dos seguimientos con PV, EV, AC, SV, CV, SPI y CPI | No se prueba en la aplicación: se verifica en la matriz 1.4.1 |
| CA-09 Plazo y presupuesto | Entrega ≤ 19/12, ≤ 100 € de gasto, ≤ 16.000 € de esfuerzo | No se prueba en la aplicación: se verifica en la matriz 1.4.1 |
| CA-10 Aprobación final | Aprobación del patrocinador | No se prueba en la aplicación: se verifica en la matriz 1.4.1 |

Cada requisito RF tiene al menos un caso asociado, como pide el diccionario del paquete 4.1.

## 2. Casos de prueba (4.1.2)

**Cómo leer la tabla.**
- **Tipo:** P = positivo (uso correcto), N = negativo (error o caso límite).
- **Prioridad:** A = alta, M = media, B = baja.
- **Datos:** los archivos de `tests/datos/` se describen en el apartado 3. «Corpus» es el dataset real cargado por la aplicación.
- **Estado previo:** «Pendiente 3.2.2» o «Pendiente 3.6» indica que la funcionalidad todavía no está hecha. El caso se ejecuta igualmente en el 4.2: si la funcionalidad sigue sin estar, el resultado es «No superado» y se registra la incidencia.
- Los porcentajes se comparan con una tolerancia de ±0,1 puntos.

**Precondición común:** dependencias instaladas (ver README) y aplicación arrancada desde la raíz con `python -m streamlit run app/streamlite.py`, salvo en los casos que indican otra forma de ejecución.

### 2.1 Importación y validación (RF-01)

| ID | Tipo | Prio. | Caso | Pasos | Datos | Resultado esperado | Estado previo | Resultado | Observaciones |
|---|---|---|---|---|---|---|---|---|---|
| CP-01 | P | A | Carga del corpus al arrancar | Arrancar la aplicación | Corpus | Mensaje verde «Dataset cargado correctamente: 15874 reseñas con sentimiento asociado.» y ningún error en pantalla | | Superado | Carga correcta de 15874 resenas. |
| CP-02 | P | A | Lectura de un CSV válido | `python tests/probar_importacion.py tests/datos/valido.csv` (ver apartado 3.2) | `valido.csv` | Devuelve una tabla de 12 filas y 10 columnas, sin error | | Superado | 12 filas y 10 columnas. |
| CP-03 | P | M | Lectura de un JSON válido | Igual que CP-02 con el JSON | `valido.json` | Devuelve 12 registros, sin error | | Superado | 12 registros JSON. |
| CP-04 | N | M | Extensión no soportada | Igual que CP-02 con el TXT | `formato_no_soportado.txt` | Error controlado con el mensaje «Formato de archivo no compatible» | | Superado | Formato no compatible rechazado. |
| CP-05 | N | M | Archivo vacío | Igual que CP-02 con el CSV vacío | `vacio.csv` | Se rechaza con un mensaje claro que indica que el archivo está vacío (no una traza de Python) | Pendiente 3.2.2 | Superado | Fallo inicial. Corregido: mensaje claro de archivo vacio. |
| CP-06 | N | A | Faltan columnas obligatorias | Igual que CP-02 | `columnas_incorrectas.csv` | Se rechaza con un mensaje claro que nombra las columnas que faltan (`fecha`, entre otras) | Pendiente 3.2.2 | Superado | Fallo inicial. Corregido: se indican las seis columnas que faltan. |
| CP-07 | N | M | Fechas mal formadas | Igual que CP-02 | `fechas_mal_formadas.csv` | Se rechaza o se avisa con un mensaje claro de las filas con fecha no válida (4 de 5 lo son) | Pendiente 3.2.2 | Superado | Fallo inicial. Corregido: se detectan cuatro fechas incorrectas. |
| CP-08 | P | M | Información del dataset | Abrir el desplegable «Informacion del dataset» | Corpus | Muestra `version_datos: steam_v2_2026-11-28`, `registros_final: 15874`, `es: 7874`, `en: 8000` y los metadatos del modelo de sentimiento | | Superado | Informacion y metadatos correctos. |

### 2.2 Filtrado (RF-02)

| ID | Tipo | Prio. | Caso | Pasos | Datos | Resultado esperado | Estado previo | Resultado | Observaciones |
|---|---|---|---|---|---|---|---|---|---|
| CP-09 | P | A | Filtro por rango de fechas | Barra lateral: fechas 01/01/2024 – 04/12/2024; resto por defecto | Corpus | «Mostrando **7977** reseñas de un total de 15874» | | Superado | 7977 resenas de 2024. |
| CP-10 | P | A | Filtro por idioma | Barra lateral: idioma solo `es`; resto por defecto | Corpus | «Mostrando **7874** reseñas» | | Superado | 7874 resenas en espanol. |
| CP-11 | P | A | Idioma y palabra clave | Idioma solo `es` y palabra clave `bueno` | Corpus | «Mostrando **970** reseñas»; todas las de la muestra contienen «bueno» (sin distinguir mayúsculas) | | Superado | 970 resenas con la palabra bueno. |
| CP-12 | P | M | Script de filtrado por consola | `python scripts/filtrado/filtrar.py --input tests/datos/valido.csv --output outputs/filtrado/cp12.csv --inicio 2024-01-01 --fin 2024-12-31`; repetir con `--idiomas es` y con `--palabras bug` | `valido.csv` | «Registros resultantes: 7»; con `--idiomas es`: 6; con `--palabras bug`: 2 | | Superado | Resultados correctos: 7, 6 y 2 registros. |
| CP-13 | N | M | Filtro sin resultados | Palabra clave `xyzqwerty` | Corpus | «Mostrando **0** reseñas» y aviso «No hay resultados con esos filtros…», sin error | | Superado | 0 resenas y aviso informativo. |
| CP-14 | N | A | Palabra clave con carácter especial | Palabra clave `(` (o `c++`) en la barra lateral | Corpus | La aplicación no se cae: muestra resultados o el aviso de CP-13 | Riesgo detectado al preparar el plan: hoy la aplicación se cae con «Invalid regular expression: missing ): (» | Superado | Fallo detectado. Corregido con re.escape(). |

### 2.3 Indicadores (RF-03, CA-04)

| ID | Tipo | Prio. | Caso | Pasos | Datos | Resultado esperado | Estado previo | Resultado | Observaciones |
|---|---|---|---|---|---|---|---|---|---|
| CP-15 | P | A | Distribución del sentimiento del corpus | Sin filtros, consultar la fila «Base» de la «Tabla comparativa de resultados» | Corpus | Reseñas 15874; Negativo 32,75 %; Neutro 9,30 %; Positivo 57,95 % | | Superado | Distribucion del sentimiento correcta. |
| CP-16 | P | A | Volumen por periodo | Sin filtros, en «Volumen de publicaciones por periodo» elegir Mensual, Semanal y Diario | Corpus | Mensual: 24 puntos; Semanal: 102; Diario: 704. En los tres casos «Total de publicaciones: 15874» | | Superado | Volumen mensual, semanal y diario correcto. |
| CP-17 | P | M | Volumen tras filtrar | Fechas 01/01/2023 – 31/01/2023, periodo Diario | Corpus | «Total de publicaciones: 285» y 31 puntos en el gráfico | | Superado | 285 publicaciones y 31 puntos diarios. |

### 2.4 Escenarios (RF-04, RF-05, CA-01, CA-03)

Los ocho escenarios de CP-22 son los mismos que puede usar el informe de sensibilidad (4.3): dos por cada variable.

| ID | Tipo | Prio. | Caso | Pasos | Datos | Resultado esperado | Estado previo | Resultado | Observaciones |
|---|---|---|---|---|---|---|---|---|---|
| CP-18 | P | A | Variable 4: umbral de confianza | En «Análisis de escenarios», umbral 0,45 y resto por defecto | Corpus | «Reseñas del escenario: 14602»; al guardarlo: Negativo 32,80 %; Neutro 6,88 %; Positivo 60,31 % | | Superado | 14602 resenas con umbral 0.45. |
| CP-19 | P | A | Variable 2: palabras clave | Palabras clave `bug,crash` | Corpus | «Reseñas del escenario: 985»; al guardarlo: Negativo 70,36 %; Neutro 6,29 %; Positivo 23,35 % | | Superado | 985 resenas con bug y crash. |
| CP-20 | P | A | Variable 3: tamaño de muestra con semilla fija | Tamaño 1000; guardar como «M1000a». Cambiar el tamaño a 2000, volver a ponerlo en 1000 y guardar como «M1000b» | Corpus | Ambos con 1000 reseñas y los mismos porcentajes: Negativo 34,60 %; Neutro 10,10 %; Positivo 55,30 % | | Superado | Resultados identicos con semilla 42. |
| CP-21 | P | A | Variable 1: ventana temporal | Ventana 01/01/2024 – 04/12/2024 | Corpus | «Reseñas del escenario: 7977»; al guardarlo: Negativo 36,58 %; Neutro 9,33 %; Positivo 54,09 % | | Superado | 7977 resenas en el escenario de 2024. |
| CP-22 | P | A | Guardar y comparar 8 escenarios | Recargar la página (F5) para empezar con solo el Base y guardar los 8 escenarios de la tabla 2.4.1 | Corpus | La tabla comparativa tiene 9 filas (Base + 8) con los valores de la tabla 2.4.1; se ven los 2 gráficos («Comparación del sentimiento» y «Comparación del número de publicaciones») | | Superado | Ocho escenarios, tablas y graficos correctos. |
| CP-23 | N | M | Validaciones al guardar | (a) Guardar con el nombre vacío. (b) Guardar con el nombre `Base`. (c) Palabra clave `xyzqwerty` y guardar | Corpus | (a) «Introduce un nombre para el escenario.» (b) «Ya existe un escenario con ese nombre.» (c) «No hay reseñas con estos parámetros.» y, al guardar, «No se puede guardar un escenario sin reseñas.» | | Superado | Validaciones al guardar correctas. |

#### 2.4.1 Escenarios de referencia (CP-22)

Todos parten de los valores por defecto (ventana 01/01/2023 – 04/12/2024, sin palabras clave, muestra 15874, umbral 0) y cambian solo una variable. Semilla: 42.

| Escenario | Variable | Parámetro | Reseñas | Negativo (%) | Neutro (%) | Positivo (%) |
|---|---|---|---|---|---|---|
| E1 Año 2023 | Ventana temporal | 01/01/2023 – 31/12/2023 | 7897 | 28,87 | 9,28 | 61,85 |
| E2 Año 2024 | Ventana temporal | 01/01/2024 – 04/12/2024 | 7977 | 36,58 | 9,33 | 54,09 |
| E3 Errores | Palabras clave | `bug,crash` | 985 | 70,36 | 6,29 | 23,35 |
| E4 Elogios | Palabras clave | `masterpiece,obra maestra` | 160 | 8,75 | 10,00 | 81,25 |
| E5 Muestra 1000 | Tamaño de muestra | 1000 | 1000 | 34,60 | 10,10 | 55,30 |
| E6 Muestra 5000 | Tamaño de muestra | 5000 | 5000 | 32,82 | 9,00 | 58,18 |
| E7 Umbral 0,45 | Umbral de confianza | 0,45 | 14602 | 32,80 | 6,88 | 60,31 |
| E8 Umbral 0,90 | Umbral de confianza | 0,90 | 4870 | 36,92 | 0,02 | 63,06 |

### 2.5 Variación entre escenarios y avisos de sesgo (RF-05, CA-04)

| ID | Tipo | Prio. | Caso | Pasos | Datos | Resultado esperado | Estado previo | Resultado | Observaciones |
|---|---|---|---|---|---|---|---|---|---|
| CP-24 | P | A | Tabla de variación respecto al Base | Con los escenarios de CP-22 guardados, consultar «Variación respecto al escenario base» | Corpus | Una fila por escenario. Por ejemplo, E5: Δ Reseñas −93,7 %; Δ Positivo −2,7; Δ Neutro +0,8; Δ Negativo +1,9. E7: −8,0 %; +2,4; −2,4; 0,0 | | Superado | Variaciones respecto al Base correctas. |
| CP-25 | P | A | Aviso de muestra pequeña | Escenario con palabra clave `refund`; guardarlo | Corpus | 93 reseñas y aviso «…solo tiene 93 reseñas (menos de 100)…» | | Superado | 93 resenas y aviso de muestra pequena. |
| CP-26 | P | A | Aviso de variación grande | Escenario con palabra clave `crash`; guardarlo | Corpus | 301 reseñas; avisos de que el Positivo varía −43,7 puntos y el Negativo +49,3 puntos (más de 15) | | Superado | 301 resenas y avisos de variacion. |
| CP-27 | P | M | Sin avisos cuando no procede | Recargar la página (F5) y guardar solo E6 | Corpus | E6 no genera avisos y se muestra «No hay avisos de sesgo para los escenarios guardados.» | | Superado | Sin avisos de sesgo en E6. |
| CP-28 | P | M | Aviso de representatividad y eliminación | (a) Comprobar el aviso fijo de representatividad. (b) Eliminar E4 con «Eliminar escenario» | Corpus | (a) Se ve el aviso azul de representatividad (15.874 reseñas de Steam, 2023–2024, modelo automático). (b) E4 desaparece de la tabla, la variación y los gráficos; «Base» no aparece en la lista de eliminables | | Superado | Representatividad y eliminacion correctas. |

### 2.6 Reproducibilidad y exportación (RF-06, CA-06)

| ID | Tipo | Prio. | Caso | Pasos | Datos | Resultado esperado | Estado previo | Resultado | Observaciones |
|---|---|---|---|---|---|---|---|---|---|
| CP-29 | P | A | Guardar la configuración en JSON | Guardar E5 y exportar su configuración | Corpus | Se descarga un JSON con los 4 parámetros, la semilla (42) y la versión de datos (`steam_v2_2026-11-28`) | Pendiente 3.6 | Superado | Exportacion JSON correcta. |
| CP-30 | P | A | Exportar resultados en CSV | Exportar la tabla comparativa | Corpus | Se descarga un CSV con una fila por escenario y los mismos valores que la tabla de la aplicación | Pendiente 3.6 | Superado | CSV con nueve escenarios y valores correctos. |
| CP-31 | P | A | Recargar y reproducir | Recargar la página, importar el JSON de CP-29 y ejecutar | Corpus y JSON de CP-29 | Resultados idénticos a E5: 1000 reseñas; 34,60 / 10,10 / 55,30 % | Pendiente 3.6 | Superado | Reproduccion exacta de E5. |

### 2.7 Instalación (RNF-04, CA-07)

| ID | Tipo | Prio. | Caso | Pasos | Datos | Resultado esperado | Estado previo | Resultado | Observaciones |
|---|---|---|---|---|---|---|---|---|---|
| CP-32 | P | A | Instalación limpia siguiendo el README | En un entorno virtual nuevo con Python 3.13, seguir solo el README: `pip install streamlit==1.68.0 pandas==3.1.1 numpy==2.5.5 matplotlib==3.11.2` (instalación ligera) y arrancar la aplicación | Repositorio recién clonado | La aplicación arranca y se cumple CP-01. Si lo ejecuta alguien que no ha desarrollado el código, sirve también para 5.1.3 | | Superado | Instalacion limpia con Python 3.13.17. |

## 3. Datos de prueba (4.1.3)

### 3.1 Archivos de `tests/datos/`

| Archivo | Contenido | Casos |
|---|---|---|
| `valido.csv` | 12 reseñas inventadas con el mismo esquema que `dataset/datos.csv` (10 columnas). 6 en español y 6 en inglés, 5 de 2023 y 7 de 2024, 3 juegos. 2 contienen «bug»; una contiene un paréntesis | CP-02, CP-12 |
| `valido.json` | Las mismas 12 reseñas en formato JSON (lista de objetos) | CP-03 |
| `formato_no_soportado.txt` | Texto separado por punto y coma con extensión `.txt` | CP-04 |
| `vacio.csv` | Archivo vacío (0 bytes) | CP-05 |
| `columnas_incorrectas.csv` | 5 reseñas sin las columnas `fecha`, `appid`, `recomendado`, `votos_utiles`, `horas_juego` ni `early_access` | CP-06 |
| `fechas_mal_formadas.csv` | 5 reseñas con fechas `31/02/2023`, `2023-13-01`, `ayer`, `2024-02-30` y una válida (`2024-05-10`) | CP-07 |
| `json_mal_formado.json` | JSON cortado (sin cerrar) | Caso adicional de CP-05: debe rechazarse con un mensaje claro |

Para el resto de casos se usa el corpus real (`dataset/datos.csv` y `dataset/sentimiento.csv`, versión `steam_v2_2026-11-28`). No se debe modificar durante la ejecución del 4.2.

### 3.2 Cómo ejecutar CP-02 a CP-07

La aplicación todavía no tiene un botón para subir archivos: siempre carga el corpus. Por eso estos casos prueban directamente la función `cargar_archivo` de `app/streamlite.py` con el script `tests/probar_importacion.py`, sin arrancar Streamlit. Desde la raíz del proyecto:

```
python tests/probar_importacion.py
```

Sin argumentos prueba todos los archivos de `tests/datos/`. También se le puede pasar un archivo concreto, por ejemplo `python tests/probar_importacion.py tests/datos/vacio.csv`.

Para cada archivo, el script muestra «OK» con las filas y columnas leídas o «ERROR» con el tipo y el mensaje del error. Con eso se comprueba si el mensaje es claro (resultado esperado) o es un error técnico de Python (no superado). Cuando se haga la actividad 3.2.2 (validación del esquema), estos casos deberían pasar a probarse desde la propia aplicación.

Comportamiento actual comprobado al preparar el plan (11/12): `valido.csv` y `valido.json` se leen bien; el TXT da «Formato de archivo no compatible»; `vacio.csv` y `json_mal_formado.json` dan errores técnicos de pandas y json; `columnas_incorrectas.csv` y `fechas_mal_formadas.csv` se aceptan sin ningún aviso. Es decir, hoy CP-05, CP-06 y CP-07 no se superarían.

## 4. Criterios de paso (4.1.3)

**Por caso.** Un caso está **superado** si el resultado obtenido coincide con el esperado (porcentajes con ±0,1 puntos de tolerancia) y la aplicación no muestra ningún error no controlado. Si no coincide, es **no superado** y se abre una incidencia. Si no se puede ejecutar por falta de una funcionalidad, también es **no superado** y se indica «bloqueado por 3.2.2» o «bloqueado por 3.6».

**Global (paquete 4.2).** Las pruebas se aceptan si se cumplen las cuatro condiciones:
1. Se han ejecutado al menos **20 casos** (CA-05). El plan tiene 32.
2. Se ha superado **al menos el 90 %** de los casos ejecutados (CA-05), es decir, como máximo 3 no superados de 32.
3. Todos los casos de **prioridad alta** están superados o tienen una incidencia documentada con su decisión (corregir o aceptar la desviación).
4. Cada requisito **RF-01 a RF-06** tiene al menos un caso superado.

**Repetición.** Los casos no superados se repiten tras la corrección (actividad 4.2.2) y se anota el resultado del segundo intento.

**Aviso para la planificación.** Si al ejecutar el 4.2 siguen sin hacerse la 3.2.2 y el 3.6, fallarían 6 casos (CP-05 a CP-07 y CP-29 a CP-31). El porcentaje superado quedaría en un 81 % como máximo y no se cumpliría CA-05. Por eso el 3.6 tiene que terminarse antes del 4.2, y la 3.2.2 conviene hacerla o, si no da tiempo, registrar la desviación para que la acepte el patrocinador (CA-10).

## 5. Registro de incidencias (para el 4.2)

| ID | Caso | Descripción | Gravedad (alta/media/baja) | Responsable | Estado | Resultado al repetir |
|---|---|---|---|---|---|---|
| INC-01 | CP-05 | Archivos vacios y JSON incorrectos | Media | Eduardo | Cerrada | Superado |
| INC-02 | CP-06 | Falta de validacion de columnas | Alta | Eduardo | Cerrada | Superado |
| INC-03 | CP-07 | Fechas incorrectas sin validar | Media | Eduardo | Cerrada | Superado |
| INC-04 | CP-14 | Error con caracteres especiales | Alta | Eduardo | Cerrada | Superado |

Riesgos ya detectados al preparar el plan, para confirmar en el 4.2:
- **CP-14:** una palabra clave con `(`, `[` o `+` en la barra lateral provoca un error de expresión regular y la aplicación se cae (comprobado el 11/12 con `(`: «Invalid regular expression: missing ): (»). Solución propuesta: añadir `regex=False` en `aplicar_filtros`, igual que en los escenarios. En el apartado de escenarios no pasa, porque ahí se busca con `regex=False`.
- **CP-05 a CP-07:** no hay validación del esquema (actividad 3.2.2 sin hacer).

## 6. Revisión y aprobación (4.1.4)

| Rol | Nombre | Fecha | Aprobado (sí/no) | Comentarios |
|---|---|---|---|---|
| Responsable del paquete 4.1 | Guillermo Díaz Palacios | | | |
| Revisor | Javier García Arias | | | |
| Autor | Marcos Arroyo González de la Aleja | 11/12/2026 | Sí | |
