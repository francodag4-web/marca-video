import React from 'react';
import {AbsoluteFill, Img, staticFile} from 'remotion';
import {z} from 'zod';
import {C, LOGO, TITULAR, HANDLE} from './marca';
import {Titular} from './Titular';

// Portada de reel 1080x1920. Todo lo importante va dentro de la zona 3:4 central (y 240-1680),
// que es lo que se ve en la cuadrícula del perfil.
export const portadaReelSchema = z.object({
  kicker: z.string(),
  titular: z.string(),
  dato: z.string().describe('Cifra destacada en la pastilla verde; vacío = sin pastilla'),
  foto: z.string().describe('Ruta dentro de public/'),
});

export const PortadaReel: React.FC<z.infer<typeof portadaReelSchema>> = ({kicker, titular, dato, foto}) => (
  <AbsoluteFill style={{backgroundColor: C.pizarra}}>
    <Img src={staticFile(foto)} style={{width: '100%', height: '100%', objectFit: 'cover'}} />
    <AbsoluteFill style={{background: `linear-gradient(180deg, ${C.casiNegro}99 0%, transparent 22%, transparent 52%, ${C.casiNegro}E6 78%, ${C.casiNegro}F2 100%)`}} />
    {/* Sello y @ arriba, dentro de la zona visible en la cuadrícula */}
    <div style={{position: 'absolute', top: 280, left: 80, display: 'flex', alignItems: 'center', gap: 16, fontFamily: LOGO, fontWeight: 500, fontSize: 26, color: C.crema}}>
      <Img src={staticFile('marca/02-sello.svg')} style={{width: 72, height: 72}} />
      <span style={{opacity: 0.92, textShadow: '0 2px 10px rgba(0,0,0,0.5)'}}>{HANDLE}</span>
    </div>
    <div style={{position: 'absolute', left: 80, right: 80, bottom: 1920 - 1660, display: 'flex', flexDirection: 'column', gap: 30}}>
      <Titular kicker={kicker} titular={titular} escala={1.05} />
      {dato && (
        <div style={{alignSelf: 'flex-start', background: C.verdeMarca, color: C.casiNegro, fontFamily: TITULAR, fontSize: 64, lineHeight: 1,
          padding: '16px 30px 10px', borderRadius: 16, boxShadow: '0 10px 30px rgba(0,0,0,0.4)'}}>{dato}</div>
      )}
    </div>
  </AbsoluteFill>
);
