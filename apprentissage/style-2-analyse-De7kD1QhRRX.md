# Style 2 : analyse du reel De7kD1QhRRX

> **Mise à jour 2026-11-29 :** Michaël a validé le réglage de l'exemple v05 (« Ok style »), qui diffère de certaines propositions ci-dessous (Roboto Condensed **Light**, approche -12 px, bloc ancré en haut à 230 px, sans ombre, texture encre). Valeurs qui font foi : `remotion/src/style2/tokens.ts` et `style-2/README.md`.

> Analyse du 2026-11-28 pour un **deuxième style de montage face cam** mikha_dlm. Rien n'a été modifié dans le skill, la charte ou Remotion. Les valeurs « proposition » restent à valider par Michaël.
> Reel : https://www.instagram.com/reel/De7kD1QhRRX/ (compte d4monjr, morceau « ANGEL EYES », prod. @1rickanthony et @apgokrazy, 164 commentaires au moment du relevé).
> Planche : `apprentissage/style-2-planche.jpg` (18 moments clés, puis 2 bandes image par image sur l'apparition d'un mot : images 64 à 67 et 136 à 139).

## 0. Ce qu'est la vidéo (à savoir avant tout)

- **Ce n'est pas un face cam parlé** : c'est un **extrait de clip de rap/R&B**, trois gars qui dansent et font du playback dans une cuisine la nuit. Le texte à l'écran, ce sont **les paroles chantées**.
- **Format 16:9 horizontal** (1276 × 718, 30 i/s, 25,3 s), publié tel quel en Reel. Il faut donc **transposer** le style au 9:16 (section 5).
- Ce qui se reprend pour un face cam : **la typo et la mise en page des sous-titres** (bloc justifié qui se remplit mot par mot), la sobriété (aucun bruitage, aucun effet) et l'étalonnage de nuit.

Méthode : page embed `…/embed/captioned/`, URL de la vidéo trouvée dans le HTML, téléchargement local (scratchpad). Images : ffmpeg. Transcription : whisper-cpp large-v3-turbo + aligneur Qwen3 (anglais). Son : earshot `timeline`. Temps d'apparition des mots, positions et couleurs : mesurés sur les pixels (script Python, venv earshot). Rien installé.

## 1. Transcription et chronométrage

Paroles (telles qu'affichées) : « angel eyes you make it hard for me to look away / in the sky i was falling i was lost i found a way / let the feeling just take over us exactly what / we do huh / huh huh yeah / i traveled all across the world and i can never find / you ».

| Bloc | Début → fin à l'écran | Contenu (lignes) | Mots | Après le dernier mot |
|---|---|---|---|---|
| — | 0,00 → 2,20 s | aucun texte (geste « mains sur les yeux ») | 0 | |
| 1 | 2,20 → 6,63 s | angel eyes you / make it hard / for me to / look away | 11 | 18 images (0,6 s), puis écran vide 1,4 s |
| 2 | ≈ 8,0 → 12,90 s | in the sky / i was falling / i was lost / i found a / way | 12 | 24 images (0,8 s), puis écran vide 2,8 s |
| 3 | 15,73 → 17,97 s | let the / feeling just / take over us / exactly what | 10 | 8 images, remplacé directement |
| 4 (ad-lib) | 17,97 → 19,10 s | we do huh (1 ligne centrée) | 3 | remplacé directement |
| 5 (ad-lib) | 19,10 → 21,13 s | huh huh yeah (1 ligne centrée) | 3 | |
| 6 | 21,13 → 24,50 s | i traveled all / across the / world and i / can never find | 12 | 20 images, remplacé |
| 7 | 24,50 → 25,27 s | you (seul, centré) | 1 | dernière image : noir + « you » |

- Écart entre deux mots : **6 images au plus court** (0,2 s, une double croche à 79 BPM), souvent 6 à 10 images.
- Synchro : chaque mot apparaît **sur l'attaque de la syllabe chantée** (écart mesuré 0 à ±3 images avec l'aligneur ; sur du chant la mesure est moins précise que sur ta voix). Whisper seul se trompait jusqu'à 3 s sur ce morceau : ne pas s'y fier pour du chant.

## 2. Sous-titres

| Élément | Relevé |
|---|---|
| Police | **Grotesque type Helvetica / Neue Haas, étirée en hauteur** (≈ 120-130 %), donc d'aspect condensé. « a » à deux étages, « g » à un étage, « y » à queue droite, « t » à pied arrondi. Pas de métadonnée : identification à l'œil. **Plus proche gratuite : Roboto Condensed Medium** (Google Fonts, OFL) ; variante plus fidèle : **Inter Medium étirée à 125 % en hauteur** (transform CSS). Thunder et Anton (DA rouge) sont trop grasses et trop « affiche » pour ce rendu |
| Graisse | Regular à Medium (trait ≈ 13 % de la hauteur des ascendantes) |
| Taille | Ascendantes (haut du « l » → ligne de base) **86 px sur 718**, soit 12 % de la hauteur de l'image ; corps estimé ≈ 115 px ; c'est très gros |
| Interligne | **143 px** de ligne de base à ligne de base, ≈ 1,25 fois le corps : serré |
| Couleur | Blanc cassé mesuré **#F7F5F7** (≈ #F5F5F5 ; peut-être #FFFFFF abîmé par la compression) |
| Contour / ombre / fond | **Aucun** contour, aucun fond. Ombre : rien de visible (au mieux un halo très faible). La lisibilité vient du fond très sombre |
| Casse | **Tout en minuscules**, « i » compris ; aucune ponctuation |
| Alignement | **Justifié des deux côtés** : premier mot collé au bord gauche, dernier au bord droit, espaces élargis entre les deux (« let ……… the »). Une ligne d'un seul mot reste à gauche (« way », « look »). La dernière ligne d'un bloc est aussi justifiée si elle a 2 mots ou plus |
| Largeur du bloc | x 354 → 920 sur 1276 (566 px, **44 % de la largeur**), centré ; bloc 1 un peu plus large (317 → 957) |
| Position | **Ancré par le haut**, haut des lettres à y ≈ 85 (12 % de la hauteur) ; le bloc descend ligne par ligne et **passe sur les visages** sans gêne. Les ad-libs (« we do huh », « huh huh yeah ») et le dernier « you » sont **une ligne centrée au milieu de l'écran** (y ≈ 42-55 %) |
| Mots par bloc | 10 à 12 (4 à 5 lignes, **2 à 3 mots par ligne**) ; ad-libs : 1 à 3 mots |
| Coupures de ligne | À la largeur, pas au sens (« i found a / way », « for me to / look away ») |
| Apparition | **Mot par mot, en coupe sèche** : 0 image d'animation (ni pop, ni fondu, ni montée ; vérifié image par image, planche bas). **Chaque mot apparaît à sa place finale** : la justification est calculée sur le bloc complet, donc rien ne bouge quand les mots suivants arrivent (même principe que tes « places réservées » de la DA rouge) |
| Sortie | Le bloc entier disparaît d'un coup, 0,6 à 0,8 s après le dernier mot, ou au moment où le bloc suivant commence |
| Mot dit surligné / couleur d'accent | Aucun : un seul blanc partout |
| Emojis | Aucun |
| Zones sûres | Le haut du bloc (y 85/718) serait hors zone sûre en 9:16 ; en 16:9 Instagram ne met rien dessus |

## 3. Montage et image

| Élément | Relevé |
|---|---|
| Nombre de plans | **1 seul plan-séquence de 25,3 s**, aucune coupe (vérifié : les seuls pics de différence d'image sont des mouvements de caméra rapides) |
| Jump cuts | Aucun |
| Zooms / recadrages | **Aucun zoom numérique**. Tout le mouvement vient de la caméra à l'épaule : grand-angle (déformation visible), contre-plongée, la caméra danse avec eux et s'approche des visages sur les temps forts |
| B-roll, incrustations, motion design | Aucun |
| Titre d'accroche | **Aucun** : 2,2 s sans texte, l'accroche est le geste (mains sur les yeux, puis « angel eyes ») |
| Étalonnage | **Très sombre** : luminance médiane 16/255 ; ombres légèrement bleutées **#0E0D12** (72 % de l'image), tons moyens bleu-gris **#4D5A66**, saturation basse ; peaux chaudes ; touches cyan (bandes du survêtement, télé). Noirs écrasés, ambiance nuit intérieure, éclairage de plafonniers |
| Fond | Décor réel (cuisine), pas de fond graphique |
| Format | 16:9, 1276 × 718, 30 i/s |
| Fin | Dernier mot « you » seul au centre, puis **1 image noire** avec « you » : coupe nette qui relance la boucle sur « angel eyes » |

## 4. Son et structure

- **Son** : uniquement le morceau (lo-fi hip-hop / R&B chanté, **≈ 79 BPM**). -14,1 LUFS intégrés, pic -0,9 dBTP. **Aucun bruitage** (pas de whoosh, pop, clic ni riser ajouté) ; les deux « trous » (3,80 s : 0,55 s ; 9,90 s : 0,3 s) sont des arrêts du beat dans le morceau. Pas de voix off, pas de silence coupé (plan-séquence).
- **Accroche (0-3 s)** : visage masqué par les mains, puis le premier mot « angel » tombe à 2,2 s pile sur le chant, le geste illustre la parole (« angel eyes » = mains sur les yeux).
- **Déroulé** : 4 blocs de paroles qui se remplissent au rythme du chant, deux ad-libs centrés comme respiration, un dernier mot isolé.
- **Appel à l'action** : aucun dans la vidéo (dans la légende : « out now », crédits, hashtags).
- **Fin / boucle** : « …can never find / you » puis noir : la phrase finit sur le mot qui renvoie au début (« angel eyes »), boucle naturelle.

## 5. Comparaison avec le style 1

Style 1 = la charte (`CHARTE/`, Gilroy et jaune) **et** la DA rouge en test (`DA MIKHA/DECISIONS.md`), utilisée sur les vidéos 4 à 6.

| Point | Style 1 (charte jaune / DA rouge) | Reel De7kD1QhRRX | Identique / différent |
|---|---|---|---|
| Police des sous-titres | Gilroy ExtraBold 75 px / Thunder LC 70 px | Grotesque condensée Medium, très grande (≈ 140 px en 9:16) | Différent |
| Casse | Majuscule au 1er mot de la phrase | Tout en minuscules | Différent |
| Ponctuation | Aucune | Aucune | Identique |
| Mots à l'écran | 1 à 3 (jaune) / groupe long sur 1-2 lignes (rouge) | 10 à 12 mots, 4-5 lignes | Différent |
| Apparition | Groupe entier (jaune) / mot par mot avec montée de 5 images (rouge) | Mot par mot, coupe sèche, 0 image | Proche de la DA rouge « sur fond rouge » (mot par mot sans animation) |
| Places réservées | Oui (DA rouge) | Oui (justification sur le bloc final) | Identique |
| Alignement | Centré | Justifié des deux côtés | Différent |
| Position | Calé par le bas à 1340-1382 px, sous le visage | Ancré en haut, sur les visages ; ad-libs au centre | Différent |
| Couleur / accent | Blanc, jaune #FFB900 ou rouge #F12F19 | Blanc cassé seul, aucun accent | Différent |
| Ombre | Ombre portée (DA rouge) / aucune sauf tenue claire (jaune) | Aucune visible | Différent (DA rouge) |
| Titre d'accroche | Titre en 3 lignes / bloc derrière la tête + riser | Aucun titre : accroche visuelle | Différent |
| Cadrage | Nouveau cadrage à chaque phrase, zooms × 1,06 à × 1,23 | Aucun zoom, caméra à l'épaule | Différent |
| Coupes | Coupes sèches, silences et hésitations coupés | Plan-séquence | Différent (mais un face cam aura toujours des coupes) |
| Séquences d'illustration | Fond blanc / fond rouge grainé, affiches, étiquettes | Aucune | Différent |
| Bruitages | Riser, clic, déclencheur | Aucun | Différent |
| Musique | Fournie, ≈ 8,5 dB sous la voix, coupée net | Le morceau est la bande-son | Coupure nette identique ; niveau sans objet |
| Étalonnage | Rush tel quel | Nuit, très sombre, ombres bleutées | Différent |
| Fin | Rien, arrêt sur la dernière phrase | Dernier mot isolé + 1 image noire, boucle | Proche (pas de carte de fin) |
| Emojis | Aucun | Aucun | Identique |

## 6. Fiche « style 2 » (propositions, prêtes à devenir des règles)

Canevas 1080 × 1920, 30 i/s. Nom de travail : **« bloc justifié »**. Activé par `"da": "bloc"` dans `plan.json` (proposition).

### Sous-titres
- **Police** : Roboto Condensed Medium (gratuite, OFL, à déposer dans `CHARTE/07_typographies/`). Variante plus fidèle à tester : Inter Medium avec étirement vertical × 1,25.
- **Taille** : corps **140 px** (ascendantes ≈ 104 px), interlettrage 0. **Interligne 175 px** (ligne de base à ligne de base).
- **Couleur** : **#F5F5F5**, aucun accent, aucun contour, aucun fond.
- **Ombre** : `drop-shadow(0 4px 12px rgba(0,0,0,.45))` (proposition : absente de la référence, mais ton face cam sera plus clair que ce clip de nuit, et tu as demandé des ombres sur la DA rouge).
- **Casse** : tout en minuscules, « i » et noms propres compris (comme le texte en escalier de la DA rouge) ; nombres en chiffres ; aucune ponctuation.
- **Bloc** : x **195 → 885** (690 px, centré sur 540, hors colonne des boutons). **Une phrase par bloc** (8 à 12 mots), **4 lignes au plus**, 2 à 3 mots par ligne.
- **Remplissage des lignes** : on ajoute des mots tant que la ligne tient dans 690 px avec un espace minimal de 49 px (0,35 corps) ; puis **justification des deux côtés** (premier mot à x 195, dernier mot fini à x 885, espaces égaux). Ligne d'un seul mot : à gauche. Coupure à la largeur, sans chercher le sens (comme la référence) ; un mot trop long pour la ligne seule passe en 120 px (proposition).
- **Position, option A (fidèle)** : ancré par le haut, haut des ascendantes à **y = 300** ; bas du bloc au plus à 300 + 3 × 175 + 140 ≈ 965 px. Il passe sur le visage, comme dans la référence.
- **Position, option B (plus sûre pour un face cam)** : ancré par le bas, dernière ligne de base à **1340 px**, le bloc monte (haut ≥ 640 px).
- **Mot isolé / interjection** (« bref », « voilà », un mot choc, le dernier mot de la vidéo) : bloc d'une ligne **centré**, ligne de base à y ≈ 830 (milieu de la zone sûre, 792), proposition.
- **Apparition** : **mot par mot, coupe sèche, 0 image d'animation**, à l'attaque du mot (temps de l'aligneur) ; chaque mot à sa place finale dès le début du bloc.
- **Sortie** : bloc entier d'un coup, **au plus 18 images (0,6 s) après le dernier mot**, ou à l'arrivée du bloc suivant ; pas de texte pendant une illustration qui montre déjà les mots (règle actuelle conservée).
- **Hook** : pas de titre séparé ; la phrase d'accroche est le premier bloc, mot par mot, dès la première image (proposition). Option : garder le titre en bloc de la DA rouge.

### Montage
- **Coupes** : on garde ta chasse aux hésitations (coupes sèches), mais **cadrage fixe × 1 pendant toute la vidéo** : pas de recadrage par phrase, pas de zoom progressif. Le bloc de texte qui continue de se remplir par-dessus une coupe masque le saut (proposition).
- **Option rythme** : un seul punch-in × 1,10 en coupe sèche sur le mot le plus fort de la vidéo, 1 fois au plus (proposition, absent de la référence).
- **Au tournage** (à ajouter à `FICHE_TOURNAGE.md` si validé) : caméra à la main ou grand-angle en légère contre-plongée, décor réel, lumière basse ; laisser le haut du cadre assez calme pour le bloc (option A).
- **Illustrations** : aucune par défaut ; si besoin, coupe sèche plein cadre sur l'image, le bloc continue par-dessus.
- **Étalonnage** (seulement si le rush s'y prête, à tester sur un rush) : exposition baissée (médiane ≈ 16-25/255), ombres vers **#0E0D12**, tons moyens vers **#4D5A66**, saturation -30 %, peaux préservées. Une LUT à fabriquer dans `CHARTE/06_assets/luts/`.
- **Fin** : dernier mot seul centré, puis **1 image noire** (coupe nette), musique coupée net sur cette image ; phrase finale pensée pour renvoyer à la première (boucle).

### Son
- Voix -14 LUFS, pic -1 dBTP (inchangé).
- Musique fournie par Michaël, ≈ 8,5 dB sous la voix (inchangé), dès la première image puisqu'il n'y a plus de riser (proposition).
- **Aucun bruitage** : ni riser, ni clic, ni déclencheur, ni whoosh. C'est l'écart le plus net avec le style 1.

## 7. Limites et questions pour Michaël

- La référence est un clip musical 16:9, pas un face cam parlé : les tailles en 9:16 sont **déduites** (mise à l'échelle sur une largeur de bloc de 690 px), à vérifier sur une image de ton rush avant toute règle.
- La police est identifiée à l'œil ; si tu connais l'appli utilisée (CapCut, Edits…), on peut trouver la police exacte.
- À trancher : position A (sur le visage) ou B (sous le visage) ; ombre ou pas ; hook sans titre ou avec le titre en bloc ; étalonnage de nuit systématique ou seulement pour les vidéos tournées le soir.
- Fichiers de travail (vidéo, images, transcriptions) dans le scratchpad de la session, pas dans le projet.
