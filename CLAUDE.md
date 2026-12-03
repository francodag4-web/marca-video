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

Paleta y fuentes confirmadas por Franco. Los valores salen de `marca/colores.json`.

**Tipografía** (`marca/fuentes/`, licencia OFL):
- Titulares: **Bebas Neue**, mayúsculas, interlineado 0,92. Palabras clave entre `*asteriscos*` → menta.
- Textos, kicker y subtítulos: **Inter** (kicker 700 con espaciado; subtítulo 400; subtítulos de vídeo 800).

**Fórmula de post/portada** (ver `plantillas/src/Portada.tsx`):
`KICKER · SERIE` → titular con pregunta/tensión → frase corta → pie `@francoalderete.pf` + `Desliza →`.
Series en uso: «Esto o aquello · NN», «Rugby · …», testimonios en primera persona. Subtítulo típico: «Mi respuesta, y cuándo cambiaría de idea.»

## Vídeo
- Formatos: reel 1080×1920 (9:16), feed 1080×1350 (4:5), horizontal 1920×1080.
- **Color**: LUT `marca/luts/verde-pizarra-suave.cube` por defecto; `verde-pizarra.cube` para gimnasio/noche.
  Nunca filtros extra encima. Piel natural por encima de todo.
- **Audio**: −14 LUFS integrados, pico −1 dBTP (dos pasadas, EBU R128). Música siempre por debajo de la voz (−18 a −22 dB respecto a voz), con licencia.
- **Ritmo**: quitar silencios con margen de 0,25 s (no cortar respiraciones: si suena robótico, subir a 0,35 s).
  Gancho en los primeros 2–3 s con titular en pantalla. Cierre de 2,5 s con logo, @ y CTA.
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
python3 scripts/crear_reel.py brutos/video.mp4 --kicker "Rugby · El día antes" \
  --titular "¿Pesas el día antes del partido? *Sí, así.*" --subtitulo "Mi respuesta, y cuándo cambiaría de idea."
```
1. `scripts/procesar.py`: auto-editor (silencios) → reencuadre → LUT → loudnorm.
2. `scripts/subtitular.py`: faster-whisper (es) → `.srt` + bloques para Remotion.
3. `plantillas/` (Remotion): gancho + subtítulos + cierre → `salidas/<nombre>-reel.mp4`.
Portadas: editar `defaultProps` de `Portada` o `npm run portada -- --props=...` desde `plantillas/`.
En la nube: `export REMOTION_CHROME=$(ls -d /opt/pw-browsers/chromium_headless_shell-*/*/chrome-headless-shell | head -1)`.
Los vídeos en bruto van en `brutos/` (ignorado por git) o se pasan por Drive; nunca se suben al repo.

## Pendiente
- Logo nuevo en proceso (crear/editar con la paleta). Cuando exista: PNG transparente o SVG → `marca/logo.png`; mientras tanto el cierre usa un círculo «FA».
- Enlaces de referencia en `referencias/README.md`.
- Probar subtítulos (faster-whisper) con un vídeo real con voz y ajustar el margen de cortes a su forma de hablar.
