"""Paso 2: transcribe el vídeo con faster-whisper y genera subtítulos de marca.

Salidas: <nombre>.srt (para Instagram/YouTube/editor) y <nombre>.subs.json (bloques de 2-3 palabras para Remotion).
La primera vez descarga el modelo (Hugging Face). Revisa siempre el texto: corrige nombres y términos técnicos.

Uso: python3 scripts/subtitular.py limpio.mp4 [--modelo small|medium|large-v3] [--palabras 3]
"""
import argparse, json, os

# Descarga clásica de Hugging Face (un solo servidor de CDN): funciona igual en la nube y en tu ordenador
os.environ.setdefault("HF_HUB_DISABLE_XET", "1")
from pathlib import Path

VOCAB = "Preparador físico, rugby, S&C, sentadilla, peso muerto, isquios, placaje, melé, readaptación, RFD, CoD, Bronco test."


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

    bloques = []
    for s in segs:
        ws = [w for w in (s.words or []) if w.word.strip()]
        for i in range(0, len(ws), o.palabras):
            g = ws[i:i + o.palabras]
            bloques.append({"ini": round(g[0].start, 3), "fin": round(g[-1].end, 3),
                            "palabras": [{"p": w.word.strip(), "ini": round(w.start, 3), "fin": round(w.end, 3)} for w in g]})
    base = Path(o.video).with_suffix("")
    Path(f"{base}.subs.json").write_text(json.dumps(bloques, ensure_ascii=False, indent=1))
    with open(f"{base}.srt", "w") as f:
        for i, b in enumerate(bloques, 1):
            f.write(f"{i}\n{srt_t(b['ini'])} --> {srt_t(b['fin'])}\n{' '.join(w['p'] for w in b['palabras'])}\n\n")
    print(f"OK -> {base}.srt y {base}.subs.json ({len(bloques)} bloques)")


if __name__ == "__main__":
    main()
