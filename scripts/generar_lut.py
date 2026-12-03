"""Genera la LUT de marca 'verde pizarra' (.cube, 33 puntos).

Estilo extraído de los posts recientes de @francoalderete.pf:
sombras verde-azuladas oscuras, saturación contenida, luces limpias.
Ajustes suaves para que no parezca un filtro (Rec.709, sin tocar tonos de piel en exceso).
Uso: python3 scripts/generar_lut.py [intensidad 0-1] > marca/luts/verde-pizarra.cube
"""
import sys, colorsys

N = 33
k = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
SOMBRA = (0x13 / 255, 0x21 / 255, 0x1F / 255)   # #13211F
LUZ = (1.0, 0.99, 0.97)                          # luces ligeramente cálidas (piel natural)

def grade(r, g, b):
    # 1) contraste suave en S (protege negros y blancos)
    def s(x): return x + 0.10 * k * (x - 0.5) * (1 - abs(2 * x - 1))
    r, g, b = s(r), s(g), s(b)
    # 2) bajar saturación 12 % salvo tonos de piel (matiz 0.0-0.12)
    h, l, sat = colorsys.rgb_to_hls(r, g, b)
    piel = 0.0 <= h <= 0.12
    sat *= 1 - (0.05 if piel else 0.12) * k
    # 3) empujar verdes/cianes hacia el verde de marca
    if 0.20 <= h <= 0.55:
        h += (0.40 - h) * 0.15 * k
    r, g, b = colorsys.hls_to_rgb(h, l, sat)
    # 4) split-toning: sombras -> verde pizarra, luces -> blanco limpio
    lum = 0.2126 * r + 0.7152 * g + 0.0722 * b
    ws = max(0.0, 1 - lum / 0.45) * 0.22 * k
    wl = max(0.0, (lum - 0.7) / 0.3) * 0.08 * k
    r = r * (1 - ws) + SOMBRA[0] * ws + (LUZ[0] - r) * wl
    g = g * (1 - ws) + SOMBRA[1] * ws + (LUZ[1] - g) * wl
    b = b * (1 - ws) + SOMBRA[2] * ws + (LUZ[2] - b) * wl
    return [min(1.0, max(0.0, v)) for v in (r, g, b)]

print('TITLE "Franco Alderete - Verde Pizarra"')
print(f"LUT_3D_SIZE {N}")
for bi in range(N):
    for gi in range(N):
        for ri in range(N):
            print("%.6f %.6f %.6f" % tuple(grade(ri / (N - 1), gi / (N - 1), bi / (N - 1))))
