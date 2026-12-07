import math, os
import render_waterfront as R
from render_waterfront import Theme, F_, S_, ICONS, style_block
from load_city import load

F = load()
VX0, VX1 = 0, 2330.5          # data units (6 m)
VYC = 760
W, H = 1920, 1080
s = W / (VX1 - VX0)
VY0 = VYC - H / s / 2; VY1 = VYC + H / s / 2

ICONS.update({
 'plane': '<path d="M0 -11 C1.6 -11 2 -9 2 -7 V-2 L11 3 V6 L2 3 V8 L5 10.5 V12 L0 10.8 L-5 12 V10.5 L-2 8 V3 L-11 6 V3 L-2 -2 V-7 C-2 -9 -1.6 -11 0 -11 Z" style="{c}"/>',
 'cap': '<path d="M0 -9 L13 -3 L0 3 L-13 -3 Z" style="{c}"/><path d="M-7 0 V6 C-4 9 4 9 7 6 V0 L0 3 Z" style="{c}"/><path d="M11 -2 V6" style="fill:none;{s};stroke-width:1.8" stroke-linecap="round"/>',
 'baseball': '<circle r="10.5" style="{c}"/><path d="M-5.5 -8.5 C-2 -4 -2 4 -5.5 8.5 M5.5 -8.5 C2 -4 2 4 5.5 8.5" style="fill:none;stroke:{bgc};stroke-width:1.6" stroke-linecap="round"/>',
 'museum': '<path d="M0 -12 L12 -5 H-12 Z" style="{c}"/><rect x="-12" y="8" width="24" height="3.5" rx="1" style="{c}"/><rect x="-9.5" y="-3" width="3.4" height="10" style="{c}"/><rect x="-1.7" y="-3" width="3.4" height="10" style="{c}"/><rect x="6.1" y="-3" width="3.4" height="10" style="{c}"/>',
 'arena': '<circle r="10.5" style="{c}"/><path d="M-10.5 0 H10.5 M0 -10.5 V10.5 M-7.4 -7.4 C-3 -3 -3 3 -7.4 7.4 M7.4 -7.4 C3 -3 3 3 7.4 7.4" style="fill:none;stroke:{bgc};stroke-width:1.5"/>',
 'tree': '<path d="M0 -12 L9 2 H4 L10 9 H-10 L-4 2 H-9 Z" style="{c}"/><rect x="-1.8" y="8" width="3.6" height="5" rx="1" style="{c}"/>',
})

# ---------------- coastline -> water polygons (clip to view, land on the left) ----------------
BX0, BX1, BY0, BY1 = VX0 - 2, VX1 + 2, VY0 - 2, VY1 + 2
BW, BH = BX1 - BX0, BY1 - BY0
def perim(p):
    x, y = p
    if abs(y - BY1) < 1e-6: return x - BX0
    if abs(x - BX1) < 1e-6: return BW + (BY1 - y)
    if abs(y - BY0) < 1e-6: return BW + BH + (BX1 - x)
    return 2*BW + BH + (y - BY0)
CORNERS = [(0, (BX0, BY1)), (BW, (BX1, BY1)), (BW+BH, (BX1, BY0)), (2*BW+BH, (BX0, BY0))]
PER = 2*(BW+BH)
inside = lambda p: BX0 < p[0] < BX1 and BY0 < p[1] < BY1
def seg_clip(a, b):
    """Liang-Barsky: returns (t0,t1) of segment a->b inside box or None"""
    dx, dy = b[0]-a[0], b[1]-a[1]; t0, t1 = 0.0, 1.0
    for p, q in ((-dx, a[0]-BX0), (dx, BX1-a[0]), (-dy, a[1]-BY0), (dy, BY1-a[1])):
        if p == 0:
            if q < 0: return None
        else:
            r = q / p
            if p < 0: t0 = max(t0, r)
            else: t1 = min(t1, r)
    return (t0, t1) if t0 <= t1 else None
def snap(p):
    x, y = p
    d = [(abs(y-BY1), (x, BY1)), (abs(x-BX1), (BX1, y)), (abs(y-BY0), (x, BY0)), (abs(x-BX0), (BX0, y))]
    return min(d)[1]
def clip_chain(pts):
    pieces, cur = [], None
    for a, b in zip(pts, pts[1:]):
        r = seg_clip(a, b)
        if r is None:
            if cur: pieces.append(cur); cur = None
            continue
        t0, t1 = r
        pa = (a[0]+(b[0]-a[0])*t0, a[1]+(b[1]-a[1])*t0); pb = (a[0]+(b[0]-a[0])*t1, a[1]+(b[1]-a[1])*t1)
        if cur is None: cur = [snap(pa) if t0 > 0 or not inside(a) else pa]
        cur.append(pb if t1 >= 1 and inside(b) else snap(pb))
        if t1 < 1 or not inside(b): pieces.append(cur); cur = None
    if cur: pieces.append(cur)
    return [p for p in pieces if len(p) >= 2 and not inside(p[0]) and not inside(p[-1])]

chains = [f['pts'] for f in F if f['code'] == 'C']
islands, segs = [], []
for c in chains:
    if math.dist(c[0], c[-1]) < 12: islands.append(c); continue
    if inside(c[0]) or inside(c[-1]):  # dangling fragment inside the view; ignore
        continue
    segs += clip_chain(c)
def build_water():
    polys = []; used = [False]*len(segs)
    entries = [(perim(sg[0]), i) for i, sg in enumerate(segs)]
    for i0 in range(len(segs)):
        if used[i0]: continue
        ring = []; i = i0
        while True:
            used[i] = True; ring += segs[i]
            te = perim(segs[i][-1])
            # next entry clockwise from te
            best = min(entries, key=lambda e: ((e[0]-te) % PER))
            tn, j = best
            # add corners passed between te and tn (clockwise)
            span = (tn - te) % PER
            for tc, cp in sorted(CORNERS, key=lambda c: (c[0]-te) % PER):
                if 0 < (tc - te) % PER < span: ring.append(cp)
            if j == i0: break
            if used[j]: break
            i = j
        polys.append(ring)
    return polys
WATER = build_water()

AIRPORT = next(f['pts'] for f in F if f['code'] == 'A')
def _pip(pt, poly):
    x, y = pt; c = False
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if (y1 > y) != (y2 > y) and x < (x2-x1)*(y-y1)/(y2-y1) + x1: c = not c
    return c
def in_airport(pts):
    cx = sum(p[0] for p in pts)/len(pts); cy = sum(p[1] for p in pts)/len(pts)
    return _pip((cx, cy), AIRPORT)

# ---------------- rendering ----------------
def P(p): return ((p[0]-VX0)*s, (VY1-p[1])*s)
def path(pts, close=False): return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in map(P, pts)) + ('Z' if close else '')

def city(t, fn, transparent_water=False):
    o = []
    o.append(f'<svg xmlns="http://www.w3.org/2000/svg" class="sq-map" viewBox="0 0 {W} {H}" role="img">')
    if t.mode == 'vars': o.append(f'<style>\n{style_block()}\n</style>')
    o.append(f'''<defs>
  <linearGradient id="sqm-sea" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{W}" y2="{H}"><stop offset="0" style="stop-color:{t.c('water1')}"/><stop offset="1" style="stop-color:{t.c('water2')}"/></linearGradient>
  <pattern id="sqm-waves" x="0" y="0" width="34" height="16" patternUnits="userSpaceOnUse"><path d="M0 8 q 8.5 -4.5 17 0 t 17 0" style="fill:none;{S_(t,'waves','1.1','.15')}"/></pattern>
  <filter id="sqm-glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="4"/></filter>
  <filter id="sqm-shadow" x="-20%" y="-30%" width="140%" height="170%"><feDropShadow dx="0" dy="6" stdDeviation="9" style="flood-color:#000;flood-opacity:{t.shadow_op()}"/></filter>
</defs>''')
    water_d = ' '.join(path(r, True) for r in WATER)
    if transparent_water:
        o.append(f'<mask id="sqm-landmask" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">'
                 f'<rect width="{W}" height="{H}" fill="white"/><path d="{water_d}" fill="black"/>')
        for f in F:
            if f['code'] == 'W': o.append(f'<path d="{path(f["pts"], True)}" fill="black"/>')
        o.append('</mask>')
    land_mask = ' mask="url(#sqm-landmask)"' if transparent_water else ''
    water_fill = 'none' if transparent_water else 'url(#sqm-sea)'
    o.append('<g id="sqm-basemap">')
    o.append(f'<rect width="{W}" height="{H}" style="{F_(t,"land")}"{land_mask}/>')
    o.append(f'<g id="harbor"><path d="{water_d}" fill="{water_fill}"/><path d="{water_d}" fill="url(#sqm-waves)"/>')
    for r in islands: o.append(f'<path d="{path(r, True)}" style="{F_(t,"land")}"/>')
    o.append('</g>')
    o.append(f'<g id="parks" style="{F_(t,"park")}"{land_mask}>')
    for f in F:
        if f['code'] == 'G' and not in_airport(f['pts']): o.append(f'<path d="{path(f["pts"], True)}"/>')
    o.append('</g>')
    o.append('<g id="inland-water">')
    for f in F:
        if f['code'] == 'W':
            d = path(f["pts"], True)
            o.append(f'<path d="{d}" fill="{water_fill}"/><path d="{d}" fill="url(#sqm-waves)"/>')
        if f['code'] == 'Wi': o.append(f'<path d="{path(f["pts"], True)}" style="{F_(t,"park")}"/>')
    o.append('</g>')
    # shoreline glow on harbor edges
    shore = ' '.join(path(sg) for sg in segs) + ' ' + ' '.join(path(r, True) for r in islands)
    o.append(f'<path d="{shore}" style="fill:none;{S_(t,"shoreGlow","3.5",".32")}" filter="url(#sqm-glow)"/>')
    o.append(f'<path d="{shore}" style="fill:none;{S_(t,"shoreLine","1",".4")}"/>')
    # airport
    o.append('<g id="taxiways" fill="none" stroke-linecap="round">')
    for f in F:
        if f['code'] == 'X': o.append(f'<path d="{path(f["pts"])}" style="{S_(t,"road","1.4")}"/>')
    o.append('</g><g id="runways" fill="none" stroke-linecap="butt">')
    for f in F:
        if f['code'] == 'R': o.append(f'<path d="{path(f["pts"])}" style="{S_(t,"roadMajor","6")}"/>')
    o.append('</g>')
    # roads
    widths = [('HE', 'road', 1.1), ('HS', 'road', 1.5), ('HP', 'roadMajor', 2.2), ('HT', 'roadMajor', 2.8), ('HM', 'roadMajor', 3.6)]
    o.append('<g id="roads" fill="none" stroke-linecap="round" stroke-linejoin="round">')
    for code, k, w in widths:
        d = ' '.join(path(f['pts']) for f in F if f['code'] == code)
        o.append(f'<path d="{d}" style="{S_(t,k,w)}"/>')
    o.append('</g>')
    # Route 1A under the harbor (Sumner + Callahan tunnels), not in the OSM extract because tunnels were dropped.
    # Converted from the waterfront dataset; drawn like any other trunk road.
    TUNNEL_1A = [[(1384, 940), (1281, 852), (1178, 760)]]  # one centreline between the two tunnel bores
    o.append(f'<g id="route-1a" fill="none" stroke-linecap="round" stroke-linejoin="round" style="{S_(t,"roadMajor",4.2)}">')
    for seg in TUNNEL_1A: o.append(f'<path d="{path(seg)}"/>')
    o.append('</g>')
    o.append('</g>')  # basemap

    # ---------- labels ----------
    m = R.Map.__new__(R.Map); m.t = t; m.o = o; m.z = 1
    halo = f'paint-order:stroke;stroke:{t.c("land")};stroke-linejoin:round'
    # Boston
    gx0, gy0 = P((1068, 820)); sx0, sy0 = P((1239, 688))
    bx = (gx0 + sx0) / 2; by = (gy0 + sy0) / 2 + 56 * 0.727 / 2  # cap-height centred between the two dots
    o.append(f'<text x="{bx:.0f}" y="{by:.0f}" text-anchor="middle" style="font-family:{t.fb()};{F_(t,"heading")};{halo};stroke-width:9" font-weight="800" font-size="56" letter-spacing="3">BOSTON</text>')
    # harbor
    hx, hy = 1640, 930
    for i, l in enumerate(['BOSTON', 'HARBOR']):
        o.append(f'<text x="{hx:.0f}" y="{hy + i*38:.0f}" text-anchor="middle" style="font-family:{t.fb()};{F_(t,"ocean",".75")}" font-weight="600" font-size="32" letter-spacing="7">{l}</text>')
    # callouts (dots + cards)
    sx, sy = P((1239, 688)); m.callout((sx, sy), (sx - 60, sy + 150), ['LOGO'], 'highlight', None, ts=46)
    ax, ay = P((1830, 870)); m.callout((ax, ay), (ax - 60, ay - 200), ['Boston Logan', 'Airport'], 'highlight', 'plane')
    mx, my = P((657, 700)); m.callout((mx, my), (mx - 230, my - 175), ['MIT'], 'highlight', 'cap')
    cx, cy = P((1020, 612)); m.callout((cx, cy), (cx - 180, cy + 170), ['Boston', 'Common'], 'highlight', 'tree')
    gx, gy = P((1068, 820)); m.callout((gx, gy), (gx - 330, gy - 150), ['TD Garden'], 'highlight', 'arena')
    fx, fy = P((587, 458)); m.callout((fx, fy), (fx - 360, fy - 120), ['Fenway', 'Park'], 'highlight', 'baseball')
    ux, uy = P((631, 323)); m.callout((ux, uy), (ux - 440, uy + 60), ['Museum of', 'Fine Arts'], 'highlight', 'museum')
    o.append(f'<text class="osm-contributors" x="{W-24}" y="{H-20}" text-anchor="end" style="font-family:{t.fb()};fill:transparent" font-size="13">Map data © OpenStreetMap contributors</text>')
    o.append('</svg>')
    open(fn, 'w').write('\n'.join(o))

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'build')
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    print('water rings', len(WATER), 'segs', len(segs), 'islands', len(islands))
    for mode in ('vars', 'dark', 'light'):
        sfx = '' if mode == 'vars' else f'-preview-{mode}'
        city(Theme(mode), f'{OUT}/squiggleconf-map-city{sfx}.svg')
    city(Theme('vars'), f'{OUT}/squiggleconf-map-city-site.svg', transparent_water=True)
