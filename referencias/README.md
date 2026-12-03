# Referencias de estilo

## Del propio perfil (estilo a seguir)
Posts recientes que definen la dirección actual: oscuro, verde pizarra, titular Bebas en blanco + menta.
- «¿Quieres empezar a entrenar y no sabes por dónde?» (portada fijada, retrato con velo oscuro)
- «Hombro tocado. Fuera de forma. Así lo cuenta él.» (testimonio, foto de campo)
- Serie «Esto o aquello» 01–04 (máquinas vs pesos libres, fuerza máxima vs potencia, al fallo, tiempo controlado vs explosiva)
- «¿Pesas el día antes del partido? Sí, así.» / «¿Tus isquios aguantan un sprint?» (reels de ejercicio con titular)

## Del propio perfil (estilo a abandonar)
Verdes saturados a pantalla completa, fuentes mezcladas (serif, caligráfica, condensadas distintas), textos encima de la cara.
Ej.: «Lucha y carrera», «Bronco Test», «Entreno navideño», «Bandas elásticas».

## Externas (añadir 2–3 enlaces)
- 

## Análisis de 5 reels de referencia (dic-2026, medido con ffmpeg + faster-whisper)
Vídeos en `brutos/referencias/` (no se suben al repo).
| | Duración | Cortes /10 s | Voz | Ritmo de habla | Volumen |
|---|---|---|---|---|---|
| ref1 rutina de velocidad | 25,5 s | 3,1 | sí, desde 0,0 s | 237 pal/min | −14,3 LUFS |
| ref2 tabla de evidencia | 20,0 s | 0 | no (música + texto) | — | −14,1 LUFS |
| ref3 10 ejercicios de cuello | 45,6 s | 2,2 | no (música + rótulos) | — | −14,1 LUFS |
| ref4 organizar la semana | 144,9 s | 2,8 | sí, desde 0,0 s | 245 pal/min | −14,1 LUFS |
| ref5 el más rápido del equipo | 34,0 s | 0 (fondo fijo + collage) | sí, desde 0,0 s | 241 pal/min | −14,1 LUFS |

Patrones comunes:
- La voz empieza en el primer fotograma: nada de intro. Gancho = promesa o pregunta en < 3 s.
- Ritmo rápido (~240 pal/min, voz algo acelerada en edición) y un cambio de plano cada 3–4 s.
- Subtítulos de **una palabra** centrados (ref1, ref4, ref5); título fijo arriba durante todo el vídeo (ref3, ref5).
- 20–45 s es lo habitual; cierre con CTA («comenta», «sígueme», «guárdalo»).
- Todas a −14 LUFS: confirma nuestro estándar de audio.
