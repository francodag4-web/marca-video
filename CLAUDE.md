# Marca de vídeo · Franco Alderete (@francoalderete.pf)

Preparador físico online/presencial, especializado en rugby (S&C, readaptación).
Este repo es la memoria de la marca: **todo vídeo o portada sigue estas reglas**. Si algo choca con ellas, pregunta antes.

## Identidad visual (estilo actual, dic-2026)
La evolución del perfil va hacia un estilo **oscuro, sobrio y editorial**: foto real desaturada con velo verde pizarra,
titular grande en mayúsculas, palabras clave en menta. El estilo antiguo (verdes saturados, fuentes mezcladas,
tipografías con serif o caligráficas) **no se usa**.

| Rol | HEX | Uso |
|---|---|---|
| Verde marca | `#7EE56E` | Logo, iconos, detalles puntuales (nunca como fondo grande) |
| Menta | `#BCECC8` | Palabras clave del titular, kicker, palabra activa en subtítulos, CTA |
| Pizarra | `#2B3B3A` | Fondos y velo sobre fotos |
| Pizarra profundo | `#13211F` | Degradado inferior, cierre, sombras de la LUT |
| Casi negro | `#0B1916` | Degradado superior en reels |
| Blanco | `#F7FAF9` | Titular y textos |
| Crema | `#F8F4E8` | Fondo claro (documentos, web, logo claro, sello) |
| Verde medio | `#72C356` | Barra de progreso sobre fondo claro |
| Verde bosque | `#2A722C` | Punto del logo sobre fondo claro |

Paleta y fuentes confirmadas por Franco. Los valores salen de `marca/colores.json`.

**Tipografía** (`marca/fuentes/`, licencia OFL):
- Titulares: **Bebas Neue**, mayúsculas, interlineado 0,92. Palabras clave entre `*asteriscos*` → menta.
- Textos, kicker y subtítulos: **Inter** (kicker 700 con espaciado; subtítulo 400; subtítulos de vídeo 800).
- Logo, nombre y lemas: **Poppins** (SemiBold 600 nombre, Medium 500 lemas), mayúsculas con espaciado.

## Logo (definitivo, elegido por Franco) · `marca/logos/`
Símbolo: **FA** de trazo redondeado (A en arco) + **punto verde** (el siguiente paso) + **barra de progreso** debajo.
Transmite confianza: formas redondeadas y estables, nada de puntas, flechas ni cortes agresivos.
| Pieza | Archivo | Uso |
|---|---|---|
| 01 Principal | `01-principal-{claro,oscuro,mono}.svg` | Documentos, web, firma, junto a escudos de clubes. Lema «Preparador físico · Rendimiento y rugby» |
| 02 Rugby | `02-rugby-{claro,oscuro,mono}.svg` | Contenido y colaboraciones de rugby. FA + balón ORIGINAL de Franco (`balon.svg`, vectorizado de `fuente-balon-original.png` con `scripts/vectorizar_balon.py`; no redibujar) + punto; lema «Tu progreso, con método» |
| 02 Sello | `02-sello.svg`, `02-sello-lema-*.svg` | Foto de perfil (`png/foto-perfil-1080.png`), marca de agua, cierre de vídeos. Lema «Entrena con criterio» |
| 03 Progreso | `03-progreso-*.svg` | Recurso gráfico: barra grande + sello + lema. En vídeo, la barra se llena en el cierre |
Reglas: el FA va centrado ópticamente en los círculos (letras + barra; el punto queda fuera del cálculo). No añadir estrellas ✦ ni iconos genéricos (gráficos, flechas); el punto verde es el único acento.
Claro sobre crema/blanco, oscuro sobre pizarra o vídeo, mono para una tinta. Se regeneran con `python3 scripts/generar_logos.py`.

**Fórmula de post/portada** (ver `plantillas/src/Portada.tsx`):
`KICKER · SERIE` → titular con pregunta/tensión → frase corta → pie `@francoalderete.pf` + `Desliza →`.
Series en uso: «Esto o aquello · NN», «Rugby · …», testimonios en primera persona. Subtítulo típico: «Mi respuesta, y cuándo cambiaría de idea.»

## Vídeo
- Formatos: reel 1080×1920 (9:16), feed 1080×1350 (4:5), horizontal 1920×1080.
- **Color**: LUT `marca/luts/verde-pizarra-suave.cube` por defecto; `verde-pizarra.cube` para gimnasio/noche.
  Nunca filtros extra encima. Piel natural por encima de todo.
- **Audio**: −14 LUFS integrados, pico −1 dBTP (dos pasadas, EBU R128). Música siempre por debajo de la voz (−18 a −22 dB respecto a voz), con licencia.
- **Ritmo**: quitar silencios con margen de 0,25 s (no cortar respiraciones: si suena robótico, subir a 0,35 s).
  Gancho en los primeros 2–3 s con titular en pantalla. Cierre de 2,5 s: sello, nombre, barra de progreso que se llena, lema y @.
- **Subtítulos**: bloques de 2–3 palabras, Inter 800 mayúsculas, palabra activa en menta, a ~70 % de altura
  (fuera de la zona de la interfaz de Instagram). Revisar siempre el texto de whisper.
- Transiciones: cortes secos. Como mucho fundido de 6–10 fotogramas. Nada de zooms/transiciones de plantilla.

## Que no se note la IA
- La IA solo **limpia y ordena** (cortes, subtítulos, color, audio). Nunca voces, caras ni gestos generados;
  B-roll solo grabado por Franco.
- Mantener imperfecciones naturales: respiraciones, pausas con intención, sonido ambiente bajo.
- Un único estilo de subtítulo, color y tipografía en todos los vídeos: la coherencia es lo que construye marca.
- Revisar ortografía y tildes (escribir «senior» sin tilde).

## Flujo (comprobado)
```bash
.venv/bin/python scripts/crear_reel.py brutos/video.mp4 --kicker "Rugby · El día antes" \
  --titular "¿Pesas el día antes del partido? *Sí, así.*" --subtitulo "Mi respuesta, y cuándo cambiaría de idea."
```
1. `scripts/procesar.py`: auto-editor (silencios) → reencuadre → LUT → loudnorm.
2. `scripts/subtitular.py`: faster-whisper (es) → `.srt` + bloques para Remotion.
3. `plantillas/` (Remotion): gancho + subtítulos + cierre → `salidas/<nombre>-reel.mp4`.
Portadas: editar `defaultProps` de `Portada` o `npm run portada -- --props=...` desde `plantillas/`.
Navegador de Remotion: se detecta solo (en la nube usa el Chromium preinstalado). Las dependencias se instalan solas al arrancar la sesión (script del entorno); a mano: `python3 -m venv .venv && .venv/bin/pip install -r scripts/requirements.txt` y `cd plantillas && npm ci`.
Los vídeos en bruto van en `brutos/` (ignorado por git) o se pasan por Drive; nunca se suben al repo.

## Pendiente
- Enlaces de referencia en `referencias/README.md`.
- Subtítulos comprobados con voz sintética en español (transcripción exacta, dic-2026). Falta un vídeo real de Franco para ajustar el margen de cortes a su forma de hablar.

### Recursos (B-roll) y ventanas emergentes
- Clip de recurso: `.venv/bin/python scripts/broll.py clip.mov nombre --desde 1.6 --hasta 4.6 --dura 1.5` (reencuadra 9:16, LUT, sin audio, ajusta velocidad) → `plantillas/public/broll/nombre.mp4`.
- En el `.props.json` del reel: `"insertos": [{"src": "broll/nombre.mp4", "ini": 22.7, "fin": 24.3, "etiqueta": "NÓRDICO"}]` (corte seco a pantalla completa, etiqueta verde arriba) y `"ventanas": [{"src": "ventanas/imagen.jpg", "ini": 10.3, "fin": 12.8, "etiqueta": "..."}]` (tarjeta emergente). Tiempos = segundos del vídeo procesado (los de los subtítulos).
- Ajustar los insertos al momento en que se nombra el ejercicio; usar la fase más visual (bajada del nórdico, bajada de la búlgara).
- Portada de reel (1080x1920, lo importante dentro de la zona 3:4 que se ve en la cuadrícula): `npx remotion still src/index.ts PortadaReel salida.jpg --props='{"kicker":"…","titular":"…\n*acento*","dato":"…","foto":"fotos/…jpg"}'` desde `plantillas/`. La foto: un fotograma del vídeo procesado, mirada a cámara y boca cerrada.
