"""Paso 2: transcribe el vídeo con faster-whisper y genera subtítulos de marca.

Salidas: <nombre>.srt (para Instagram/YouTube/editor) y <nombre>.subs.json (bloques de 2-3 palabras para Remotion).
La primera vez descarga el modelo (Hugging Face). Revisa siempre el texto: corrige nombres y términos técnicos.

Uso: python3 scripts/subtitular.py limpio.mp4 [--modelo small|medium|large-v3] [--palabras 3]
"""
import argparse, json, os

# Descarga clásica de Hugging Face (un solo servidor de CDN): funciona igual en la nube y en tu ordenador
os.environ.setdefault("HF_HUB_DISABLE_XET", "1")
from pathlib import Path

VOCAB = ("Preparador físico, rugby, World Rugby, Activate, conmociones, S&C, sentadilla, peso muerto, isquios, nórdico, "
         "zancada, búlgara, ejercicios unilaterales, placaje, melé, readaptación, pliometría, hipertrofia, RFD, CoD, Bronco test.")
RAIZ = Path(__file__).resolve().parent.parent
DEBILES = {"y", "e", "o", "u", "de", "del", "la", "el", "los", "las", "un", "una", "que", "a", "al", "lo", "en", "con", "por", "para", "se", "tu", "mi", "es"}


def corregir(palabras):
    """Aplica marca/correcciones.json y une '%' con su número ('60' + '%' -> '60 %')."""
    fix = json.loads((RAIZ / "marca/correcciones.json").read_text())
    out = []
    for w in palabras:
        txt = w["p"]
        nucleo = txt.strip(".,;:¿?¡!")
        if nucleo in fix and not nucleo.startswith("_"):
            txt = txt.replace(nucleo, fix[nucleo])
        if txt.startswith("%") and out:
            out[-1]["p"] += " %" + txt[1:]
            out[-1]["fin"] = w["fin"]
            continue
        out.append({**w, "p": txt})
    return out


def agrupar(palabras, maximo):
    """Bloques de <= maximo palabras que no cruzan signos de puntuación, repartidos de forma equilibrada
    y sin terminar un bloque en palabra débil ('lo', 'de', 'y'...) cuando se puede evitar."""
    frases, actual = [], []
    for w in palabras:
        actual.append(w)
        if w["p"][-1] in ".,;:?!":
            frases.append(actual); actual = []
    if actual:
        frases.append(actual)
    bloques = []
    for f in frases:
        n = len(f); k = -(-n // maximo)                       # nº de bloques
        tam = [n // k + (1 if i < n % k else 0) for i in range(k)]
        trozos, i = [], 0
        for t in tam:
            trozos.append(f[i:i+t]); i += t
        for j in range(len(trozos) - 1):                       # mover palabra débil final al bloque siguiente
            if len(trozos[j]) > 1 and trozos[j][-1]["p"].lower() in DEBILES and len(trozos[j+1]) < maximo + 1:
                trozos[j+1].insert(0, trozos[j].pop())
        bloques += [t for t in trozos if t]
    return [{"ini": b[0]["ini"], "fin": b[-1]["fin"], "palabras": b} for b in bloques]


def srt_t(s):
    ms = int(round(s * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); se, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{se:02},{ms:03}"


def main():
    a = argparse.ArgumentParser()
    a.add_argument("video")
    a.add_argument("--modelo", default="small")
    a.add_argument("--palabras", type=int, default=3)
    o = a.parse_args()
    from faster_whisper import WhisperModel
    modelo = WhisperModel(o.modelo, device="auto", compute_type="auto")
    segs, _ = modelo.transcribe(o.video, language="es", word_timestamps=True, vad_filter=True, initial_prompt=VOCAB)

    palabras = [{"p": w.word.strip(), "ini": round(w.start, 3), "fin": round(w.end, 3)}
                for s in segs for w in (s.words or []) if w.word.strip()]
    bloques = agrupar(corregir(palabras), o.palabras)
    base = Path(o.video).with_suffix("")
    Path(f"{base}.subs.json").write_text(json.dumps(bloques, ensure_ascii=False, indent=1))
    with open(f"{base}.srt", "w") as f:
        for i, b in enumerate(bloques, 1):
            f.write(f"{i}\n{srt_t(b['ini'])} --> {srt_t(b['fin'])}\n{' '.join(w['p'] for w in b['palabras'])}\n\n")
    print(f"OK -> {base}.srt y {base}.subs.json ({len(bloques)} bloques)")


if __name__ == "__main__":
    main()
