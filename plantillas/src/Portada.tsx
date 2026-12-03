import React from 'react';
import {AbsoluteFill, Img, staticFile} from 'remotion';
import {z} from 'zod';
import {C, LOGO, HANDLE} from './marca';
import {Titular} from './Titular';

export const portadaSchema = z.object({
  kicker: z.string(),
  titular: z.string(),
  subtitulo: z.string(),
  foto: z.string().describe('Ruta dentro de public/, vacío = fondo liso'),
  pie: z.string(),
});

export const Portada: React.FC<z.infer<typeof portadaSchema>> = ({kicker, titular, subtitulo, foto, pie}) => (
  <AbsoluteFill style={{backgroundColor: C.pizarra}}>
    {foto && <Img src={staticFile(foto)} style={{width: '100%', height: '100%', objectFit: 'cover', filter: 'saturate(0.75) brightness(0.8)'}} />}
    <AbsoluteFill style={{background: `linear-gradient(180deg, ${C.pizarra}B3 0%, ${C.pizarra}66 40%, ${C.pizarraProfundo}F2 100%)`}} />
    <AbsoluteFill style={{padding: 72, justifyContent: 'flex-start', paddingTop: 110}}>
      <Titular kicker={kicker} titular={titular} subtitulo={subtitulo} />
    </AbsoluteFill>
    {/* Pie de marca: sello + @ (Poppins) a la izquierda, indicación a la derecha */}
    <div style={{position: 'absolute', bottom: 44, left: 72, right: 72, display: 'flex', justifyContent: 'space-between', alignItems: 'center', fontFamily: LOGO, fontWeight: 500, fontSize: 24, letterSpacing: 1, color: C.crema}}>
      <div style={{display: 'flex', alignItems: 'center', gap: 16}}>
        <Img src={staticFile('marca/02-sello.svg')} style={{width: 64, height: 64}} />
        <span style={{opacity: 0.9}}>{HANDLE}</span>
      </div>
      <span style={{opacity: 0.85}}>{pie}</span>
    </div>
  </AbsoluteFill>
);
