# SocialPulse

Aplicación web en Python y Streamlit para analizar reseñas de videojuegos: carga las reseñas, las filtra por fecha, idioma, juego y palabras clave, muestra el volumen de publicaciones y el sentimiento, y compara escenarios de análisis para ver cómo cambian los resultados según los parámetros elegidos.

Es el Producto Mínimo Viable (PMV) del equipo 4 de la asignatura Gestión de Proyectos TIC (Universidad de Extremadura, curso 2026/27).

## Qué hace la aplicación

- **Importación:** carga las reseñas (`dataset/datos.csv`) y su sentimiento (`dataset/sentimiento.csv`), comprueba que encajan y muestra las estadísticas del dataset y los metadatos del análisis de sentimiento.
- **Filtrado:** desde la barra lateral se filtra por rango de fechas, idioma, juego y palabras clave. La tabla y los gráficos se actualizan al momento.
- **Indicadores:** distribución del sentimiento (positivo, neutro, negativo) y volumen de publicaciones por día, semana o mes.
- **Escenarios:** se definen escenarios cambiando cuatro variables (ventana temporal, palabras clave, tamaño de la muestra y umbral de confianza del sentimiento) con una semilla fija, y se comparan con el escenario base en tablas y gráficos.
- **Variación y avisos de sesgo:** para cada escenario se calcula la variación respecto al base y se avisa cuando la muestra es pequeña o el sentimiento cambia mucho.
- **Reproducibilidad:** la configuración de cada escenario se descarga en JSON y los resultados en CSV; al recargar un JSON se reproduce el escenario y se comprueba que da lo mismo.

## Requisitos

- Python 3.13 (es la versión con la que se han probado las dependencias).
- Las librerías de `requirements.txt`, con las versiones fijadas.

## Instalación

Desde la carpeta raíz del proyecto:

```
pip install -r requirements.txt
```

`requirements.txt` incluye también torch y transformers, que ocupan varios GB y **solo hacen falta para recalcular el sentimiento**. La aplicación solo lee `dataset/sentimiento.csv`, así que para usarla basta con:

```
pip install streamlit==1.68.0 pandas==3.1.1 numpy==2.5.5 matplotlib==3.11.2
```

> **Nota para Windows:** Streamlit tiene rutas internas muy largas. Si `pip install` falla con un error que menciona *Windows Long Path support*, crea el entorno virtual en una carpeta con una ruta corta (por ejemplo `C:\venvs\socialpulse`) o activa las rutas largas de Windows.

## Ejecución

Desde la carpeta raíz del proyecto:

```
python -m streamlit run app/streamlite.py
```

Se abre la aplicación en el navegador (por defecto en http://localhost:8501).

## Manual de uso

La pantalla tiene cuatro partes que se usan de arriba abajo.

### 1. Consultar el dataset
Al arrancar, la aplicación carga las 15.874 reseñas y muestra el mensaje «Dataset cargado correctamente». En el desplegable **Información del dataset** se ven las estadísticas (registros por idioma y por juego, versión de los datos) y los metadatos del modelo de sentimiento.

### 2. Filtrar las reseñas (barra lateral)
- **Rango de fechas:** elige la fecha de inicio y la de fin (hay que marcar las dos).
- **Idiomas** y **Fuentes (Juegos):** deja marcados solo los que quieras analizar.
- **Palabras clave:** escribe una o varias separadas por comas (por ejemplo `bug, crash`). No distingue mayúsculas y admite caracteres especiales.

Debajo se actualizan al momento el número de reseñas («Mostrando N reseñas de un total de 15874»), una muestra de las reseñas filtradas, la **distribución del sentimiento** y el **volumen de publicaciones** por día, semana o mes. Si ningún registro cumple los filtros, aparece un aviso.

### 3. Crear y comparar escenarios
1. En **Análisis de escenarios**, cambia una o varias de las cuatro variables: ventana temporal, palabras clave, tamaño de la muestra (con semilla fija 42) y umbral de confianza del sentimiento. Se muestra el resultado del escenario.
2. En **Comparación de escenarios**, ponle un nombre y pulsa **Guardar escenario**. El escenario **Base** (todo el dataset) se crea solo.
3. Con varios escenarios guardados se muestran la **tabla comparativa**, los gráficos de sentimiento y de número de publicaciones, la **variación respecto al escenario base** y los **avisos de sesgo** (muestras de menos de 100 reseñas o cambios de más de 15 puntos).
4. Con **Eliminar escenario** se quita un escenario de la comparación.

### 4. Exportar y reproducir
- **Descargar configuración JSON:** guarda los parámetros de un escenario, su semilla y la versión de los datos.
- **Descargar resultados CSV:** guarda la tabla comparativa (separador punto y coma, listo para Excel).
- **Recargar configuración:** sube un JSON descargado antes y pulsa **Reproducir escenario**. La aplicación vuelve a calcularlo y compara los resultados originales con los nuevos; si coinciden, lo indica con un mensaje verde.

Los 8 escenarios del análisis de sensibilidad están en `outputs/sensibilidad/configuraciones/` y se pueden reproducir así.

### Arquitectura
La aplicación sigue tres capas: **datos** (`dataset/`, CSV y JSON con versión fija), **lógica** (carga y validación, filtrado, indicadores, escenarios y exportación, en `app/streamlite.py` y `scripts/`) y **presentación** (interfaz de Streamlit). El diagrama está en [docs/Diagrama_arquitectura_SocialPulse.png](docs/Diagrama_arquitectura_SocialPulse.png) y la explicación en la actividad 3.1.4 de [docs/Documentacion_Actividades.md](docs/Documentacion_Actividades.md).

## Pruebas

- Plan de pruebas (32 casos): [docs/Plan_de_pruebas_4.1.md](docs/Plan_de_pruebas_4.1.md).
- Resultados: [docs/Reporte_de_pruebas_4.2.md](docs/Reporte_de_pruebas_4.2.md).
- Prueba de la importación con los archivos de `tests/datos/`: `python tests/probar_importacion.py`.
- Análisis de sensibilidad: [docs/Informe_de_sensibilidad_4.3.md](docs/Informe_de_sensibilidad_4.3.md).

## Estructura del repositorio

```
SocialPulse/
├── app/streamlite.py           Aplicación Streamlit (punto de entrada)
├── dataset/                    Datos de entrada
│   ├── datos.csv               15.874 reseñas anonimizadas
│   ├── sentimiento.csv         Sentimiento de cada reseña
│   ├── estadisticas.json       Estadísticas y versión del dataset
│   └── sentimiento_metadatos.json  Modelo, parámetros y huellas del análisis
├── scripts/
│   ├── filtrado/filtrar.py     Filtrado por consola
│   └── sentimiento/            Preparación del corpus, análisis y gráfico de sentimiento
├── ejecutables/                Ejecutables .bat y .ps1 para lanzar los scripts sin usar la terminal
├── outputs/                    Resultados generados (filtrado, sentimiento, validación y sensibilidad)
├── tests/                      Datos de prueba y script de pruebas de importación
├── docs/                       Documentación del proyecto (actividades, cronograma, RACI, alcance)
├── FUENTES_DATASET.md          Procedencia de los datos y del modelo
└── requirements.txt            Dependencias con versiones fijadas
```

## Scripts auxiliares

- **Filtrado por consola:** genera un CSV con las reseñas filtradas.

  ```
  python scripts/filtrado/filtrar.py --inicio 2023-01-01 --fin 2024-12-31 --idiomas es en --palabras juego game
  ```

  También se puede lanzar con `ejecutables/filtrado/ejecutar_filtrado.bat`.

- **Análisis de sentimiento:** recalcula `dataset/sentimiento.csv` y el gráfico de distribución. Se lanza con `ejecutables/sentimiento/ejecutar_sentimiento.bat`, que crea su propio entorno e instala sus dependencias. Ver `docs/LEEME_sentimiento.md`.

## Datos

- **Origen:** 15.874 reseñas de Steam en español (7.874) e inglés (8.000), publicadas entre 2023 y 2024, de 8 juegos de géneros distintos (Hogwarts Legacy, HELLDIVERS 2, Resident Evil 4, EA SPORTS FC 24, Stumble Guys, Lethal Company, Satisfactory y Age of Empires IV).
- **Preparación:** selección de juegos, filtro de periodo e idioma, eliminación de duplicados, anonimización y muestreo de hasta 1.000 reseñas por idioma y juego (semilla 42). Versión de datos: `steam_v2_2026-11-28`.
- **Sentimiento:** asignado con el modelo multilingüe `cardiffnlp/twitter-xlm-roberta-base-sentiment` en tres clases (positivo, neutro, negativo).

Todos los detalles (transformaciones, huellas SHA-256 y fuentes descartadas) están en [FUENTES_DATASET.md](FUENTES_DATASET.md).

### Citas

Dataset (licencia [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)):

> Abdelqader, H. (2025). *Steam Games Metadata and Player Reviews (2020–2024)* (Versión 2) [Conjunto de datos]. Mendeley Data. https://doi.org/10.17632/jxy85cr3th.2

Modelo de sentimiento:

> Barbieri, F., Espinosa Anke, L. y Camacho-Collados, J. (2022). XLM-T: Multilingual Language Models in Twitter for Sentiment Analysis and Beyond. En *Proceedings of the 13th Language Resources and Evaluation Conference (LREC 2022)*, 258-266.

## Limitaciones

- Los datos son una muestra de reseñas de Steam: no representan a todos los jugadores ni a otras plataformas.
- El modelo de sentimiento se entrenó con tuits, no con reseñas de juegos, y puede fallar con la ironía y los memes. Además es más negativo que la recomendación de Steam (58,0 % de reseñas positivas frente a un 81,9 % de recomendadas).
- Los escenarios se guardan durante la sesión de Streamlit; para conservarlos hay que descargar su configuración JSON y volver a cargarla.

## Equipo

Equipo 4 · Gestión de Proyectos TIC · Universidad de Extremadura

- Javier García Arias
- Eduardo Casillas Dávila
- Ángel Luis Rodríguez Conejo
- Guillermo Díaz Palacios
- Marcos Arroyo González de la Aleja

La documentación de lo que ha hecho cada miembro está en [docs/Documentacion_Actividades.md](docs/Documentacion_Actividades.md).
