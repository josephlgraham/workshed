"""Build public/data/frost/<zip3>.json from NOAA's 1991-2020 freeze normals.

Run once per decade, when NOAA publishes new normals. Nothing to do in between.

Inputs, neither kept in the repo:
  1. NOAA annual/seasonal normals, by station (tar.gz), from
     https://noaa-normals-pds.s3.amazonaws.com/normals-annualseasonal/1991-2020/archive/
  2. ZIP code centers: lib/codes.js from the npm package `zipcodes` 8.0.0,
     dumped to JSON with
       node -e "console.log(JSON.stringify(require('./lib/codes.js').codes))"

  python3 scripts/build-frost-data.py normals.tar.gz zips.json

Each ZIP code gets its nearest station. The dates are NOAA's own published
32°F freeze probabilities, not something recalculated here.
"""
import csv, io, json, math, pathlib, re, sys, tarfile

FIELDS = {
    'last50': 'ANN-TMIN-PRBLST-T32FP50',   # half of years have a later last frost
    'last10': 'ANN-TMIN-PRBLST-T32FP10',   # one year in ten does
    'first50': 'ANN-TMIN-PRBFST-T32FP50',  # half of years have an earlier first frost
    'first10': 'ANN-TMIN-PRBFST-T32FP10',  # one year in ten does
}
STATES = set('AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY PR'.split())
KEEP_UPPER = {'AP', 'N', 'S', 'E', 'W', 'NE', 'NW', 'SE', 'SW', 'NNE', 'ENE', 'ESE', 'SSE', 'SSW', 'WSW', 'WNW', 'NNW', 'AFB', 'NAS', 'WSO', 'WFO', 'WSFO'}


SPELL_OUT = {'AP': 'Airport', 'Intl': 'International', 'Muni': 'Municipal', 'Fld': 'Field', 'Rgnl': 'Regional', 'Cntrl': 'Central', 'Pk': 'Park', 'Twr': 'Tower', 'Dept': 'Department'}


def date(v):
    return [int(x) for x in v.split('/')] if '/' in v else None


def station_name(raw):
    m = re.match(r'(.+), ([A-Z]{2}) ', raw + ' ')
    name, state = m.groups() if m else (raw, '')
    words = [w if w in KEEP_UPPER else w.title() for w in name.split()]
    return ' '.join(SPELL_OUT.get(w, w) for w in words) + f', {state}'


def load_stations(path):
    out = []
    with tarfile.open(path) as tar:
        for member in tar:
            if not member.name.endswith('.csv'):
                continue
            head, row = list(csv.reader(io.TextIOWrapper(tar.extractfile(member), 'utf8')))[:2]
            d = {k: v.strip() for k, v in zip(head, row)}
            if FIELDS['last50'] not in d:
                continue
            dates = {k: date(d.get(col, '')) for k, col in FIELDS.items()}
            out.append((float(d['LATITUDE']), float(d['LONGITUDE']), station_name(d['NAME']), round(float(d['ELEVATION']) * 3.28084), dates))
    return out


def miles(a, b, c, d):
    a, b, c, d = map(math.radians, (a, b, c, d))
    h = math.sin((c - a) / 2) ** 2 + math.cos(a) * math.cos(c) * math.sin((d - b) / 2) ** 2
    return 7917.5 * math.asin(math.sqrt(h))


def main(normals, zips):
    stations = load_stations(normals)
    grid = {}
    for s in stations:
        grid.setdefault((math.floor(s[0]), math.floor(s[1])), []).append(s)
    files = {}
    for z, info in json.load(open(zips)).items():
        lat, lon = info.get('latitude'), info.get('longitude')
        if info.get('state') not in STATES or not lat or not lon or not re.fullmatch(r'\d{5}', z):
            continue
        near, r = [], 1
        while not near and r < 8:
            near = [s for i in range(-r, r + 1) for j in range(-r, r + 1) for s in grid.get((math.floor(lat) + i, math.floor(lon) + j), [])]
            r += 1
        if not near:
            continue
        best = min(near, key=lambda s: miles(lat, lon, s[0], s[1]))
        f = files.setdefault(z[:3], {'s': [], 'z': {}})
        rec = {'name': best[2], 'ft': best[3], **best[4]}
        if rec not in f['s']:
            f['s'].append(rec)
        f['z'][z[3:]] = [f"{info['city']}, {info['state']}", f['s'].index(rec), round(miles(lat, lon, best[0], best[1]))]
    out = pathlib.Path(__file__).resolve().parent.parent / 'public/data/frost'
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob('*.json'):
        old.unlink()
    for prefix, f in files.items():
        (out / f'{prefix}.json').write_text(json.dumps(f, separators=(',', ':'), sort_keys=True), encoding='utf8')
    dist = sorted(v[2] for f in files.values() for v in f['z'].values())
    print(len(stations), 'stations;', len(dist), 'ZIPs in', len(files), 'files; miles to station: median', dist[len(dist) // 2], '95th pct', dist[int(len(dist) * .95)], 'max', dist[-1])


main(*sys.argv[1:3])
