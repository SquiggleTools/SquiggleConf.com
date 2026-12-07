# Data pipeline

All the geometry comes from OpenStreetMap through the Overpass API.
It was fetched in a browser, because the build machine had no network access.
It was then simplified and saved as compact text files in `data/`.

## The data files

Each line is one feature: `CODE|name|extra|x,y dx,dy dx,dy ...`.
The waterfront files have three fields after the code and the city files have two (`CODE|name|coords`).
Coordinates are delta-encoded integers: the first pair is absolute, and each pair after it is an offset from the previous point.

### Waterfront (`lines1.txt`, `lines2.txt`, `polys.txt`)

- **Units:** 1e-5 degrees, measured from the origin lat 42.3555, lon -71.0610.
  1 x unit is 0.8226 m and 1 y unit is 1.1132 m, so y is multiplied by `KY = 1.3533` to get a true aspect ratio.
- **Codes:**
  - `H|name|highway_class` is a road.
    A trailing `^` on the class means a bridge.
  - `P` is a pier: a line in lines\*.txt, or a polygon in polys.txt.
  - `C` is coastline, with land on the left.
    The chained pieces form the shoreline.
  - `B` is a building, `Bi` an inner ring.
  - `G` is a park or plaza.
    `extra` holds the leisure or landuse value.
  - `W` is water.
  - `N` is a named point.
    These aren't used for drawing.
- **Overpass bounding box:** `42.353,-71.064,42.366,-71.040`.
  Footways tagged as sidewalks or crossings were dropped.
  Douglas-Peucker simplification at 1.0–1.2 units.
- **Key coordinates in data units:**
  - Old State House: 353,323
  - Faneuil Hall: 477,453
  - Quincy Market: 620,472
  - Marriott: 1015,468
  - New England Aquarium: 1164,370
  - Simons Theatre: 1084,331

### City (`city1.txt`, `city2.txt`)

- **Units:** 6 m, measured from the origin lat 42.322, lon -71.14.
  `x = (lon+71.14)*cos(42.362°)*111320/6` and `y = (lat-42.322)*111320/6`.
  The aspect ratio is already true.
- **Codes:**
  - `C` is a joined coastline chain.
  - `W` and `Wi` are water outer and inner rings.
    Relations were assembled into rings.
  - `G` and `Gi` are parks, landuse grass/cemetery/forest/recreation and nature reserves.
    Areas under 18,000 m² were dropped.
  - `A` is the Logan aerodrome outline.
    It is used only to remove grass inside the airfield; it isn't drawn.
  - `U` is the MIT campus.
    It isn't drawn.
  - `R` is a runway and `X` a taxiway.
  - Roads by class: `HM` motorway, `HT` trunk, `HP` primary, `HS` secondary, `HE` tertiary.
    Tunnels and link roads were dropped, as were residential and unclassified streets.
- **Overpass bounding box:** `42.322,-71.14,42.402,-70.97`.
  Douglas-Peucker simplification at 2.5 units, 1.2 for the coastline.
- **Key coordinates in data units:**
  - Simons Theatre: 1239,688
  - Logan: 1830,870
  - MIT (Killian Court): 657,700
  - Boston Common: 1020,612
  - Fenway Park: 587,458
  - MFA: 631,323
  - TD Garden: 1068,820

## Turning the coastline into water (render_city.py)

The coastline chains are clipped to the view box using Liang-Barsky clipping.
OSM coastline always runs with land on the left, so water is on the right.

- **Water polygon:** after a piece leaves the view box, the boundary is walked clockwise in y-up coordinates to the next point where a piece enters.
  Box corners passed along the way are added.
- **Islands:** chains whose two ends are within 12 units of each other are treated as closed islands and filled as land.
- **Fragments:** short loose pieces that end inside the view are ignored.
- **Inland water:** rivers and the inner harbor (`W`) are drawn on top with the same gradient and wave pattern.

## Fetching fresh data

Run this in a browser console on any page; overpass-api.de and overpass.private.coffee both allow cross-origin requests:

```js
const bb = "42.322,-71.14,42.402,-70.97"; // south,west,north,east
const q = `[out:json][timeout:180];(
way["natural"="coastline"](${bb});
way["natural"="water"](${bb}); relation["natural"="water"](${bb});
way["highway"~"^(motorway|trunk|primary|secondary|tertiary|motorway_link|trunk_link|primary_link)$"](${bb});
way["leisure"~"^(park|golf_course|nature_reserve|common)$"](${bb}); relation["leisure"~"^(park|nature_reserve)$"](${bb});
way["landuse"~"^(grass|recreation_ground|cemetery|forest)$"](${bb});
way["aeroway"~"^(runway|taxiway|aerodrome)$"](${bb}); relation["aeroway"="aerodrome"](${bb});
);out body geom qt;`;
const r = await fetch("https://overpass-api.de/api/interpreter", {
	method: "POST",
	body: "data=" + encodeURIComponent(q),
});
const osm = await r.json();
```

The waterfront fetch used the same pattern on the smaller bounding box, adding `way["building"]`, the full `way["highway"]` set and `way["man_made"="pier"]`.

Next, project each point with the formulas above.
Join way pieces end-to-end into chains or rings, simplify them with Douglas-Peucker, and write them in the line format described above.

If you have network access, you can write Python that does all of this directly on the JSON and skip the browser step.
The browser step was a workaround for this environment.
