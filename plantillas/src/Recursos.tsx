import React from 'react';
import {AbsoluteFill, Img, OffthreadVideo, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, TITULAR} from './marca';

// Inserto: un clip de recurso (B-roll) a pantalla completa, con corte seco y etiqueta del ejercicio.
export type Inserto = {src: string; ini: number; fin: number; etiqueta?: string};
// Ventana: una imagen que aparece como tarjeta emergente sobre el vídeo (estudio, manual, captura...).
export type Ventana = {src: string; ini: number; fin: number; etiqueta?: string};

const Etiqueta: React.FC<{texto: string}> = ({texto}) => {
  const f = useCurrentFrame();
  const x = interpolate(f, [0, 6], [-40, 0], {extrapolateRight: 'clamp'});
  return (
    <div style={{position: 'absolute', top: 230, left: 70, transform: `translateX(${x}px)`, opacity: interpolate(f, [0, 6], [0, 1], {extrapolateRight: 'clamp'}),
      background: C.verdeMarca, color: C.casiNegro, fontFamily: TITULAR, fontSize: 64, lineHeight: 1, padding: '14px 26px 8px', borderRadius: 14,
      boxShadow: '0 8px 24px rgba(0,0,0,0.35)'}}>{texto}</div>
  );
};

const Tarjeta: React.FC<{v: Ventana; frames: number}> = ({v, frames}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const pop = spring({frame: f, fps, config: {damping: 11, stiffness: 170, mass: 0.8}});
  const fuera = interpolate(f, [frames - 7, frames], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const escala = (0.55 + 0.45 * pop) * (0.85 + 0.15 * fuera);
  const giro = interpolate(pop, [0, 1], [-7, -2]);
  const vis = Math.min(interpolate(f, [0, 4], [0, 1], {extrapolateRight: 'clamp'}), fuera);
  return (
    <AbsoluteFill style={{opacity: vis}}>
      <AbsoluteFill style={{background: `${C.casiNegro}8C`}} />
      <AbsoluteFill style={{alignItems: 'center', paddingTop: 330}}>
        <div style={{transform: `scale(${escala}) rotate(${giro}deg)`, width: 900, background: C.blanco, borderRadius: 28, padding: 14,
          boxShadow: `0 30px 80px rgba(0,0,0,0.55), 0 0 0 6px ${C.verdeMarca}`}}>
          <Img src={staticFile(v.src)} style={{width: '100%', display: 'block', borderRadius: 18}} />
        </div>
        {v.etiqueta && (
          <div style={{marginTop: 46, transform: `scale(${pop})`, background: C.verdeMarca, color: C.casiNegro, fontFamily: TITULAR, fontSize: 60,
            lineHeight: 1, padding: '14px 28px 8px', borderRadius: 14}}>{v.etiqueta}</div>
        )}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

export const Insertos: React.FC<{items: Inserto[]}> = ({items}) => {
  const {fps} = useVideoConfig();
  return (
    <>
      {items.map((it, i) => {
        const d = Math.round((it.fin - it.ini) * fps);
        return (
          <Sequence key={i} from={Math.round(it.ini * fps)} durationInFrames={d}>
            <AbsoluteFill style={{backgroundColor: C.casiNegro}}>
              <OffthreadVideo src={staticFile(it.src)} muted style={{width: '100%', height: '100%', objectFit: 'cover'}} />
            </AbsoluteFill>
            {it.etiqueta && <Etiqueta texto={it.etiqueta} />}
          </Sequence>
        );
      })}
    </>
  );
};

export const Ventanas: React.FC<{items: Ventana[]}> = ({items}) => {
  const {fps} = useVideoConfig();
  return (
    <>
      {items.map((v, i) => {
        const d = Math.round((v.fin - v.ini) * fps);
        return (
          <Sequence key={i} from={Math.round(v.ini * fps)} durationInFrames={d}>
            <Tarjeta v={v} frames={d} />
          </Sequence>
        );
      })}
    </>
  );
};
