import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
S = sys.argv[1]
rng = np.random.default_rng(1)
fond = ImageEnhance.Brightness(Image.open(f"{S}/../typos/fond.jpg").convert("RGB")).enhance(0.45)
fond = fond.crop((0, 150, 1080, 750))
f = ImageFont.truetype(f"{S}/fonts/RobotoCondensed.ttf", 150); f.set_variation_by_name(b"Medium")
def calque():
    m = Image.new("L", fond.size, 0); d = ImageDraw.Draw(m)
    d.text((150, 120), "je vais vous", font=f, fill=255); d.text((150, 300), "FAR AWAY", font=f, fill=255)
    return m
def compo(m, glow=0, grain=0):
    im = fond.copy()
    if glow:
        g = m.filter(ImageFilter.GaussianBlur(glow)); im = Image.composite(Image.new("RGB", im.size, "#F5F5F5"), im, g.point(lambda v: v*0.35))
    im = Image.composite(Image.new("RGB", im.size, "#F5F5F5"), im, m)
    if grain:
        a = np.asarray(im).astype(np.float32); a += rng.normal(0, grain, a.shape[:2])[..., None]; im = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    return im
def rugueux(m, amp=2.5, echelle=3):
    a = np.asarray(m).astype(np.float32); h, w = a.shape
    n = Image.fromarray((rng.random((h//echelle, w//echelle))*255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
    n2 = Image.fromarray((rng.random((h//echelle, w//echelle))*255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
    dx = (np.asarray(n)/255-0.5)*2*amp; dy = (np.asarray(n2)/255-0.5)*2*amp
    yy, xx = np.mgrid[0:h, 0:w]
    out = a[np.clip(yy+dy, 0, h-1).astype(int), np.clip(xx+dx, 0, w-1).astype(int)]
    return Image.fromarray(out.astype(np.uint8))
def compresse(im, q=18):
    p = f"{S}/_tmp.jpg"; small = im.resize((im.width*2//3, im.height*2//3), Image.BILINEAR); small.save(p, quality=q)
    return Image.open(p).resize(im.size, Image.BICUBIC)
m = calque()
variantes = [
 ("A. Net (ce que je t'ai montré)", compo(m)),
 ("B. Flou léger + halo", compo(m.filter(ImageFilter.GaussianBlur(1.2)), glow=6)),
 ("C. B + grain sur toute l'image", compo(m.filter(ImageFilter.GaussianBlur(1.0)), glow=6, grain=9)),
 ("D. Bords rugueux (encre) + grain", compo(rugueux(m).filter(ImageFilter.GaussianBlur(0.8)), grain=8)),
 ("E. Passage compression (effet reel)", compresse(compo(m.filter(ImageFilter.GaussianBlur(0.8)), glow=4))),
 ("F. Tout : rugueux + halo + grain + compression", compresse(compo(rugueux(m, 1.8).filter(ImageFilter.GaussianBlur(0.8)), glow=6, grain=7), 30)),
]
lab = ImageFont.truetype("/System/Library/Fonts/HelveticaNeue.ttc", 30)
cases = []
for nom, im in variantes:
    z = im.crop((130, 280, 640, 500)).resize((1020, 440), Image.LANCZOS)
    c = Image.new("RGB", (1020, 490), "black"); c.paste(z, (0, 0)); ImageDraw.Draw(c).text((10, 448), nom, font=lab, fill="#FFD400"); cases.append(c)
o = Image.open(f"{S}/orig.png"); W, H = o.size
z = o.crop((int(W*0.555), int(H*0.135), int(W*0.70), int(H*0.255))).resize((1020, 440), Image.LANCZOS)
c = Image.new("RGB", (1020, 490), "black"); c.paste(z, (0, 0)); ImageDraw.Draw(c).text((10, 448), "Clip d'origine (zoom)", font=lab, fill="#FFD400")
cases.insert(0, c)
pl = Image.new("RGB", (2040, 490*4), "black")
for i, c in enumerate(cases): pl.paste(c, ((i%2)*1020, (i//2)*490))
pl.save(f"{S}/textures.jpg", quality=90)
