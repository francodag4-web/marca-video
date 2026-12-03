import React from 'react';
import {AbsoluteFill, Img, interpolate, staticFile, useCurrentFrame} from 'remotion';
import {C, TEXTO, TITULAR, HANDLE} from './marca';

export const Cierre: React.FC<{cta: string; logo: string}> = ({cta, logo}) => {
  const f = useCurrentFrame();
  const o = interpolate(f, [0, 10], [0, 1], {extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{backgroundColor: C.pizarraProfundo, justifyContent: 'center', alignItems: 'center', gap: 36, opacity: o}}>
      {logo ? (
        <Img src={staticFile(logo)} style={{width: 220, height: 220, objectFit: 'contain'}} />
      ) : (
        <div style={{width: 200, height: 200, borderRadius: '50%', backgroundColor: C.verdeMarca, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: TITULAR, fontSize: 110, color: C.pizarraProfundo}}>FA</div>
      )}
      <div style={{fontFamily: TITULAR, fontSize: 96, color: C.blanco}}>{HANDLE}</div>
      <div style={{fontFamily: TEXTO, fontWeight: 500, fontSize: 36, color: C.menta}}>{cta}</div>
    </AbsoluteFill>
  );
};
