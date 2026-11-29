// Style 2 : sous-titres en bloc justifié (prototype apprentissage/style-2/style2_v05.py).
// Une phrase par bloc, 4 lignes au plus, coupures à la largeur ; lignes justifiées des deux côtés
// sauf la dernière du bloc (et une ligne d'un seul mot), alignée à gauche. Tout en minuscules, sans
// ponctuation. Chaque mot apparaît à sa place finale, en coupe sèche, à son début (aligneur) ; le
// bloc entier disparaît 0,7 s après son dernier mot ou à l'arrivée du bloc suivant.
// Texture : encre qui bave (seuil irrégulier sur les lettres floutées), halo léger ; le grain et la
// luminosité sont posés sur toute l'image par MontageStyle2.
import { loadFont } from "@remotion/fonts";
import { useEffect, useMemo, useState } from "react";
import { staticFile, useCurrentFrame, useDelayRender } from "remotion";
import { CANEVAS } from "../charte/tokens";
import { BLOC, ENCRE, IMAGE, POLICE_STYLE2 } from "./tokens";

let chargement: Promise<unknown> | null = null;
const charger = () =>
  (chargement ??= loadFont({
    family: POLICE_STYLE2.famille,
    url: staticFile(POLICE_STYLE2.fichier),
    weight: "100 900",
  }));

export const PolicesStyle2: React.FC<{ children: React.ReactNode }> = ({
  children,
}) => {
  const { delayRender, continueRender, cancelRender } = useDelayRender();
  const [attente] = useState(() =>
    delayRender("Chargement de la police du style 2"),
  );
  const [pret, setPret] = useState(false);
  useEffect(() => {
    charger()
      .then(() => {
        setPret(true);
        continueRender(attente);
      })
      .catch((e) => cancelRender(e));
  }, [attente, continueRender, cancelRender]);
  return pret ? <>{children}</> : null;
};

type MotSource = { texte: string; phrase: string; debut: number; fin: number };
type MotPlace = { texte: string; x: number; y: number; debut: number };
export type BlocPlace = { debut: number; fin: number; mots: MotPlace[] };

export const nettoyer = (t: string) =>
  t.replace(/[.,!?;:«»"“”…]/g, "").toLowerCase().trim();

let contexte: CanvasRenderingContext2D | null = null;
// Largeur d'un mot avec l'approche (pas d'approche après la dernière lettre)
const largeurMot = (texte: string) => {
  if (!contexte) contexte = document.createElement("canvas").getContext("2d");
  const ctx = contexte!;
  ctx.font = `${POLICE_STYLE2.graisse} ${BLOC.taille}px "${POLICE_STYLE2.famille}"`;
  ctx.letterSpacing = "0px";
  return ctx.measureText(texte).width + BLOC.approche * ([...texte].length - 1);
};

export const placerBlocs = (
  motsSource: MotSource[],
  duree: number,
  largeur: (t: string) => number = largeurMot,
): BlocPlace[] => {
  const mots = motsSource
    .map((m) => ({ ...m, texte: nettoyer(m.texte) }))
    .filter((m) => m.texte.length > 0);
  const utile = BLOC.droite - BLOC.gauche;
  // Remplissage : par phrase, ligne pleine à la largeur, nouveau bloc après 4 lignes
  const blocs: (typeof mots)[][] = [];
  let lignes: (typeof mots)[] = [];
  let ligne: typeof mots = [];
  const fermer = () => {
    if (ligne.length) lignes.push(ligne);
    if (lignes.length) blocs.push(lignes);
    lignes = [];
    ligne = [];
  };
  let phrase: string | null = null;
  for (const m of mots) {
    if (phrase !== null && m.phrase !== phrase) fermer();
    phrase = m.phrase;
    const essai = [...ligne, m];
    const l =
      essai.reduce((s, x) => s + largeur(x.texte), 0) +
      BLOC.espaceMin * (essai.length - 1);
    if (l > utile && ligne.length) {
      lignes.push(ligne);
      ligne = [m];
      if (lignes.length === BLOC.lignesMax) {
        blocs.push(lignes);
        lignes = [];
      }
    } else {
      ligne = essai;
    }
  }
  fermer();

  return blocs.map((b, i) => {
    const dernier = b[b.length - 1][b[b.length - 1].length - 1];
    const suivant = i + 1 < blocs.length ? blocs[i + 1][0][0].debut : duree;
    const fin = Math.min(
      suivant,
      duree,
      dernier.fin + BLOC.maintienApresDernierMot,
    );
    const places: MotPlace[] = [];
    b.forEach((l, li) => {
      const y = BLOC.ligneDeBase + li * BLOC.interligne;
      const ls = l.map((m) => largeur(m.texte));
      const justifiee = li < b.length - 1 && l.length > 1;
      const espace = justifiee
        ? (utile - ls.reduce((s, x) => s + x, 0)) / (l.length - 1)
        : BLOC.espaceMin;
      let x = BLOC.gauche;
      l.forEach((m, k) => {
        places.push({ texte: m.texte, x, y, debut: m.debut });
        x += ls[k] + espace;
      });
    });
    return { debut: b[0][0].debut, fin, mots: places };
  });
};

// Bruit fixe du seuil (deux échelles, ≈ 4 px et ≈ 12 px comme le prototype). Les turbulences SVG
// sont centrées sur 0,5 : BRUIT.ecart est leur écart type mesuré (mélange 0,6 / 0,4), pour que le
// seuil varie comme dans le prototype (écart type mesuré 0,061 pour variation 0,18).
const BRUIT = { fin: 0.2, large: 0.07, moyenne: 0.5, ecart: 0.076 };
const ECART_SEUIL = 0.061 * (ENCRE.variation / 0.18) * ENCRE.calageSvg.variation;

// Grain des lettres : même turbulence que le grain de l'image (MontageStyle2), adoucie comme par la
// compression locale du prototype (JPEG sur la zone du texte)
export const BRUIT_GRAIN = { frequence: 0.9, ecart: 0.118 };

export const FiltreEncre: React.FC<{ id: string; seed: number }> = ({
  id,
  seed,
}) => {
  const K = (IMAGE.grain / BRUIT_GRAIN.ecart) * ENCRE.compression.grain;
  const G = ECART_SEUIL / BRUIT.ecart;
  const k = ENCRE.pente;
  return (
    <filter
      id={id}
      x={0}
      y={0}
      width={CANEVAS.largeur}
      height={CANEVAS.hauteur}
      filterUnits="userSpaceOnUse"
      colorInterpolationFilters="sRGB"
    >
      <feGaussianBlur in="SourceAlpha" stdDeviation={ENCRE.flou} result="flou" />
      <feTurbulence type="fractalNoise" baseFrequency={BRUIT.fin} numOctaves={1} seed={7} result="t1" />
      <feColorMatrix in="t1" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  1 0 0 0 0" result="n1" />
      <feTurbulence type="fractalNoise" baseFrequency={BRUIT.large} numOctaves={1} seed={12} result="t2" />
      <feColorMatrix in="t2" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  1 0 0 0 0" result="n2" />
      <feComposite in="n1" in2="n2" operator="arithmetic" k1={0} k2={0.6} k3={0.4} k4={0} result="bruit" />
      {/* lettres = clamp(pente × (flou − seuil) + 0,5), seuil = 0,42 + G × (bruit − moyenne) */}
      <feComposite
        in="flou"
        in2="bruit"
        operator="arithmetic"
        k1={0}
        k2={k}
        k3={-k * G}
        k4={0.5 - k * (ENCRE.seuil + ENCRE.calageSvg.seuil) + k * G * BRUIT.moyenne}
        result="seuil"
      />
      <feGaussianBlur in="seuil" stdDeviation={ENCRE.adoucir + ENCRE.compression.flou} result="lettres" />
      <feGaussianBlur in="lettres" stdDeviation={ENCRE.halo.flou} result="haloFlou" />
      <feComponentTransfer in="haloFlou" result="halo">
        <feFuncA type="linear" slope={ENCRE.halo.opacite * ENCRE.calageSvg.halo} />
      </feComponentTransfer>
      <feMerge result="masque">
        <feMergeNode in="halo" />
        <feMergeNode in="lettres" />
      </feMerge>
      <feFlood floodColor={BLOC.couleur} result="blanc" />
      <feTurbulence type="fractalNoise" baseFrequency={BRUIT_GRAIN.frequence} numOctaves={2} seed={seed} result="tg" />
      <feColorMatrix in="tg" type="matrix" values="1 0 0 0 0  1 0 0 0 0  1 0 0 0 0  0 0 0 0 1" result="grainBrut" />
      <feGaussianBlur in="grainBrut" stdDeviation={ENCRE.compression.flou} result="grain" />
      <feComposite in="blanc" in2="grain" operator="arithmetic" k1={0} k2={1} k3={K} k4={-K * 0.5} result="couleur" />
      <feComposite in="couleur" in2="masque" operator="in" />
    </filter>
  );
};

export const SousTitresBloc: React.FC<{ mots: MotSource[]; duree: number }> = ({
  mots,
  duree,
}) => {
  const frame = useCurrentFrame();
  const blocs = useMemo(() => placerBlocs(mots, duree), [mots, duree]);
  const bloc = blocs.find((b) => frame >= b.debut && frame < b.fin);
  if (!bloc) return null;
  return (
    <svg
      width={CANEVAS.largeur}
      height={CANEVAS.hauteur}
      style={{ position: "absolute", left: 0, top: 0 }}
    >
      <defs>
        <FiltreEncre id="encre-s2" seed={frame + 1} />
      </defs>
      <g filter="url(#encre-s2)">
        {bloc.mots
          .filter((m) => m.debut <= frame)
          .map((m, i) => (
            <text
              key={i}
              x={m.x}
              y={m.y}
              fontFamily={POLICE_STYLE2.famille}
              fontWeight={POLICE_STYLE2.graisse}
              fontSize={BLOC.taille}
              fill="#FFFFFF"
              style={{ letterSpacing: `${BLOC.approche}px`, whiteSpace: "pre" }}
            >
              {m.texte}
            </text>
          ))}
      </g>
    </svg>
  );
};
