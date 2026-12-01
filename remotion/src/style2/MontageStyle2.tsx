// Style 2 « bloc justifié » (plan.json : "style": 2) : face cam seul, sans hook, cadrage, séquence,
// bruitage ni musique ; image -14 %, sous-titres en bloc justifié (SousTitresBloc), grain sur toute
// l'image (nouveau tirage à chaque image, déterministe ; turbulence centrée sur 0,5, écart type mesuré
// BRUIT_GRAIN.ecart).
import { Video } from "@remotion/media";
import { AbsoluteFill, interpolate, staticFile, useCurrentFrame } from "remotion";
import { CANEVAS } from "../charte/tokens";
import type { Montage } from "../montage/donnees";
import { BRUIT_GRAIN, PolicesStyle2, SousTitresBloc } from "./SousTitresBloc";
import { IMAGE } from "./tokens";

const borne = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;


const FiltreGrain: React.FC<{ id: string; seed: number }> = ({ id, seed }) => {
  const K = IMAGE.grain / BRUIT_GRAIN.ecart;
  return (
    <svg width={0} height={0} style={{ position: "absolute" }}>
      <defs>
        <filter
          id={id}
          x={0}
          y={0}
          width={CANEVAS.largeur}
          height={CANEVAS.hauteur}
          filterUnits="userSpaceOnUse"
          colorInterpolationFilters="sRGB"
        >
          <feTurbulence type="fractalNoise" baseFrequency={BRUIT_GRAIN.frequence} numOctaves={2} seed={seed} result="t" />
          <feColorMatrix in="t" type="matrix" values="1 0 0 0 0  1 0 0 0 0  1 0 0 0 0  0 0 0 0 1" result="bruit" />
          <feComposite in="SourceGraphic" in2="bruit" operator="arithmetic" k1={0} k2={1} k3={K} k4={-K * 0.5} />
        </filter>
      </defs>
    </svg>
  );
};

export const MontageStyle2: React.FC<{ M: Montage; video: string }> = ({
  M,
  video,
}) => {
  const frame = useCurrentFrame();
  return (
    <PolicesStyle2>
      <FiltreGrain id="grain-s2" seed={frame + 1} />
      <AbsoluteFill
        style={{ backgroundColor: "black", filter: "url(#grain-s2)" }}
      >
        <AbsoluteFill style={{ filter: `brightness(${IMAGE.luminosite})` }}>
          {M.segments.map((s) => (
            <Video
              key={s.id}
              name={`Face cam ${s.id} (${s.phrase})`}
              src={staticFile(`${video}/rush.mp4`)}
              from={s.montageDebutFrame}
              durationInFrames={s.dureeFrames}
              trimBefore={s.sourceDebutFrame}
              volume={(f) =>
                interpolate(
                  f,
                  [0, 2, s.dureeFrames - 2, s.dureeFrames],
                  [0, 1, 1, 0],
                  borne,
                )
              }
              objectFit="cover"
              style={{ position: "absolute", width: "100%", height: "100%" }}
            />
          ))}
        </AbsoluteFill>
      </AbsoluteFill>
      {/* au-dessus du grain de l'image : les lettres portent leur propre grain, adouci */}
      <SousTitresBloc
        mots={M.mots}
        duree={M.duree}
        fps={M.fps}
        disposition={"disposition" in M ? M.disposition : "bloc"}
      />
    </PolicesStyle2>
  );
};
