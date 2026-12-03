import React from 'react';
import {AbsoluteFill, OffthreadVideo, Sequence, interpolate, staticFile, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {z} from 'zod';
import {C} from './marca';
import {Titular} from './Titular';
import {Subtitulos, Bloque} from './Subtitulos';
import {Cierre} from './Cierre';
import {Insertos, Ventanas, Inserto, Ventana} from './Recursos';

export const reelSchema = z.object({
  video: z.string(),
  duracion: z.number().describe('segundos del vídeo procesado'),
  kicker: z.string(),
  titular: z.string(),
  subtitulo: z.string(),
  segundosTitular: z.number(),
  bloques: z.array(z.any()),
  cta: z.string(),
  logo: z.string(),
  segundosCierre: z.number(),
  insertos: z.array(z.object({src: z.string(), ini: z.number(), fin: z.number(), etiqueta: z.string().optional()})).optional()
    .describe('clips de recurso a pantalla completa (segundos del vídeo procesado)'),
  ventanas: z.array(z.object({src: z.string(), ini: z.number(), fin: z.number(), etiqueta: z.string().optional()})).optional()
    .describe('imágenes emergentes sobre el vídeo'),
});
export type ReelProps = z.infer<typeof reelSchema>;

const Gancho: React.FC<Pick<ReelProps, 'kicker' | 'titular' | 'subtitulo' | 'segundosTitular'>> = (p) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const fin = p.segundosTitular * fps;
  const entrada = interpolate(f, [0, 12], [0, 1], {extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
  const salida = interpolate(f, [fin - 10, fin], [1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{opacity: Math.min(entrada, salida)}}>
      <AbsoluteFill style={{background: `linear-gradient(180deg, ${C.casiNegro}D9 0%, ${C.casiNegro}80 38%, transparent 60%)`}} />
      <AbsoluteFill style={{padding: '220px 80px 0', transform: `translateY(${(1 - entrada) * 24}px)`}}>
        <Titular kicker={p.kicker} titular={p.titular} subtitulo={p.subtitulo} escala={0.95} />
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

export const Reel: React.FC<ReelProps> = (p) => {
  const {fps} = useVideoConfig();
  const dur = Math.round(p.duracion * fps);
  return (
    <AbsoluteFill style={{backgroundColor: C.casiNegro}}>
      <Sequence durationInFrames={dur}>
        <OffthreadVideo src={staticFile(p.video)} />
        <Insertos items={(p.insertos ?? []) as Inserto[]} />
        <Ventanas items={(p.ventanas ?? []) as Ventana[]} />
        <Subtitulos bloques={p.bloques as Bloque[]} />
        {p.titular && (
          <Sequence durationInFrames={Math.round(p.segundosTitular * fps)}>
            <Gancho {...p} />
          </Sequence>
        )}
      </Sequence>
      {p.segundosCierre > 0 && (
        <Sequence from={dur} durationInFrames={Math.round(p.segundosCierre * fps)}>
          <Cierre cta={p.cta} logo={p.logo} />
        </Sequence>
      )}
    </AbsoluteFill>
  );
};
