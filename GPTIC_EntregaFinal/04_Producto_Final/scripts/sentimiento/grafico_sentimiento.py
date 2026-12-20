"""Tarea 3.4.2 · SocialPulse · Distribución del sentimiento y su gráfico.
Uso: python scripts/grafico_sentimiento.py dataset/sentimiento.csv outputs
Genera: distribucion_sentimiento.png, distribucion_sentimiento.csv (tabla), distribucion_sentimiento.md
"""
import sys, os
import pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

CLASES = ["negativo", "neutro", "positivo"]
COLOR = {"negativo": "#ec4647", "neutro": "#b4b4b4", "positivo": "#257de0"}  # divergente rojo-gris-azul
TXT, TXT2 = "#191919", "#666666"
CORTO = {"Age of Empires IV: Anniversary Edition": "Age of Empires IV", "HELLDIVERS™ 2": "HELLDIVERS 2",
         "EA SPORTS FC™ 24": "EA SPORTS FC 24"}

def tabla(df, por):
    t = pd.crosstab(df[por], df["sentimiento"], normalize="index").reindex(columns=CLASES, fill_value=0) * 100
    t["n"] = df.groupby(por).size()
    return t

def barras(ax, t, titulo):
    y = range(len(t))
    izq = [0.0] * len(t)
    for c in CLASES:
        v = t[c].tolist()
        ax.barh(y, v, left=izq, color=COLOR[c], height=0.62, edgecolor="white", linewidth=2, label=c.capitalize())
        for i, (l, w) in enumerate(zip(izq, v)):
            if w >= 7:
                ax.text(l + w / 2, i, f"{w:.0f} %", ha="center", va="center", fontsize=8.5,
                        color="white" if c != "neutro" else TXT)
        izq = [a + b for a, b in zip(izq, v)]
    ax.set_yticks(list(y), [f"{CORTO.get(i, i)}  (n={n:,})".replace(",", ".") for i, n in zip(t.index, t["n"])],
                  fontsize=9, color=TXT)
    ax.set_xlim(0, 100); ax.invert_yaxis()
    ax.set_xticks([0, 25, 50, 75, 100], ["0 %", "25 %", "50 %", "75 %", "100 %"], fontsize=8, color=TXT2)
    for s in ax.spines.values(): s.set_visible(False)
    ax.tick_params(length=0)
    ax.set_title(titulo, loc="left", fontsize=10.5, color=TXT, pad=8)

def main(entrada, salida):
    os.makedirs(salida, exist_ok=True)
    df = pd.read_csv(entrada, encoding="utf-8")
    df["total"] = "Corpus completo"
    df["idioma_n"] = df["idioma"].map({"es": "Español", "en": "Inglés"})
    t_tot, t_idi = tabla(df, "total"), tabla(df, "idioma_n")
    t_jue = tabla(df, "fuente").sort_values("positivo", ascending=False)
    arriba = pd.concat([t_tot, t_idi])

    fig = plt.figure(figsize=(9, 6.8), dpi=200)
    gs = fig.add_gridspec(2, 1, height_ratios=[3, 8], hspace=0.38)
    a1, a2 = fig.add_subplot(gs[0]), fig.add_subplot(gs[1])
    barras(a1, arriba, "Corpus completo y por idioma")
    barras(a2, t_jue, "Por juego (ordenados de más a menos positivo)")
    fig.suptitle("SocialPulse · Distribución del sentimiento en reseñas de Steam (2023-2024)",
                 x=0.02, ha="left", fontsize=12.5, color=TXT, weight="bold")
    h, l = a1.get_legend_handles_labels()
    fig.legend(h, l, loc="upper left", bbox_to_anchor=(0.02, 0.952), ncol=3, frameon=False, fontsize=9)
    fig.text(0.02, 0.01, "Fuente: Abdelqader (2025), Steam Games Metadata and Player Reviews (2020–2024), "
             "Mendeley Data, doi:10.17632/jxy85cr3th.2 (CC BY 4.0).\nSentimiento: "
             + df.attrs.get("metodo", METODO), fontsize=7, color=TXT2)
    fig.subplots_adjust(left=0.27, right=0.98, top=0.85, bottom=0.09)
    fig.savefig(os.path.join(salida, "distribucion_sentimiento.png"))

    todo = pd.concat([arriba, t_jue]).round(1)
    todo.index.name = "grupo"
    todo.to_csv(os.path.join(salida, "distribucion_sentimiento.csv"))
    with open(os.path.join(salida, "distribucion_sentimiento.md"), "w", encoding="utf-8") as f:
        f.write("| Grupo | n | Negativo % | Neutro % | Positivo % |\n|---|---|---|---|---|\n")
        for g, r in todo.iterrows():
            f.write(f"| {CORTO.get(g, g)} | {int(r['n'])} | {r['negativo']} | {r['neutro']} | {r['positivo']} |\n")
    print(todo)

METODO = os.environ.get("SP_METODO", "modelo cardiffnlp/twitter-xlm-roberta-base-sentiment (multilingüe, 3 clases).")
if __name__ == "__main__":
    main(*sys.argv[1:])
