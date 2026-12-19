# SocialPulse - Documentación de actividades

Autor: Eduardo Casillas Dávila  
Colaboradores: Javier García Arias, Marcos Arroyo González de la Aleja, Ángel Luis Rodríguez Conejo
Equipo: 4  
Fecha: 01/12/2026

## Introducción

En este documento se explican las actividades que he realizado dentro del proyecto SocialPulse. Para su implementación he utilizado Python, Pandas y Streamlit, aprovechando el código y los datos que ya habían preparado mis compañeros.

Las modificaciones se han realizado principalmente en el archivo `app/streamlite.py`.

## 3.1 Entorno y arquitectura base

Se ha establecido la base técnica y estructural del proyecto para asegurar el trabajo colaborativo del equipo y la escalabilidad del Producto Mínimo Viable (PMV).

### Actividad 3.1.1

Se ha creado un repositorio centralizado en GitHub (`jgarciaqs/SocialPulse`) configurado como público para permitir el acceso del profesorado y la colaboración del equipo.

Se ha definido una estructura de carpetas modular para separar responsabilidades:

- `app/`: Contiene el punto de entrada de la aplicación Streamlit.

- `src/socialpulse/`: Se reservó para modularizar el código (data, metrics, scenarios, ui). Para el PMV la lógica se ha mantenido en `app/streamlite.py` y `scripts/`, así que la carpeta, que solo contenía archivos vacíos, se eliminó antes de la entrega.

- `dataset/`: Archivos de datos de entrada (CSV, JSON).

- `ejecutables/`: Contiene scripts de automatización (.bat y .ps1) para facilitar la ejecución de los módulos sin necesidad de usar la terminal.

- `outputs/`: Resultados generados por los scripts (excluido del control de versiones).

- `scripts/`: Utilidades y prototipos ejecutables por consola.

- `tests/`: Pruebas unitarias.

- `docs/`: Documentación del proyecto.

Para la gestión de dependencias y asegurar la reproducibilidad del entorno, se ha creado un archivo requirements.txt (ver actividad 3.1.3). Este archivo incluye las librerías esenciales del ecosistema Python que utiliza el proyecto (como pandas, streamlit, matplotlib, y las necesarias para el análisis de sentimiento). Además, se ha implementado un archivo .gitignore para evitar subir al repositorio archivos temporales o resultados generados localmente.

### Actividad 3.1.2

Se ha desarrollado el esqueleto inicial del frontend en el archivo app/streamlite.py utilizando la librería Streamlit.

Se ha configurado la página mediante `st.set_page_config()` (estableciendo título y diseño amplio) y se ha creado una barra lateral de navegación (`st.sidebar`). Esta estructura permitirá albergar los diferentes módulos del sistema (importación, filtrado, análisis de sensibilidad e indicadores) a medida que se vayan integrando.

Al ejecutar la aplicación con el comando `python -m streamlit run app/streamlite.py`, se ha comprobado que el servidor local arranca correctamente y renderiza la interfaz base en el navegador, mostrando el título del proyecto y el menú de navegación listo para recibir los componentes interactivos.

### Actividad 3.1.3 - Selección de librerías

**Responsable:** Marcos Arroyo González de la Aleja

Se han seleccionado y documentado las librerías del proyecto. El criterio ha sido usar librerías de Python libres, muy extendidas y con buena documentación, que permitan construir el PMV en poco tiempo y que cualquier miembro del equipo pueda instalar con un solo comando. Todas las dependencias quedan fijadas, con su versión, en el archivo `requirements.txt` de la raíz del repositorio:

```
pip install -r requirements.txt
python -m streamlit run app/streamlite.py
```

#### Librerías elegidas

| Librería | Versión | Licencia | Uso en SocialPulse | Dónde se usa |
|---|---|---|---|---|
| Streamlit | 1.68.0 | Apache 2.0 | Interfaz web interactiva: barra lateral, filtros, tablas y gráficos (`st.bar_chart`, `st.line_chart`) | `app/streamlite.py` |
| pandas | 3.1.1 | BSD-3 | Carga del CSV, filtrado por fecha, idioma, juego y palabras clave, agregación de volumen y cálculo de métricas | `app/streamlite.py`, `scripts/filtrado/filtrar.py`, `scripts/sentimiento/` |
| NumPy | 2.5.5 | BSD-3 | Cálculo numérico, como dependencia de pandas, matplotlib y torch | Indirecto |
| matplotlib | 3.11.2 | PSF/BSD | Gráfico estático de distribución del sentimiento exportado a `outputs/` | `scripts/sentimiento/grafico_sentimiento.py` |
| transformers (Hugging Face) | 5.24.1 | Apache 2.0 | Carga del modelo de sentimiento y su tokenizador | `scripts/sentimiento/sentimiento.py` |
| torch (PyTorch) | 2.15.0 | BSD-3 | Motor de inferencia del modelo de sentimiento (CPU) | `scripts/sentimiento/sentimiento.py` |
| tokenizers, sentencepiece, protobuf | 0.23.3 · 0.2.3 · 7.36.2 | Apache 2.0 · Apache 2.0 · BSD-3 | Tokenización del modelo XLM-RoBERTa | Indirecto |
| huggingface_hub | 2.5.0 | Apache 2.0 | Descarga del modelo en una revisión fija, para que el resultado sea reproducible | `scripts/sentimiento/sentimiento.py` |

Además se usan módulos de la librería estándar de Python, que no requieren instalación: `json` (importación de archivos JSON), `datetime` (rangos de fechas), `io`, `zipfile`, `csv`, `re`, `hashlib`, `random`, `argparse`, `collections`, `os` y `sys`.

#### Modelo de sentimiento

Para el análisis de sentimiento se usa el modelo preentrenado `cardiffnlp/twitter-xlm-roberta-base-sentiment`, que es multilingüe (el dataset tiene reseñas en español y en inglés) y clasifica en tres clases: positivo, neutro y negativo. Esta elección la hizo Ángel al preparar el corpus (actividad 3.4.2) y aquí se recoge su justificación dentro de la selección de librerías.

#### Justificación frente a las alternativas

- **Streamlit frente a Dash, Flask o Django.** Streamlit permite crear una interfaz con filtros y gráficos escribiendo solo Python, sin HTML, CSS ni JavaScript, y se actualiza sola al cambiar un filtro. Para un PMV de 7 semanas con 1 h diaria por persona es la opción más rápida. Dash da más control sobre el diseño, pero exige definir callbacks; Flask y Django exigirían construir el frontend a mano.
- **pandas frente a Polars o CSV a mano.** Con 15.874 reseñas el rendimiento no es un problema y todo el equipo conoce pandas. Polars sería más rápido, pero añade una curva de aprendizaje que no compensa.
- **Gráficos nativos de Streamlit y matplotlib frente a Plotly.** Los gráficos de la app usan las funciones nativas de Streamlit, que no necesitan otra dependencia. matplotlib se usa solo para exportar el gráfico de sentimiento como imagen. Plotly se deja como posible mejora si se necesitan gráficos más interactivos.
- **Modelo Transformer frente a diccionarios de polaridad (VADER, TextBlob).** VADER y TextBlob funcionan sobre todo en inglés y fallan con el español y con la ironía típica de las reseñas de videojuegos. Un modelo multilingüe preentrenado trata los dos idiomas con el mismo criterio. A cambio es más pesado (torch), por lo que el sentimiento se calcula una vez por lotes con `scripts/sentimiento/` y la app solo lee el resultado (`dataset/sentimiento.csv`), sin cargar el modelo.

#### Decisiones para la reproducibilidad

- Versiones fijadas con `==` en `requirements.txt`, comprobadas juntas con Python 3.13.
- El modelo de sentimiento se descarga en una revisión concreta y se guarda el commit en los metadatos de la salida.
- Las versiones de sentimiento coinciden con `ejecutables/sentimiento/requirements.txt`, que se mantiene para el ejecutable `.bat` y `.ps1` de esa tarea.
- Las dependencias pesadas (torch, transformers) solo hacen falta para recalcular el sentimiento. Para usar la app basta con streamlit, pandas y numpy.

### Actividad 3.1.4 - Diagrama de arquitectura

Se ha diseñado el diagrama de arquitectura del sistema para documentar la estructura, las dependencias y el flujo de información del Producto Mínimo Viable (PMV). Se ha optado por un diseño modular dividido en tres capas principales (Presentación, Lógica y Datos), garantizando así la separación de responsabilidades y facilitando el mantenimiento y las pruebas del código.

#### 1. Capa de Datos (Almacenamiento)
Es la capa más baja y actúa como repositorio del sistema. Está compuesta por los archivos generados por los módulos lógicos:

- `datos.csv`: El corpus principal limpio y estructurado (15.874 reseñas).

- `sentimiento.csv`: El archivo que contiene las etiquetas y probabilidades calculadas por el modelo NLP.

#### 2. Capa Lógica (Backend)
Contiene el núcleo funcional del proyecto, implementado mediante scripts de Python que operan de forma independiente al frontend. Se divide en los siguientes bloques:

- Procesamiento base: `preparar_corpus.py` se encarga de transformar los datos crudos en el archivo `datos.csv`.

- Análisis NLP: `sentimiento.py` y `validar_indicadores.py` leen el corpus, aplican el modelo de lenguaje y generan las métricas en `sentimiento.csv`.

- Manipulación y escenarios: `filtrar.py` y la lógica de escenarios (que actúa como entrada) consumen el corpus para aislar subconjuntos de datos según los parámetros del usuario.

- Visualización lógica: `grafico_sentimiento.py` procesa los datos filtrados y las etiquetas de sentimiento para preparar las tablas y figuras finales.

#### 3. Capa de Presentación (Frontend)
Desarrollada íntegramente en Streamlit mediante el archivo principal `app/streamlite.py`. Se encarga de la interacción con el usuario y se subdivide en dos áreas:

- Sidebar (Filtros): Actúa como entrada del sistema. Envía los parámetros seleccionados por el usuario (fechas, idiomas, palabras clave, etc.) hacia la capa lógica.

- Panel Principal (Tablas y Gráficos): Actúa como salida. Consume los resultados procesados por los módulos lógicos y los renderiza dinámicamente en la pantalla.

#### Flujo de información:
El flujo de datos es descendente y ascendente. El usuario interactúa con la capa de presentación (Sidebar), la cual envía los parámetros a la capa lógica. Los scripts de esta capa consultan la capa de datos, realizan los cálculos pertinentes y devuelven los resultados al Panel Principal para que el usuario pueda visualizar los cambios en tiempo real.

## 3.2 Módulo de importación y validación

### Actividad 3.2.1 - Carga de ficheros CSV/JSON

Se ha creado una función llamada cargar_archivo() que permite leer archivos CSV y JSON dependiendo de su extensión. Para los archivos CSV se utiliza la librería Pandas, y para los archivos JSON se utiliza la librería nativa `json` de Python.

Los archivos utilizados por la aplicación son:

- `dataset/datos.csv`

- `dataset/sentimiento.csv`

- `dataset/estadisticas.json`

- `dataset/sentimiento_metadatos.json`

### Actividad 3.2.2 - Validación de esquema y mensajes de error

Además de la carga, la función `cargar_datos()` integra un sistema de validación para garantizar la integridad de la información. Se comprueba que no existan identificadores duplicados en los archivos, que no se pierdan reseñas al unir los datos y que todos los registros tengan un sentimiento válido asignado. Si el sistema detecta un formato de archivo no soportado (por ejemplo, `.txt`) o datos inconsistentes, lanza una excepción controlada (`ValueError`) mostrando un mensaje de error descriptivo al usuario.

### Actividad 3.2.3 - Pruebas unitarias del módulo de importación

Para validar este módulo, se ha desarrollado el script `tests/probar_importacion.py`. Este script utiliza el módulo `ast` de Python para extraer dinámicamente la función `cargar_archivo` del archivo principal `app/streamlite.py` y probarla de forma aislada sin necesidad de arrancar la interfaz de Streamlit.

Se ha creado una batería de pruebas en la carpeta `tests/datos/` que incluye archivos válidos e inválidos: un CSV vacío, un CSV con columnas incorrectas, fechas mal formadas, un JSON mal estructurado y un archivo de texto no soportado. Al ejecutar el script, el sistema procesa todos los archivos y devuelve por consola un informe indicando si la carga ha sido correcta (`OK`) o si ha saltado el error esperado (`ERROR`).

También se ha añadido un apartado desplegable en la aplicación para consultar las estadísticas del dataset y los metadatos del análisis de sentimiento. Al ejecutar la aplicación se han cargado correctamente las 15.874 reseñas y se ha comprobado que se puede consultar la información de los archivos JSON.

## 3.3 Módulo de Filtrado

Se ha creado un script ejecutable llamado filtrar.py que contiene la función principal `filtrar_datos()`, encargada de procesar y refinar el corpus original.

Para el procesamiento de los datos se utiliza la librería Pandas, aplicando máscaras booleanas sobre el DataFrame. La información fluye de forma previa e independiente al análisis de sentimiento, garantizando la modularidad del sistema.

Los archivos utilizados son:

- Entrada: `dataset/datos.csv`
- Salida: `outputs/filtrado/corpus_filtrado.csv`

También se ha añadido un script de automatización (`ejecutar_filtrado.bat`) para facilitar las pruebas por consola y un módulo en la aplicación Streamlit para realizar el filtrado visual e interactivo.

### Actividad 3.3.1 - Filtro por rango de fechas

Se ha implementado la lógica para acotar el conjunto de datos según un periodo temporal.

Para ello, la columna `fecha` se transforma a formato `datetime` mediante Pandas, permitiendo aplicar condiciones de mayor o igual (fecha de inicio) y menor o igual (fecha de fin). En la interfaz de Streamlit, esto se controla mediante el widget `st.date_input`.

Al ejecutar el filtrado por fechas, se ha comprobado que el sistema descarta correctamente las reseñas que quedan fuera del intervalo seleccionado, devolviendo únicamente el volumen de datos ajustado al periodo.

### Actividad 3.3.2 - Filtros por idioma, palabras clave y fuente

Se ha desarrollado la lógica para el filtrado categórico y semántico del texto.

Idioma y Fuente: Se utiliza la función `.isin()` de Pandas para permitir la selección múltiple de categorías (por ejemplo, filtrar solo reseñas en es o de un juego específico).

Palabras clave: Se utiliza `.str.contains()` con expresiones regulares para buscar los términos introducidos por el usuario dentro de la columna 
`texto`, ignorando mayúsculas y minúsculas.

En la interfaz, esto se representa con menús desplegables (`st.multiselect`) y un campo de texto abierto (`st.text_input`). Al aplicar estos filtros, se ha validado que la tabla resultante solo contiene los registros que cumplen con los criterios léxicos y de categoría especificados.

### Actividad 3.3.3 - Integración de los filtros en la interfaz

Se ha integrado el motor de filtrado dentro del archivo principal de la aplicación (`app/streamlite.py`), conectando la lógica de Pandas con el frontend de Streamlit.

Los controles se han ubicado estratégicamente en una barra lateral (`st.sidebar`). Para optimizar el rendimiento, se ha implementado un sistema de caché (`@st.cache_data`) que mantiene el dataset original en memoria, evitando recargar el archivo CSV en cada interacción.

Al ejecutar la aplicación, se ha comprobado que los resultados se actualizan dinámicamente en tiempo real. La interfaz muestra el número de registros resultantes, una tabla interactiva (`st.dataframe`) con las reseñas filtradas y un gráfico de barras (`st.bar_chart`) que refleja el volumen de publicaciones por juego tras aplicar los filtros.

## 3.4 Modulo de indicadores

### Actividad 3.4.1 - Comprobaciones de la integración del sentimiento

Se han unido los datos de las reseñas con los resultados del análisis de sentimiento utilizando el identificador de cada reseña como campo común.

Antes y después de realizar la unión se hacen varias comprobaciones:

- Que no existan identificadores repetidos.
- Que no se pierdan reseñas durante la unión.
- Que todas las reseñas tengan un sentimiento asociado.
- Que los sentimientos sean positivo, negativo o neutro.

Si alguna comprobación falla, el programa muestra un error.

Con el dataset actual se han cargado correctamente las 15.874 reseñas con su sentimiento asociado.

### Actividad 3.4.2 - Distribución del sentimiento y su gráfico

Se ha creado un script llamado `grafico_sentimiento.py` que procesa el archivo `sentimiento.csv` para calcular y visualizar la distribución del sentimiento (positivo, neutro y negativo) en el corpus.

Para el cálculo de los porcentajes se utiliza la función `crosstab()` de Pandas, normalizando los resultados por filas. Los datos se agrupan en tres niveles:

Corpus completo y por idioma (español e inglés).

Por juego (ordenados de mayor a menor porcentaje de sentimiento positivo).

Para la visualización se utiliza la librería `matplotlib`, generando un gráfico de barras horizontales apiladas. Se ha definido una paleta de colores divergente (rojo para negativo, gris para neutro, azul para positivo) y se ha personalizado la tipografía para facilitar la lectura.

El script exporta automáticamente los resultados en tres formatos dentro de la carpeta `outputs/sentimiento/`:

- `distribucion_sentimiento.png` (el gráfico visual).

- `distribucion_sentimiento.csv` (la tabla de datos).

- `distribucion_sentimiento.md` (la tabla en formato Markdown).

Al ejecutar el script sobre el corpus actual, se ha comprobado que se generan correctamente las tablas y gráficos comparativos sin errores de formato.

### Actividad 3.4.3 - Volumen de publicaciones por periodo

Se ha añadido un gráfico de líneas que muestra el número de reseñas publicadas a lo largo del tiempo.

El usuario puede elegir entre tres periodos:

- Diario.
- Semanal.
- Mensual.

Para agrupar las reseñas por fecha se utiliza la función `resample()` de Pandas y para contar las publicaciones se utiliza `size()`.

El gráfico utiliza los datos que ya han sido filtrados, por lo que se actualiza al cambiar las fechas, el idioma, los juegos o las palabras clave.

También se muestra el número total de publicaciones.

Sin aplicar filtros, el total obtenido es de 15.874 publicaciones.

### 3.4.4 - Validar indicadores con una muestra de control

Se ha desarrollado el script `validar_indicadores.py` para comprobar la fiabilidad del modelo de sentimiento (XLM-T). Como muestra de control, se utiliza la etiqueta que los propios usuarios de Steam pusieron en sus reseñas originales: "Recomendado" o "No recomendado".

Dado que la etiqueta de Steam no tiene clase "neutra", el cálculo del acuerdo se realiza excluyendo las reseñas neutras (evaluando 14.397 registros). Se calculan varias métricas estadísticas:

- Acuerdo bruto: Porcentaje de coincidencia directa entre el modelo y Steam (79,7 %).

- Kappa de Cohen: Para medir el acuerdo corrigiendo el azar (0,51, lo que indica un acuerdo moderado).

- AUC (Área bajo la curva): Para medir la capacidad del score continuo del modelo para separar las reseñas recomendadas de las no recomendadas (0,90).

También se realiza una validación de integridad previa mediante hashes SHA-256 para asegurar que los archivos de datos y sentimiento no han sido alterados, y se comprueba que las probabilidades suman 1 en cada registro.

El script genera un informe con los resultados (`validacion_3.4.4.md`), un archivo JSON con todas las métricas y un gráfico comparativo (`validacion_por_juego.png`).

Los resultados demuestran que el modelo es fiable para comparar tendencias (buena AUC y ordenación de juegos), pero subestima el positivismo absoluto (detecta un 58 % de reseñas positivas frente al 82 % de recomendaciones reales en Steam), especialmente en juegos con mucho humor o ironía (como Lethal Company).

## 3.5 Modulo de escenarios y comparación

### Actividad 3.5.1 - Modelo de escenario y escenario base

Se ha diseñado una estructura de datos (un diccionario de Python) para definir qué es un "escenario". Cada escenario almacena su nombre identificativo, la configuración exacta de los parámetros utilizados (ventana temporal, palabras clave, muestra y umbral) y los resultados calculados a partir de ellos (número de reseñas y distribución de sentimiento).

Al iniciar la aplicación por primera vez, el sistema genera automáticamente un Escenario Base. Este escenario actúa como el punto de referencia (el statu quo) y se define aplicando el corpus completo sin restricciones adicionales:

- Rango de fechas completo (2023-2024).

- Sin filtro de palabras clave.

- Muestra completa de 15.874 reseñas.

- Umbral de confianza por defecto.

Para conservar este modelo de escenario y el escenario base mientras el usuario navega por la aplicación, se utiliza la variable de estado `st.session_state` de Streamlit. Esto garantiza que el escenario base se mantenga guardado en memoria y no se pierda al cambiar de pestaña o de filtro.

El escenario base está protegido por el sistema para que no pueda ser eliminado (a diferencia de los escenarios personalizados que se creen después), asegurando que siempre exista una referencia contra la que calcular las variaciones y métricas de comparación.

### Actividad 3.5.2 - Parametrización de las cuatro variables metodológicas

Se ha creado un apartado de análisis de escenarios en el que el usuario puede modificar cuatro variables:

- Ventana temporal.
- Palabras clave.
- Tamaño de la muestra.
- Umbral de confianza del sentimiento.

Estas variables permiten analizar cómo cambian los resultados dependiendo de los parámetros seleccionados.

Para obtener muestras reproducibles se utiliza una semilla fija.

Una de las pruebas realizadas ha sido aplicar un umbral de confianza del 45 % sobre el dataset completo. En este caso se han obtenido 14.602 reseñas de las 15.874 originales.

### Actividad 3.5.3 - Tabla y gráficos comparativos

Se ha añadido un apartado que permite guardar diferentes escenarios y comparar sus resultados.

Cada escenario guarda su nombre, los parámetros utilizados, el número de reseñas y los porcentajes de sentimiento negativo, neutro y positivo.

Se utiliza `st.session_state` para conservar los escenarios durante la sesión, aunque el usuario modifique los parámetros de la aplicación.

Se muestran los siguientes elementos:

- Una tabla comparativa de los resultados.
- Una tabla con la configuración de cada escenario.
- Un gráfico de barras con los porcentajes de sentimiento.
- Un gráfico de barras con el número de publicaciones.

También se ha añadido la opción de eliminar escenarios, excepto el escenario base.

Los escenarios se conservan durante la sesión de Streamlit, pero no se guardan de forma permanente.

### Actividad 3.5.4 - Métrica de variación y avisos de sesgo

**Responsable:** Marcos Arroyo González de la Aleja

Se ha añadido, debajo de los gráficos comparativos, una tabla llamada "Variación respecto al escenario base". Para cada escenario guardado, excepto el base, se calcula:

- Δ Reseñas (%): variación del número de reseñas respecto al base, en porcentaje.
- Δ Positivo, Δ Neutro y Δ Negativo: diferencia entre el porcentaje del escenario y el del base, en puntos porcentuales (escenario − base).

Los valores se redondean a un decimal. Si no existe el escenario base o solo está guardado el base, se muestra un mensaje explicándolo en lugar de la tabla.

También se muestran avisos de sesgo (`st.warning`) para cada escenario cuando:

- Tiene menos de 100 reseñas. Con una muestra tan pequeña, unas pocas reseñas cambian mucho los porcentajes, por lo que el resultado es poco representativo.
- Alguna clase de sentimiento varía más de 15 puntos porcentuales respecto al base. Una diferencia tan grande suele deberse al filtro o a la muestra elegidos y no a un cambio real de opinión, por lo que conviene revisarla antes de sacar conclusiones.

Los dos umbrales están definidos como constantes al principio de la sección (`MINIMO_RESEÑAS = 100` y `MAXIMA_VARIACION = 15`) para poder cambiarlos fácilmente.

Por último, se muestra un aviso fijo de representatividad: el dataset contiene 15.874 reseñas de Steam en español e inglés (2023–2024), no representa a todos los jugadores ni a otras plataformas, y el sentimiento lo asigna un modelo automático (`cardiffnlp/twitter-xlm-roberta-base-sentiment`) que puede fallar con la ironía.

## 3.6 Reproducibilidad y exportación

### Actividad 3.6.1 - Guardar configuración en JSON

Se ha añadido un apartado que permite seleccionar cualquiera de los escenarios guardados y descargar su configuración en un archivo JSON.

Para ello se recuperan los parámetros y resultados del escenario almacenado en `st.session_state` y se utiliza la librería `json` de Python para convertir el diccionario a formato JSON.

También se ha añadido un desplegable que permite consultar la configuración antes de descargarla.

El archivo descargado tiene el nombre del escenario seleccionado. Por ejemplo, para el escenario base se genera el archivo `Base.json`.

### Actividad 3.6.2 - Exportar resultados en CSV

Se ha añadido un botón que permite descargar los resultados de todos los escenarios guardados durante la sesión.

Para realizar la exportación se utiliza la tabla comparativa creada en la actividad 3.5.3 y la función `to_csv()` de Pandas.

El archivo generado contiene:

- Nombre del escenario.
- Número de reseñas.
- Porcentaje de sentimiento negativo.
- Porcentaje de sentimiento neutro.
- Porcentaje de sentimiento positivo.

El archivo se descarga con el nombre `resultados_escenarios.csv`. Se utiliza el punto y coma como separador de columnas y la coma como separador decimal para facilitar su apertura en Excel.

### Actividad 3.6.3 - Recargar configuración y verificar reproducción

Se ha creado una función llamada `reproducir_escenario()` que permite volver a ejecutar un escenario utilizando los parámetros guardados en un archivo JSON.

El usuario puede cargar el archivo desde la propia aplicación. Antes de reproducir el escenario se comprueba que la versión del dataset coincide con la versión guardada en la configuración.

Se vuelven a aplicar los filtros de fechas, palabras clave, tamaño de muestra y umbral de confianza. Para seleccionar la muestra se utiliza la semilla almacenada en el JSON.

Una vez ejecutado el escenario, se muestra una tabla con los resultados originales y los obtenidos al reproducirlo.

Si los resultados coinciden, se muestra un mensaje indicando que el escenario se ha reproducido correctamente. En caso contrario, se muestra un mensaje de error.

Se ha realizado una prueba con el escenario base, obteniendo los siguientes resultados:

| Resultado | Original | Reproducido |
|---|---:|---:|
| Número de reseñas | 15.874 | 15.874 |
| Negativo (%) | 32,75 | 32,75 |
| Neutro (%) | 9,30 | 9,30 |
| Positivo (%) | 57,95 | 57,95 |

Los resultados obtenidos coinciden con los originales.

### Actividad 3.6.4 - Documentar el formato de configuración

Para guardar la configuración de los escenarios se utiliza el formato JSON, ya que permite almacenar los parámetros de forma organizada y volver a leerlos fácilmente desde Python.

Los campos que contiene el archivo son los siguientes:

| Campo | Tipo de dato | Descripción |
|---|---|---|
| nombre | String | Nombre del escenario |
| fecha_inicio | String | Fecha inicial del análisis |
| fecha_fin | String | Fecha final del análisis |
| palabras_clave | String | Palabras utilizadas para filtrar las reseñas |
| tamano_muestra | Integer | Número máximo de reseñas de la muestra |
| semilla | Integer | Semilla utilizada para seleccionar la muestra |
| umbral | Float | Confianza mínima del sentimiento, entre 0 y 1 |
| version_datos | String | Versión del dataset utilizado |
| resultados | Object | Resultados originales del escenario |

Dentro del campo `resultados` se almacena el número de reseñas y los porcentajes de sentimiento negativo, neutro y positivo.

Un ejemplo del archivo generado para el escenario base es:

```json
{
    "nombre": "Base",
    "fecha_inicio": "2023-01-01",
    "fecha_fin": "2024-12-04",
    "palabras_clave": "",
    "tamano_muestra": 15874,
    "semilla": 42,
    "umbral": 0,
    "version_datos": "steam_v2_2026-11-28",
    "resultados": {
        "resenas": 15874,
        "negativo": 32.75,
        "neutro": 9.3,
        "positivo": 57.95
    }
}
```

Para volver a utilizar una configuración guardada hay que seguir los siguientes pasos:

1. Entrar en el apartado de reproducibilidad y exportación.
2. Seleccionar el archivo JSON guardado anteriormente.
3. Pulsar el botón de reproducir escenario.
4. Comprobar que los resultados obtenidos coinciden con los originales.

Para obtener los mismos resultados es necesario utilizar los mismos datos, mantener su orden y aplicar los mismos parámetros y semilla.

La comprobación realizada compara el número de reseñas y los porcentajes de sentimiento, no los identificadores individuales de las reseñas.

Todas las funcionalidades de este paquete se han integrado en el archivo `app/streamlite.py`.

## Pruebas realizadas

| Actividad | Comprobación | Resultado |
|---|---|---|
| 3.1.1 | Configuración del repositorio y ejecución de requirements | Correcto |
| 3.1.2	| Arranque del esqueleto de Streamlit |	Correcto |
| 3.3.1	| Filtro por rango de fechas (validación de fechas descartadas fuera del intervalo) | Correcto |
| 3.3.2	| Filtros combinados (idioma, fuente y palabras clave) sobre el corpus | Correcto |
| 3.3.3	| Integración en Streamlit (la tabla y el gráfico reaccionan a los widgets) | Interfaz dinámica |
| 3.3 (General) | Ejecución del script automatizado | 1240 registros generados |
| 3.2.1 | Carga de archivos CSV y JSON | Correcto |
| 3.4.1 | Unión de reseñas y sentimientos | 15.874 reseñas |
| 3.4.3 | Generación del gráfico mensual | Correcto |
| 3.5.2 | Aplicación del umbral del 45 % | 14.602 reseñas |
| 3.5.3 | Creación de varios escenarios | Correcto |
| 3.5.3 | Generación de tablas y gráficos | Correcto |
| 3.6.1 | Descarga de la configuración del escenario Base en JSON | Correcto |
| 3.6.2 | Descarga del archivo de resultados CSV | Correcto |
| 3.6.3 | Recarga y reproducción del escenario Base | Resultados idénticos |
| 3.6.4 | Documentación del formato JSON | Correcto |

## Ejecución de la aplicación

Para ejecutar la aplicación hay que situarse en la carpeta raíz del proyecto, tener instaladas las dependencias necesarias y ejecutar el siguiente comando:

`python -m streamlit run app/streamlite.py`

La aplicación se abrirá en el navegador y se podrán utilizar las funcionalidades descritas anteriormente.