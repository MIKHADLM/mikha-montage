import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
S = sys.argv[1]; rng = np.random.default_rng(5)
W, H = 1080, 1920
fond = ImageEnhance.Brightness(Image.open(f"{S}/fond.jpg").convert("RGB")).enhance(0.86)
f = ImageFont.truetype(f"{S}/fonts/RobotoCondensed.ttf", 140); f.set_variation_by_name(b"Light")
BL = Image.new("RGB", (W, H), "#F5F5F5")
def nz(e): return np.asarray(Image.fromarray((rng.random((H//e, W//e))*255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32)/255
N4, N12 = nz(4), nz(12)
def largeur(w, tr): return f.getlength(w) + tr*(len(w)-1)
def mot(d, x, y, w, tr):
    for i, ch in enumerate(w): d.text((x + f.getlength(w[:i]) + tr*i, y), ch, font=f, fill=255)
def rendu(tr):
    m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m)
    mots = "je vais vous parler de far away".split(); X0, X1, Y0, I, G = 130, 950, 230, 172, 30
    L, cur = [], []
    for w in mots:
        e = cur+[w]
        if sum(largeur(x, tr) for x in e) + G*(len(e)-1) > X1-X0 and cur: L.append(cur); cur = [w]
        else: cur = e
    L.append(cur)
    for k, l in enumerate(L):
        ws = [largeur(x, tr) for x in l]; j = k < len(L)-1 and len(l) > 1
        gap = (X1-X0-sum(ws))/(len(l)-1) if j else G; x = X0
        for w, wi in zip(l, ws): mot(d, x, Y0+k*I, w, tr); x += wi+gap
    b = np.asarray(m.filter(ImageFilter.GaussianBlur(1.8))).astype(np.float32)/255
    s = 0.45 + (N4-0.5)*2*0.12*0.6 + (N12-0.5)*2*0.12*0.4
    a = np.clip((b-s)*6+0.5, 0, 1)
    core = Image.fromarray((a*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.7))
    g = core.filter(ImageFilter.GaussianBlur(7)).point(lambda v: v*0.35)
    im = Image.composite(BL, Image.composite(BL, fond, g), core)
    x = np.asarray(im).astype(np.float32) + rng.normal(0, 6, (H, W))[..., None]
    return Image.fromarray(x.clip(0, 255).astype(np.uint8))
lab = ImageFont.truetype("/System/Library/Fonts/HelveticaNeue.ttc", 26); out = []
for nom, tr in [("A. Espacement normal", 0), ("B. Serré -4 px", -4), ("C. Plus serré -8 px", -8), ("D. Très serré -12 px", -12)]:
    t = rendu(tr).crop((0, 120, W, 1000)).resize((540, 440), Image.LANCZOS)
    c = Image.new("RGB", (540, 476), "black"); c.paste(t, (0, 0)); ImageDraw.Draw(c).text((8, 446), nom, font=lab, fill="#FFD400"); out.append(c)
pl = Image.new("RGB", (1080, 952), "black")
for i, c in enumerate(out): pl.paste(c, ((i%2)*540, (i//2)*476))
pl.save(f"{S}/track.jpg", quality=90)
