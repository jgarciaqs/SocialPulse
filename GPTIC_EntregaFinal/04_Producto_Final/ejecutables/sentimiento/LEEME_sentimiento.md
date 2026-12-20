# SocialPulse · Tarea 3.4.2 · Cómo reproducir la distribución del sentimiento

## Qué hace
Clasifica cada reseña de `dataset/datos.csv` (15.874 reseñas, ES y EN) como **negativa, neutra o positiva** con el modelo multilingüe `cardiffnlp/twitter-xlm-roberta-base-sentiment` (Barbieri et al., 2022, «XLM-T») y dibuja la distribución: corpus completo, por idioma y por juego.

## Requisitos
- Windows con Python 3.10 o superior (https://www.python.org/downloads/, marcando «Add python.exe to PATH").
- Unos 3 GB libres (librerías + modelo) y conexión a internet la primera vez.

## Cómo ejecutarlo
Doble clic en **`ejecutar_sentimiento.bat`**. O, desde PowerShell en esta carpeta: `.\ejecutar_sentimiento.ps1` (añade `-SinPrueba` para saltarte la prueba).

| Paso | Qué hace | Por qué |
|---|---|---|
| 1 | Comprueba que hay Python ≥ 3.10 | Las librerías lo necesitan |
| 2 | Crea `.venv`, un Python aislado para el proyecto | No mezcla librerías con el resto del PC; todos usan lo mismo |
| 3 | Instala `requirements.txt` (versiones fijadas) | Que cualquier integrante obtenga exactamente el mismo resultado |
| 4 | Prueba con 200 reseñas y pide confirmación | Detectar fallos en 1 minuto en vez de en 30 |
| 5 | Clasifica las 15.874 reseñas → `dataset/sentimiento.csv` | Resultado por reseña: probabilidades, etiqueta y puntuación |
| 6 | Genera `outputs/distribucion_sentimiento.png`, `.csv` y `.md` | El gráfico y la tabla para la memoria |

## Cómo decide el modelo
Divide el texto en tokens (máx. 256; lo que pasa de ahí se corta), lo procesa teniendo en cuenta el contexto y devuelve tres probabilidades que suman 1. La etiqueta es la clase con mayor probabilidad. Además se guarda `score = p_positivo − p_negativo`, de −1 a +1.

## Trazabilidad
`dataset/sentimiento_metadatos.json` registra el modelo y su revisión exacta, los parámetros, las versiones de Python/torch/transformers, la fecha y las huellas SHA-256 de la entrada y la salida. Estos datos van a `FUENTES_DATASET.md` (Fuente 2). Si otro integrante lo repite, la huella de `datos.csv` debe ser `5adbe8cf4a346e3173a7ef464f1985de8155b46a1e7240502b39127bade82c4f`.

## Archivos
Estructura esperada (el ejecutable funciona tanto en la carpeta del proyecto como en una subcarpeta suya):
```
proyecto/
├── dataset/datos.csv
├── scripts/sentimiento.py, grafico_sentimiento.py
├── sentimientoEXE/ejecutar_sentimiento.bat, .ps1, requirements.txt
├── .venv/          (se crea solo)
└── outputs/     (se crea solo)
```
- `sentimientoEXE/ejecutar_sentimiento.bat` / `.ps1`: el proceso completo
- `sentimientoEXE/requirements.txt`: librerías y versiones
- `scripts/sentimiento.py`: clasificación
- `scripts/grafico_sentimiento.py`: gráfico y tabla

## Limitaciones a declarar
El modelo se entrenó con tuits, no con reseñas; la ironía y los memes le cuestan (riesgo R3). La validación contra la etiqueta «recomendado» de Steam se hace en la 3.4.4.
