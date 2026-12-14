# Make a "bad phone photo" of the receipt (messy.png) and a clean scan of it (after.png). python3 messy.py
import json, numpy as np
from PIL import Image, ImageFilter, ImageDraw
rng = np.random.default_rng(3); W, H = 1080, 1920
page = np.asarray(Image.open('clean.png').convert('RGB')).astype(float) / 255; ph, pw = page.shape[:2]
yy, xx = np.mgrid[0:ph, 0:pw]
# creases: random fold lines, light on one side, dark on the other
shade = np.zeros((ph, pw))
for _ in range(7):
    a = rng.uniform(0, np.pi); cx, cy = rng.uniform(.2, .8) * pw, rng.uniform(.15, .85) * ph
    d = (xx - cx) * np.cos(a) + (yy - cy) * np.sin(a); w = rng.uniform(25, 60)
    shade += np.sign(d) * np.exp(-np.abs(d) / w) * rng.uniform(.05, .11) - np.exp(-np.abs(d) / 2.5) * .12
def soft(r, x, y, s): return np.exp(-(((xx - x) ** 2 + (yy - y) ** 2) ** .5 - r) ** 2 / (2 * s * s))
ring = soft(95, 690, 1080, 7) * .5 + soft(95, 690, 1080, 22) * .18
coffee = np.array([.55, .35, .18])
def messify(p, k):
    p = p * (1 + k * shade[..., None])
    p = p * (1 - k * ring[..., None] * (1 - coffee))
    return np.clip(p, 0, 1)
dirty = messify(page, 1.0) * np.array([.98, .93, .82])   # yellowed
# scan result: Auto Enhance look (white paper, crisp text, faint trace of creases)
after = np.clip((messify(page, .12) - .04) / .92, 0, 1)
Image.fromarray((after * 255).astype(np.uint8)).save('after.png')
# table: wood grain
g = rng.standard_normal((48, 12)); g = np.asarray(Image.fromarray(((g - g.min()) / np.ptp(g) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(float) / 255
fine = np.asarray(Image.fromarray((rng.random((960, 60)) * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR)).astype(float) / 255
wood = np.array([96, 62, 38]) / 255 * (0.75 + .35 * g[..., None] + .15 * fine[..., None])
bg = Image.fromarray((np.clip(wood, 0, 1) * 255).astype(np.uint8))
d = ImageDraw.Draw(bg, 'RGBA')
d.ellipse((-160, 1540, 260, 1960), fill=(20, 12, 8, 140))                      # mug shadow
d.ellipse((-190, 1500, 230, 1920), fill=(232, 228, 220, 255)); d.ellipse((-150, 1540, 190, 1880), fill=(70, 40, 22, 255))  # mug + coffee
# pen
pen = Image.new('RGBA', (560, 40)); pd = ImageDraw.Draw(pen); pd.rounded_rectangle((0, 6, 540, 34), 14, fill=(28, 44, 110, 255)); pd.polygon([(540, 10), (560, 20), (540, 30)], fill=(200, 200, 200, 255))
pen = pen.rotate(28, expand=True); bg.paste(pen, (560, 120), pen)
# warp page into a tilted quad
Q = [(150, 430), (935, 540), (1000, 1600), (70, 1460)]
src = [(0, 0), (pw, 0), (pw, ph), (0, ph)]
A = []; B = []
for (x, y), (u, v) in zip(Q, src):
    A += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]; B += [u, v]
coef = np.linalg.solve(np.array(A, float), np.array(B, float))
pg = Image.fromarray((dirty * 255).astype(np.uint8)).convert('RGBA').transform((W, H), Image.PERSPECTIVE, coef, Image.BICUBIC)
sh = Image.new('L', (W, H)); ImageDraw.Draw(sh).polygon([(x + 18, y + 26) for x, y in Q], fill=150); sh = sh.filter(ImageFilter.GaussianBlur(22))
bg.paste((10, 6, 4), (0, 0), sh); bg.paste(pg, (0, 0), pg)
img = np.asarray(bg).astype(float) / 255
Y, X = np.mgrid[0:H, 0:W]
light = .52 + .48 * np.exp(-((X - 150) ** 2 + (Y - 700) ** 2) / (2 * 900 ** 2))      # dim room, lamp at left
hand = 1 - .62 * np.exp(-(((X - 860) / 380) ** 2 + ((Y - 760) / 520) ** 2) ** 1.4)    # hand shadow, top right
img = img * light[..., None] * hand[..., None] * np.array([1, .96, .86])
img += rng.normal(0, .025, img.shape)
Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.1)).save('messy.png')
json.dump(Q, open('quad.json', 'w')); print('ok')
