"""Prepara un clip de recurso (B-roll) para insertarlo en un reel.

Recorta un tramo, lo ajusta a la duración que ocupará en el reel (acelera o ralentiza),
lo reencuadra a 1080x1920, le aplica la LUT de marca y quita el audio.

  .venv/bin/python scripts/broll.py clip.mov nordico --desde 1.6 --hasta 4.6 --dura 1.56
  -> plantillas/public/broll/nordico.mp4
"""
import argparse, subprocess
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
LUTS = {"suave": "verde-pizarra-suave.cube", "fuerte": "verde-pizarra.cube"}

a = argparse.ArgumentParser()
a.add_argument("clip"); a.add_argument("nombre")
a.add_argument("--desde", type=float, required=True); a.add_argument("--hasta", type=float, required=True)
a.add_argument("--dura", type=float, help="segundos que ocupará en el reel (por defecto, los mismos)")
a.add_argument("--lut", default="suave", choices=[*LUTS, "ninguna"])
o = a.parse_args()

tramo = o.hasta - o.desde
factor = (o.dura or tramo) / tramo
vf = [f"setpts={factor:.4f}*(PTS-STARTPTS)", "fps=30",
      "scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos", "crop=1080:1920", "unsharp=5:5:0.4"]
if o.lut != "ninguna":
    vf.append(f"lut3d={RAIZ / 'marca/luts' / LUTS[o.lut]}")
sal = RAIZ / "plantillas/public/broll" / f"{o.nombre}.mp4"
sal.parent.mkdir(parents=True, exist_ok=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(o.desde), "-to", str(o.hasta), "-i", o.clip,
                "-vf", ",".join(vf), "-an", "-c:v", "libx264", "-crf", "16", "-preset", "slow",
                "-pix_fmt", "yuv420p", str(sal)], check=True)
print("OK ->", sal.relative_to(RAIZ))
