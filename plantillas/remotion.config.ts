import {Config} from '@remotion/cli/config';
import {existsSync, readdirSync} from 'node:fs';
import {join} from 'node:path';
Config.setVideoImageFormat('jpeg');
Config.setJpegQuality(95);
Config.setCodec('h264');
Config.setCrf(18);
Config.setPixelFormat('yuv420p');

// Navegador: REMOTION_CHROME si está definida; si no, el Chromium preinstalado de la nube (/opt/pw-browsers);
// si no hay ninguno (tu ordenador), Remotion descarga el suyo automáticamente.
const buscarChrome = (): string | undefined => {
  if (process.env.REMOTION_CHROME) return process.env.REMOTION_CHROME;
  const base = '/opt/pw-browsers';
  if (!existsSync(base)) return undefined;
  for (const d of readdirSync(base).filter((n) => n.startsWith('chromium_headless_shell-')).sort().reverse()) {
    for (const sub of readdirSync(join(base, d))) {
      const exe = join(base, d, sub, 'chrome-headless-shell');
      if (existsSync(exe)) return exe;
    }
  }
  return undefined;
};
const chrome = buscarChrome();
if (chrome) Config.setBrowserExecutable(chrome);
