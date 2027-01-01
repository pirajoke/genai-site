"""Картинки французской версии (/fr/): заставка, марка, полоса деревни, портреты и виньетки карты.
Исходники (Figma AI, гравюра): shot/fr-hero-src.png (1536×864), shot/fr-portraits-src.png (3×3 портрета).
Запуск: python3 shot/fr-assets.py"""
import os, numpy as np
from PIL import Image, ImageFilter
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S = os.path.join(R, 'site')
hero = Image.open(os.path.join(R, 'shot', 'fr-hero-src.png')).convert('RGB')
def cut_sky(im, ramp):  # небо → прозрачность (как scene.py), мягкий левый край
    a = np.asarray(im).astype(np.int16); sky = np.median(a[5:50, 60:420].reshape(-1, 3), 0)
    d = np.sqrt(((a - sky) ** 2).sum(-1)); al = (np.clip((d - 18) / 22, 0, 1) * 255).astype(np.uint8)
    al = np.asarray(Image.fromarray(al).filter(ImageFilter.MedianFilter(3))).astype(float)
    if ramp: al *= np.clip(np.arange(im.width) / ramp, 0, 1)[None]
    return Image.fromarray(np.dstack([a.astype(np.uint8), al.astype(np.uint8)]), 'RGBA')
# заставка 1639×850, прижата вправо
h = hero.resize((round(hero.width * 850 / hero.height), 850), Image.LANCZOS)
o = Image.new('RGBA', (1639, 850)); o.paste(cut_sky(h, 260), (1639 - h.width, 0)); o.save(os.path.join(S, 'fr', 'scene.webp'), quality=88, method=6)
# полоса деревни 2488×850 (низ и середина заставки)
b = hero.crop((0, 340, 1536, 864)); b = b.resize((2488, round(b.height * 2488 / b.width)), Image.LANCZOS).crop((0, 0, 2488, 850))
cut_sky(b, 0).save(os.path.join(S, 'fr', 'village.webp'), quality=85, method=6)
# портреты: сетка 3×3
g = Image.open(os.path.join(R, 'shot', 'fr-portraits-src.png')).convert('RGB'); c = g.width / 3
cell = lambda r, k, pad=0: g.crop((round(k * c) + pad, round(r * c) + pad, round((k + 1) * c) - pad, round((r + 1) * c) - pad))
NAMES = [['antoine', 'jean', 'marie'], ['francois', 'joseph', 'anne'], ['claudine', 'paul', 'jeanne']]
for r, row in enumerate(NAMES):
    for k, n in enumerate(row): cell(r, k, 6).resize((220, 220), Image.LANCZOS).save(os.path.join(S, 'fr', 'rod', f'f-{n}.webp'), quality=86)
# марка: крестьянин в шляпе на серо-голубой бумаге (как p2-eu)
st = np.asarray(cell(0, 0, 0).resize((420, 420), Image.LANCZOS)).astype(float) * (np.array([196, 210, 222]) / 255)
Image.fromarray(st.clip(0, 255).astype(np.uint8)).save(os.path.join(S, 'fr', 'p2.webp'), quality=88)
# виньетки карты: синий дуотон, мягкий овал
def vig(box, w, name):
    im = hero.crop(box).convert('L'); im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    t = np.asarray(im).astype(float)[..., None] / 255; ink, pap = np.array([31, 63, 102]), np.array([236, 241, 247])
    rgb = ink + (pap - ink) * t; H, W = im.height, im.width; y, x = np.mgrid[0:H, 0:W]
    e = ((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2; al = np.clip((1 - e) / .35, 0, 1) * np.clip((1 - t[..., 0]) * 3.2, 0, 1)
    Image.fromarray(np.dstack([rgb, al[..., None] * 255]).astype(np.uint8), 'RGBA').save(os.path.join(S, 'fr', 'rod', name), quality=88)
vig((0, 170, 420, 600), 360, 'v-house.webp')
vig((1000, 0, 1530, 560), 360, 'v-church.webp')
print(sorted(os.listdir(os.path.join(S, 'fr', 'rod'))))
