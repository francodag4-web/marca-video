"""Propuestas de logo (ronda 4): rendimiento / progresión que inspire confianza, estilo mixto.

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
# Ronda 4: transmitir confianza. Trazo de grosor uniforme con terminaciones redondeadas,
# formas simétricas sobre una base estable, aire alrededor y el verde solo como acento.
# (Formas redondeadas -> cercanía; angulosas -> agresividad: Jiang et al., 2016, J. Consumer Research.)

def trazo(d, col, sw):
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'


def F_A(x, B, H, sw, col, sep=None):
    """F y A de trazo redondeado. La A es un arco (sin vértice puntiagudo)."""
    sep = sep or H * 0.30
    top = B - H
    wf = H * 0.46
    f = trazo(f"M {x} {B} L {x} {top} L {x+wf} {top} M {x} {top+H*0.46} L {x+wf*0.82} {top+H*0.46}", col, sw)
    ax = x + wf + sep
    wa = H * 0.62
    r = wa / 2
    a = trazo(f"M {ax} {B} L {ax} {top+r} A {r} {r} 0 0 1 {ax+wa} {top+r} L {ax+wa} {B} "
              f"M {ax} {top+H*0.60} L {ax+wa} {top+H*0.60}", col, sw)
    return f + a, ax + wa


def sim_enlace(v, b, f):
    """Enlace: la F y la A comparten sus trazos (brazo superior = arco de la A, brazo medio = travesaño).
    Idea: acompañamiento, una sola línea continua entre entrenador y deportista."""
    sw, B, H = 72, 740, 440
    top = B - H
    x, ax, wa = 240, 500, 280
    r = wa / 2
    d = (f"M {x} {B} L {x} {top} L {ax+r} {top} A {r} {r} 0 0 1 {ax+wa} {top+r} L {ax+wa} {B} "
         f"M {ax} {B} L {ax} {top+r} A {r} {r} 0 0 1 {ax+r} {top}")
    s = trazo(d, b, sw)
    s += trazo(f"M {x} {top+H*0.48} L {x+130} {top+H*0.48}", b, sw)          # brazo medio de la F
    s += trazo(f"M {ax} {top+H*0.62} L {ax+wa} {top+H*0.62}", b, sw)         # travesaño de la A
    s += f'<circle cx="{ax+wa}" cy="{top-6-sw}" r="{sw*0.55}" fill="{v}"/>'   # punto verde: el siguiente paso
    return s


def sim_sello(v, b, f):
    """Sello: cuadrado de esquinas muy suaves (credencial, profesional) con FA y tres puntos que suben."""
    s = (f'<rect x="150" y="150" width="700" height="700" rx="190" fill="none" stroke="{b}" stroke-width="30"/>')
    letras, fin = F_A(318, 600, 260, 52, b, sep=72)
    s += letras
    for i, h in enumerate([34, 58, 82]):
        s += f'<rect x="{438 + i*48}" y="{745 - h}" width="28" height="{h}" rx="14" fill="{v}"/>'
    return s


def sim_progreso(v, b, f):
    """Barra de progreso: FA sobre una pista redondeada con el tramo recorrido en verde."""
    letras, fin = F_A(285, 600, 330, 64, b, sep=95)
    pista = trazo("M 285 720 L 715 720", b, 30).replace('stroke-linecap', 'stroke-opacity="0.28" stroke-linecap')
    tramo = trazo("M 285 720 L 590 720", v, 30)
    return letras + pista + tramo


OPCIONES = {
    "opcion-1-enlace": ("Enlace", sim_enlace, "PREPARADOR FÍSICO · RENDIMIENTO Y RUGBY"),
    "opcion-2-sello": ("Sello", sim_sello, "ENTRENA CON CRITERIO"),
    "opcion-3-progreso": ("Barra de progreso", sim_progreso, "TU PROGRESO, CON MÉTODO"),
}


def horizontal(fn, lema, v, b, f, nombre_col, lema_col):
    """Símbolo a la izquierda, nombre (Inter 400, espaciado) y lema debajo. Lienzo ancho x 800."""
    simb = f'<g transform="translate(40 40) scale(0.72)">{fn(v, b, f)}</g>'
    n, wn = texto(NOMBRE, 820, 400, 112, nombre_col, peso=400, track=0.24)
    l, wl = texto(lema, 824, 548, 46, lema_col, peso=500, track=0.30)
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
