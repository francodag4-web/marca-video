import {loadFont} from '@remotion/fonts';
import {staticFile} from 'remotion';
import colores from './colores.json';

export const C = colores;
export const TITULAR = 'Bebas Neue';
export const TEXTO = 'Inter';
export const HANDLE = '@francoalderete.pf';

export const fuentesListas = Promise.all([
  loadFont({family: TITULAR, url: staticFile('fuentes/BebasNeue-Regular.ttf')}),
  loadFont({family: TEXTO, url: staticFile('fuentes/Inter-Variable.ttf'), weight: '100 900'}),
]);

// "¿TIEMPO CONTROLADO o *EJECUCIÓN EXPLOSIVA?*" -> las palabras entre asteriscos van en menta
export const partesTitular = (t: string) =>
  t.split(/(\*[^*]+\*)/g).filter(Boolean).map((p) =>
    p.startsWith('*') ? {texto: p.slice(1, -1), acento: true} : {texto: p, acento: false});
