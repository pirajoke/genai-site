"""Данные французской карты рода (вымышленная семья Delmas из Оверни) для /fr/: site/fr/rod/map-fr.json
(+ /tmp/rod-fr-cities.json, /tmp/rod-fr-vig.json для рисунка). Потом: python3 shot/rod-geo-fr.py <ne>.
Годы и темп шкалы те же, что у русской и польской карт."""
import json, os, math
O = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'site', 'fr', 'rod')
K = 70; CX = K * math.cos(math.radians(46.5)); LON0, LAT0 = -5.2, 51.6
P = lambda lon, lat: (round((lon - LON0) * CX, 1), round((LAT0 - lat) * K, 1))
KN = [[0, 1684], [.07, 1800], [.3, 1824], [.37, 1846], [.58, 1864], [.63, 1877], [.88, 1912], [1, 2026]]
# место: (долгота, широта), подпись dx, dy, сдвиг % · людей сегодня · мин. масштаб подписи на телефоне · имя
PL = {'zal': ((2.62, 45.02), (14, 18, 0), 38, .75, 'Saint-Aubin'), 'cle': ((3.08, 45.78), (-14, 0, -100), 24, .62, 'Clermont-Ferrand'),
      'par': ((2.35, 48.86), (16, 4, 0), 41, 0, 'Paris'), 'ste': ((4.39, 45.43), (14, 18, 0), 14, .8, 'Saint-Étienne'),
      'lha': ((0.11, 49.49), (-14, 4, -100), 12, 0, 'Le Havre'), 'lyo': ((4.84, 45.76), (14, -8, 0), 19, .45, 'Lyon'),
      'bdx': ((-0.58, 44.84), (-14, 4, -100), 15, 0, 'Bordeaux'), 'lil': ((3.06, 50.63), (-14, 4, -100), 17, 0, 'Lille'),
      'mar': ((5.37, 43.30), (-14, 18, -100), 13, 0, 'Marseille'), 'rei': ((4.03, 49.26), (14, 4, 0), 9, .45, 'Reims'),
      'tls': ((1.44, 43.60), (-14, 4, -100), 12, 0, 'Toulouse')}
NARROW = {'lyo': (14, -8, 0, 460)}
assert sum(v[2] for v in PL.values()) == 214
# ветвь, откуда, куда, годы пути, подпись года, изгиб, место портрета, портрет, до какого года виден, место на телефоне
LEGS = [(0, 'zal', 'cle', 1806, 1815, '1811', .3, (-36, -64, -5), 'jean', 1853, None), (1, 'zal', 'par', 1809, 1819, '1814', -.18, (-62, -30, -4), 'antoine', 1847, None), (2, 'zal', 'ste', 1812, 1822, '1816', -.3, (40, 50, 4), 'marie', 1850, None),
        (1, 'par', 'lha', 1847, 1855.5, '1852', -.2, (-20, -58, -4), '', 1881, None), (2, 'ste', 'lyo', 1850, 1858.5, '1854', -.3, (54, -40, 5), 'claudine', 1885, None), (0, 'cle', 'par', 1853, 1861.5, '1856', .16, (60, 10, 4), 'francois', 1878, None),
        (0, 'par', 'lil', 1878, 1886.5, '1884', -.2, (-60, -30, -4), 'anne', 1896, None), (1, 'lha', 'bdx', 1881, 1891, '1887', -.22, (-54, 0, -4), '', 1902, None), (2, 'lyo', 'mar', 1885, 1895, '1891', .2, (66, -8, 4), 'joseph', 0, None),
        (0, 'lil', 'rei', 1890, 1901, '1896', .25, (54, -52, 4), 'paul', 0, None), (0, 'lil', 'par', 1894, 1905, '1899', -.3, (-66, 20, -5), 'jeanne', 0, None), (1, 'bdx', 'tls', 1901, 1910.5, '1908', .2, (30, 58, -4), '', 0, None)]
WHO = [('Jean Delmas', 'Devient tailleur de pierre.'), ('Antoine Delmas', 'Frère de Jean. Porteur d’eau.'), ('Marie Delmas', 'Sœur de Jean. Épouse un passementier.'),
       ('Louis Delmas', 'Fils d’Antoine. Commis au port.'), ('Claudine Faure', 'Fille de Marie. Tisseuse de soie.'), ('François Delmas', 'Fils de Jean. Café-charbon à Paris.'),
       ('Anne Delmas', 'Veuve de François. Institutrice.'), ('Émile Delmas', 'Fils de Louis. Tonnelier.'), ('Joseph Faure', 'Fils de Claudine. Marin à Marseille.'),
       ('Paul Delmas', 'Fils d’Anne. Cheminot.'), ('Jeanne Delmas', 'Fille d’Anne. Modiste à Paris.'), ('Henri Delmas', 'Fils d’Émile. Photographe.')]
CAPS = ['Première trace de la famille : le village de Saint-Aubin.', 'Deux frères et une sœur quittent le village.', 'Leurs enfants vont plus loin : jusqu’à la Manche et au Rhône.', 'Les petits-enfants : de Lille à Marseille.', 'La famille s’agrandit. Toutes les branches sur un seul site.']
VIG = [['v-church.webp', 625, 330, 96, 1.0556], ['v-house.webp', 88, 212, 96, 1.025], ['v-train.webp', 470, 262, 140, .625]]
json.dump(VIG, open('/tmp/rod-fr-vig.json', 'w')); json.dump([P(*v[0]) for v in PL.values()], open('/tmp/rod-fr-cities.json', 'w'))
places = {k: dict(name=v[4], x=P(*v[0])[0], y=P(*v[0])[1], lab=v[1], n=v[2], n0=1, min=v[3], **({'labn': NARROW[k]} if k in NARROW else {})) for k, v in PL.items()}
legs = [dict(br=b, name=n, at=a, **{'from': f}, y0=y0, y1=y1, y=y, t=s, bend=bend, off=off, img=img and f'f-{img}.webp', till=till, **({'offn': offn} if offn else {})) for (b, f, a, y0, y1, y, bend, off, img, till, offn), (n, s) in zip(LEGS, WHO)]
z = places['zal']
open(os.path.join(O, 'map-fr.json'), 'w').write(json.dumps(dict(knots=KN, places=places, legs=legs, caps=[[u, c] for u, c in zip((0, .075, .372, .633, .9), CAPS)], vig=VIG, start=[z['x'] - 170, z['y'] - 110, z['x'] + 150, z['y'] + 110]), ensure_ascii=False, separators=(',', ':')) + '\n')
for k, v in places.items(): print(k, v['x'], v['y'])
