// Copia fuentes, colores y logo de ../marca a la plantilla: una sola fuente de verdad.
import {cpSync, mkdirSync, readdirSync} from 'node:fs';
mkdirSync('public/fuentes', {recursive: true});
mkdirSync('public/marca', {recursive: true});
cpSync('../marca/fuentes', 'public/fuentes', {recursive: true});
cpSync('../marca/colores.json', 'src/colores.json');
for (const f of readdirSync('../marca')) if (/^logo\.(png|svg|webp)$/i.test(f)) cpSync(`../marca/${f}`, `public/marca/${f}`);
console.log('Marca sincronizada');
