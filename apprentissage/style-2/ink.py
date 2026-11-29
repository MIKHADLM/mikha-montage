import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
S = sys.argv[1]; rng = np.random.default_rng(5)
W, H = 1080, 600
fond = ImageEnhance.Brightness(Image.open(f"{S}/fond.jpg").convert("RGB")).enhance(0.5).crop((0, 150, 1080, 750))
f = ImageFont.truetype(f"{S}/fonts/RobotoCondensed.ttf", 150); f.set_variation_by_name(b"Regular")
m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m); d.text((150, 140), "far away", font=f, fill=255)
BL = Image.new("RGB", (W, H), "#F5F5F5")
def nz(e):
    return np.asarray(Image.fromarray((rng.random((H//e, W//e))*255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32)/255
def ink(m, flou=2.5, seuil=0.42, var=0.18, halo=0.35):
    b = np.asarray(m.filter(ImageFilter.GaussianBlur(flou))).astype(np.float32)/255
    s = seuil + (nz(4)-0.5)*2*var*0.6 + (nz(12)-0.5)*2*var*0.4
    a = np.clip((b - s)*6 + 0.5, 0, 1)  # bord qui bave de façon irrégulière, adouci
    core = Image.fromarray((a*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.7))
    g = core.filter(ImageFilter.GaussianBlur(7)).point(lambda v: v*halo)
    im = Image.composite(BL, Image.composite(BL, fond, g), core)
    x = np.asarray(im).astype(np.float32) + rng.normal(0, 6, (H, W))[..., None]
    return Image.fromarray(x.clip(0, 255).astype(np.uint8))
V = [("A. Sans ink bleed (F actuel)", None), ("B. Ink bleed léger", dict(flou=1.8, seuil=0.45, var=0.12)),
     ("C. Ink bleed moyen", dict(flou=2.6, seuil=0.42, var=0.18)), ("D. Ink bleed fort", dict(flou=3.6, seuil=0.38, var=0.25))]
lab = ImageFont.truetype("/System/Library/Fonts/HelveticaNeue.ttc", 28); cases = []
o = Image.open(f"{S}/orig.png"); Wo, Ho = o.size
z = o.crop((int(Wo*0.555), int(Ho*0.135), int(Wo*0.70), int(Ho*0.255))).resize((900, 380), Image.LANCZOS)
c = Image.new("RGB", (900, 420), "black"); c.paste(z, (0, 0)); ImageDraw.Draw(c).text((10, 386), "Clip d'origine (zoom)", font=lab, fill="#FFD400"); cases.append(c)
for nom, p in V:
    if p is None:
        r = m.filter(ImageFilter.GaussianBlur(0.8)); g = r.filter(ImageFilter.GaussianBlur(6)).point(lambda v: v*0.35)
        im = Image.composite(BL, Image.composite(BL, fond, g), r)
    else: im = ink(m, **p)
    z = im.crop((130, 130, 700, 370)).resize((900, 380), Image.LANCZOS)
    c = Image.new("RGB", (900, 420), "black"); c.paste(z, (0, 0)); ImageDraw.Draw(c).text((10, 386), nom, font=lab, fill="#FFD400"); cases.append(c)
cases.append(Image.new("RGB", (900, 420), "black"))
pl = Image.new("RGB", (1800, 420*3), "black")
for i, c in enumerate(cases): pl.paste(c, ((i%2)*900, (i//2)*420))
pl.save(f"{S}/ink.jpg", quality=90)
