// Style 2 « bloc justifié » (validé par Michaël le 2026-11-29 sur l'exemple v05, vidéo 6) : face cam
// seul, sous-titres en bloc justifié qui se remplit mot par mot, texture « encre » et grain.
// Valeurs reprises du prototype apprentissage/style-2/style2_v05.py (canevas 1080 × 1920).
// Activé par "style": 2 dans plan.json ; le style 1 (charte ou DA rouge) reste le défaut.

export const POLICE_STYLE2 = {
  famille: "Roboto Condensed S2",
  fichier: "charte/polices/RobotoCondensed-VariableFont_wght.ttf",
  graisse: 300, // Light
} as const;

export const BLOC = {
  taille: 140, // corps en px
  approche: -12, // px entre deux lettres (elles se touchent un peu)
  couleur: "#F5F5F5",
  gauche: 130, // bord gauche du bloc
  droite: 950, // bord droit du bloc (zone sûre : 1018 au-dessus de y = 1088)
  ligneDeBase: 360, // 1re ligne : haut des ascendantes à 230 (zone sûre : 219) + ascendante 130
  interligne: 172, // ligne de base à ligne de base
  lignesMax: 4,
  espaceMin: 34, // espace minimal entre deux mots d'une ligne
  maintienApresDernierMot: 21, // images (0,7 s), ou jusqu'au bloc suivant
} as const;

// Texture « F » + ink bleed moyen « C » (planches apprentissage/style-2/planches/)
export const ENCRE = {
  flou: 2.6, // flou du masque des lettres avant le seuil
  seuil: 0.42, // seuil moyen (plus bas = lettres plus grasses)
  variation: 0.18, // variation du seuil (bords irréguliers)
  pente: 6, // dureté du bord après le seuil
  adoucir: 0.7, // flou final des lettres
  halo: { flou: 7, opacite: 0.35 },
  // Équivalent de la compression locale du prototype (image réduite aux 2/3 et JPEG qualité 30 sur
  // la zone du texte) : flou en plus sur les lettres, grain des lettres adouci et atténué. Réglé à
  // l'œil et à la mesure contre l'exemple v05 (2026-11-29).
  compression: { flou: 0.5, grain: 0.6 },
  // Calage du rendu SVG (Chrome) sur le prototype (Pillow) : même graisse et même bave à l'œil
  calageSvg: { seuil: 0.1, variation: 1.6, halo: 1.3 },
} as const;

export const IMAGE = {
  luminosite: 0.86, // image -14 %
  grain: 7 / 255, // écart type du grain, sur toute l'image
} as const;

// Disposition C « zigzag » (essai du 2026-12-01, vidéo 6) : une ligne par groupe de sous-titres, lignes
// décalées en escalier irrégulier, écarts entre mots variables (plus larges aux pauses).
export const ZIGZAG = {
  taille: 118,
  approche: -9,
  ligneDeBase: 350,
  interligne: 150,
  lignesMax: 5,
  gauche: 110,
  droite: 1000, // zone sûre : 1018
  decalages: [0, 190, 60, 250, 20], // retrait de chaque ligne du bloc (px), cycle
  espaceMin: 32,
  espacePause: 520, // px d'écart en plus par seconde de pause entre deux mots
  espaceMax: 170,
  espaceRythme: 96, // écart mini après le 1er mot d'une ligne sur deux (écart « posé »)
} as const;
