"""Genera las 4 propuestas de logo FA + rugby en SVG (letras convertidas a trazos: no dependen de la fuente instalada).

Uso: python3 scripts/generar_logos.py   (requiere fonttools)
Salida: marca/logo-propuestas/<opcion>.svg  y  <opcion>-mono.svg (una tinta, para fondos claros / bordado / sello)
"""
import json, math
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen

RAIZ = Path(__file__).resolve().parent.parent
C = json.loads((RAIZ / "marca/colores.json").read_text())
OUT = RAIZ / "marca/logo-propuestas"
FONT = TTFont(RAIZ / "marca/fuentes/BebasNeue-Regular.ttf")
GS, CMAP, UPM = FONT.getGlyphSet(), FONT.getBestCmap(), FONT["head"].unitsPerEm
CAP = FONT["OS/2"].sCapHeight or 700


def texto(t, cx, base, alto, color, track=0.02):
    """Texto centrado en cx, con la línea base en 'base' y altura de mayúscula 'alto' (px)."""
    s = alto / CAP
    glifos = [CMAP[ord(ch)] for ch in t]
    ancho = sum(GS[g].width for g in glifos) * s + track * alto * (len(t) - 1)
    x, out = cx - ancho / 2, []
    for g in glifos:
        pen = SVGPathPen(GS); GS[g].draw(pen)
        out.append(f'<path d="{pen.getCommands()}" transform="translate({x:.1f},{base:.1f}) scale({s:.4f},{-s:.4f})" fill="{color}"/>')
        x += GS[g].width * s + track * alto
    return "".join(out), ancho


def balon(cx, cy, rx, ry, ang, relleno=None, trazo=None, grosor=0, costura=None):
    """Balón de rugby: cuerpo ovalado con puntas redondeadas (no de fútbol americano: sin cordones)
    y una costura de panel a lo largo del eje largo, que es el rasgo que lo identifica como rugby."""
    k = 1.33 * ry
    d = (f"M {-rx} 0 C {-rx*0.78} {-k}, {rx*0.78} {-k}, {rx} 0 "
         f"C {rx*0.78} {k}, {-rx*0.78} {k}, {-rx} 0 Z")
    g = [f'<g transform="translate({cx},{cy}) rotate({ang})">',
         f'<path d="{d}" fill="{relleno or "none"}" stroke="{trazo or "none"}" stroke-width="{grosor}" stroke-linejoin="round"/>']
    if costura:
        col, w, y = costura   # y: altura relativa de la costura (-1 arriba … 1 abajo)
        g.append(f'<path d="M {-rx*0.86} {ry*y*0.25} Q 0 {ry*y*1.5} {rx*0.86} {ry*y*0.25}" fill="none" stroke="{col}" '
                 f'stroke-width="{w}" stroke-linecap="round"/>')
    g.append("</g>")
    return "".join(g)


def svg(cuerpo, titulo):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" width="1000" height="1000">'
            f'<title>{titulo}</title>{cuerpo}</svg>')


def opcion_1(v, b, f):
    """Balón monograma: FA dentro del contorno del balón."""
    letras, _ = texto("FA", 500, 640, 290, b, 0.04)
    return balon(500, 500, 450, 290, -32, trazo=v, grosor=36, costura=(v, 16, -0.8)) + letras


def opcion_2(v, b, f):
    """Conversión: palos en H, FA bajo el larguero y el balón pasando por encima."""
    palos = (f'<rect x="250" y="120" width="40" height="760" rx="20" fill="{v}"/>'
             f'<rect x="710" y="120" width="40" height="760" rx="20" fill="{v}"/>'
             f'<rect x="250" y="500" width="500" height="40" rx="20" fill="{v}"/>')
    letras, _ = texto("FA", 500, 840, 260, b, 0.06)
    return palos + letras + balon(500, 300, 125, 82, -30, relleno=v, costura=(f, 10, 0))


def opcion_3(v, b, f):
    """A-balón: el travesaño de la A es un balón de rugby."""
    letras, _ = texto("FA", 500, 800, 600, b, 0.03)
    # el balón tapa el travesaño de la A (con un borde del color de fondo para separarlo)
    return letras + balon(645, 590, 150, 86, -18, relleno=v, trazo=f, grosor=22, costura=(f, 10, 0))


def opcion_4(v, b, f):
    """Sello: círculo verde (como los destacados actuales) con el balón oscuro y FA en verde."""
    letras, _ = texto("FA", 500, 630, 250, v, 0.04)
    return (f'<circle cx="500" cy="500" r="470" fill="{v}"/>'
            + balon(500, 500, 400, 260, -32, relleno=f, costura=(v, 14, -0.8)) + letras)


OPCIONES = {
    "opcion-1-balon": ("Balón monograma", opcion_1),
    "opcion-2-conversion": ("Conversión (palos en H)", opcion_2),
    "opcion-3-a-balon": ("A-balón", opcion_3),
    "opcion-4-sello": ("Sello circular", opcion_4),
}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for nombre, (titulo, fn) in OPCIONES.items():
        # color: verde marca + blanco, pensado para fondo pizarra (fondo transparente)
        (OUT / f"{nombre}.svg").write_text(svg(fn(C["verdeMarca"], C["blanco"], C["pizarra"]), f"FA · {titulo}"))
        # una tinta: todo pizarra profundo sobre claro (el 'hueco' se deja en blanco)
        (OUT / f"{nombre}-mono.svg").write_text(svg(fn(C["pizarraProfundo"], C["pizarraProfundo"], "#FFFFFF"), f"FA · {titulo} (una tinta)"))
    print("OK ->", OUT)
