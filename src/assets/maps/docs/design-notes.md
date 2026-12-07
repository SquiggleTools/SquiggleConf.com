# Design notes and feedback history

These are the decisions and corrections from the design review with the site owner.
Read them before changing the style; several were explicit reversals.

## General

- The maps should sell the location.
  They should show how central and walkable everything is, without unrelated places on the map.
- Dark theme is the main one (MVP), but everything must use theme variables so it can be re-themed.
  The light theme has to work too.
- Quality comes before file size or build time.
- Keep detail low.
  The removals so far:
  - Thin pier lines and small dock pieces sticking out into the water.
  - Small footpaths and service alleys that ran into building walls.
    Paths inside parks are kept.
  - On the city map, residential streets and buildings, which also aren't in the data.
- The color palette should be calm.
  Every highlighted place now uses one blue (`--sqMap-highlight`, the Faneuil Hall blue).
  An earlier version had a different color for each place and was rejected as too busy.
  Yellow is the only warm color and is used only for "the heart of downtown" and the walking route and badge.
- Parks should read clearly as green in dark mode (`#123f2b`, outline `#1d5a3c`).
- The coastline outline is subtle: a 5px glow at 38% opacity plus a 1.2px line at 42%.
  The waves are 17% opacity, or 15% on the city map.
- Every area of water, ocean or river, gets the wave pattern.
  On the city map all water shares one gradient in canvas coordinates, so the shades match.
- There's no faded border around the edge.
  It was tried and removed.

## Label boxes

- Every label is two lines (one line is fine for short names: MIT, TD Garden).
  There are no subtitles; they were removed as too small at this size.
- Label text is 32px Urbanist 700 with a line height of 1.24.
- Padding is the same on every box: the icon column is 86px and the right padding is 30px, measured from the real text width.
- The SquiggleConf label shows only the logo, with no icon and no "IMAX Theater" text, so it looks different from the others.
  It is 46px tall.
- No brand logos except SquiggleConf.

## Locations map

- The downtown label reads "the heart of" / "downtown", both 44px Urbanist 700 in `--sqMap-heart`, then "BOSTON" in 96px Inter 800 uppercase.
- All three lines have an outline in the land color (`--sqMap-land`) behind the letters, using `paint-order: stroke`.
- There is no yellow glow behind BOSTON; it was removed.
- The lower-left corner of the map is blurred so the label stands out.
  The blur is 8.4px at the corner and fades to nothing along the line from (186,0) to (626,1080).
- The ocean label is in the bottom-right: "Atlantic" / "Ocean" in italic 60px, with "BOSTON HARBOR" at 30px, spaced out, on one line.
- The SquiggleConf label sits to the left, over the city, not out over the water.
- The coastline glow and line fade vertically: full strength through the middle 50%, half strength at the top and bottom edges (`#coast-highlight`, masked by `#sqm-coastmask`).

## Lunch walk

- It shows only the theater, the route and Faneuil Hall Marketplace.
  There is no ocean label and no Marriott or Aquarium label.
- The badge reads "right across the street" / "~3 min walk".
  It is centered at (1125, 405), above the route near the middle of the map, and its width comes from the measured text width plus 72px.

- The start and end dots of the route use the route color (`--sqMap-route`), matching the marching dots.

## City map

- Nothing is highlighted, not even the airport boundary.
  The user was explicit about this.
  Places are marked only with dots and label boxes.
  The runways and taxiways are drawn in the plain road colors.
- BOSTON is 56px, centered between the TD Garden and SquiggleConf dots, with the same outline as on the locations map.
- BOSTON HARBOR is two lines at 32px, in open water at the bottom right.
- Label placement:
  - Fenway Park: up and to the left of its dot.
  - Museum of Fine Arts: down and to the left.
  - Boston Common: below its dot, toward the middle.
  - SquiggleConf: below its dot.
  - TD Garden: up and to the left.
- Route 1A crosses the harbor from the North End to East Boston and continues to Logan.
  In real life it runs through the Sumner and Callahan tunnels, not over a bridge.
  It is drawn as a single line, an ordinary solid road in the major-road color (`#route-1a`), with no route label and no dashes, as the user asked.
  The I-90 crossing (Ted Williams Tunnel) was deliberately left off.
