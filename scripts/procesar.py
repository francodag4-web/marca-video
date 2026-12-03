"""Paso 1: limpia y unifica un vídeo en bruto con la marca.

  1. Quita silencios/tiempos muertos (auto-editor), con margen para que los cortes respiren.
  2. Reencuadra al formato (reel 9:16, feed 4:5, horizontal 16:9).
  3. Aplica la LUT de marca (color igual en todos los vídeos).
  4. Normaliza el audio a -14 LUFS / -1 dBTP en dos pasadas (EBU R128).

Uso: python3 scripts/procesar.py bruto.mp4 -o limpio.mp4 [--formato reel] [--lut fuerte|suave|ninguna] [--sin-cortes]
"""
import argparse, json, re, shutil, subprocess, sys, tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
FORMATOS = {"reel": (1080, 1920), "feed": (1080, 1350), "horizontal": (1920, 1080)}
LUTS = {"fuerte": "verde-pizarra.cube", "suave": "verde-pizarra-suave.cube"}
LUFS, TP, LRA = -14, -1.0, 11


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"Error en: {' '.join(map(str, cmd))}\n{r.stderr[-2000:]}")
    return r


def main():
    a = argparse.ArgumentParser()
    a.add_argument("entrada")
    a.add_argument("-o", "--salida", required=True)
    a.add_argument("--formato", choices=FORMATOS, default="reel")
    a.add_argument("--lut", choices=[*LUTS, "ninguna"], default="suave")
    a.add_argument("--sin-cortes", action="store_true")
    a.add_argument("--margen", default="0.25s", help="aire que se deja antes/después de cada frase")
    o = a.parse_args()

    tmp = Path(tempfile.mkdtemp())
    fuente = Path(o.entrada)
    if not o.sin_cortes:
        ae = shutil.which("auto-editor") or str(Path(sys.executable).parent / "auto-editor")
        cortado = tmp / "cortado.mp4"
        r = subprocess.run([ae, str(fuente), "--margin", o.margen, "--no-open", "-o", str(cortado)], capture_output=True, text=True)
        if r.returncode == 0:
            fuente = cortado
        else:
            print("Aviso: auto-editor no encontró qué cortar (audio muy bajo o vacío); sigo sin cortes.")

    w, h = FORMATOS[o.formato]
    vf = [f"scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos", f"crop={w}:{h}"]
    if o.lut != "ninguna":
        lut = (RAIZ / "marca/luts" / LUTS[o.lut]).as_posix().replace(":", r"\:")
        vf.append(f"lut3d='{lut}':interp=tetrahedral")
    vf.append("format=yuv420p")

    # pasada 1: medir sonoridad
    af = f"highpass=f=70,loudnorm=I={LUFS}:TP={TP}:LRA={LRA}"
    r = run(["ffmpeg", "-hide_banner", "-i", str(fuente), "-af", af + ":print_format=json", "-f", "null", "-"])
    m = json.loads(re.findall(r"\{[^{}]+\}", r.stderr)[-1])
    af2 = (f"{af}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
           f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,aresample=48000")
    # pasada 2: render final
    run(["ffmpeg", "-y", "-hide_banner", "-i", str(fuente), "-vf", ",".join(vf), "-af", af2,
         "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-c:a", "aac", "-b:a", "192k",
         "-movflags", "+faststart", o.salida])
    shutil.rmtree(tmp, ignore_errors=True)
    print(f"OK -> {o.salida}")


if __name__ == "__main__":
    main()
