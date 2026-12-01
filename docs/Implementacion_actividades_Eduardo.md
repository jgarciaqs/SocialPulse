# SocialPulse - Documentación de actividades

Autor: Eduardo Casillas Dávila  
Equipo: 4  
Fecha: 01/12/2026

## 1. Introducción

En este documento se explican las actividades que he realizado dentro del proyecto SocialPulse. Para su implementación he utilizado Python, Pandas y Streamlit, aprovechando el código y los datos que ya habían preparado mis compañeros.

Las modificaciones se han realizado principalmente en el archivo `app/streamlite.py`.

## 2. Actividad 3.2.1 - Carga de archivos CSV y JSON

Se ha creado una función llamada `cargar_archivo()` que permite leer archivos CSV y JSON dependiendo de su extensión.

Para los archivos CSV se utiliza Pandas y para los archivos JSON se utiliza la librería json de Python.

Los archivos utilizados son:

- `dataset/datos.csv`
- `dataset/sentimiento.csv`
- `dataset/estadisticas.json`
- `dataset/sentimiento_metadatos.json`

También se ha añadido un apartado desplegable en la aplicación para consultar las estadísticas del dataset y los metadatos del análisis de sentimiento.

Al ejecutar la aplicación se han cargado correctamente las 15.874 reseñas y se ha comprobado que se puede consultar la información de los archivos JSON.

## 3. Actividad 3.4.1 - Comprobaciones de la integración del sentimiento

Se han unido los datos de las reseñas con los resultados del análisis de sentimiento utilizando el identificador de cada reseña como campo común.

Antes y después de realizar la unión se hacen varias comprobaciones:

- Que no existan identificadores repetidos.
- Que no se pierdan reseñas durante la unión.
- Que todas las reseñas tengan un sentimiento asociado.
- Que los sentimientos sean positivo, negativo o neutro.

Si alguna comprobación falla, el programa muestra un error.

Con el dataset actual se han cargado correctamente las 15.874 reseñas con su sentimiento asociado.

## 4. Actividad 3.4.3 - Volumen de publicaciones por periodo

Se ha añadido un gráfico de líneas que muestra el número de reseñas publicadas a lo largo del tiempo.

El usuario puede elegir entre tres periodos:

- Diario.
- Semanal.
- Mensual.

Para agrupar las reseñas por fecha se utiliza la función `resample()` de Pandas y para contar las publicaciones se utiliza `size()`.

El gráfico utiliza los datos que ya han sido filtrados, por lo que se actualiza al cambiar las fechas, el idioma, los juegos o las palabras clave.

También se muestra el número total de publicaciones.

Sin aplicar filtros, el total obtenido es de 15.874 publicaciones.

## 5. Actividad 3.5.2 - Parametrización de las cuatro variables metodológicas

Se ha creado un apartado de análisis de escenarios en el que el usuario puede modificar cuatro variables:

- Ventana temporal.
- Palabras clave.
- Tamaño de la muestra.
- Umbral de confianza del sentimiento.

Estas variables permiten analizar cómo cambian los resultados dependiendo de los parámetros seleccionados.

Para obtener muestras reproducibles se utiliza una semilla fija.

Una de las pruebas realizadas ha sido aplicar un umbral de confianza del 45 % sobre el dataset completo. En este caso se han obtenido 14.602 reseñas de las 15.874 originales.

## 6. Actividad 3.5.3 - Tabla y gráficos comparativos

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

## 7. Pruebas realizadas

| Actividad | Comprobación | Resultado |
|---|---|---|
| 3.2.1 | Carga de archivos CSV y JSON | Correcto |
| 3.4.1 | Unión de reseñas y sentimientos | 15.874 reseñas |
| 3.4.3 | Generación del gráfico mensual | Correcto |
| 3.5.2 | Aplicación del umbral del 45 % | 14.602 reseñas |
| 3.5.3 | Creación de varios escenarios | Correcto |
| 3.5.3 | Generación de tablas y gráficos | Correcto |

## 8. Ejecución de la aplicación

Para ejecutar la aplicación hay que situarse en la carpeta raíz del proyecto, tener instaladas las dependencias necesarias y ejecutar el siguiente comando:

`python -m streamlit run app/streamlite.py`

La aplicación se abrirá en el navegador y se podrán utilizar las funcionalidades descritas anteriormente.

## 9. Conclusión

Se han implementado las cinco actividades y se han integrado con las funcionalidades que ya habían desarrollado los compañeros.

La aplicación permite cargar los datos, comprobar su integración, visualizar el volumen de publicaciones, modificar los parámetros de análisis y comparar diferentes escenarios.

Las modificaciones se han realizado sin cambiar la planificación original del proyecto.