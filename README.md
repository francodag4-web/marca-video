# marca-video
Sistema de edición de vídeo con la marca de @francoalderete.pf. Reglas en `CLAUDE.md`.

## Instalar (una vez)
```bash
python3 -m venv .venv && .venv/bin/pip install -r scripts/requirements.txt
cd plantillas && npm install
```
Requiere ffmpeg, Python 3.10+ y Node 20+.

## Crear un reel
```bash
.venv/bin/python scripts/crear_reel.py brutos/video.mp4 --kicker "Rugby · Contacto" --titular "¿Tu cuello aguanta el *próximo placaje?*"
```
