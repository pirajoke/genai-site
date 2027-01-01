"""Данные европейской карты рода (вымышленная польская семья Ковальских) для /en/ и /fr/:
site/eu/rod/map-en.json, map-fr.json (+ cities.json, vig.json для рисунка карты). Потом: python3 shot/rod-geo-eu.py <ne>.
Годы, ветви и темп шкалы те же, что у русской карты (shot/rod-data.py)."""
import json, os, math
O = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'site', 'eu', 'rod')
K = 45; CX = K * math.cos(math.radians(50)); LON0, LAT0 = -2.84, 55.68
P = lambda lon, lat: (round((lon - LON0) * CX, 1), round((LAT0 - lat) * K, 1))
KN = [[0, 1684], [.07, 1800], [.3, 1824], [.37, 1846], [.58, 1864], [.63, 1877], [.88, 1912], [1, 2026]]
# место: (долгота, широта), подпись dx, dy, сдвиг % · людей сегодня · мин. масштаб подписи на телефоне · имя EN · имя FR
PL = {'zal': ((22.0, 49.6), (14, 18, 0), 38, .75, 'Zalesie', 'Zalesie'), 'krk': ((19.94, 50.06), (-14, 4, -100), 31, 0, 'Kraków', 'Cracovie'),
      'war': ((21.01, 52.23), (14, -4, 0), 14, .62, 'Warsaw', 'Varsovie'), 'lod': ((19.46, 51.76), (-14, 4, -100), 16, .8, 'Łódź', 'Łódź'),
      'vie': ((16.37, 48.21), (14, 4, 0), 17, .45, 'Vienna', 'Vienne'), 'tri': ((13.78, 45.65), (16, 4, 0), 13, 0, 'Trieste', 'Trieste'),
      'gda': ((18.65, 54.35), (16, 2, 0), 12, 0, 'Gdańsk', 'Gdańsk'), 'boc': ((7.22, 51.48), (14, 18, 0), 19, .45, 'Bochum', 'Bochum'),
      'mun': ((11.58, 48.14), (14, 18, -20), 11, .45, 'Munich', 'Munich'), 'par': ((2.35, 48.86), (-16, 4, -100), 23, 0, 'Paris', 'Paris'),
      'lil': ((3.06, 50.63), (0, -14, -50), 12, 0, 'Lille', 'Lille'), 'lyo': ((4.84, 45.76), (16, 4, 0), 8, 0, 'Lyon', 'Lyon')}
NARROW = {'par': (-6, -15, -82, 760), 'krk': (-10, 2, -100, 760), 'lyo': (0, 21, -50, 460)}
assert sum(v[2] for v in PL.values()) == 214
# ветвь, откуда, куда, годы пути, подпись года, изгиб, место портрета, портрет, до какого года виден, место на телефоне
LEGS = [(0, 'zal', 'krk', 1806, 1815, '1811', .3, (-52, -48, -5), 'stefan', 1853, None), (1, 'zal', 'vie', 1809, 1819, '1814', .22, (-50, -44, -4), 'tomasz', 1847, None), (2, 'zal', 'war', 1812, 1822, '1816', -.42, (44, -54, 4), 'maria', 1850, None),
        (1, 'vie', 'tri', 1847, 1855.5, '1852', .18, (-54, -14, -4), '', 1881, None), (2, 'war', 'gda', 1850, 1858.5, '1854', .16, (-54, 40, 5), 'jerzy', 1885, None), (0, 'krk', 'lod', 1853, 1861.5, '1856', -.26, (-88, 0, -4), 'franciszek', 1878, None),
        (0, 'lod', 'boc', 1878, 1886.5, '1884', -.3, (54, -46, -4), 'anna', 1896, None), (1, 'tri', 'mun', 1881, 1891, '1887', .2, (64, -30, 4), '', 1902, None), (2, 'gda', 'par', 1885, 1895, '1891', .22, (-34, -58, -4), 'weronika', 0, (-26, -74, -4)),
        (0, 'boc', 'lil', 1890, 1901, '1896', -.2, (4, -58, 4), 'piotr', 0, None), (0, 'boc', 'par', 1894, 1905, '1899', .16, (-94, 66, -5), 'zofia', 0, (48, -76, 5)), (1, 'mun', 'lyo', 1901, 1910.5, '1908', .26, (42, -52, 4), '', 0, None)]
T = {'en': dict(
    who=[('Stefan Kowalski', 'Became a clockmaker.'), ('Tomasz Kowalski', 'Stefan’s brother. Built a mill on the Danube.'), ('Maria Kowalska', 'Stefan’s sister. Married a merchant.'), ('Józef Kowalski', 'Tomasz’s son. Ran a shipping office in the port.'), ('Jerzy', 'Maria’s son. Built ships.'), ('Franciszek Kowalski', 'Stefan’s son. Worked at a textile mill.'),
         ('Anna Kowalska', 'Franciszek’s widow. Taught at a Polish school in the Ruhr.'), ('Łukasz Kowalski', 'Józef’s son. Ran a brewery.'), ('Weronika', 'Jerzy’s daughter. Became a telephonist.'), ('Piotr Kowalski', 'Anna’s son. Worked in the mines of the Nord.'), ('Zofia Kowalska', 'Anna’s daughter. Met Weronika in Paris.'), ('Stanisław Kowalski', 'Łukasz’s son. Opened a photo studio.')],
    caps=['First record of the family: Zalesie village.', 'Two brothers and a sister leave the village.', 'Their children go further: to the Baltic and the Adriatic.', 'Grandchildren: from the Ruhr to Paris and Lyon.', 'The family grows. Every branch on one website.']), 'fr': dict(
    who=[('Stefan Kowalski', 'Devient horloger.'), ('Tomasz Kowalski', 'Frère de Stefan. Construit un moulin sur le Danube.'), ('Maria Kowalska', 'Sœur de Stefan. Épouse un marchand.'), ('Józef Kowalski', 'Fils de Tomasz. Tient un bureau maritime au port.'), ('Jerzy', 'Fils de Maria. Construit des navires.'), ('Franciszek Kowalski', 'Fils de Stefan. Travaille dans une filature.'),
         ('Anna Kowalska', 'Veuve de Franciszek. Enseigne dans une école polonaise de la Ruhr.'), ('Łukasz Kowalski', 'Fils de Józef. Dirige une brasserie.'), ('Weronika', 'Fille de Jerzy. Devient téléphoniste.'), ('Piotr Kowalski', 'Fils d’Anna. Mineur dans le Nord.'), ('Zofia Kowalska', 'Fille d’Anna. Retrouve Weronika à Paris.'), ('Stanisław Kowalski', 'Fils de Łukasz. Ouvre un atelier de photographie.')],
    caps=['Première trace de la famille : le village de Zalesie.', 'Deux frères et une sœur quittent le village.', 'Leurs enfants vont plus loin : jusqu’à la Baltique et l’Adriatique.', 'Les petits-enfants : de la Ruhr à Paris et Lyon.', 'La famille s’agrandit. Toutes les branches sur un seul site.'])}
VIG = [['v-house.webp', 728, 292, 128, .8333], ['v-train.webp', 392, 196, 176, .625], ['v-church.webp', 440, 16, 104, 1.25]]
dump = lambda n, d: open(os.path.join(O, n), 'w').write(json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '\n')
json.dump(VIG, open('/tmp/rod-eu-vig.json', 'w')); json.dump([P(*v[0]) for v in PL.values()], open('/tmp/rod-eu-cities.json', 'w'))
for i, lang in enumerate(T):
    t = T[lang]
    places = {k: dict(name=v[4 + i], x=P(*v[0])[0], y=P(*v[0])[1], lab=v[1], n=v[2], n0=1, min=v[3], **({'labn': NARROW[k]} if k in NARROW else {})) for k, v in PL.items()}
    legs = [dict(br=b, name=n, at=a, **{'from': f}, y0=y0, y1=y1, y=y, t=s, bend=bend, off=off, img=img and f'f-{img}.webp', till=till, **({'offn': offn} if offn else {})) for (b, f, a, y0, y1, y, bend, off, img, till, offn), (n, s) in zip(LEGS, t['who'])]
    z = places['zal']
    dump(f'map-{lang}.json', dict(knots=KN, places=places, legs=legs, caps=[[u, c] for u, c in zip((0, .075, .372, .633, .9), t['caps'])], vig=VIG, start=[z['x'] - 170, z['y'] - 110, z['x'] + 150, z['y'] + 110]))
print(sorted(os.listdir(O)))
