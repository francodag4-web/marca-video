"""Propuestas de logo FA (ronda 2): conceptos de entrenamiento, letras geométricas propias.

Las letras se dibujan con formas (no con una fuente) para un acabado moderno y para que
el SVG no dependa de nada instalado. Colores desde marca/colores.json.
Uso: python3 scripts/generar_logos.py  ->  marca/logo-propuestas/<opcion>.svg y <opcion>-mono.svg
"""
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
C = json.loads((RAIZ / "marca/colores.json").read_text())
OUT = RAIZ / "marca/logo-propuestas"


def F(x, top, H, w, col, brazo=None):
    """F geométrica: fuste + brazo superior + brazo medio (más corto)."""
    brazo = brazo or H * 0.62
    return (f'<rect x="{x}" y="{top}" width="{w}" height="{H}" fill="{col}"/>'
            f'<rect x="{x}" y="{top}" width="{brazo}" height="{w}" fill="{col}"/>'
            f'<rect x="{x}" y="{top + H*0.44}" width="{brazo*0.82}" height="{w*0.92}" fill="{col}"/>')


def A(cx, top, H, w, col, travesano=True, ancho=None):
    """A geométrica de vértice plano y piernas de grosor uniforme. Devuelve (svg, y_travesaño)."""
    ancho = ancho or H * 0.80
    base = top + H
    ap = w * 0.62                                   # medio ancho del vértice plano
    k = (ancho / 2 - ap) / H                        # inclinación de la pierna (dx por dy)
    dxh = w * (1 + k * k) ** 0.5                    # grosor perpendicular -> desplazamiento horizontal
    y_in = top + (dxh - ap) / k                     # vértice del hueco interior
    ext = f"M {cx-ancho/2} {base} L {cx-ap} {top} L {cx+ap} {top} L {cx+ancho/2} {base} Z"
    inn = f"M {cx-ancho/2+dxh} {base} L {cx} {y_in} L {cx+ancho/2-dxh} {base} Z"
    yt = base - H * 0.30
    s = f'<path d="{ext} {inn}" fill="{col}" fill-rule="evenodd"/>'
    if travesano:
        xl = cx - ap - k * (yt - top)               # borde exterior de la pierna a esa altura
        s += f'<rect x="{xl}" y="{yt - w*0.42}" width="{2*(cx-xl)}" height="{w*0.84}" fill="{col}"/>'
    return s, yt, k, ap, ancho


def FA(cx_total, top, H, w, col, gap=None, travesano=True):
    """F + A centradas en cx_total, con el espacio justo (la A se mete bajo los brazos de la F)."""
    gap = gap if gap is not None else w * 0.6
    brazo = H * 0.60
    ancho = H * 0.80
    ap = w * 0.62
    k = (ancho / 2 - ap) / H
    # posición de la A respecto a x=0 de la F: que no choque con el brazo superior ni con el medio
    cx_rel = max(brazo + gap + ap + k * w, brazo * 0.82 + gap + ap + k * (H * 0.44 + w * 0.92))
    total = cx_rel + ancho / 2                      # ancho del conjunto
    x0 = cx_total - total / 2
    a = A(x0 + cx_rel, top, H, w, col, travesano)
    return F(x0, top, H, w, col, brazo), a, x0, x0 + cx_rel


def svg(cuerpo, titulo):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" width="1000" height="1000">'
            f'<title>{titulo}</title>{cuerpo}</svg>')


def op_barra(v, b, f):
    """Barra olímpica: la barra (verde) es el travesaño de la A y atraviesa el monograma."""
    H, w, top = 400, 88, 300
    f_svg, (a_svg, yt, *_), x0, cxa = FA(500, top, H, w, b, travesano=False)
    s = f_svg + a_svg
    s += f'<rect x="130" y="{yt-24-7}" width="740" height="{48+14}" rx="12" fill="{f}"/>'   # aire alrededor de la barra
    s += f'<rect x="130" y="{yt-24}" width="740" height="48" rx="10" fill="{v}"/>'
    for sx in (1, -1):
        s += f'<rect x="{500 + sx*335 - 22}" y="{yt-135}" width="44" height="270" rx="14" fill="{v}"/>'
        s += f'<rect x="{500 + sx*390 - 16}" y="{yt-92}" width="32" height="184" rx="12" fill="{v}"/>'
    return s


def op_progresion(v, b, f):
    """Progresión: la A sin travesaño es una flecha hacia arriba; debajo, la escalera de cargas."""
    H, w, top = 420, 88, 240
    f_svg, (a_svg, *_), x0, cxa = FA(500, top, H, w, b, travesano=False)
    y0 = top + H + 95
    xs = [x0, x0 + 130, x0 + 260, x0 + 390, cxa + 165]
    pts = [(xs[0], y0+45), (xs[1], y0+45), (xs[1], y0+15), (xs[2], y0+15), (xs[2], y0-15), (xs[3], y0-15), (xs[3], y0-45), (xs[4], y0-45)]
    d = "M " + " L ".join(f"{x:.0f} {y:.0f}" for x, y in pts)
    return (f_svg + a_svg + f'<path d="{d}" fill="none" stroke="{v}" stroke-width="28" stroke-linejoin="round" stroke-linecap="round"/>'
            + f'<circle cx="{xs[4]:.0f}" cy="{y0-45}" r="28" fill="{v}"/>')


def op_kettlebell(v, b, f):
    """Kettlebell: silueta verde con FA calada en pizarra."""
    s = (f'<path d="M 330 430 L 330 300 Q 330 160 500 160 Q 670 160 670 300 L 670 430 L 590 430 L 590 310 '
         f'Q 590 240 500 240 Q 410 240 410 310 L 410 430 Z" fill="{v}"/>')
    s += f'<circle cx="500" cy="615" r="290" fill="{v}"/>'
    f_svg, (a_svg, *_), *_ = FA(500, 500, 250, 58, f)
    return s + f_svg + a_svg


def op_sprint(v, b, f):
    """Sprint: monograma inclinado con líneas de velocidad; travesaño de la A en verde."""
    H, w, top = 420, 88, 290
    f_svg, (a_svg, yt, k, ap, ancho), x0, cxa = FA(540, top, H, w, b, travesano=False)
    xl = cxa - ap - k * (yt - top)
    tr = f'<rect x="{xl}" y="{yt-w*0.42}" width="{2*(cxa-xl)}" height="{w*0.84}" fill="{v}"/>'
    lineas = "".join(f'<rect x="{x0 - 40 - l}" y="{y}" width="{l}" height="32" rx="16" fill="{v}"/>'
                     for y, l in [(top + 10, 150), (top + H*0.44 + 8, 110), (top + H*0.80, 70)])
    return f'<g transform="translate(75 0) skewX(-12)">{lineas}{f_svg}{a_svg}{tr}</g>'


OPCIONES = {
    "opcion-1-barra": ("Barra", op_barra),
    "opcion-2-progresion": ("Progresión", op_progresion),
    "opcion-3-kettlebell": ("Kettlebell", op_kettlebell),
    "opcion-4-sprint": ("Sprint", op_sprint),
}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for nombre, (titulo, fn) in OPCIONES.items():
        (OUT / f"{nombre}.svg").write_text(svg(fn(C["verdeMarca"], C["blanco"], C["pizarra"]), f"FA · {titulo}"))
        (OUT / f"{nombre}-mono.svg").write_text(svg(fn(C["pizarraProfundo"], C["pizarraProfundo"], "#FFFFFF"), f"FA · {titulo} (una tinta)"))
    print("OK ->", OUT)
