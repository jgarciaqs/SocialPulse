# SocialPulse

Aplicación web en Python y Streamlit para analizar reseñas de videojuegos: carga las reseñas, las filtra por fecha, idioma, juego y palabras clave, muestra el volumen de publicaciones y el sentimiento, y compara escenarios de análisis para ver cómo cambian los resultados según los parámetros elegidos.

Es el Producto Mínimo Viable (PMV) del equipo 4 de la asignatura Gestión de Proyectos TIC (Universidad de Extremadura, curso 2026/27).

## Qué hace la aplicación

- **Importación:** carga las reseñas (`dataset/datos.csv`) y su sentimiento (`dataset/sentimiento.csv`), comprueba que encajan y muestra las estadísticas del dataset y los metadatos del análisis de sentimiento.
- **Filtrado:** desde la barra lateral se filtra por rango de fechas, idioma, juego y palabras clave. La tabla y los gráficos se actualizan al momento.
- **Indicadores:** distribución del sentimiento (positivo, neutro, negativo) y volumen de publicaciones por día, semana o mes.
- **Escenarios:** se definen escenarios cambiando cuatro variables (ventana temporal, palabras clave, tamaño de la muestra y umbral de confianza del sentimiento) con una semilla fija, y se comparan con el escenario base en tablas y gráficos.
- **Variación y avisos de sesgo:** para cada escenario se calcula la variación respecto al base y se avisa cuando la muestra es pequeña o el sentimiento cambia mucho.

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
├── outputs/                    Resultados generados por los scripts
├── src/socialpulse/            Código modular (en preparación)
├── tests/                      Pruebas (en preparación)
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
- Los escenarios se guardan solo durante la sesión de Streamlit.

## Equipo

Equipo 4 · Gestión de Proyectos TIC · Universidad de Extremadura

- Javier García Arias
- Eduardo Casillas Dávila
- Ángel Luis Rodríguez Conejo
- Guillermo
- Marcos Arroyo González de la Aleja

La documentación de lo que ha hecho cada miembro está en [docs/Documentacion_Actividades.md](docs/Documentacion_Actividades.md).
