"""Данные карты рода: site/rod/geo.json (рисунок карты) и map-ru.json / map-en.json (вымышленная семья Ворониных).
Запуск: python3 shot/rod-data.py <geo.json от построителя карты>. Карта: Natural Earth, общественное достояние."""
import json, os, sys
O = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'site', 'rod')
G = json.load(open(sys.argv[1]))
# год идёт неравномерно: [доля шкалы, год]
KN = [[0, 1684], [.07, 1800], [.3, 1824], [.37, 1846], [.58, 1864], [.63, 1877], [.88, 1912], [1, 2026]]
# место: подпись dx, dy, сдвиг % · людей сегодня · наименьший масштаб, при котором подпись видна на телефоне · имя EN
PL = {'zar': ((-14, 6, -100), 38, .75, 'Zarechye'), 'msk': ((-14, 4, -100), 31, 0, 'Moscow'), 'yar': ((14, -4, 0), 14, .62, 'Yaroslavl'), 'nnv': ((2, 24, -50), 16, .8, 'Nizhny Novgorod'), 'srt': ((14, 4, 0), 17, .45, 'Saratov'), 'ast': ((16, 4, 0), 13, 0, 'Astrakhan'),
      'arh': ((16, 2, 0), 12, 0, 'Arkhangelsk'), 'kzn': ((14, 18, 0), 19, .45, 'Kazan'), 'orb': ((14, 18, -20), 11, .45, 'Orenburg'), 'spb': ((-16, 4, -100), 23, 0, 'St Petersburg'), 'tmk': ((0, 26, -50), 12, 0, 'Tomsk'), 'ekb': ((16, 4, 0), 8, 0, 'Yekaterinburg')}
NARROW = {'spb': (-6, -15, -82, 760), 'msk': (-10, 2, -100, 760), 'ekb': (0, 21, -50, 460)}  # последнее число: до какой ширины карты
assert sum(v[1] for v in PL.values()) == 214
# ветвь, откуда, куда, годы пути, подпись года, изгиб, место портрета, портрет, до какого года виден, место на телефоне
LEGS = [(0, 'zar', 'msk', 1806, 1815, '1811', .3, (-52, -48, -5), 'p4', 1853, None), (1, 'zar', 'srt', 1809, 1819, '1814', .22, (-50, -44, -4), 'timofey', 1847, None), (2, 'zar', 'yar', 1812, 1822, '1816', -.42, (44, -54, 4), 'praskovya', 1850, None),
        (1, 'srt', 'ast', 1847, 1855.5, '1852', .18, (-54, -14, -4), '', 1881, None), (2, 'yar', 'arh', 1850, 1858.5, '1854', .16, (-54, 40, 5), 'egor', 1885, None), (0, 'msk', 'nnv', 1853, 1861.5, '1856', -.26, (88, 0, 4), 'p2', 1878, None),
        (0, 'nnv', 'kzn', 1878, 1886.5, '1884', -.3, (54, -46, -4), 'p5', 1896, None), (1, 'ast', 'orb', 1881, 1891, '1887', .2, (64, -30, 4), '', 1902, None), (2, 'arh', 'spb', 1885, 1895, '1891', .22, (-34, -58, -4), 'vera', 0, (-26, -74, -4)),
        (0, 'kzn', 'tmk', 1890, 1901, '1896', -.2, (4, -58, 4), 'p6', 0, None), (0, 'kzn', 'spb', 1894, 1905, '1899', .16, (-94, 66, -5), 'p3', 0, (48, -76, 5)), (1, 'orb', 'ekb', 1901, 1910.5, '1908', .26, (42, -52, 4), '', 0, None)]
T = {'ru': dict(
    who=[('Степан Воронин', 'Стал самоварным мастером.'), ('Тимофей Воронин', 'Брат Степана. Поставил мельницу на Волге.'), ('Прасковья Воронина', 'Сестра Степана. Вышла за купца.'), ('Архип Воронин', 'Сын Тимофея. Рыбный промысел.'), ('Егор', 'Сын Прасковьи. Строил корабли.'), ('Фёдор Воронин', 'Сын Степана. Держал лавку на ярмарке.'),
         ('Анна Воронина', 'Вдова Фёдора. Увезла детей, учила в школе.'), ('Лука Воронин', 'Сын Архипа. Торговал хлебом.'), ('Вера', 'Дочь Егора. Стала телефонисткой.'), ('Пётр Воронин', 'Сын Анны. Строил железную дорогу.'), ('Евдокия Воронина', 'Дочь Анны. Встретила в столице Веру.'), ('Савелий Воронин', 'Сын Луки. Открыл фотоателье.')],
    caps=['Первая запись о роде: деревня Заречье.', 'Два брата и сестра уходят из деревни.', 'Их дети идут дальше: к Белому морю и Каспию.', 'Внуки: от Петербурга до Томска.', 'Семья растёт. Все ветви на одном сайте.']), 'en': dict(
    who=[('Stepan Voronin', 'Became a samovar maker.'), ('Timofey Voronin', 'Stepan’s brother. Built a mill on the Volga.'), ('Praskovya Voronina', 'Stepan’s sister. Married a merchant.'), ('Arkhip Voronin', 'Timofey’s son. Ran a fishery.'), ('Yegor', 'Praskovya’s son. Built ships.'), ('Fyodor Voronin', 'Stepan’s son. Kept a stall at the fair.'),
         ('Anna Voronina', 'Fyodor’s widow. Taught at a school.'), ('Luka Voronin', 'Arkhip’s son. Traded grain.'), ('Vera', 'Yegor’s daughter. Became a telephonist.'), ('Pyotr Voronin', 'Anna’s son. Built the railway.'), ('Yevdokia Voronina', 'Anna’s daughter. Met Vera in the capital.'), ('Savely Voronin', 'Luka’s son. Opened a photo studio.')],
    caps=['First record of the family: Zarechye village.', 'Two brothers and a sister leave the village.', 'Their children go further: to the White Sea and the Caspian.', 'Grandchildren: from St Petersburg to Tomsk.', 'The family grows. Every branch on one website.'])}
VIG = [['v-house.webp', 92, 330, 128, .8333], ['v-train.webp', 770, 262, 176, .625], ['v-church.webp', 500, 60, 116, .8333]]
clear = lambda t: not any(x - 6 < t[0] < x + w + 6 and y - 6 < t[1] < y + w * r + 6 for _, x, y, w, r in VIG)
fir = lambda x, y: f'M{x} {y - 7}l-3.6 6h2.4l-3.4 5.4h9.2l-3.4-5.4h2.4zM{x} {y + 4.4}v2.6'
hill = lambda x, y: f'M{x - 8} {y + 5}q5-12 8-12q4 1 9 12M{x} {y - 6}l3 8M{x + 2.6} {y - 5}l3.4 8'
dump = lambda n, d: open(os.path.join(O, n), 'w').write(json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '\n')
dump('geo.json', {**{k: G[k] for k in ('land', 'lakes', 'rivers')}, 'deco': ''.join(fir(*t) for t in G['trees'] if clear(t)) + ''.join(hill(*t) for t in G['hills'] if clear(t))})
for lang, t in T.items():
    places = {k: dict(name=G['places'][k][0] if lang == 'ru' else v[3], x=G['places'][k][1], y=G['places'][k][2], lab=v[0], n=v[1], n0=1, min=v[2], **({'labn': (0, -17, -64, 760) if (lang, k) == ('en', 'spb') else NARROW[k]} if k in NARROW else {})) for k, v in PL.items()}
    legs = [dict(br=b, name=n, at=a, **{'from': f}, y0=y0, y1=y1, y=y, t=s, bend=bend, off=off, img=img and f'f-{img}.webp', till=till, **({'offn': offn} if offn else {})) for (b, f, a, y0, y1, y, bend, off, img, till, offn), (n, s) in zip(LEGS, t['who'])]
    dump(f'map-{lang}.json', dict(knots=KN, places=places, legs=legs, caps=[[u, c] for u, c in zip((0, .075, .372, .633, .9), t['caps'])], vig=VIG, start=[96, 214, 420, 436]))
print({f: os.path.getsize(os.path.join(O, f)) for f in sorted(os.listdir(O))})
