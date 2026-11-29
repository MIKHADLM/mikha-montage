import json, sys, re, subprocess, io, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
V, S = sys.argv[1:3]
W, H, FPS = 1080, 1920, 30
c = json.load(open(f"{V}/transcription/decoupage.json"))
mm = json.load(open(f"{V}/transcription/mots_montage.json"))["mots"]
segs = c["segments"]
def t_montage(t):
    for s in segs:
        if s["sourceDebutS"] - 0.05 <= t <= s["sourceFinS"] + 0.05:
            return s["montageDebutS"] + max(0, t - s["sourceDebutS"])
    return None
mots = []
for w in mm:
    t = t_montage(w["debutS"])
    if t is None: continue
    txt = re.sub(r"[.,!?;:«»\"]", "", w["texte"]).lower()
    mots.append(dict(t=t, txt=txt, phrase=w["phrase"]))
font = ImageFont.truetype(f"{S}/fonts/RobotoCondensed.ttf", 140); font.set_variation_by_name(b"Medium")
X0, X1, Y0, INTER, MAXL, GAPMIN = 130, 950, 230, 172, 4, 34
mesure = ImageDraw.Draw(Image.new("L", (10, 10)))
# blocs : par phrase, 4 lignes max
blocs, cur, lignes, ligne = [], None, [], []
def ferme():
    global lignes, ligne
    if ligne: lignes.append(ligne)
    if lignes: blocs.append(lignes)
    lignes, ligne = [], []
prev = None
for m in mots:
    if prev is not None and m["phrase"] != prev: ferme()
    prev = m["phrase"]
    essai = ligne + [m]
    w = sum(mesure.textlength(x["txt"], font=font) for x in essai) + GAPMIN*(len(essai)-1)
    if w > X1 - X0 and ligne:
        lignes.append(ligne); ligne = [m]
        if len(lignes) == MAXL: blocs.append(lignes); lignes = []
    else: ligne = essai
ferme()
# positions
items = []  # (t_apparition, t_fin_bloc, x, y, txt)
fin_total = c["dureeMontageS"]
for bi, b in enumerate(blocs):
    debut_suiv = blocs[bi+1][0][0]["t"] if bi+1 < len(blocs) else fin_total
    for li, l in enumerate(b):
        y = Y0 + li*INTER
        ws = [mesure.textlength(x["txt"], font=font) for x in l]
        justif = li < len(b)-1 and len(l) > 1
        gap = (X1-X0-sum(ws))/(len(l)-1) if justif else GAPMIN
        x = X0
        for m, w in zip(l, ws):
            items.append((m["t"], debut_suiv, x, y, m["txt"])); x += w + gap
rng = np.random.default_rng(7)
def bruit(echelle=3, amp=1.8):
    h, w = H, W
    n1 = np.asarray(Image.fromarray((rng.random((h//echelle, w//echelle))*255).astype(np.uint8)).resize((w, h), Image.BICUBIC))
    n2 = np.asarray(Image.fromarray((rng.random((h//echelle, w//echelle))*255).astype(np.uint8)).resize((w, h), Image.BICUBIC))
    return (n1/255-0.5)*2*amp, (n2/255-0.5)*2*amp
DX, DY = bruit()
yy, xx = np.mgrid[0:H, 0:W]
IY = np.clip(yy+DY, 0, H-1).astype(int); IX = np.clip(xx+DX, 0, W-1).astype(int)
cache = {}
def masque(t):
    vis = tuple(i for i, it in enumerate(items) if it[0] <= t < it[1])
    if vis in cache: return cache[vis]
    m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m)
    for i in vis: d.text((items[i][2], items[i][3]), items[i][4], font=font, fill=255)
    a = np.asarray(m)[IY, IX]
    r = Image.fromarray(a.astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8))
    g = r.filter(ImageFilter.GaussianBlur(6)).point(lambda v: v*0.35)
    cache.clear(); cache[vis] = (r, g, len(vis) > 0)
    return cache[vis]
BLANC = Image.new("RGB", (W, H), "#F5F5F5")
lire = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", f"{S}/base.mp4", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
ecrire = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", f"{S}/base.mp4", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "copy", "-shortest", f"{S}/style2_exemple_v01.mp4"], stdin=subprocess.PIPE)
k = 0
while True:
    raw = lire.stdout.read(W*H*3)
    if len(raw) < W*H*3: break
    t = k / FPS
    fr = Image.frombytes("RGB", (W, H), raw)
    fr = ImageEnhance.Brightness(fr).enhance(0.86)
    r, g, has = masque(t)
    if has:
        im = Image.composite(BLANC, fr, g); im = Image.composite(BLANC, im, r)
        a = np.asarray(im).astype(np.float32); a += rng.normal(0, 7, (H, W))[..., None]
        im = Image.fromarray(a.clip(0, 255).astype(np.uint8))
        # compression locale sur la zone du texte seulement
        buf = io.BytesIO(); im.resize((W*2//3, H*2//3), Image.BILINEAR).save(buf, "JPEG", quality=30)
        comp = Image.open(buf).resize((W, H), Image.BICUBIC)
        zone = r.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(6))
        im = Image.composite(comp, im, zone)
    else:
        a = np.asarray(fr).astype(np.float32); a += rng.normal(0, 7, (H, W))[..., None]
        im = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    ecrire.stdin.write(im.tobytes()); k += 1
ecrire.stdin.close(); ecrire.wait()
print(k, "images,", len(blocs), "blocs,", len(mots), "mots")
