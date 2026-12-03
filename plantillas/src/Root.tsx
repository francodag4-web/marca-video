import React from 'react';
import {Composition, Still, delayRender, continueRender} from 'remotion';
import {Reel, reelSchema} from './Reel';
import {Portada, portadaSchema} from './Portada';
import {PortadaReel, portadaReelSchema} from './PortadaReel';
import {fuentesListas} from './marca';

const h = delayRender('Cargando fuentes de marca');
fuentesListas.then(() => continueRender(h));

export const Root: React.FC = () => (
  <>
    <Composition
      id="Reel"
      component={Reel}
      schema={reelSchema}
      width={1080}
      height={1920}
      fps={30}
      durationInFrames={300}
      calculateMetadata={({props}: {props: {duracion: number; segundosCierre: number}}) => ({durationInFrames: Math.round((props.duracion + props.segundosCierre) * 30)})}
      defaultProps={{
        video: 'video/ejemplo.mp4',
        duracion: 8,
        kicker: 'Rugby · El día antes',
        titular: '¿Pesas el día\nantes del partido?\n*Sí, así.*',
        subtitulo: 'Mi respuesta, y cuándo cambiaría de idea.',
        segundosTitular: 2.8,
        bloques: [],
        cta: 'TU PROGRESO, CON MÉTODO',
        logo: '',
        segundosCierre: 2.5,
      }}
    />
    <Still
      id="Portada"
      component={Portada}
      schema={portadaSchema}
      width={1080}
      height={1350}
      defaultProps={{
        kicker: 'Esto o aquello · 04',
        titular: '¿Tiempo\ncontrolado\n*o ejecución\nexplosiva?*',
        subtitulo: 'Mi respuesta, y cuándo cambiaría de idea.',
        foto: '',
        pie: 'Desliza →',
      }}
    />
    <Still
      id="PortadaReel"
      component={PortadaReel}
      schema={portadaReelSchema}
      width={1080}
      height={1920}
      defaultProps={{kicker: 'Rugby · Lesiones', titular: '¿Tu calentamiento\n*te protege?*', dato: 'HASTA −60 % CONMOCIONES', foto: 'fotos/activate-portada.jpg'}}
    />
  </>
);
