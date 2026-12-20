"""SocialPulse - Preparación del corpus (actividades 2.2.1, 2.2.2 y 2.2.3).

Lee las reseñas directamente del zip original (sin extraerlo ni modificarlo),
selecciona 8 juegos, filtra el periodo 2023-2024, limpia, detecta el idioma
(español / inglés), anonimiza y toma una muestra reproducible de hasta
1.000 reseñas por idioma y juego. Solo usa la biblioteca estándar de Python.

Uso:
    python preparar_corpus.py "<ruta a Game Reviews.zip>" "<ruta a games.json>" "<carpeta de salida>"

Salida (en la carpeta de salida):
    datos.csv                corpus final (UTF-8)
    estadisticas.json        estadísticas y recuento de cada transformación
    estadisticas.md          las mismas estadísticas en formato legible
"""
import csv
import hashlib
import io
import json
import os
import random
import re
import sys
import zipfile
from collections import Counter
from datetime import date, datetime

SEMILLA = 42
MAX_POR_IDIOMA_Y_JUEGO = 1000
FECHA_MIN = date(2023, 1, 1)
FECHA_MAX = date(2024, 12, 31)
VERSION_DATOS = "steam_v2_2026-11-28"

JUEGOS = {  # appid: tipo (para documentar la variedad de géneros)
    "990080": "RPG / mundo abierto",
    "553850": "Shooter cooperativo",
    "2050650": "Terror / supervivencia",
    "2195250": "Deportes",
    "1677740": "Multijugador / party",
    "1966720": "Indie / terror cooperativo",
    "526870": "Simulación / automatización",
    "1466860": "Estrategia (RTS)",
}

# Detección de idioma heurística por palabras vacías (no hay columna de idioma).
# v2: solo cuentan palabras exclusivas de cada idioma y se descartan las reseñas
# con marcadores de francés, italiano, portugués o turco.
ES = set("""que el los las muy pero juego para por una del al hay son porque bueno buen
todo nada también tambien cuando sin sus eso esto está mucho poco mejor peor juegazo
como este esta pero ya lo más mas tiene puedes jugar juegos bien mal""".split())
EN = set("""the and is it this game to of you in that for with but not are was have
be on my so if just its it's very can like good fun play your all at they has""".split())
OTROS = set("""je jeu et pas très vraiment c'est est une avec mais pour sur les
che gioco molto sono il di non per ma questo
não nao jogo você voce minha muito bom isso pra mais ótimo otimo também tambem um uma
bir ve bu çok oyun için""".split())
MARCAS_OTROS = ("ı", "ş", "ğ", "ç", "ã", "õ", "ê", "è", "à", "ù", "ç")
PALABRA = re.compile(r"[a-záéíóúüñçãõâêôèàùışğ']+")


def detectar_idioma(texto):
    bajo = texto.lower()
    palabras = PALABRA.findall(bajo)
    if len(palabras) < 3:
        return None
    es = sum(p in ES for p in palabras)
    en = sum(p in EN for p in palabras)
    otros = sum(p in OTROS for p in palabras)
    if any(m in bajo for m in MARCAS_OTROS):
        otros += 2
    if "ñ" in bajo or "¿" in texto or "¡" in texto:
        es += 2
    n = len(palabras)
    if es >= 2 and es / n >= 0.12 and es > 2 * en and es > 2 * otros:
        return "es"
    if en >= 2 and en / n >= 0.12 and en > 2 * es and en > 2 * otros:
        return "en"
    return None


def sha256(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for bloque in iter(lambda: f.read(8 * 1024 * 1024), b""):
            h.update(bloque)
    return h.hexdigest()


def main(ruta_zip, ruta_games, carpeta_salida):
    os.makedirs(carpeta_salida, exist_ok=True)
    with open(ruta_games, encoding="utf-8") as f:
        juegos_meta = json.load(f)

    pasos = Counter()
    filas_finales = []
    por_juego = {}
    rng = random.Random(SEMILLA)

    with zipfile.ZipFile(ruta_zip) as z:
        nombres = {n.split("/")[-1].split("_")[0]: n for n in z.namelist() if n.endswith(".csv")}
        for appid in JUEGOS:
            nombre_juego = juegos_meta.get(appid, {}).get("name", appid)
            with z.open(nombres[appid]) as fb:
                lector = csv.DictReader(io.TextIOWrapper(fb, encoding="utf-8", newline=""))
                vistos, candidatos = set(), {"es": [], "en": []}
                for r in lector:
                    pasos["1_leidas"] += 1
                    try:
                        fecha = datetime.strptime(r["post_date"].strip(), "%B %d, %Y").date()
                    except (ValueError, KeyError, AttributeError):
                        pasos["2_descartadas_fecha_invalida"] += 1
                        continue
                    if not (FECHA_MIN <= fecha <= FECHA_MAX):
                        pasos["3_descartadas_fuera_de_periodo"] += 1
                        continue
                    texto = (r.get("review") or "").strip()
                    if not texto:
                        pasos["4_descartadas_texto_vacio"] += 1
                        continue
                    clave = (texto, fecha)
                    if clave in vistos:
                        pasos["5_descartadas_duplicadas"] += 1
                        continue
                    vistos.add(clave)
                    idioma = detectar_idioma(texto)
                    if idioma is None:
                        pasos["6_descartadas_idioma_no_es_en"] += 1
                        continue
                    candidatos[idioma].append({  # anonimización: no se copia 'user'
                        "fecha": fecha.isoformat(),
                        "idioma": idioma,
                        "fuente": nombre_juego,
                        "appid": appid,
                        "texto": texto,
                        "recomendado": r.get("recommend", "").strip() == "Recommended",
                        "votos_utiles": int(float((r.get("helpfulness") or "0").replace(",", "") or 0)),
                        "horas_juego": r.get("playtime", ""),
                        "early_access": bool((r.get("early_access_review") or "").strip()),
                    })
            por_juego[nombre_juego] = {"tipo": JUEGOS[appid]}
            for idioma in ("es", "en"):
                lista = candidatos[idioma]
                por_juego[nombre_juego][f"disponibles_{idioma}"] = len(lista)
                muestra = rng.sample(lista, min(MAX_POR_IDIOMA_Y_JUEGO, len(lista)))
                pasos["7_no_seleccionadas_muestreo"] += len(lista) - len(muestra)
                por_juego[nombre_juego][f"seleccionadas_{idioma}"] = len(muestra)
                filas_finales.extend(muestra)

    filas_finales.sort(key=lambda f: (f["fuente"], f["fecha"]))
    for i, f in enumerate(filas_finales, 1):
        f["id"] = f"SP{i:06d}"

    columnas = ["id", "fecha", "idioma", "fuente", "appid", "texto", "recomendado",
                "votos_utiles", "horas_juego", "early_access"]
    ruta_csv = os.path.join(carpeta_salida, "datos.csv")
    with open(ruta_csv, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=columnas)
        w.writeheader()
        w.writerows(filas_finales)

    n = len(filas_finales)
    rec = sum(f["recomendado"] for f in filas_finales)
    palabras = [len(f["texto"].split()) for f in filas_finales]
    fechas = [f["fecha"] for f in filas_finales]
    est = {
        "version_datos": VERSION_DATOS,
        "semilla": SEMILLA,
        "periodo": [FECHA_MIN.isoformat(), FECHA_MAX.isoformat()],
        "registros_final": n,
        "rango_fechas": [min(fechas), max(fechas)] if fechas else None,
        "por_idioma": dict(Counter(f["idioma"] for f in filas_finales)),
        "por_juego": por_juego,
        "pct_recomendadas": round(100 * rec / n, 1) if n else None,
        "pct_no_recomendadas": round(100 * (n - rec) / n, 1) if n else None,
        "longitud_media_palabras": round(sum(palabras) / n, 1) if n else None,
        "transformaciones": dict(sorted(pasos.items())),
        "sha256_datos_csv": sha256(ruta_csv),
    }
    with open(os.path.join(carpeta_salida, "estadisticas.json"), "w", encoding="utf-8") as f:
        json.dump(est, f, ensure_ascii=False, indent=2)

    lineas = ["# Estadísticas del corpus SocialPulse", "",
              f"- Versión de datos: `{VERSION_DATOS}` · semilla {SEMILLA}",
              f"- Registros finales: {n}",
              f"- Rango de fechas: {est['rango_fechas']}",
              f"- Por idioma: {est['por_idioma']}",
              f"- Recomendadas / no recomendadas: {est['pct_recomendadas']} % / {est['pct_no_recomendadas']} %",
              f"- Longitud media: {est['longitud_media_palabras']} palabras",
              f"- SHA-256 de datos.csv: `{est['sha256_datos_csv']}`", "",
              "| Juego | Tipo | Disp. ES | Disp. EN | Selecc. ES | Selecc. EN |", "|---|---|---|---|---|---|"]
    for j, d in por_juego.items():
        lineas.append(f"| {j} | {d['tipo']} | {d['disponibles_es']} | {d['disponibles_en']} | "
                      f"{d['seleccionadas_es']} | {d['seleccionadas_en']} |")
    lineas += ["", "## Transformaciones", ""] + [f"- {k}: {v}" for k, v in est["transformaciones"].items()]
    with open(os.path.join(carpeta_salida, "estadisticas.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lineas) + "\n")
    print("\n".join(lineas))


if __name__ == "__main__":
    main(*sys.argv[1:4])
