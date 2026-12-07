import os
import math
import re
from load_waterfront import load, KY
F = load()

# ---------- theme tokens: (light, dark) — mixed exactly like the site does ----------
# site vars are referenced with fallbacks so the SVG also works standalone (dark by default)
SITE = {'colorBlue1': '#bcdfe9', 'colorBlue2': '#38ced6', 'colorBlue3': '#116d9a', 'colorBlue4': '#063052',
        'colorBlue5': '#041930', 'colorSea': '#004077', 'colorLagoon': '#9fe7ff', 'colorSunrise': '#ffd98a',
        'colorViolet': '#cd62ff', 'colorTerminalOrange': '#ff5e00', 'colorWhiteIsh': '#eaeaf7'}
def sv(n): return f'var(--{n}, {SITE[n]})'
TOK = {
 # name:        (light,     dark)
 'land':        ('#e6edf2', '#0a1a2c'),
 'pier':        ('#d9e3ea', '#0c1f33'),
 'bldg':        ('#cfdae3', '#142a42'),
 'bldgEdge':    ('#b9c8d4', '#1b3552'),
 'park':        ('#d2e8da', '#123f2b'),
 'parkEdge':    ('#bad8c6', '#1d5a3c'),
 'road':        ('#ffffff', '#17304b'),
 'roadMajor':   ('#ffffff', '#1f3f62'),
 'foot':        ('#bfcdd8', '#1d3a58'),
 'water1':      ('#c6e8f2', '#06385f'),
 'water2':      ('#9fd4e8', '#04223e'),
 'waves':       ('colorBlue3', 'colorLagoon'),
 'shoreGlow':   ('colorBlue2', 'colorBlue2'),
 'shoreLine':   ('colorBlue3', 'colorLagoon'),
 'pierEdge':    ('colorBlue3', 'colorLagoon'),
 'card':        ('#ffffff', 'colorBlue5'),
 'heading':     ('colorBlue5', 'colorWhiteIsh'),
 'street':      ('colorBlue4', 'colorBlue1'),
 'ocean':       ('colorSea', 'colorLagoon'),
 'heart':       ('#c47a00', 'colorSunrise'),
 'casing':      ('#ffffff', 'colorBlue5'),
 'route':       ('#e39500', 'colorSunrise'),
 'badge':       ('colorSunrise', 'colorSunrise'),
 'badgeText':   ('colorBlue5', 'colorBlue5'),
 'highlight':   ('#4f86e0', '#86b6ff'),
 'squiggle':    ('#F14C4C', '#F14C4C'),
 'pinCenter':   ('#ffffff', '#ffffff'),
 'pinRing':     ('colorBlue5', '#020e1a'),
}
FADE_LIGHT, FADE_DARK = '#ffffff', '#020e1a'
def lit(v): return SITE.get(v, v)
def css_val(v): return sv(v) if v in SITE else v

def style_block():
    lines = ['.sq-map {', '  --sqMap-dark: var(--themeDarkness, 100%);']
    for k, (l, d) in TOK.items():
        lines.append(f'  --sqMap-{k}: color-mix(in srgb, {css_val(l)}, {css_val(d)} var(--sqMap-dark));')
    lines.append('  --sqMap-fade: var(--colorBackground, #020e1a);')
    lines.append('  --sqMap-shadowOpacity: calc(.16 + var(--themeDark, 1) * .39);')
    lines.append("  --sqMap-fontHeading: var(--fontFamilyHeading, Urbanist, Inter, sans-serif);")
    lines.append("  --sqMap-fontBody: var(--fontFamilyBody, Inter, sans-serif);")
    lines.append('}')
    return '\n'.join(lines)

class Theme:
    """mode: 'vars' -> CSS custom properties (for the site); 'dark'/'light' -> literal colors (previews)."""
    def __init__(self, mode): self.mode = mode
    def c(self, k):
        if self.mode == 'vars': return f'var(--sqMap-{k})'
        l, d = TOK[k]; return lit(d if self.mode == 'dark' else l)
    def fade(self): return 'var(--sqMap-fade)' if self.mode == 'vars' else (FADE_DARK if self.mode == 'dark' else FADE_LIGHT)
    def shadow_op(self): return 'var(--sqMap-shadowOpacity)' if self.mode == 'vars' else ('.55' if self.mode == 'dark' else '.16')
    def fh(self): return 'var(--sqMap-fontHeading)' if self.mode == 'vars' else "Urbanist, Inter, sans-serif"
    def fb(self): return 'var(--sqMap-fontBody)' if self.mode == 'vars' else "Inter, sans-serif"
    def dark(self): return self.mode != 'light'

# fill / stroke helpers emit style= so var() works in browsers
def F_(t, k, op=None): return f'fill:{t.c(k)}' + (f';fill-opacity:{op}' if op is not None else '')
def S_(t, k, w, op=None): return f'stroke:{t.c(k)};stroke-width:{w}' + (f';stroke-opacity:{op}' if op is not None else '')

idx = [i for i, f in enumerate(F) if f['code'] == 'C']
segs = {F[i]['pts'][0]: F[i]['pts'] for i in idx}
chain = list(segs[(973, -93)])
while chain[-1] in segs: chain += segs[chain[-1]][1:]
WATER = [(973, -400)] + chain + [(1095, 1400), (4000, 1400), (4000, -400)]

def _pip(pt, poly):
    x, y = pt; inside = False
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if (y1 > y) != (y2 > y) and x < (x2-x1)*(y-y1)/(y2-y1) + x1: inside = not inside
    return inside
PARKS = [f['pts'] for f in F if f['code'] == 'G' and f['extra'] not in ('retail', 'marina', 'common')]
def _mid(pts):
    L = [math.hypot(b[0]-a[0], b[1]-a[1]) for a, b in zip(pts, pts[1:])]; half = sum(L)/2
    for (a, b), l in zip(zip(pts, pts[1:]), L):
        if half <= l and l > 0: r = half/l; return (a[0]+(b[0]-a[0])*r, a[1]+(b[1]-a[1])*r)
        half -= l
    return pts[0]
def in_park(pts): return any(_pip(_mid(pts), p) for p in PARKS)
def area(pts): return abs(sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(pts, pts[1:]+pts[:1])))/2
MINOR = ('footway', 'path', 'cycleway', 'service', 'steps')

def dist_m(pts): return sum(math.hypot((b[0]-a[0])*0.8226, (b[1]-a[1])*1.1132) for a, b in zip(pts, pts[1:]))

def find_b(cx, cy, tol=12):
    best = None
    for f in F:
        if f['code'] != 'B': continue
        xs = [p[0] for p in f['pts']]; ys = [p[1] for p in f['pts']]
        d = math.hypot((min(xs)+max(xs))/2-cx, (min(ys)+max(ys))/2-cy)
        if d < tol and (best is None or d < best[0]): best = (d, f)
    return best[1]
AQUARIUM = [find_b(1164, 370, 20)]; IMAX = [find_b(1084, 331)]; MARRIOTT = [find_b(1015, 468, 20)]
FANEUIL = [find_b(477, 453), find_b(620, 472)] + [f for f in F if f['code']=='B' and f['pts'][0] in ((546,457),(527,487),(522,455),(537,411),(542,472))]

URBANIST_700_32 = {'TD Garden': 158.7, 'Fenway': 111.7, 'Park': 64.5, 'Museum of': 160.6, 'Fine Arts': 125.4, 'Airport': 103.3, 'Boston Logan': 193, 'MIT': 58.2, 'Boston': 96, 'Common': 130.9, 'Aquarium': 142.4, 'Boston Marriott': 222.7, 'Faneuil Hall': 164, 'IMAX Theater': 205.4,
    'Long Wharf': 168.7, 'Marketplace': 182.8, 'New England': 191.7, 'SquiggleConf': 196.1}  # measured in-browser from squiggleconf.com's font
from PIL import ImageFont
_inter = {}
def text_w(t, line, size):
    if line == 'LOGO': return LOGO_H_K * size * 585 / 108
    if t.mode == 'vars': return URBANIST_700_32[line] * size / 32
    f = _inter.setdefault(size, ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', size))
    return f.getlength(line)
PAD_L, ICON_COL, PAD_R = 18, 86, 30
LOGO_H_K = 1.12   # logo box height relative to font size
from logo_paths import SQUIGGLE_D, TEXT_D
def logo(t, x, y, h, gid='squiggleconf-logo'):
    k = h / 108
    return (f'<g class="{gid}" transform="translate({x:.1f},{y:.1f}) scale({k:.4f})">'
            f'<path d="{SQUIGGLE_D}" style="fill:none;stroke:{t.c("squiggle")};stroke-width:12" stroke-linecap="round"/>'
            f'<path d="{TEXT_D}" style="{F_(t,"heading")}"/></g>')

ICONS = {
 'fish': '<path d="M-8 0 C-4 -7 5 -7 9 0 C5 7 -4 7 -8 0 Z" style="{c}"/><path d="M-8 0 L-12 -5 L-12 5 Z" style="{c}"/><circle cx="4.5" cy="-1.5" r="1.4" style="{bg}"/>',
 'screen': '<rect x="-10" y="-8" width="20" height="12" rx="2" style="{c}"/><path d="M-6 8 h12" style="fill:none;{s};stroke-width:2.4" stroke-linecap="round"/><path d="M-2 -5 L3 -2 L-2 1 Z" style="{bg}"/>',
 'bed': '<path d="M-10 6 V-6 M-10 2 H10 V6" style="fill:none;{s};stroke-width:2.4" stroke-linecap="round" stroke-linejoin="round"/><rect x="-3" y="-4" width="12" height="5" rx="1.5" style="{c}"/><circle cx="-6" cy="-1.5" r="2.3" style="{c}"/>',
 'fork': '<path d="M-5 -9 V-2 M-8 -9 V-3 Q-8 1 -5 1 Q-2 1 -2 -3 V-9 M-5 1 V9" style="fill:none;{s};stroke-width:2" stroke-linecap="round"/><path d="M5 9 V-9 Q9 -6 9 0 L5 1" style="fill:none;{s};stroke-width:2" stroke-linecap="round" stroke-linejoin="round"/>',
}

class Map:
    def __init__(self, t, X0, X1, Yc, W=1920, H=1080, z=1.0):
        self.t, self.W, self.H, self.z = t, W, H, z
        self.s = W / (X1 - X0); self.X0 = X0; self.Y1 = Yc + (H / self.s / KY) / 2
        self.o = []
    def P(self, p): return ((p[0]-self.X0)*self.s, (self.Y1-p[1])*KY*self.s)
    def path(self, pts, close=False):
        return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in map(self.P, pts)) + ('Z' if close else '')
    def base(self, coast_fade=False, transparent_water=False):
        t, z, W, H, o = self.t, self.z, self.W, self.H, self.o
        cls = ' class="sq-map"'
        o.append(f'<svg xmlns="http://www.w3.org/2000/svg"{cls} viewBox="0 0 {W} {H}" role="img">')
        if t.mode == 'vars': o.append(f'<style>\n{style_block()}\n</style>')
        fd = t.fade()
        o.append(f'''<defs>
  <linearGradient id="sqm-sea" x1="0" y1="0" x2="1" y2="1"><stop offset="0" style="stop-color:{t.c('water1')}"/><stop offset="1" style="stop-color:{t.c('water2')}"/></linearGradient>
  <pattern id="sqm-waves" width="{46*z:.0f}" height="{22*z:.0f}" patternUnits="userSpaceOnUse"><path d="M0 {11*z:.1f} q {11.5*z:.1f} {-6*z:.1f} {23*z:.1f} 0 t {23*z:.1f} 0" style="fill:none;{S_(t,'waves',f'{1.4*z:.2f}', '.17')}"/></pattern>
  <filter id="sqm-glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{6*z:.1f}"/></filter>
  <filter id="sqm-softglow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{14*z:.1f}"/></filter>
  <filter id="sqm-shadow" x="-20%" y="-30%" width="140%" height="170%"><feDropShadow dx="0" dy="6" stdDeviation="9" style="flood-color:#000;flood-opacity:{t.shadow_op()}"/></filter>
  <radialGradient id="sqm-heart" cx=".5" cy=".5" r=".5"><stop offset="0" style="stop-color:{t.c('heart')};stop-opacity:.30"/><stop offset=".5" style="stop-color:{t.c('heart')};stop-opacity:.10"/><stop offset="1" style="stop-color:{t.c('heart')};stop-opacity:0"/></radialGradient>
  <linearGradient id="sqm-fl" x1="0" x2="1"><stop offset="0" style="stop-color:{fd}"/><stop offset="1" style="stop-color:{fd};stop-opacity:0"/></linearGradient>
  <linearGradient id="sqm-fr" x1="1" x2="0"><stop offset="0" style="stop-color:{fd}"/><stop offset="1" style="stop-color:{fd};stop-opacity:0"/></linearGradient>
  <linearGradient id="sqm-ft" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color:{fd}"/><stop offset="1" style="stop-color:{fd};stop-opacity:0"/></linearGradient>
  <linearGradient id="sqm-fb" x1="0" y1="1" x2="0" y2="0"><stop offset="0" style="stop-color:{fd}"/><stop offset="1" style="stop-color:{fd};stop-opacity:0"/></linearGradient>
</defs>''')
        if transparent_water:
            o.append(f'<mask id="sqm-landmask" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">'
                     f'<rect width="{W}" height="{H}" fill="white"/><path d="{self.path(WATER, True)}" fill="black"/></mask>')
        o.append('<g id="sqm-basemap">')
        if transparent_water: o.append('<g mask="url(#sqm-landmask)">')
        o.append(f'<rect width="{W}" height="{H}" style="{F_(t,"land")}"/>')
        o.append(f'<g id="parks" style="{F_(t,"park")};{S_(t,"parkEdge",z)}">')
        for f in F:
            if f['code'] == 'G' and f['extra'] not in ('retail', 'marina', 'common'):
                o.append(f'<path d="{self.path(f["pts"], True)}"/>')
        o.append('</g>')
        if transparent_water: o.append('</g>')
        water_fill = 'none' if transparent_water else 'url(#sqm-sea)'
        o.append(f'<g id="water"><path d="{self.path(WATER, True)}" fill="{water_fill}"/><path d="{self.path(WATER, True)}" fill="url(#sqm-waves)"/>')
        if coast_fade:  # full strength through the middle 50%, half strength at the top/bottom edges
            o.append(f'<linearGradient id="sqm-coastfade" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="{H}">'
                     '<stop offset="0" stop-color="#fff" stop-opacity=".5"/><stop offset=".25" stop-color="#fff"/>'
                     '<stop offset=".75" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity=".5"/></linearGradient>'
                     f'<mask id="sqm-coastmask" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="url(#sqm-coastfade)"/></mask>')
            o.append('<g id="coast-highlight" mask="url(#sqm-coastmask)">')
        o.append(f'<path d="{self.path(chain)}" style="fill:none;{S_(t,"shoreGlow",f"{5*z:.1f}",".38")}" filter="url(#sqm-glow)"/>')
        o.append(f'<path d="{self.path(chain)}" style="fill:none;{S_(t,"shoreLine",f"{1.2*z:.2f}",".42")}"/>')
        if coast_fade: o.append('</g>')
        o.append('</g>')
        o.append(f'<g id="piers" stroke-linecap="round">')
        for f in F:
            if f['code'] == 'P':
                if f['src'] == 'polys.txt' and area(f['pts']) > 1500:
                    o.append(f'<path d="{self.path(f["pts"], True)}" style="{F_(t,"pier")};{S_(t,"pierEdge",z,".35")}"/>')
        o.append('</g>')
        widths = {'primary': 9, 'secondary': 7, 'tertiary': 6, 'motorway_link': 6, 'motorway': 8, 'primary_link': 6,
                  'unclassified': 5, 'residential': 5, 'living_street': 4.5, 'pedestrian': 4.5, 'service': 3,
                  'footway': 1.6, 'path': 1.4, 'cycleway': 1.6}
        order = ['path', 'footway', 'cycleway', 'service', 'pedestrian', 'living_street', 'residential', 'unclassified',
                 'tertiary', 'primary_link', 'motorway_link', 'secondary', 'motorway', 'primary']
        o.append('<g id="roads" fill="none" stroke-linecap="round" stroke-linejoin="round">')
        for cls_ in order:
            for f in F:
                if f['code'] != 'H' or f['extra'].rstrip('^*') != cls_: continue
                c = cls_
                if c in MINOR and not in_park(f['pts']): continue
                k = 'roadMajor' if c in ('primary', 'secondary', 'motorway', 'tertiary') else ('foot' if c in ('footway', 'path', 'cycleway') else 'road')
                dash = f' stroke-dasharray="{2*z:.1f} {4*z:.1f}"' if k == 'foot' else ''
                o.append(f'<path d="{self.path(f["pts"])}" style="{S_(t,k,f"{widths[c]*z:.1f}")}"{dash}/>')
        o.append('</g>')
        o.append(f'<g id="buildings" style="{F_(t,"bldg")};{S_(t,"bldgEdge",f"{0.8*z:.1f}")}">')
        for f in F:
            if f['code'] == 'B': o.append(f'<path d="{self.path(f["pts"], True)}"/>')
        o.append('</g>')
        o.append('</g>')
    def highlight(self, feats, k, id_):
        t, z = self.t, self.z
        self.o.append(f'<g id="{id_}">')
        for f in feats: self.o.append(f'<path d="{self.path(f["pts"], True)}" style="{F_(t,k)}" opacity=".55" filter="url(#sqm-glow)"/>')
        for f in feats: self.o.append(f'<path d="{self.path(f["pts"], True)}" style="{F_(t,k,".92")};stroke:#ffffff;stroke-opacity:.7;stroke-width:{1.2*z:.1f}"/>')
        self.o.append('</g>')
    def street(self, a, b, text, size=14, op=.4):
        (x1, y1), (x2, y2) = self.P(a), self.P(b)
        ang = math.degrees(math.atan2(y2-y1, x2-x1))
        if ang > 90: ang -= 180
        if ang < -90: ang += 180
        self.o.append(f'<text transform="translate({(x1+x2)/2:.1f},{(y1+y2)/2:.1f}) rotate({ang:.1f})" text-anchor="middle" dy="5" style="font-family:{self.t.fb()};{F_(self.t,"street",op)}" font-weight="600" letter-spacing="2.5" font-size="{size}">{text}</text>')
    def callout(self, anchor, card_xy, lines, k, icon, pin=True, ts=32):
        t, o = self.t, self.o
        ax, ay = anchor; cx, cy = card_xy
        lh = ts * 1.24
        tx = ICON_COL if icon else PAD_R
        w = tx + max(text_w(t, l, ts) for l in lines) + PAD_R
        h = len(lines) * lh + 34
        x0, y0 = cx, cy - h/2
        if x0 <= ax <= x0 + w:
            ex, ey = ax, (y0 + h if ay > y0 + h else y0)
        else:
            ex = x0 if ax < x0 else x0 + w; ey = min(max(ay, y0 + 16), y0 + h - 16)
        o.append(f'<g class="sq-map-callout">')
        o.append(f'<path d="M{ax:.1f},{ay:.1f} L{ex:.1f},{ey:.1f}" style="{S_(t,k,2.2,".85")}" stroke-dasharray="1 6" stroke-linecap="round"/>')
        if pin:
            o.append(f'<circle cx="{ax:.1f}" cy="{ay:.1f}" r="14" style="{F_(t,k)}" opacity=".35" filter="url(#sqm-glow)"/>')
            o.append(f'<circle cx="{ax:.1f}" cy="{ay:.1f}" r="8.5" style="{F_(t,"pinCenter")};{S_(t,"pinRing",3)}"/>')
        o.append(f'<g filter="url(#sqm-shadow)"><rect x="{x0:.1f}" y="{y0:.1f}" width="{w:.1f}" height="{h:.1f}" rx="20" style="{F_(t,"card",".94")};{S_(t,k,2,".8")}"/></g>')
        icx = x0 + 44
        if icon:
            o.append(f'<circle cx="{icx:.1f}" cy="{cy:.1f}" r="27" style="{F_(t,k,".18")}"/>')
            o.append(f'<g transform="translate({icx:.1f},{cy:.1f}) scale(1.3)">' + ICONS[icon].format(c=F_(t,k), s=f'stroke:{t.c(k)}', bg=F_(t,'card'), bgc=t.c('card')) + '</g>')
        ty = cy - (len(lines)-1) * lh / 2 + ts * 0.36
        for i, l in enumerate(lines):
            if l == 'LOGO':
                lh_ = LOGO_H_K * ts; lc = ty + i*lh - ts*0.36
                o.append(logo(t, x0+tx, lc - lh_/2, lh_))
            else:
                o.append(f'<text x="{x0+tx:.1f}" y="{ty + i*lh:.1f}" style="font-family:{t.fh()};{F_(t,"heading")}" font-weight="700" font-size="{ts}">{l}</text>')
        o.append('</g>')
    def finish(self, fn, id_prefix=''):
        W, H, o, t = self.W, self.H, self.o, self.t
        f = 90
        pass
        o.append(f'<text class="osm-contributors" x="{W-24}" y="{H-20}" text-anchor="end" style="font-family:{t.fb()};fill:transparent" font-size="13">Map data © OpenStreetMap contributors</text>')
        o.append('</svg>')
        svg = '\n'.join(o)
        if id_prefix:
            svg = re.sub(r'\bid="([^"]+)"', lambda m: f'id="{id_prefix}{m.group(1)}"', svg)
            svg = re.sub(r'url\(#([^)]+)\)', lambda m: f'url(#{id_prefix}{m.group(1)})', svg)
            svg = re.sub(r'\bhref="#([^"]+)"', lambda m: f'href="#{id_prefix}{m.group(1)}"', svg)
        open(fn, 'w').write(svg)

def overview(t, fn):
    m = Map(t, 150, 1660, 400); m.base(coast_fade=True, transparent_water=t.mode == 'vars'); P = m.P; o = m.o
    # feathered blur in the lower-left: 0 at the line (186,0)->(626,1080), full at the bottom-left corner
    o.append('''<defs>
  <filter id="sqm-blur" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur stdDeviation="8.4"/></filter>
  <linearGradient id="sqm-blurgrad" gradientUnits="userSpaceOnUse" x1="537" y1="861" x2="0" y2="1080">
    <stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".35" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="1"/>
  </linearGradient>
  <mask id="sqm-blurmask" maskUnits="userSpaceOnUse" x="0" y="0" width="1920" height="1080"><path d="M0,0 L186,0 L626,1080 L0,1080 Z" fill="url(#sqm-blurgrad)"/></mask>
</defs>''')
    o.append('<g id="lower-left-blur" mask="url(#sqm-blurmask)"><use href="#sqm-basemap" filter="url(#sqm-blur)"/></g>')
    hx, hy = 300, 800
    m.highlight(FANEUIL, 'highlight', 'faneuil-hall'); m.highlight(MARRIOTT, 'highlight', 'marriott')
    m.highlight(AQUARIUM, 'highlight', 'aquarium'); m.highlight(IMAX, 'highlight', 'imax')
    m.street((934, 356), (918, 413), 'ATLANTIC AVE', 13); m.street((509, 350), (690, 377), 'STATE ST', 13)
    m.street((1060, 436), (1173, 454), 'LONG WHARF', 12, .5)
    # ocean
    ox, oy = 1660, 820
    for i, l in enumerate(['Atlantic', 'Ocean']):
        o.append(f'<text x="{ox}" y="{oy + i*66}" text-anchor="middle" style="font-family:{t.fh()};{F_(t,"ocean",".92")}" font-weight="800" font-style="italic" font-size="60">{l}</text>')
    o.append(f'<text x="{ox}" y="{oy + 130}" text-anchor="middle" style="font-family:{t.fb()};{F_(t,"ocean",".7")}" font-weight="600" font-size="30" letter-spacing="6">BOSTON HARBOR</text>')
    # heart
    halo = f'paint-order:stroke;stroke:{t.c("land")};stroke-linejoin:round'
    o.append(f'<g id="heart-of-downtown" text-anchor="middle">')
    o.append(f'<text x="{hx:.0f}" y="{hy-50:.0f}" style="font-family:{t.fh()};{F_(t,"heart")};{halo};stroke-width:8" font-weight="700" font-size="44">the heart of</text>')
    o.append(f'<text x="{hx:.0f}" y="{hy+4:.0f}" style="font-family:{t.fh()};{F_(t,"heart")};{halo};stroke-width:8" font-weight="700" font-size="44">downtown</text>')
    o.append(f'<text x="{hx:.0f}" y="{hy+104:.0f}" style="font-family:{t.fb()};{F_(t,"heading")};{halo};stroke-width:12" font-weight="800" font-size="96" letter-spacing="4">BOSTON</text></g>')
    fx, fy = P((600, 470)); m.callout((fx, fy), (fx - 200, fy - 175), ['Faneuil Hall', 'Marketplace'], 'highlight', 'fork')
    mx, my = P((1015, 470)); m.callout((mx, my), (mx - 150, my - 205), ['Boston Marriott', 'Long Wharf'], 'highlight', 'bed')
    ax, ay = P((1175, 370)); m.callout((ax, ay), (ax + 80, ay - 115), ['New England', 'Aquarium'], 'highlight', 'fish')
    ix, iy = P((1084, 331)); m.callout((ix, iy), (ix - 470, iy + 170), ['LOGO'], 'highlight', None, ts=46)
    m.finish(fn)

ROUTE = [(1092, 360), (1060, 372), (1030, 380), (1028, 415), (991, 425), (918, 413), (857, 404),
         (848, 429), (842, 441), (833, 454), (822, 468), (809, 471), (793, 469), (767, 464), (735, 462)]

def lunch(t, fn):
    m = Map(t, 500, 1300, 420, z=1.4); m.base(transparent_water=t.mode == 'vars'); P = m.P; o = m.o
    m.highlight(FANEUIL, 'highlight', 'faneuil-hall'); m.highlight(IMAX, 'highlight', 'imax')
    m.street((934, 356), (918, 413), 'ATLANTIC AVE', 17, .45); m.street((1060, 436), (1173, 454), 'LONG WHARF', 17, .5)
    d = m.path(ROUTE)
    o.append(f'<g id="route" fill="none" stroke-linecap="round" stroke-linejoin="round">')
    o.append(f'<path d="{d}" style="{S_(t,"route",26,".35")}" filter="url(#sqm-softglow)"/>')
    o.append(f'<path d="{d}" style="{S_(t,"casing",14)}"/>')
    o.append(f'<path d="{d}" style="{S_(t,"route",7)}" stroke-dasharray="0.1 17"/></g>')
    sx, sy = P(ROUTE[0]); ex, ey = P(ROUTE[-1])
    o.append(f'<circle cx="{sx:.0f}" cy="{sy:.0f}" r="13" style="{F_(t,"route")};{S_(t,"casing",4)}"/>')
    o.append(f'<circle cx="{ex:.0f}" cy="{ey:.0f}" r="13" style="{F_(t,"route")};{S_(t,"casing",4)}"/>')
    L1, L2 = 'right across the street', '~3 min walk'
    if t.mode == 'vars': w1, w2 = 394.4, 165.7   # measured in the site's Urbanist (800 40px / 700 30px)
    else:
        from PIL import ImageFont
        w1 = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf', 40).getlength(L1)
        w2 = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 30).getlength(L2)
    bw, bh = round(max(w1, w2) + 72), 124
    bx, by = 1125 - bw / 2, 405 - bh / 2
    o.append(f'<g id="walk-badge" text-anchor="middle"><g filter="url(#sqm-shadow)"><rect x="{bx:.0f}" y="{by:.0f}" width="{bw}" height="{bh}" rx="24" style="{F_(t,"badge")}"/></g>')
    o.append(f'<text x="{bx+bw/2:.0f}" y="{by+54:.0f}" style="font-family:{t.fh()};{F_(t,"badgeText")}" font-weight="800" font-size="40">{L1}</text>')
    o.append(f'<text x="{bx+bw/2:.0f}" y="{by+96:.0f}" style="font-family:{t.fh()};{F_(t,"badgeText",".78")}" font-weight="700" font-size="30">{L2}</text></g>')
    m.callout((ex, ey), (ex - 200, ey - 205), ['Faneuil Hall', 'Marketplace'], 'highlight', 'fork', pin=False)
    m.callout((sx, sy), (sx - 470, sy + 210), ['LOGO'], 'highlight', None, ts=46, pin=False)
    m.finish(fn, id_prefix='lunch-')
    return dist_m(ROUTE)

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'build')
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    pass
    for mode in ('vars', 'dark', 'light'):
        sfx = '' if mode == 'vars' else f'-preview-{mode}'
        overview(Theme(mode), f'{OUT}/squiggleconf-map-locations{sfx}.svg')
        r = lunch(Theme(mode), f'{OUT}/squiggleconf-map-lunch-walk{sfx}.svg')
    print('route m', round(r))
