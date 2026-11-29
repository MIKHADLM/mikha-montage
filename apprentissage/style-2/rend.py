import sys
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
S, D, C = sys.argv[1:4]
F = f"{S}/fonts"
polices = [
 ("1. Roboto Condensed (proche du clip)", f"{F}/RobotoCondensed.ttf", 0, b"Medium"),
 ("2. Helvetica Neue Condensed (Mac)", "/System/Library/Fonts/HelveticaNeue.ttc", None, None),
 ("3. Avenir Next Condensed (Mac)", "/System/Library/Fonts/Avenir Next Condensed.ttc", None, None),
 ("4. Oswald", f"{F}/Oswald.ttf", 0, b"Regular"),
 ("5. Barlow Condensed", f"{F}/BarlowCondensed-Medium.ttf", 0, None),
 ("6. Archivo Narrow", f"{F}/ArchivoNarrow.ttf", 0, b"Medium"),
 ("7. Saira Condensed", f"{F}/SairaCondensed-Medium.ttf", 0, None),
 ("8. Pathway Gothic One", f"{F}/PathwayGothicOne-Regular.ttf", 0, None),
 ("9. League Gothic", f"{F}/LeagueGothic.ttf", 0, None),
 ("10. Bebas Neue", f"{F}/BebasNeue-Regular.ttf", 0, None),
 ("11. Anton (ta DA)", f"{D}/Anton-Regular.ttf", 0, None),
 ("12. Thunder (ta DA)", f"{D}/Thunder-LC.ttf", 0, None),
]
def trouve_index(path, mots):
    for i in range(30):
        try:
            f = ImageFont.truetype(path, 40, index=i)
        except Exception: break
        n = " ".join(f.getname()).lower()
        if all(m in n for m in mots) and "italic" not in n and "oblique" not in n: return i
    return 0
mots = "je vais vous parler de FAR AWAY".split()
fond = ImageEnhance.Brightness(Image.open(f"{S}/fond.jpg").convert("RGB")).enhance(0.75)
X0, X1, Y0, TAILLE, INTER = 150, 930, 260, 140, 170
vignettes = []
for nom, path, idx, var in polices:
    if idx is None:
        idx = trouve_index(path, ["condensed", "medium"]) or trouve_index(path, ["condensed", "bold"]) or trouve_index(path, ["condensed"])
    f = ImageFont.truetype(path, TAILLE, index=idx)
    if var:
        try: f.set_variation_by_name(var)
        except Exception: pass
    im = fond.copy(); d = ImageDraw.Draw(im)
    lignes, cur = [], []
    for m in mots:
        essai = cur + [m]
        w = sum(d.textlength(x, font=f) for x in essai) + 30*(len(essai)-1)
        if w > X1-X0 and cur: lignes.append(cur); cur = [m]
        else: cur = essai
    lignes.append(cur)
    for k, l in enumerate(lignes):
        y = Y0 + k*INTER
        ws = [d.textlength(x, font=f) for x in l]
        if k < len(lignes)-1 and len(l) > 1:
            gap = (X1-X0-sum(ws))/(len(l)-1); x = X0
            for m, w in zip(l, ws): d.text((x, y), m, font=f, fill="#F5F5F5"); x += w+gap
        else:
            x = X0
            for m, w in zip(l, ws): d.text((x, y), m, font=f, fill="#F5F5F5"); x += w+32
    t = im.resize((360, 640))
    dd = ImageDraw.Draw(t); dd.rectangle((0, 600, 360, 640), fill="black")
    dd.text((8, 606), nom, font=ImageFont.truetype("/System/Library/Fonts/HelveticaNeue.ttc", 22), fill="#FFD400")
    vignettes.append(t)
    print(nom, "->", " ".join(f.getname()))
planche = Image.new("RGB", (360*4, 640*3), "black")
for i, v in enumerate(vignettes): planche.paste(v, ((i%4)*360, (i//4)*640))
planche.save(f"{S}/typos-far-away.jpg", quality=88)
