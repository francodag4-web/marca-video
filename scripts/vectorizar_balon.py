"""Pasa a vector el balón original de Franco (marca/logos/fuente-balon-original.png) sin modificar su forma.

Trazado con potrace (curvas Bézier) y recortado a su caja. Salida: marca/logos/balon.svg (path en un viewBox ajustado),
que generar_logos.py inserta tal cual en el logo de rugby.
Uso: python3 scripts/vectorizar_balon.py
"""
from pathlib import Path
import numpy as np
from PIL import Image
import potrace

RAIZ = Path(__file__).resolve().parent.parent
im = Image.open(RAIZ / "marca/logos/fuente-balon-original.png").convert("RGBA")
fondo = Image.new("RGBA", im.size, "white")
gris = np.array(Image.alpha_composite(fondo, im).convert("L"))
a = gris < 128                                      # tinta = True (la transparencia cuenta como fondo blanco)
ys, xs = np.where(a)
x0, y0, x1, y1 = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
bm = potrace.Bitmap(~a[y0:y1, x0:x1])   # potracer traza los valores False: se invierte
plist = bm.trace(turdsize=10, alphamax=1.0, opticurve=True, opttolerance=0.2)

def f(p): return f"{p.x:.2f} {p.y:.2f}"
d = []
for curva in plist:
    d.append(f"M {f(curva.start_point)}")
    for seg in curva.segments:
        if seg.is_corner:
            d.append(f"L {f(seg.c)} L {f(seg.end_point)}")
        else:
            d.append(f"C {f(seg.c1)} {f(seg.c2)} {f(seg.end_point)}")
    d.append("Z")
w, h = x1 - x0, y1 - y0
(RAIZ / "marca/logos/balon.svg").write_text(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
    f'<path d="{" ".join(d)}" fill="#13211F" fill-rule="evenodd"/></svg>')
print(f"OK -> balon.svg ({w}x{h}, {len(plist)} contornos)")
