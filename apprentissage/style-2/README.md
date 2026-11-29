# Style 2 « bloc justifié » : prototype validé

> Validé par Michaël le 2026-11-29 (« Ok style ») sur l'exemple v05 (vidéo 6). Intégré au skill
> `montage-facecam` (section « Style 2 ») et à Remotion (`remotion/src/style2/`, `"style": 2`).
> Analyse de départ : `../style-2-analyse-De7kD1QhRRX.md`, planche `../style-2-planche.jpg`.

| Fichier | Rôle |
|---|---|
| `style2_v05.py` | Rendu validé (valeurs de référence) : Roboto Condensed Light 140 px, approche -12 px, bloc x 130 → 950, haut 230, interligne 172, encre « C » (flou 2,6, seuil 0,42, variation 0,18), halo 7 à 35 %, grain 7, compression JPEG locale, image × 0,86 |
| `style2.py`, `style2_v04.py` | Versions précédentes (v01, v04 : approche -8 px) |
| `texture.py`, `ink.py`, `fines.py`, `track.py`, `rend.py` | Planches de choix : textures A à F, ink bleed A à D, graisses fines, approche, polices |
| `fonts/` | Polices libres testées (Google Fonts) |
| `planches/` | Planches de choix, images de l'exemple v05, comparaison Remotion / v05 |
| `fond.jpg` | Image de fond des planches |

Relancer le prototype : `python3 style2_v05.py <a_monter/6> <dossier avec fonts/ et base.mp4>`
(Python avec numpy et Pillow, ex. venv earshot ; `base.mp4` = face cam seul monté de la vidéo 6, non
gardé car trop lourd : à refaire avec `remotion/scripts/exporter_facecam.py`).
