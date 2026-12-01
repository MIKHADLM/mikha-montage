# PLAN DE MONTAGE : vidéo 7 (test style 2, sous-titres)

> **Rôle :** plan du test « style 2 » sur le rush « Timeline 1 - test étalonnage Claude ». **Statut :** v01 à relire par Michaël, rien de validé.

## Demande (Michaël, Telegram privé, 30/11/2026 ~21h40, extrait fourni)

« Je viens de rajouter une vidéo [...] Timeline 1 - test étalonnage Claude [...] J'aimerais qu'on y applique le style numéro deux en terme de sous-titres »

## Rush

`rush.mp4` : 1400 x 960 (pas 9:16), 25 i/s, 72 s, h264 bt709, un homme face cam à droite du cadre, pièce sombre, micro devant. Test d'étalonnage : **aucune retouche de couleur** (seule la luminosité -14 % propre au style 2 est appliquée par le style, voir ci-dessous).

## Choix de format (à juger par Michaël)

Le style 2 est dessiné pour un canevas 1080 x 1920 (bloc à x 130 → 950, haut à 230 px, zone sûre Instagram/TikTok de `FORMATS.md`). Le rush est large (1,46:1) et le visage est à droite : un recadrage centré sur l'image ferait perdre l'homme.

**Variante rendue (v01) : canevas 9:16 1080 x 1920, rush recadré sur le visage** (`rush_9x16.mp4`) : fenêtre de 635 x 960 px du rush (x 757 → 1392, visage au centre), agrandie ×1,7 (1080 x 1632), posée en bas du canevas ; bande de 288 px au-dessus, noire, avec un fondu de 150 px vers l'image. Conséquence : le haut du crâne tombe vers y 530, comme sur l'exemple v05 de la vidéo 6 ; le bloc de texte (230 → ~900) est donc surtout au-dessus et sur le haut du front, sur fond sombre.
- Pour : format Reels / TikTok / Shorts, le style 2 est rendu tel que validé, bloc dans la zone sûre.
- Contre : l'image est agrandie ×1,7 (plus molle, grain du rush amplifié) et seule une partie du cadre reste (micro, tableau, rideau gauche perdus). Le fondu en haut est un ajout.

**Autre variante non rendue : format natif 1400 x 960.** Elle demanderait de faire varier la taille du canevas Remotion et toutes les valeurs du style 2 (`remotion/src/style2/tokens.ts`, 1080 px de large), ce qui n'est pas à bas coût et sortirait du style validé. Si tu la préfères, à dire : je la prépare séparément.

## Découpage (aucune coupe, test de sous-titres)

Vidéo gardée entière (72 s) : un seul segment, aucune hésitation retirée (rien de signalé par le contrôle des hésitations : voix continue, pas de doublon). Le style 2 ne l'impose pas.

Contenu sonore : la voix de Michaël (0 → 5,3 s ; 16 → 28,6 s ; 33 → 47,5 s), et des extraits de la chanson (« Far Away » de Smils) aux temps 5,3 → 16 s, 28,6 → 33 s, 47,5 → 56 s (non sous-titrés : instrumental / paroles chantées pas reprises) et l'extrait final 56 → 70,5 s (paroles chantées, **sous-titrées**).
- Alignement : l'aligneur dérivait sur la prise entière à cause des extraits musicaux ; mots alignés par 4 fenêtres (voix) et l'extrait final aligné à part. Temps des paroles chantées : moins sûrs (±0,5 s possible).
- Orthographe : « Smils » = reconnaissance whisper, à confirmer. Texte relu : `transcription/choix.json`.

## Style 2

`"style": 2` dans `plan.json` : face cam seul, image -14 %, grain, sous-titres Roboto Condensed Light 140 px en minuscules sans ponctuation, bloc de 4 lignes au plus, une phrase par bloc (les phrases se coupent aux points du texte relu), mot par mot en coupe sèche. Aucun hook, zoom, bruitage, musique ajoutés.

## Questions pour Michaël

1. Format : 9:16 recadré (v01) ou natif 1400 x 960 ?
2. Sous-titrer aussi les extraits chantés 5 → 16 s, 29 → 33 s, 47 → 56 s (paroles non reprises) ?
3. Orthographe de « Smils » ; faut-il sous-titrer les paroles de l'extrait final ?
