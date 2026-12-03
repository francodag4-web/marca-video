"""Logos definitivos de Franco Alderete (dic-2026), elegidos por Franco y redibujados en vector.

  01 principal  FA + punto verde + barra de progreso | FRANCO ALDERETE | lema   (documentos, web, clubes)
  02 rugby      FA + balón + punto verde, lema debajo                          (contenido y colaboraciones de rugby)
  02 sello      círculo crema con FA + barra de progreso                       (foto de perfil, marca de agua)
  03 progreso   barra de progreso grande + sello + lema                        (cierre de vídeos, portadas, banners)

Letras del símbolo: trazo redondeado propio. Nombre y lemas: Poppins (OFL). Todo el texto va en trazos.
Uso: python3 scripts/generar_logos.py  ->  marca/logos/*.svg
"""
import json
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen

RAIZ = Path(__file__).resolve().parent.parent
C = json.loads((RAIZ / "marca/colores.json").read_text())
OUT = RAIZ / "marca/logos"
NOMBRE = "FRANCO ALDERETE"
LEMA_PRINCIPAL = "PREPARADOR FÍSICO · RENDIMIENTO Y RUGBY"
LEMA_RUGBY = "TU PROGRESO, CON MÉTODO"
LEMA_SELLO = "ENTRENA CON CRITERIO"
_F = {}


def fuente(archivo):
    if archivo not in _F:
        f = TTFont(RAIZ / "marca/fuentes" / archivo)
        _F[archivo] = (f.getGlyphSet(), f.getBestCmap(), f["OS/2"].sCapHeight)
    return _F[archivo]


def ancho_texto(t, alto, archivo, track):
    gs, cmap, cap = fuente(archivo)
    s = alto / cap
    return sum(gs[cmap[ord(ch)]].width * s for ch in t) + track * alto * (len(t) - 1)


def texto(t, x, base, alto, color, archivo="Poppins-SemiBold.ttf", track=0.06, centro=False):
    """Texto en trazos. alto = altura de mayúscula en px. Devuelve (svg, ancho)."""
    gs, cmap, cap = fuente(archivo)
    s = alto / cap
    w = ancho_texto(t, alto, archivo, track)
    cx = x - w / 2 if centro else x
    out = []
    for ch in t:
        g = cmap[ord(ch)]
        pen = SVGPathPen(gs); gs[g].draw(pen)
        if pen.getCommands():
            out.append(f'<path d="{pen.getCommands()}" transform="translate({cx:.1f},{base:.1f}) scale({s:.4f},{-s:.4f})" fill="{color}"/>')
        cx += gs[g].width * s + track * alto
    return "".join(out), w


def trazo(d, col, sw, op=1):
    return (f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-opacity="{op}" '
            f'stroke-linecap="round" stroke-linejoin="round"/>')


# ---------- piezas ----------

def fa(x, B, H, col):
    """FA de trazo redondeado (A en arco). Devuelve (svg, x_final)."""
    sw = H * 0.19
    top = B - H
    wf = H * 0.50
    f = trazo(f"M {x} {B} L {x} {top} L {x+wf} {top} M {x} {top+H*0.47} L {x+wf*0.84} {top+H*0.47}", col, sw)
    ax = x + wf + H * 0.27
    wa = H * 0.62
    r = wa / 2
    a = trazo(f"M {ax} {B} L {ax} {top+r} A {r} {r} 0 0 1 {ax+wa} {top+r} L {ax+wa} {B} "
              f"M {ax} {top+H*0.62} L {ax+wa} {top+H*0.62}", col, sw)
    return f + a, ax + wa


def barra(x0, x1, y, grosor, col_lleno, col_pista, op_pista=1, lleno=0.72):
    return (trazo(f"M {x0} {y} L {x1} {y}", col_pista, grosor, op_pista)
            + trazo(f"M {x0} {y} L {x0 + (x1-x0)*lleno} {y}", col_lleno, grosor))


def simbolo(x, B, H, letras, punto, lleno, pista, op_pista=1, con_barra=True):
    """FA + punto (el siguiente paso) + barra de progreso debajo."""
    s, xf = fa(x, B, H, letras)
    sw = H * 0.19
    s += f'<circle cx="{xf + sw*0.35}" cy="{B - H - sw*1.25}" r="{sw*0.55}" fill="{punto}"/>'
    if con_barra:
        s += barra(x - sw*0.2, xf + sw*0.2, B + H*0.36, H*0.075, lleno, pista, op_pista)
    return s, xf


def balon(x, top, alto, col):
    """Balón ORIGINAL de Franco (marca/logos/balon.svg, vectorizado de su imagen): se escala, no se redibuja."""
    import re
    src = (RAIZ / "marca/logos/balon.svg").read_text()
    vw, vh = map(float, re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', src).groups())
    d = re.search(r' d="([^"]+)"', src).group(1)
    k = alto / vh
    return (f'<path d="{d}" fill="{col}" fill-rule="evenodd" transform="translate({x:.1f} {top:.1f}) scale({k:.5f})"/>',
            vw * k)


def svg(cuerpo, titulo, w, h, fondo=None):
    bg = f'<rect width="{w:.0f}" height="{h:.0f}" fill="{fondo}"/>' if fondo else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}">'
            f'<title>{titulo}</title>{bg}{cuerpo}</svg>')


# ---------- variantes de color ----------
# claro: sobre crema/blanco · oscuro: sobre pizarra/vídeo · mono: una tinta (sellos, bordado, fotocopia)
TEMAS = {
    "claro":  dict(letras=C["pizarraProfundo"], punto=C["verdeBosque"], lleno=C["verdeMedio"], pista=C["pizarraProfundo"], op=0.45, lema=C["pizarraProfundo"]),
    "oscuro": dict(letras=C["crema"], punto=C["verdeMarca"], lleno=C["verdeMarca"], pista=C["crema"], op=0.30, lema=C["menta"]),
    "mono":   dict(letras=C["pizarraProfundo"], punto=C["pizarraProfundo"], lleno=C["pizarraProfundo"], pista=C["pizarraProfundo"], op=0.30, lema=C["pizarraProfundo"]),
}


def principal(t):
    H = 300
    s, xf = simbolo(60, 60 + 60 + H, H, t["letras"], t["punto"], t["lleno"], t["pista"], t["op"])
    xt = xf + 150
    n, wn = texto(NOMBRE, xt, 300, 108, t["letras"], "Poppins-SemiBold.ttf", 0.10)
    l, wl = texto(LEMA_PRINCIPAL, xt + 4, 420, 44, t["lema"], "Poppins-Medium.ttf", 0.12)
    return s + n + l, xt + max(wn, wl) + 60, 560


def rugby(t):
    H = 300
    s, xf = fa(120, 420, H, t["letras"])
    sw = H * 0.19
    alto_b = H * 1.02
    bal, wb = balon(xf + sw * 1.25, 420 - alto_b + 6, alto_b, t["letras"])
    s += bal
    s += f'<circle cx="{xf + sw*1.25 + wb*0.22}" cy="{420 - H - sw*0.55}" r="{sw*0.5}" fill="{t["punto"]}"/>'   # el punto sustituye a la estrella
    w = xf + sw * 1.25 + wb + 120
    l1, _ = texto("TU PROGRESO,", w / 2, 540, 40, t["lema"], "Poppins-Medium.ttf", 0.10, centro=True)
    l2, _ = texto("CON MÉTODO", w / 2, 610, 40, t["lema"], "Poppins-Medium.ttf", 0.10, centro=True)
    return s + l1 + l2, w, 660


def sello(t, con_lema=False):
    """Círculo crema con FA + barra. Pensado como foto de perfil (se ve igual sobre cualquier fondo)."""
    fondo = C["crema"] if t is not TEMAS["mono"] else "none"
    borde = "" if fondo != "none" else f' stroke="{C["pizarraProfundo"]}" stroke-width="24"'
    s = f'<circle cx="500" cy="500" r="480" fill="{fondo}"{borde}/>'
    H = 300
    sw = H * 0.19
    # caja real del bloque FA + barra (los trazos redondeados sobresalen sw/2):
    #   horizontal: de x - sw/2 a x + 1.39H + sw/2      vertical: de (B - H - sw/2) a (B + 0.36H + 0.0375H)
    ancho = 1.39 * H + sw
    alto = H + sw / 2 + 0.36 * H + 0.0375 * H
    x = 500 - ancho / 2 + sw / 2
    B = 500 - alto / 2 + sw / 2 + H
    c = TEMAS["mono"] if t is TEMAS["mono"] else TEMAS["claro"]
    sim, _ = simbolo(x, B, H, c["letras"], c["punto"], c["lleno"], c["pista"], c["op"])
    s += sim
    h = 1000
    if con_lema:
        l, _ = texto(LEMA_SELLO, 500, 1120, 50, t["lema"], "Poppins-Medium.ttf", 0.12, centro=True)
        s += l
        h = 1180
    return s, 1000, h


def progreso(t):
    """Barra grande + sello + lema (sustituye al icono de gráfico)."""
    s = barra(80, 1380, 160, 120, t["lleno"], t["pista"], t["op"], lleno=0.86)
    sel, _, _ = sello(t)
    s += f'<g transform="translate(1470 30) scale(0.26)">{sel}</g>'
    l, _ = texto(LEMA_RUGBY, 730, 400, 64, t["letras"], "Poppins-Medium.ttf", 0.10, centro=True)
    return s + l, 1760, 470


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for tema, t in TEMAS.items():
        for nombre, fn in (("01-principal", principal), ("02-rugby", rugby), ("03-progreso", progreso)):
            cuerpo, w, h = fn(t)
            (OUT / f"{nombre}-{tema}.svg").write_text(svg(cuerpo, f"Franco Alderete · {nombre} ({tema})", w, h))
    for tema in ("claro", "mono"):
        cuerpo, w, h = sello(TEMAS[tema])
        (OUT / f"02-sello{'' if tema == 'claro' else '-mono'}.svg").write_text(svg(cuerpo, "Franco Alderete · sello", w, h))
    for tema in ("claro", "oscuro"):
        cuerpo, w, h = sello(TEMAS[tema], con_lema=True)
        (OUT / f"02-sello-lema-{tema}.svg").write_text(svg(cuerpo, "Franco Alderete · sello con lema", w, h))
    print("OK ->", OUT, len(list(OUT.glob('*.svg'))), "archivos")
