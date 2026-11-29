import sys, io, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
S = sys.argv[1]; F = f"{S}/fonts"; rng = np.random.default_rng(3)
P = [("1. Roboto Condensed Regular", f"{F}/RobotoCondensed.ttf", 0, b"Regular"),
     ("2. Roboto Condensed Light", f"{F}/RobotoCondensed.ttf", 0, b"Light"),
     ("3. Barlow Condensed Regular", f"{F}/BarlowCondensed-Regular.ttf", 0, None),
     ("4. Barlow Condensed Light", f"{F}/BarlowCondensed-Light.ttf", 0, None),
     ("5. Oswald Light", f"{F}/Oswald.ttf", 0, b"Light"),
     ("6. Oswald ExtraLight", f"{F}/Oswald.ttf", 0, b"ExtraLight"),
     ("7. Avenir Next Condensed Regular", "/System/Library/Fonts/Avenir Next Condensed.ttc", 7, None),
     ("8. Pathway Gothic One", f"{F}/PathwayGothicOne-Regular.ttf", 0, None)]
W, H = 1080, 1920
fond = ImageEnhance.Brightness(Image.open(f"{S}/fond.jpg").convert("RGB")).enhance(0.86)
yy, xx = np.mgrid[0:H, 0:W]
def nz():
    n = Image.fromarray((rng.random((H//3, W//3))*255).astype(np.uint8)).resize((W, H), Image.BICUBIC); return (np.asarray(n)/255-0.5)*3.6
IY = np.clip(yy+nz(), 0, H-1).astype(int); IX = np.clip(xx+nz(), 0, W-1).astype(int)
mots = "je vais vous parler de far away".split()
X0, X1, Y0, INTER = 130, 950, 230, 172
BL = Image.new("RGB", (W, H), "#F5F5F5"); lab = ImageFont.truetype("/System/Library/Fonts/HelveticaNeue.ttc", 22)
out = []
for nom, p, idx, var in P:
    f = ImageFont.truetype(p, 140, index=idx)
    if var: f.set_variation_by_name(var)
    m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m)
    lignes, cur = [], []
    for w in mots:
        e = cur + [w]
        if sum(d.textlength(x, font=f) for x in e) + 34*(len(e)-1) > X1-X0 and cur: lignes.append(cur); cur = [w]
        else: cur = e
    lignes.append(cur)
    for k, l in enumerate(lignes):
        ws = [d.textlength(x, font=f) for x in l]; just = k < len(lignes)-1 and len(l) > 1
        gap = (X1-X0-sum(ws))/(len(l)-1) if just else 34; x = X0
        for w, wi in zip(l, ws): d.text((x, Y0+k*INTER), w, font=f, fill=255); x += wi+gap
    r = Image.fromarray(np.asarray(m)[IY, IX].astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))
    g = r.filter(ImageFilter.GaussianBlur(6)).point(lambda v: v*0.35)
    im = Image.composite(BL, Image.composite(BL, fond, g), r)
    a = np.asarray(im).astype(np.float32) + rng.normal(0, 7, (H, W))[..., None]; im = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    b = io.BytesIO(); im.resize((720, 1280), Image.BILINEAR).save(b, "JPEG", quality=30); comp = Image.open(b).resize((W, H), Image.BICUBIC)
    im = Image.composite(comp, im, r.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(6)))
    t = im.crop((0, 120, W, 1000)).resize((540, 440), Image.LANCZOS)
    c = Image.new("RGB", (540, 476), "black"); c.paste(t, (0, 0)); ImageDraw.Draw(c).text((8, 446), nom, font=lab, fill="#FFD400"); out.append(c)
pl = Image.new("RGB", (540*4, 476*2), "black")
for i, c in enumerate(out): pl.paste(c, ((i%4)*540, (i//4)*476))
pl.save(f"{S}/typos-fines.jpg", quality=90)
