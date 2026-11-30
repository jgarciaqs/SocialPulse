# Procedencia de los datos · SocialPulse

Registro de todas las fuentes de datos y modelos que usamos en el proyecto. Cada vez que descarguemos, sustituyamos o transformemos un conjunto de datos, lo añadimos o actualizamos aquí.

---

## Fuente 1 · Steam Games Metadata and Player Reviews (2020–2024)

| Campo | Valor |
|---|---|
| Nombre | Steam Games Metadata and Player Reviews (2020–2024) |
| Autor / titular | Hisham Abdelqader (University of Wollongong) |
| Repositorio | Mendeley Data |
| URL | https://data.mendeley.com/datasets/jxy85cr3th/2 |
| DOI | https://doi.org/10.17632/jxy85cr3th.2 |
| Versión | 2 (publicada el 30/06/2025) |
| Licencia | Creative Commons Atribución 4.0 Internacional (CC BY 4.0) · https://creativecommons.org/licenses/by/4.0/ |
| Recogida original (según el autor) | Nov. 2024 – ene. 2025, mediante la API pública de Steam; excluidos los juegos con menos de 25 reseñas |
| Fecha de descarga | 28/11/2026 |
| Descargado por | Ángel Luis Rodríguez |
| Archivo(s) descargado(s) | `Game Reviews.zip` (4.461.901.964 bytes; 23.107 CSV `<appid>_<n.º reseñas>.csv`, 10,5 GB descomprimido) y `games.json` (268.779.128 bytes; 65.686 juegos) |
| Ubicación en el repo | Solo enlace + huella (el zip supera el límite de GitHub de 100 MB por archivo); el original se conserva sin modificar en el PC de Ángel (`Documents\Trabajo propio actual GPT`) |
| Huella SHA-256 del original | `Game Reviews.zip`: `f79d53eba1028ac36d8927c85e20f31f626fa17f8e253a0e96755649ba6dfefc` · `games.json`: `e2545b6d13ae2758460d8520e54ef9f5c5ea7ff9738c87d95f4da70367803f18` |
| Coste | 0 € |
| Aprobación del patrocinador (H-DS) | Pendiente. Elegido por Ángel el 28/11/2026, antes de la validación de Héctor, para no retrasar el proyecto. Se comunica al grupo y a Héctor con la ficha 2.2.3 y se registra como desviación del hito H-DS |

### Columnas originales de cada CSV

`user` (nombre visible), `playtime` (horas), `post_date` (texto «Month D, YYYY»), `helpfulness` (entero), `review` (texto), `recommend` («Recommended» / «Not Recommended»), `early_access_review`. El appid del juego está en el nombre del archivo. No hay columna de idioma.

### Cita obligatoria (CC BY 4.0)

> Abdelqader, H. (2025). *Steam Games Metadata and Player Reviews (2020–2024)* (Versión 2) [Conjunto de datos]. Mendeley Data. https://doi.org/10.17632/jxy85cr3th.2

Debe aparecer en: README del repositorio, memoria académica (E3), ficha técnica (2.2.3) y pie de la app.

### Transformaciones aplicadas (de `Game Reviews.zip` a `dataset/datos.csv`)

Todas las hace `scripts/preparar_corpus.py` (versión de datos `steam_v2_2026-11-28`, semilla 42) leyendo el zip sin extraerlo ni modificarlo.

| N.º | Fecha | Responsable | Transformación | Registros antes → después |
|---|---|---|---|---|
| 1 | 28/11/2026 | Ángel Luis Rodríguez | Selección de 8 juegos, uno por género (ver ficha 2.2.3, apartado 5) | 23.107 juegos → 8 juegos · 1.286.968 reseñas leídas |
| 2 | 28/11/2026 | Ángel Luis Rodríguez | Filtro de periodo: 01/01/2023 – 31/12/2024; fecha convertida a ISO 8601 | 1.286.968 → 1.129.724 (−157.244) |
| 3 | 28/11/2026 | Ángel Luis Rodríguez | Eliminación de reseñas sin texto y duplicadas (2.2.1) | 1.129.724 → 1.072.702 (−5.634 sin texto, −51.388 duplicadas) |
| 4 | 28/11/2026 | Ángel Luis Rodríguez | Filtro de idiomas: español e inglés (detector propio v2, columna derivada `idioma`) | 1.072.702 → 450.642 (−622.060) |
| 5 | 28/11/2026 | Ángel Luis Rodríguez | Anonimización: se elimina el nombre visible del usuario (`user`) y se asigna un `id` interno (2.2.2) | Sin cambio en el n.º de registros |
| 6 | 28/11/2026 | Ángel Luis Rodríguez | Muestreo aleatorio: hasta 1.000 reseñas por idioma y juego (semilla 42) | 450.642 → 15.874 (−434.768) |

Archivo final: `dataset/datos.csv` · SHA-256: `5adbe8cf4a346e3173a7ef464f1985de8155b46a1e7240502b39127bade82c4f` · Versión de datos: `steam_v2_2026-11-28`

---

## Fuente 2 · Modelo de análisis de sentimiento (tarea 3.4.2)

| Campo | Valor |
|---|---|
| Nombre | `cardiffnlp/twitter-xlm-roberta-base-sentiment` |
| Autores | Francesco Barbieri, Luis Espinosa Anke y José Camacho-Collados (Cardiff NLP) |
| Repositorio | Hugging Face · https://huggingface.co/cardiffnlp/twitter-xlm-roberta-base-sentiment |
| Qué es | Red XLM-RoBERTa (base) preentrenada con tuits en ~30 idiomas y ajustada para sentimiento en 8 idiomas, entre ellos español e inglés. 3 clases: negativo / neutro / positivo |
| Versión (commit) | `f2f1202b1bdeb07342385c3f807f9c07cd8f5cf8` (fijada en `scripts/sentimiento.py`) |
| Licencia | La ficha del modelo no indica licencia (comprobado el 28/11/2026). Se usa con fines académicos y citando el artículo. Riesgo a comunicar a Héctor |
| Descargado / ejecutado por | Ángel Luis Rodríguez, 28/11/2026, en su PC (CPU; Python 3.15.2, torch 2.15.0+cpu, transformers 5.24.1) |
| Coste | 0 € |
| Aprobación del patrocinador | Pendiente. Elegido por Ángel el 28/11/2026 para no retrasar el proyecto; se notifica al grupo y a Héctor |

### Cita

> Barbieri, F., Espinosa Anke, L. y Camacho-Collados, J. (2022). XLM-T: Multilingual Language Models in Twitter for Sentiment Analysis and Beyond. En *Proceedings of the 13th Language Resources and Evaluation Conference (LREC 2022)*, 258-266.

### Parámetros de uso

- Texto truncado a 256 tokens; lotes de 32 reseñas.
- Etiqueta = clase con mayor probabilidad (softmax). Puntuación `score` = p_positivo − p_negativo (de −1 a +1).
- Se desactiva la conversión automática a `.safetensors` (`DISABLE_SAFETENSORS_CONVERSION=1`), así que se usan los pesos `pytorch_model.bin`.
- Reproducibilidad comprobada: dos ejecuciones independientes (28/11/2026, 21:04 y 21:19) dieron la misma huella de salida `2b3d090b…eec1cf`.
- Proceso reproducible con `sentimientoEXE/ejecutar_sentimiento.bat` y las versiones de `sentimientoEXE/requirements.txt` (ver `LEEME_sentimiento.md`).

### Transformación aplicada

| Fecha | Responsable | Transformación | Entrada → salida |
|---|---|---|---|
| 28/11/2026 | Ángel Luis Rodríguez | Clasificación del sentimiento de cada reseña (`scripts/sentimiento.py`) | `dataset/datos.csv` (15.874; SHA-256 `5adbe8cf…c82c4f`) → `dataset/sentimiento.csv` (15.874; SHA-256 `2b3d090b92b2ef43d0437bcc1e92ed2f6a303264570b50f10147b12cdfeec1cf`) |
| 28/11/2026 | Ángel Luis Rodríguez | Distribución y gráfico (`scripts/grafico_sentimiento.py`) | `dataset/sentimiento.csv` → `outputs/distribucion_sentimiento.png`, `.csv` y `.md` |

### Limitaciones conocidas

- Se entrenó con tuits, no con reseñas de juegos. La ironía y los memes le cuestan (riesgo R3).
- Es más negativo que la etiqueta de Steam: 58,0 % de reseñas positivas frente a un 81,9 % de recomendadas. El 20,8 % de las reseñas recomendadas sale como negativa: gente que recomienda el juego, pero se queja. Se analiza en la 3.4.4.

---

## Fuentes evaluadas y descartadas

| Fuente | URL | Motivo del descarte |
|---|---|---|
| Steam Reviews Dataset 2021 (copia en Hugging Face) | https://huggingface.co/datasets/GianLucaSpagnolo/Steam_Reviews_Dataset_2021 | Sin licencia ni origen documentados. Queda como alternativa solo si la fuente 1 diera problemas |
| Steam Review Dataset 2017 (Zenodo) | https://zenodo.org/record/1000885 | Sin fecha por reseña y solo en inglés |
| VADER (léxico, Hutto y Gilbert, 2014) | https://github.com/cjhutto/vaderSentiment | Solo sirve para inglés: en la prueba del 28/11/2026 clasificó como neutras el 53 % de las reseñas en español |
| Amazon Reviews 2023 (McAuley Lab) | https://huggingface.co/datasets/McAuley-Lab/Amazon-Reviews-2023 | Solo en inglés y sin licencia explícita publicada |

---

## Cómo calcular la huella SHA-256

- Windows (PowerShell): `Get-FileHash .\archivo.csv -Algorithm SHA256`
- macOS / Linux: `shasum -a 256 archivo.csv`
