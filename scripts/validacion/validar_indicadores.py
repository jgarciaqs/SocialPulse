"""SocialPulse · Tarea 3.4.4 · Validar los indicadores de sentimiento.

Compara el sentimiento calculado en la 3.4.2 (XLM-T) con la etiqueta
«recomendado / no recomendado» de Steam, que se usa como muestra de control.
También comprueba la integridad del cálculo (huellas, probabilidades, etiquetas).

Uso (desde la carpeta del proyecto):
    python scripts/validacion/validar_indicadores.py
Entradas: dataset/datos.csv, dataset/sentimiento.csv
Salidas:  outputs/validacion/validacion_3.4.4.json, .md y validacion_por_juego.png
"""
import hashlib, json, sys
from datetime import datetime
from pathlib import Path

import numpy as np
import pandas as pd

RAIZ = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[2]
DATOS, SENT = RAIZ / "dataset" / "datos.csv", RAIZ / "dataset" / "sentimiento.csv"
OUT = RAIZ / "outputs" / "validacion"; OUT.mkdir(parents=True, exist_ok=True)
SHA_DATOS = "5adbe8cf4a346e3173a7ef464f1985de8155b46a1e7240502b39127bade82c4f"
SHA_SENT = "2b3d090b92b2ef43d0437bcc1e92ed2f6a303264570b50f10147b12cdfeec1cf"


def sha256(p):
    # Git puede cambiar los saltos de línea; se normalizan a CRLF, como en el original.
    b = p.read_bytes().replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")
    return hashlib.sha256(b).hexdigest()


def auc(y, s):
    """AUC (Mann-Whitney) sin dependencias externas."""
    r = pd.Series(s).rank().values
    n1 = int(y.sum()); n0 = len(y) - n1
    return (r[y].sum() - n1 * (n1 + 1) / 2) / (n1 * n0)


def metricas(z):
    y = z["rec"].values
    nn = z[z.sentimiento != "neutro"]
    yp, yt = (nn.sentimiento == "positivo").values, nn["rec"].values
    tp = int((yp & yt).sum()); tn = int((~yp & ~yt).sum())
    fp = int((yp & ~yt).sum()); fn = int((~yp & yt).sum())
    n = tp + tn + fp + fn
    acc = (tp + tn) / n
    pe = ((tp + fp) * (tp + fn) + (tn + fn) * (tn + fp)) / n**2
    f1p = 2 * tp / (2 * tp + fp + fn); f1n = 2 * tn / (2 * tn + fp + fn)
    return {
        "n": int(len(z)), "n_sin_neutros": n,
        "recomendado_pct": 100 * y.mean(),
        "positivo_pct": 100 * (z.sentimiento == "positivo").mean(),
        "neutro_pct": 100 * (z.sentimiento == "neutro").mean(),
        "acuerdo_pct": 100 * acc, "kappa": (acc - pe) / (1 - pe), "f1_macro": (f1p + f1n) / 2,
        "auc_score": auc(y.astype(bool), z["score"].values),
        "negativo_en_recomendadas_pct": 100 * (z[z.rec].sentimiento == "negativo").mean(),
        "negativo_en_no_recomendadas_pct": 100 * (z[~z.rec].sentimiento == "negativo").mean(),
    }


def main():
    d = pd.read_csv(DATOS); s = pd.read_csv(SENT)
    s["rec"] = s["recomendado"].astype(str) == "True"
    p = s[["p_negativo", "p_neutro", "p_positivo"]]
    integridad = {
        "sha256_datos_ok": sha256(DATOS) == SHA_DATOS,
        "sha256_sentimiento_ok": sha256(SENT) == SHA_SENT,
        "mismos_ids": bool(set(d.id) == set(s.id)), "ids_unicos": bool(s.id.is_unique),
        "nulos": int(s.isna().sum().sum()),
        "probabilidades_suman_1": bool(((p.sum(axis=1) - 1).abs() < 1e-3).all()),
        "etiqueta_es_la_maxima": bool((np.array(["negativo", "neutro", "positivo"])[p.values.argmax(1)] == s.sentimiento).all()),
        "score_coherente": bool(((s.p_positivo - s.p_negativo - s.score).abs() < 1e-3).all()),
    }
    matriz = pd.crosstab(s.sentimiento, s.rec.map({True: "recomendado", False: "no_recomendado"}))
    m = s.merge(d[["id", "texto"]], on="id")
    m["tramo_palabras"] = pd.cut(m.texto.str.split().str.len(), [0, 5, 20, 60, 10**6], labels=["1-5", "6-20", "21-60", ">60"])
    m["anio"] = m.fecha.str[:4]
    umbral = {f"{t:+.2f}": 100 * ((s.score > t) == s.rec).mean() for t in (-0.5, -0.25, 0.0, 0.25)}
    res = {
        "tarea": "3.4.4", "fecha": datetime.now().isoformat(timespec="seconds"),
        "integridad": integridad, "global": metricas(s),
        "matriz_confusion": matriz.to_dict(),
        "por_idioma": {k: metricas(g) for k, g in s.groupby("idioma")},
        "por_juego": {k: metricas(g) for k, g in s.groupby("fuente")},
        "por_longitud": {str(k): metricas(g) for k, g in m.groupby("tramo_palabras", observed=True)},
        "por_anio": {k: metricas(g) for k, g in m.groupby("anio")},
        "acuerdo_segun_umbral_score_pct": umbral,
    }
    pj = pd.DataFrame(res["por_juego"]).T
    rho = pj[["recomendado_pct", "positivo_pct"]].rank().corr().iloc[0, 1]
    res["spearman_juegos_recomendado_vs_positivo"] = rho
    (OUT / "validacion_3.4.4.json").write_text(json.dumps(res, ensure_ascii=False, indent=2, default=float), encoding="utf-8")

    filas = [("Corpus completo", res["global"])] + [(("Español" if k == "es" else "Inglés"), v) for k, v in res["por_idioma"].items()] + \
        sorted(res["por_juego"].items(), key=lambda kv: -kv[1]["acuerdo_pct"])
    md = ["| Grupo | n | Recomendado % | Positivo % | Acuerdo % | Kappa | AUC |", "|---|---|---|---|---|---|---|"]
    md += [f"| {k} | {v['n']} | {v['recomendado_pct']:.1f} | {v['positivo_pct']:.1f} | {v['acuerdo_pct']:.1f} | {v['kappa']:.2f} | {v['auc_score']:.2f} |" for k, v in filas]
    (OUT / "validacion_3.4.4.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    grafico(pj)
    print(json.dumps({"integridad": integridad, "global": res["global"]}, ensure_ascii=False, indent=1, default=float))


def grafico(pj):
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    pj = pj.sort_values("recomendado_pct")
    nombres = [n.replace("™", "").replace(": Anniversary Edition", "") for n in pj.index]
    y = np.arange(len(pj))
    fig, ax = plt.subplots(figsize=(8, 4.2), dpi=200)
    for i, (r, q) in enumerate(zip(pj.recomendado_pct, pj.positivo_pct)):
        ax.plot([q, r], [i, i], color="#cccccc", lw=2, zorder=1)
    ax.scatter(pj.recomendado_pct, y, s=60, color="#257de0", label="Recomendado en Steam (referencia)", zorder=2, edgecolor="white", linewidth=1.5)
    ax.scatter(pj.positivo_pct, y, s=60, color="#f47230", label="Positivo según el modelo (XLM-T)", zorder=2, edgecolor="white", linewidth=1.5)
    for i, (r, q, a) in enumerate(zip(pj.recomendado_pct, pj.positivo_pct, pj.acuerdo_pct)):
        ax.text(101, i, f"acuerdo {a:.0f} %", va="center", fontsize=8, color="#666666")
    ax.set_yticks(y, nombres, fontsize=9, color="#191919")
    ax.set_xlim(0, 100); ax.set_xlabel("% de reseñas", color="#666666", fontsize=9)
    ax.grid(axis="x", color="#eeeeee", lw=0.8); ax.set_axisbelow(True)
    for sp in ("top", "right", "left"): ax.spines[sp].set_visible(False)
    ax.spines["bottom"].set_color("#cccccc"); ax.tick_params(colors="#666666", length=0)
    ax.set_title("El modelo marca menos reseñas positivas que las recomendadas en todos los juegos",
                 fontsize=10, color="#191919", loc="left")
    ax.legend(loc="lower center", bbox_to_anchor=(0.45, -0.32), ncol=2, frameon=False, fontsize=8)
    fig.tight_layout(); fig.savefig(OUT / "validacion_por_juego.png", bbox_inches="tight", facecolor="white"); plt.close(fig)


if __name__ == "__main__":
    main()
