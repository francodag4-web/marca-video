"""Propuestas de logo (ronda 3): rendimiento / progresión, estilo mixto.

- Símbolo sólido (letras geométricas propias) + nombre en Inter fina y espaciada + lema.
- Pensado para foto de perfil, documentos/web y para ir junto a escudos de clubes.
- Evita a propósito: círculos contenedores, palos en H, símbolos poligonales y barras separadoras.
Todo se exporta con el texto convertido a trazos (no depende de fuentes instaladas).

Uso: python3 scripts/generar_logos.py
Salida (marca/logo-propuestas/): <opcion>-simbolo.svg, <opcion>-horizontal.svg, <opcion>-horizontal-mono.svg
"""
import json
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen

RAIZ = Path(__file__).resolve().parent.parent
C = json.loads((RAIZ / "marca/colores.json").read_text())
OUT = RAIZ / "marca/logo-propuestas"
NOMBRE = "FRANCO ALDERETE"
_F = {}


def fuente(peso):
    if peso not in _F:
        f = instancer.instantiateVariableFont(TTFont(RAIZ / "marca/fuentes/Inter-Variable.ttf"), {"wght": peso, "opsz": 32})
        _F[peso] = (f.getGlyphSet(), f.getBestCmap(), f["OS/2"].sCapHeight)
    return _F[peso]


def texto(t, x, base, alto, color, peso=300, track=0.0):
    """Texto en trazos, alineado a la izquierda en x. track = espaciado en fracción del alto. Devuelve (svg, ancho)."""
    gs, cmap, cap = fuente(peso)
    s = alto / cap
    out, cx = [], x
    for ch in t:
        g = cmap[ord(ch)]
        pen = SVGPathPen(gs); gs[g].draw(pen)
        if pen.getCommands():
            out.append(f'<path d="{pen.getCommands()}" transform="translate({cx:.1f},{base:.1f}) scale({s:.4f},{-s:.4f})" fill="{color}"/>')
        cx += gs[g].width * s + track * alto
    return "".join(out), cx - x - track * alto


# ---------- símbolos (cuadrado 1000x1000) ----------

def r(x, y, w, h, c, rx=0):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{c}"/>'


def sim_vector(v, b, f):
    """Vector: F + Λ. El trazo izquierdo de la A sale de la base y sigue subiendo
    más allá del vértice hasta una punta de flecha: la línea de progreso."""
    w, H, B = 96, 460, 760
    top = B - H
    s = r(170, top, w, H, b) + r(170, top, 250, w, b) + r(170, top + H * 0.44, 205, w * 0.9, b)
    # pierna derecha de la A
    ax, ay = 600, top                      # vértice
    s += f'<path d="M {ax-40} {ay} L {ax+48} {ay} L {ax+200} {B} L {ax+104} {B} Z" fill="{b}"/>'
    # trazo de progreso: base -> vértice -> continúa (verde) con punta
    x0 = 420
    dx, dy = ax - x0, B - ay               # dirección
    L = (dx * dx + dy * dy) ** 0.5
    ux, uy = dx / L, -dy / L
    nx, ny = -uy, ux                       # normal
    hw = w / 2
    def p(x, y): return f"{x:.1f} {y:.1f}"
    x1, y1 = x0 + ux * (L * 1.0), B + uy * (L * 1.0)        # vértice
    x2, y2 = x0 + ux * (L * 1.28), B + uy * (L * 1.28)      # fin del cuerpo verde
    xt, yt = x0 + ux * (L * 1.5), B + uy * (L * 1.5)        # punta
    xs, ys = x0 - ux * 150, B - uy * 150                     # arranca bajo la base: el recorte la deja plana
    blanco = f'<path d="M {p(xs-nx*hw, ys-ny*hw)} L {p(x1-nx*hw, y1-ny*hw)} L {p(x1+nx*hw, y1+ny*hw)} L {p(xs+nx*hw, ys+ny*hw)} Z" fill="{b}"/>'
    verde = (f'<path d="M {p(x1-nx*hw, y1-ny*hw)} L {p(x2-nx*hw, y2-ny*hw)} L {p(x2-nx*hw*2.1, y2-ny*hw*2.1)} L {p(xt, yt)} '
             f'L {p(x2+nx*hw*2.1, y2+ny*hw*2.1)} L {p(x2+nx*hw, y2+ny*hw)} L {p(x1+nx*hw, y1+ny*hw)} Z" fill="{v}"/>')
    # corte limpio de la base
    # todo cortado a ras de la línea base (la pierna diagonal no asoma por debajo)
    return (f'<defs><clipPath id="base"><rect x="0" y="0" width="1000" height="{B}"/></clipPath></defs>'
            f'<g clip-path="url(#base)">{s}{blanco}{verde}</g>')


def sim_escalones(v, b, f):
    """Escalones: bloque, F y A crecen de altura sobre la misma base: progresión en tres pasos."""
    w, B = 92, 780
    s = r(150, B - 170, w, 170, v)                         # paso 1 (verde): el punto de partida
    hF = 380
    s += r(300, B - hF, w, hF, b) + r(300, B - hF, 210, w, b) + r(300, B - hF + hF * 0.44, 170, w * 0.9, b)
    hA, xa, wa = 590, 560, 290                             # A cuadrada, la más alta
    s += r(xa, B - hA, w, hA, b) + r(xa + wa - w, B - hA, w, hA, b) + r(xa, B - hA, wa, w, b)
    s += r(xa, B - hA * 0.48, wa, w * 0.9, v)              # travesaño en verde: el siguiente escalón
    return s


def sim_corte(v, b, f):
    """Corte ascendente: bloque de esquinas suaves partido por una diagonal que sube;
    FA calado. La parte baja en verde, la alta en pizarra clara."""
    s = (f'<defs><clipPath id="cl"><rect x="110" y="110" width="780" height="780" rx="90"/></clipPath></defs>'
         f'<g clip-path="url(#cl)"><rect x="0" y="0" width="1000" height="1000" fill="{b}"/>'
         f'<path d="M 0 1000 L 0 760 L 1000 360 L 1000 1000 Z" fill="{v}"/>'
         f'<path d="M 0 760 L 1000 360" stroke="{f}" stroke-width="16"/></g>')
    w, H, B = 88, 400, 700
    top = B - H
    s += r(260, top, w, H, f) + r(260, top, 220, w, f) + r(260, top + H * 0.44, 180, w * 0.9, f)
    # A de vértice plano
    cx, ap, an = 640, 52, 330
    s += (f'<path d="M {cx-an/2} {B} L {cx-ap} {top} L {cx+ap} {top} L {cx+an/2} {B} Z '
          f'M {cx-an/2+100} {B} L {cx} {top+150} L {cx+an/2-100} {B} Z" fill="{f}" fill-rule="evenodd"/>')
    s += r(cx - 95, B - 125, 190, 76, f)
    return s


OPCIONES = {
    "opcion-1-vector": ("Vector", sim_vector, "RENDIMIENTO CON MÉTODO"),
    "opcion-2-escalones": ("Escalones", sim_escalones, "PREPARADOR FÍSICO · RUGBY"),
    "opcion-3-corte": ("Corte ascendente", sim_corte, "MÁS FUERTE CADA BLOQUE"),
}


def horizontal(fn, lema, v, b, f, nombre_col, lema_col):
    """Símbolo a la izquierda, nombre fino espaciado y lema debajo. Lienzo 2600x800."""
    simb = f'<g transform="translate(40 40) scale(0.72)">{fn(v, b, f)}</g>'
    n, wn = texto(NOMBRE, 820, 400, 120, nombre_col, peso=300, track=0.32)
    l, wl = texto(lema, 824, 560, 52, lema_col, peso=600, track=0.42)
    ancho = 820 + max(wn, wl) + 60
    return ancho, simb + n + l


def svg(cuerpo, titulo, w=1000, h=1000):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h}" width="{w:.0f}" height="{h}">'
            f'<title>{titulo}</title>{cuerpo}</svg>')


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for nombre, (titulo, fn, lema) in OPCIONES.items():
        V, Bc, P, PP = C["verdeMarca"], C["blanco"], C["pizarra"], C["pizarraProfundo"]
        (OUT / f"{nombre}-simbolo.svg").write_text(svg(fn(V, Bc, P), f"FA · {titulo}"))
        w, cuerpo = horizontal(fn, lema, V, Bc, P, Bc, C["menta"])
        (OUT / f"{nombre}-horizontal.svg").write_text(svg(cuerpo, f"Franco Alderete · {titulo}", w, 800))
        w, cuerpo = horizontal(fn, lema, PP, PP, "#FFFFFF", PP, PP)
        (OUT / f"{nombre}-horizontal-mono.svg").write_text(svg(cuerpo, f"Franco Alderete · {titulo} (una tinta)", w, 800))
    print("OK ->", OUT)
