"""Todo en uno: bruto -> limpio (cortes, color, audio) -> subtítulos -> reel con gancho y cierre de marca.

Uso:
  python3 scripts/crear_reel.py bruto.mp4 \
      --kicker "Rugby · El día antes" \
      --titular "¿Pesas el día antes del partido? *Sí, así.*" \
      --subtitulo "Mi respuesta, y cuándo cambiaría de idea." \
      [--sin-subs] [--lut suave|fuerte|ninguna] [--sin-cortes]
Resultado: salidas/<nombre>-reel.mp4
"""
import argparse, json, shutil, subprocess, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PL = RAIZ / "plantillas"


def main():
    a = argparse.ArgumentParser()
    a.add_argument("video")
    a.add_argument("--kicker", default="")
    a.add_argument("--titular", default="")
    a.add_argument("--subtitulo", default="")
    a.add_argument("--cta", default="Entrenamiento online · Escríbeme")
    a.add_argument("--lut", default="suave")
    a.add_argument("--sin-cortes", action="store_true")
    a.add_argument("--sin-subs", action="store_true")
    a.add_argument("--modelo", default="small")
    o = a.parse_args()

    nombre = Path(o.video).stem
    (RAIZ / "salidas").mkdir(exist_ok=True)
    (PL / "public/video").mkdir(parents=True, exist_ok=True)
    limpio = PL / "public/video" / f"{nombre}.mp4"
    py = sys.executable
    cmd = [py, RAIZ / "scripts/procesar.py", o.video, "-o", limpio, "--formato", "reel", "--lut", o.lut]
    if o.sin_cortes: cmd.append("--sin-cortes")
    subprocess.run(list(map(str, cmd)), check=True)

    bloques = []
    if not o.sin_subs:
        subprocess.run([py, str(RAIZ / "scripts/subtitular.py"), str(limpio), "--modelo", o.modelo], check=True)
        bloques = json.loads(limpio.with_suffix(".subs.json").read_text())
        shutil.copy(limpio.with_suffix(".srt"), RAIZ / "salidas" / f"{nombre}.srt")

    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(limpio)],
                               capture_output=True, text=True, check=True).stdout)
    logo = next((f"marca/{p.name}" for p in (PL / "public/marca").glob("logo.*")), "") if (PL / "public/marca").exists() else ""
    props = {"video": f"video/{limpio.name}", "duracion": dur, "kicker": o.kicker, "titular": o.titular,
             "subtitulo": o.subtitulo, "segundosTitular": 2.8, "bloques": bloques, "cta": o.cta,
             "logo": logo, "segundosCierre": 2.5}
    pj = PL / "public/video" / f"{nombre}.props.json"
    pj.write_text(json.dumps(props, ensure_ascii=False))
    salida = RAIZ / "salidas" / f"{nombre}-reel.mp4"
    subprocess.run(["npm", "run", "-s", "render", "--", "Reel", str(salida), f"--props={pj}"], cwd=PL, check=True)
    print(f"\nLISTO -> {salida}")


if __name__ == "__main__":
    main()
