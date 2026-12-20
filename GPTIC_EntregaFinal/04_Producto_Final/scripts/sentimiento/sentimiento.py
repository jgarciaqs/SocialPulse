"""Tarea 3.4.2 · SocialPulse · Clasifica el sentimiento de cada reseña de dataset/datos.csv.

Modelo: cardiffnlp/twitter-xlm-roberta-base-sentiment (multilingüe, ES y EN;
3 clases: negativo / neutro / positivo). Textos truncados a 256 tokens.
Uso: python scripts/sentimiento.py dataset/datos.csv dataset/sentimiento.csv [n_max]
"""
import os, sys, time, hashlib, json, datetime, platform, pathlib
os.environ.setdefault("DISABLE_SAFETENSORS_CONVERSION", "1")  # evita descargar una 2.ª copia (~1 GB) en .safetensors
os.environ.setdefault("HF_HUB_DISABLE_SYMLINKS_WARNING", "1")
import transformers
import pandas as pd, torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification
from huggingface_hub import hf_hub_download

MODELO = "cardiffnlp/twitter-xlm-roberta-base-sentiment"
# Versión exacta del modelo (commit de Hugging Face), fijada el 28/11/2026. Ver FUENTES.md, Fuente 2.
REVISION = os.environ.get("SP_REVISION", "f2f1202b1bdeb07342385c3f807f9c07cd8f5cf8")
ETIQ = {0: "negativo", 1: "neutro", 2: "positivo"}

def main(entrada, salida, n_max=None):
    df = pd.read_csv(entrada, encoding="utf-8")
    if n_max: df = df.head(int(n_max))
    tok = AutoTokenizer.from_pretrained(MODELO, revision=REVISION)
    mod = AutoModelForSequenceClassification.from_pretrained(MODELO, revision=REVISION).eval()
    commit = pathlib.Path(hf_hub_download(MODELO, "config.json", revision=REVISION)).parent.name  # carpeta snapshots/<commit>
    textos = df["texto"].astype(str).tolist()
    orden = sorted(range(len(textos)), key=lambda i: len(textos[i]))  # agrupa por longitud: más rápido
    probs = [None] * len(textos); t0 = time.time()
    for b in range(0, len(orden), 32):
        idx = orden[b:b + 32]
        enc = tok([textos[i] for i in idx], padding=True, truncation=True, max_length=256, return_tensors="pt")
        with torch.no_grad():
            p = torch.softmax(mod(**enc).logits, dim=-1).tolist()
        for i, pi in zip(idx, p): probs[i] = pi
        if b % 1600 == 0: print(f"{b}/{len(orden)} · {time.time()-t0:.0f}s", flush=True)
    out = df[["id", "fecha", "idioma", "fuente", "recomendado"]].copy()
    out["p_negativo"], out["p_neutro"], out["p_positivo"] = zip(*[(round(a,4), round(b,4), round(c,4)) for a,b,c in probs])
    out["sentimiento"] = [ETIQ[max(range(3), key=lambda k: p[k])] for p in probs]
    out["score"] = (out["p_positivo"] - out["p_negativo"]).round(4)  # de -1 (muy negativo) a +1 (muy positivo)
    out.to_csv(salida, index=False)
    sha = lambda f: hashlib.sha256(open(f, "rb").read()).hexdigest()
    meta = {"tarea": "3.4.2", "modelo": MODELO, "revision_pedida": REVISION, "revision_commit": commit,
            "clases": ETIQ, "regla": "clase con mayor probabilidad (softmax)", "max_length_tokens": 256,
            "lote": 32, "score": "p_positivo - p_negativo", "n_resenas": len(out),
            "entrada": entrada, "sha256_entrada": sha(entrada), "salida": salida, "sha256_salida": sha(salida),
            "fecha": datetime.datetime.now().isoformat(timespec="seconds"), "segundos": round(time.time() - t0),
            "python": platform.python_version(), "torch": torch.__version__, "transformers": transformers.__version__}
    json.dump(meta, open(salida.rsplit(".", 1)[0] + "_metadatos.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(json.dumps(meta, ensure_ascii=False, indent=2))
    print(out["sentimiento"].value_counts(normalize=True).round(3))

if __name__ == "__main__":
    main(*sys.argv[1:])
