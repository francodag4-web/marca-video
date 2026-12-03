import React from 'react';
import {AbsoluteFill, Img, interpolate, staticFile, useCurrentFrame, Easing} from 'remotion';
import {C, LOGO, HANDLE} from './marca';

// Cierre de marca (logo 03 · progreso): sello, nombre, barra que se llena y lema/CTA.
export const Cierre: React.FC<{cta: string; logo: string}> = ({cta, logo}) => {
  const f = useCurrentFrame();
  const o = interpolate(f, [0, 10], [0, 1], {extrapolateRight: 'clamp'});
  const lleno = interpolate(f, [8, 45], [0.08, 0.86], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
  return (
    <AbsoluteFill style={{backgroundColor: C.pizarra, justifyContent: 'center', alignItems: 'center', gap: 44, opacity: o}}>
      <Img src={staticFile(logo || 'marca/02-sello.svg')} style={{width: 300, height: 300}} />
      <div style={{fontFamily: LOGO, fontWeight: 600, fontSize: 78, letterSpacing: 6, color: C.crema}}>FRANCO ALDERETE</div>
      <div style={{width: 760, height: 34, borderRadius: 17, background: `${C.crema}4D`, overflow: 'hidden'}}>
        <div style={{width: `${lleno * 100}%`, height: '100%', borderRadius: 17, background: C.verdeMarca}} />
      </div>
      <div style={{fontFamily: LOGO, fontWeight: 500, fontSize: 40, letterSpacing: 4, color: C.menta, textAlign: 'center'}}>
        {cta}
        <div style={{fontSize: 32, marginTop: 14, color: C.crema, opacity: 0.8, letterSpacing: 2}}>{HANDLE}</div>
      </div>
    </AbsoluteFill>
  );
};
