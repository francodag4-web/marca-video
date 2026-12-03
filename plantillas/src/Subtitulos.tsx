import React from 'react';
import {AbsoluteFill, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, TEXTO} from './marca';

export type Palabra = {p: string; ini: number; fin: number};
export type Bloque = {ini: number; fin: number; palabras: Palabra[]};

// Subtítulos por bloques de 2-3 palabras; la palabra que se está diciendo se resalta en menta.
export const Subtitulos: React.FC<{bloques: Bloque[]}> = ({bloques}) => {
  const t = useCurrentFrame() / useVideoConfig().fps;
  const b = bloques.find((x) => t >= x.ini && t < x.fin);
  if (!b) return null;
  return (
    <AbsoluteFill style={{justifyContent: 'flex-end', alignItems: 'center', paddingBottom: '30%'}}>
      <div style={{maxWidth: '84%', textAlign: 'center', fontFamily: TEXTO, fontWeight: 800, fontSize: 64, lineHeight: 1.1, textTransform: 'uppercase', textShadow: '0 3px 14px rgba(0,0,0,0.55)'}}>
        {b.palabras.map((w, i) => (
          <span key={i} style={{color: t >= w.ini && t < w.fin ? C.menta : C.blanco}}>{w.p}{i < b.palabras.length - 1 ? ' ' : ''}</span>
        ))}
      </div>
    </AbsoluteFill>
  );
};
