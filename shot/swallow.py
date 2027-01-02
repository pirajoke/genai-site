"""Ласточка с письмом для /en/ и /fr/: site/eu/wings.webp (полоса кадров взмаха) и site/eu/bird.webp (крупная, у цен).
Исходник один, Figma AI: shot/swallow-src.png. Крылья отделяются от тела и гнутся от плеча: линия плеча стоит на месте,
кончик крыла отстаёт. Видны оба крыла во всех кадрах: с одним крылом птица читалась как рыба (Макс, 02.01).
Запуск: python3 shot/swallow.py (нужны numpy, scipy, Pillow); печатает ширину и высоту кадра для CSS."""
import os, sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as nd
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
N, FW = 11, 340                       # кадров от «крылья вверх» до «крылья вниз», ширина кадра
PX, PY = 60, 190                      # поля вокруг исходника, чтобы крылья не упёрлись в край
im = Image.open(os.path.join(R, 'shot', 'swallow-src.png')).convert('RGB'); rgb = np.asarray(im).astype(float)
lab, _ = nd.label(rgb.min(-1) > 238); edge = np.unique(np.r_[lab[0], lab[-1], lab[:, 0], lab[:, -1]]); m = ~np.isin(lab, edge[edge > 0])
l2, n2 = nd.label(m); m = l2 == 1 + np.argmax(nd.sum(m, l2, range(1, n2 + 1)))  # без крошек на фоне
H0, W0 = m.shape
def poly(pts): i = Image.new('L', (W0, H0)); ImageDraw.Draw(i).polygon(pts, fill=255); return np.asarray(i) > 0
BACK = [(748, 548), (785, 535), (840, 510), (910, 481), (985, 456), (1046, 441)]   # где верхнее крыло лежит на спине
BELLY = [(812, 685), (880, 684), (960, 679), (1010, 667), (1060, 644), (1098, 617), (1118, 606)]  # где нижнее выходит из-под брюшка
up = m & poly(BACK + [(1046, 0), (300, 0), (300, 300), (640, 430)])
lo = m & poly(BELLY + [(1140, 700), (1000, 900), (700, 1023), (560, 1023), (760, 720)])
keep = m & poly([(x, y - 16) for x, y in BACK] + [(1046, 470), (748, 570)])        # запас спины под корнем крыла
body = (m & ~up & ~lo) | keep
def layer(k): return np.dstack([rgb * k[..., None], k * 255.0])                     # premultiplied
def pad(a): return np.pad(a, ((PY, PY), (PX, PX), (0, 0)))
near = nd.distance_transform_edt(~lo, return_indices=True); under = body & (near[0] < 60) & poly([(x, y + 4) for x, y in BELLY] + [(1118, 500), (812, 560)])
skin = rgb.copy(); skin[under] = (rgb * .8)[tuple(near[1][:, under])]                 # нижнее крыло продолжается под брюшком, чтобы на взмахе не было щели
LAY = {k: pad(layer(v)) for k, v in (('up', up), ('lo', lo), ('body', body))}
LAY['lo'] = pad(np.dstack([skin * (lo | under)[..., None], (lo | under) * 255.0]))
yy, xx = np.mgrid[0:H0 + 2 * PY, 0:W0 + 2 * PX].astype(float); xx -= PX; yy -= PY
WING = {  # линия плеча, кончик; куда приходит кончик: вверх / парит / вниз; отставание кончика
  'up': dict(a=(748, 548), b=(1046, 441), tip=(384, 24), to=((640, -120), (384, 24), (420, 330)), lag=(70, 40)),
  'lo': dict(a=(812, 690), b=(1118, 612), tip=(654, 978), to=((735, 770), (654, 978), (850, 1130)), lag=(60, -30))}
def warp(name, f, df):
    w = WING[name]; a, b, tip = (np.array(w[k], float) for k in ('a', 'b', 'tip')); n = np.array([-(b - a)[1], (b - a)[0]]); n /= np.linalg.norm(n); n *= np.sign(n @ (tip - a)); D = n @ (tip - a)
    u, g, d = (np.array(p, float) for p in w['to']); t = g + (u - d) / 2 * f + (u + d - 2 * g) / 2 * f * f - tip   # плавно через три позы
    lag = np.array(w['lag'], float) * df; v1, v2 = (t - lag) / D, lag / D                                       # сдвиг = v1·r + v2·r²/D
    r = np.linspace(0, D * 1.15, 1500); r2 = r + (n @ v1) * r + (n @ v2) * r * r / D; assert (np.diff(r2) > 0).all(), (name, f)
    q = n[0] * (xx - a[0]) + n[1] * (yy - a[1]); s = np.interp(q, r2, r, left=0); s = np.where(q > r2[-1], D * 9, s); sh = s * s / D
    X, Y = xx - s * v1[0] - sh * v2[0] + PX, yy - s * v1[1] - sh * v2[1] + PY
    return np.dstack([nd.map_coordinates(LAY[name][..., c], [Y, X], order=1) for c in range(4)])
def over(a, b): return b + a * (1 - b[..., 3:] / 255)
def tail(a, f):  # кончики хвоста чуть качаются в ответ
    k = np.clip((620 - xx) / 560, 0, 1) ** 2 * 16 * f
    return np.dstack([nd.map_coordinates(a[..., c], [yy + PY - k, xx + PX], order=1) for c in range(4)])
def pose(f, df): return over(over(warp('lo', f, df), tail(LAY['body'], -df)), warp('up', f, df))
def img(a): al = a[..., 3:]; return Image.fromarray(np.dstack([np.where(al > 0, a[..., :3] * 255 / np.maximum(al, 1), 255), al]).clip(0, 255).astype(np.uint8), 'RGBA')
def sticker(i, r, blur=.7):  # тонкая белая кайма, как у облаков
    al = i.getchannel('A'); o = Image.new('RGBA', i.size, (255, 255, 255, 0)); o.putalpha(al.filter(ImageFilter.MaxFilter(2 * r + 1)).filter(ImageFilter.GaussianBlur(blur))); o.alpha_composite(i); return o
if __name__ == '__main__':
    F = [pose(np.cos(np.pi * i / (N - 1)), np.sin(np.pi * i / (N - 1))) for i in range(N)]
    al = np.max([a[..., 3] for a in F], 0) > 8; ys, xs = np.where(al); box = tuple(int(v) for v in (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)); M = 5
    k = (FW - 2 * M) / (box[2] - box[0]); FH = round((box[3] - box[1]) * k) + 2 * M; sheet = Image.new('RGBA', (FW * N, FH))
    for i, a in enumerate(F):
        p = Image.fromarray(a.clip(0, 255).astype(np.uint8), 'RGBa').crop(box).resize((FW - 2 * M, FH - 2 * M), Image.LANCZOS).convert('RGBA'); c = Image.new('RGBA', (FW, FH)); c.paste(p, (M, M)); sheet.paste(sticker(c, 2), (i * FW, 0))
    out = os.path.join(R, 'site', 'eu', 'wings.webp'); sheet.save(out, quality=86, method=6); print('кадр', FW, 'x', FH, 'кадров', N, os.path.getsize(out) // 1024, 'КБ')
    whole = Image.fromarray(layer(m).clip(0, 255).astype(np.uint8), 'RGBa'); ys, xs = np.where(m); x0, y0, x1, y1 = (int(v) for v in (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)); w, h = x1 - x0, y1 - y0; sc = min(1500 / w, 1000 / h)
    b = Image.new('RGBA', (1560, 1060)); q = whole.crop((x0, y0, x1, y1)).resize((round(w * sc), round(h * sc)), Image.LANCZOS).convert('RGBA'); b.paste(q, ((1560 - q.width) // 2, (1060 - q.height) // 2))
    sticker(b, 8).save(os.path.join(R, 'site', 'eu', 'bird.webp'), quality=86, method=6)
