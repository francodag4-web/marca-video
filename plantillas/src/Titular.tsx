import React from 'react';
import {C, TITULAR, TEXTO, partesTitular} from './marca';

export const Titular: React.FC<{kicker?: string; titular: string; subtitulo?: string; escala?: number}> = ({kicker, titular, subtitulo, escala = 1}) => (
  <div style={{display: 'flex', flexDirection: 'column', gap: 18 * escala}}>
    {kicker && (
      <div style={{fontFamily: TEXTO, fontWeight: 700, fontSize: 24 * escala, letterSpacing: 3 * escala, color: C.menta, textTransform: 'uppercase'}}>{kicker}</div>
    )}
    <div style={{fontFamily: TITULAR, fontSize: 132 * escala, lineHeight: 0.92, color: C.blanco, textTransform: 'uppercase', whiteSpace: 'pre-line'}}>
      {partesTitular(titular).map((p, i) => (
        <span key={i} style={{color: p.acento ? C.menta : C.blanco}}>{p.texto}</span>
      ))}
    </div>
    {subtitulo && (
      <div style={{fontFamily: TEXTO, fontWeight: 400, fontSize: 30 * escala, color: C.blanco, opacity: 0.82}}>{subtitulo}</div>
    )}
  </div>
);
