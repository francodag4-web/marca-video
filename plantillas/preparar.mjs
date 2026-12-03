// Copia fuentes, colores y logos de ../marca a la plantilla: una sola fuente de verdad.
import {cpSync, mkdirSync} from 'node:fs';
mkdirSync('public/fuentes', {recursive: true});
mkdirSync('public/marca', {recursive: true});
cpSync('../marca/fuentes', 'public/fuentes', {recursive: true});
cpSync('../marca/logos', 'public/marca', {recursive: true});
cpSync('../marca/colores.json', 'src/colores.json');
console.log('Marca sincronizada');
