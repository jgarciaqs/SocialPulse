# SocialPulse - Documentación de actividades

Autor: Eduardo Casillas Dávila  
Colaboradores: Javier García Arias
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

- `src/socialpulse/`: Código fuente modularizado (data, metrics, visualization, scenarios, ui).

- `dataset/`: Archivos de datos de entrada (CSV, JSON).

- `ejecutables/`: Contiene scripts de automatización (.bat y .ps1) para facilitar la ejecución de los módulos sin necesidad de usar la terminal.

- `outputs/`: Resultados generados por los scripts (excluido del control de versiones).

- `scripts/`: Utilidades y prototipos ejecutables por consola.

- `tests/`: Pruebas unitarias.

- `docs/`: Documentación del proyecto.

Para la gestión de dependencias y asegurar la reproducibilidad del entorno, se ha creado un archivo requirements.txt. Este archivo incluye las librerías esenciales del ecosistema Python que utiliza el proyecto (como pandas, streamlit, matplotlib, y las necesarias para el análisis de sentimiento). Además, se ha implementado un archivo .gitignore para evitar subir al repositorio archivos temporales o resultados generados localmente.

### Actividad 3.1.2

Se ha desarrollado el esqueleto inicial del frontend en el archivo app/streamlite.py utilizando la librería Streamlit.

Se ha configurado la página mediante `st.set_page_config()` (estableciendo título y diseño amplio) y se ha creado una barra lateral de navegación (`st.sidebar`). Esta estructura permitirá albergar los diferentes módulos del sistema (importación, filtrado, análisis de sensibilidad e indicadores) a medida que se vayan integrando.

Al ejecutar la aplicación con el comando `python -m streamlit run app/streamlite.py`, se ha comprobado que el servidor local arranca correctamente y renderiza la interfaz base en el navegador, mostrando el título del proyecto y el menú de navegación listo para recibir los componentes interactivos.

### Actividad 3.1.4

ESTÁ EN PROCESO

## 3.2 Módulo de importación y validación

Se ha creado una función llamada `cargar_archivo()` que permite leer archivos CSV y JSON dependiendo de su extensión.

Para los archivos CSV se utiliza Pandas y para los archivos JSON se utiliza la librería json de Python.

Los archivos utilizados son:

- `dataset/datos.csv`
- `dataset/sentimiento.csv`
- `dataset/estadisticas.json`
- `dataset/sentimiento_metadatos.json`

También se ha añadido un apartado desplegable en la aplicación para consultar las estadísticas del dataset y los metadatos del análisis de sentimiento.

Al ejecutar la aplicación se han cargado correctamente las 15.874 reseñas y se ha comprobado que se puede consultar la información de los archivos JSON.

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

### Actividad 3.3.3 - 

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

## 3.5 Modulo de escenarios y comparación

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

## Ejecución de la aplicación

Para ejecutar la aplicación hay que situarse en la carpeta raíz del proyecto, tener instaladas las dependencias necesarias (se creará un archivo para instalar todas las dependencias) y ejecutar el siguiente comando:

`python -m streamlit run app/streamlite.py`

La aplicación se abrirá en el navegador y se podrán utilizar las funcionalidades descritas anteriormente.