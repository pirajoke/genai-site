"""Рисунок французской карты рода для /fr/: site/fr/rod/geo.json (Natural Earth, общественное достояние).
Запуск: python3 shot/rod-data-fr.py && python3 shot/rod-geo-fr.py <папка с ne_*.geojson>. Проекция: 70 px на градус, x сжат на cos 46.5°."""
import json, os, sys, math, random
from shapely.geometry import shape, box, Point, mapping
from shapely.ops import unary_union
D = sys.argv[1]; O = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'site', 'fr', 'rod')
K = 70; CX = K * math.cos(math.radians(46.5)); LON0, LAT0 = -5.2, 51.6
P = lambda lon, lat: ((lon - LON0) * CX, (LAT0 - lat) * K)
BB = box(-30, 28, 50, 72)
def rings(g):
    if g.geom_type == 'Polygon': yield g.exterior.coords; yield from (i.coords for i in g.interiors)
    elif g.geom_type in ('MultiPolygon', 'GeometryCollection'):
        for x in g.geoms: yield from rings(x)
def lines(g):
    if g.geom_type == 'LineString': yield g.coords
    elif g.geom_type in ('MultiLineString', 'GeometryCollection'):
        for x in g.geoms: yield from lines(x)
def path(seqs, close):
    out = []
    for cs in seqs:
        pts = [P(*c[:2]) for c in cs]; s = []; last = None
        for x, y in pts:
            q = (round(x, 1), round(y, 1))
            if q != last: s.append(q); last = q
        if len(s) < 2: continue
        out.append('M' + 'L'.join(f'{x} {y}' for x, y in s) + ('Z' if close else ''))
    return ''.join(out)
load = lambda n: [shape(f['geometry']) for f in json.load(open(os.path.join(D, n)))['features']]
land = unary_union([g.buffer(0) for g in load('ne_50m_land.geojson')]).intersection(BB).simplify(.02)
lakes = unary_union([g.buffer(0) for g in load('ne_50m_lakes.geojson')]).intersection(BB).simplify(.02)
rv = [f for f in json.load(open(os.path.join(D, 'ne_10m_rivers_lake_centerlines.geojson')))['features'] if (f['properties'].get('scalerank') or 9) <= 7]
rivers = unary_union([shape(f['geometry']) for f in rv]).intersection(box(-8, 41, 12, 53)).simplify(.02)
# ёлки и холмы: только на суше, в кадре карты, подальше от городов и виньеток (их место задаёт map-*.json)
VIG = json.load(open('/tmp/rod-fr-vig.json'))
CITIES = json.load(open('/tmp/rod-fr-cities.json'))
random.seed(7); trees = []; hills = []
core = land.difference(lakes.buffer(.05))
for i in range(9000):
    lon, lat = random.uniform(-5, 9), random.uniform(42.3, 51.2)
    if not core.contains(Point(lon, lat)): continue
    x, y = P(lon, lat)
    if any(abs(x - cx) < 26 and abs(y - cy) < 18 for cx, cy in CITIES): continue
    if any(vx - 8 < x < vx + w + 8 and vy - 8 < y < vy + w * r + 8 for _, vx, vy, w, r in VIG): continue
    if any((x - a) ** 2 + (y - b) ** 2 < 30 ** 2 for a, b in trees + hills): continue
    (hills if (lat < 46.2 and 5.6 < lon < 8 or lat < 43.2 or 2 < lon < 3.6 and 44.6 < lat < 46) or random.random() < .12 else trees).append((round(x, 1), round(y, 1)))
fir = lambda x, y: f'M{x} {y - 7}l-3.6 6h2.4l-3.4 5.4h9.2l-3.4-5.4h2.4zM{x} {y + 4.4}v2.6'
hill = lambda x, y: f'M{x - 8} {y + 5}q5-12 8-12q4 1 9 12M{x} {y - 6}l3 8M{x + 2.6} {y - 5}l3.4 8'
g = {'land': path(rings(land), True), 'lakes': path(rings(lakes), True), 'rivers': path(lines(rivers), False), 'deco': ''.join(fir(*t) for t in trees) + ''.join(hill(*t) for t in hills)}
open(os.path.join(O, 'geo.json'), 'w').write(json.dumps(g, separators=(',', ':')) + '\n')
print({k: len(v) for k, v in g.items()}, len(trees), len(hills))
