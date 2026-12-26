#!/usr/bin/env python3
"""Build data/ from the World Bank API (World Development Indicators).

python3 scripts/build.py            fetch, save raw responses in archive/, build data/
python3 scripts/build.py --offline  rebuild from archive/

Stops if the World Bank no longer marks a series CC BY-4.0, or if the API's figures look cut short.
"""
import csv, gzip, json, sys, time, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
API = 'https://api.worldbank.org/v2/'
SERIES = {'IP.JRN.ARTC.SC': 'papers', 'SP.POP.TOTL': 'population'}
DIGITS = {c: None for c in SERIES.values()}
NAME = 'by-country'
AGG_NAME = 'by-region'
MIN_COUNTRIES = 120

def get(path, name):
    f = ROOT / 'archive' / name
    if '--offline' not in sys.argv:
        req = urllib.request.Request(API + path, headers={'User-Agent': 'DataHub (+https://datahub.io)'})
        for i in range(5):
            try: body = urllib.request.urlopen(req, timeout=120).read(); json.loads(body); break
            except (OSError, ValueError) as e:
                if i == 4 or getattr(e, 'code', 500) < 500: raise
                time.sleep(5 * (i + 1))
        f.write_bytes(gzip.compress(body, mtime=0))
    return json.loads(gzip.decompress(f.read_bytes()))

places = {c['id']: c for c in get('country/all?format=json&per_page=500', 'countries.json.gz')[1]}
iso2 = {c['iso2Code']: c['id'] for c in places.values()}
v, names = {}, {}
for code, col in SERIES.items():
    meta = {m['id']: m['value'] for m in get(f'sources/2/series/{code}/metadata?format=json', f'{code}.metadata.json.gz')['source'][0]['concept'][0]['variable'][0]['metatype']}
    assert meta['License_Type'] == 'CC BY-4.0', (code, meta['License_Type'])
    head, body = get(f'country/all/indicator/{code}?format=json&per_page=30000&source=2', f'{code}.json.gz')
    assert head['pages'] == 1 and head['total'] == len(body), head
    for r in body:
        if r['value'] is not None:
            # income groups come with a two-letter code only
            code3 = r['countryiso3code'] or iso2[r['country']['id']]
            v[code3, int(r['date']), col] = r['value']
            names[code3] = r['country']['value']
unknown = set(names) - set(places)
assert not unknown, f'codes not in the World Bank country list: {unknown}'
# population is only for the per-person rate: keep places and years that have a papers figure
have = {k[:2] for k in v if k[2] != 'population'}
v = {k: x for k, x in v.items() if k[:2] in have}
names = {c: n for c, n in names.items() if c in {k[0] for k in have}}
# the source prints 0, not a blank, for places it did not yet count separately; the year is the first with papers of their own
COUNTED_FROM = {'SRB': 2007, 'MNE': 2007, 'XKX': 2008, 'SSD': 2011, 'TLS': 2003}
for c, first in COUNTED_FROM.items():
    for y in range(1996, first):
        assert not v.get((c, y, 'papers')), ('the source now has papers for', c, y)
        v.pop((c, y, 'papers'), None)
countries = {c for c in names if places[c]['region']['value'] != 'Aggregates'}
assert len(countries) >= MIN_COUNTRIES, len(countries)
for (c, y) in have:
    n, p = v.get((c, y, 'papers')), v.get((c, y, 'population'))
    if n is not None and p: v[c, y, 'papers_per_million'] = n / p * 1e6
DIGITS['papers_per_million'] = 1
COLS = list(DIGITS)
def write(name, head, codes):
    rows = [[c, names[c], y, *[('' if (x := v.get((c, y, k))) is None else round(x, DIGITS[k]) or 0) for k in COLS]]
            for c in sorted(codes, key=lambda c: names[c]) for y in sorted({k[1] for k in v if k[0] == c})]
    with open(ROOT / 'data' / name, 'w', newline='') as f: csv.writer(f, lineterminator='\n').writerows([head, *rows])
    print(name, len(rows), 'rows', len(codes), 'places')
write(f'{NAME}.csv', ['country_code', 'country', 'year', *COLS], countries)
if AGG_NAME: write(f'{AGG_NAME}.csv', ['region_code', 'region', 'year', *COLS], set(names) - countries)
