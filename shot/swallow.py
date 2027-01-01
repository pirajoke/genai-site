"""Ласточка с письмом вместо голубя для /en/ и /fr/: site/eu/wings.webp (4 кадра) и site/eu/bird.webp.
Исходники Figma AI: shot/swallow-wings-src.png, shot/swallow-src.png. Запуск: python3 shot/swallow.py"""
import os, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def cut(path):  # белый фон, связанный с краем, становится прозрачным
    im = Image.open(path).convert('RGBA'); w = Image.new('RGBA', im.size, 'white'); w.alpha_composite(im); a = np.asarray(w.convert('RGB')); lab, _ = nd.label(a.min(-1) > 238)
    edge = np.unique(np.r_[lab[0], lab[-1], lab[:, 0], lab[:, -1]]); return a, ~np.isin(lab, edge[edge > 0])
def sticker(rgb, m, size, place, r):  # белая кайма, как у наклеек на сайте
    w, h = rgb.shape[1], rgb.shape[0]; sc, ox, oy = place; im = Image.fromarray(np.dstack([rgb, (m * 255).astype(np.uint8)]), 'RGBA').resize((round(w * sc), round(h * sc)), Image.LANCZOS)
    c = Image.new('RGBA', size); c.paste(im, (round(ox), round(oy))); al = c.getchannel('A')
    o = Image.new('RGBA', size, (255, 255, 255, 0)); o.putalpha(al.filter(ImageFilter.MaxFilter(2 * r + 1)).filter(ImageFilter.GaussianBlur(.8))); o.alpha_composite(c); return o
a, m = cut(os.path.join(R, 'shot', 'swallow-wings-src.png')); lab, n = nd.label(nd.binary_dilation(m, iterations=2)); sz = nd.sum(m, lab, range(1, n + 1))
ids = sorted([i + 1 for i in np.argsort(sz)[-4:]], key=lambda i: nd.find_objects(lab)[i - 1][1].start); fr = []
for i in ids:
    k = m & (lab == i); ys, xs = np.where(k); x1 = xs.max() + 1; env = ys[xs > x1 - 20].mean(); fr.append((k, xs.min(), x1, ys.min() - env, ys.max() + 1 - env, env))
W, H, P = 449, 490, 9; sc = min((W - 2 * P) / max(f[2] - f[1] for f in fr), (H - 2 * P) / (max(f[4] for f in fr) - min(f[3] for f in fr))); top = min(f[3] for f in fr); bot = max(f[4] for f in fr)
sheet = Image.new('RGBA', (W * 4, H))
for j, (k, x0, x1, t, b, env) in enumerate(fr):
    y0 = int(env + t); y1 = int(env + b) + 1
    sheet.paste(sticker(a[y0:y1, x0:x1], k[y0:y1, x0:x1], (W, H), (sc, W - P - (x1 - x0) * sc, (H - (bot - top) * sc) / 2 + (t - top) * sc), 3), (j * W, 0))
sheet.save(os.path.join(R, 'site', 'eu', 'wings.webp'), quality=88, method=6)
a, m = cut(os.path.join(R, 'shot', 'swallow-src.png')); ys, xs = np.where(m); x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1; sc = min(1500 / (x1 - x0), 1000 / (y1 - y0))
sticker(a[y0:y1, x0:x1], m[y0:y1, x0:x1], (1560, 1060), (sc, (1560 - (x1 - x0) * sc) / 2, (1060 - (y1 - y0) * sc) / 2), 8).save(os.path.join(R, 'site', 'eu', 'bird.webp'), quality=86, method=6)
