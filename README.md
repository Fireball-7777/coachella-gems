# Coachella Gems

[Explore the map](https://fireball-7777.github.io/coachella-gems/)

An illustrated field guide to car views, tucked-away lounges, desert walks and other outings around the Coachella Valley.

Choose **Driving from** in the opening card. The map starts in Indio and remembers your departure town in this browser. **Outside the valley** leaves the start point to Google Maps and hides the local driving estimate. You can reopen the card from the town name or the filter button.

The first tile, **Select all**, starts with every category. Pick one to narrow the map, then add others or tap again to remove one. **Free only** keeps places with a free activity, sometimes on specific days. The 21+ setting starts on **Yes**. Choosing **No** hides lounges and known 21+ activities. Other places may still have age limits for particular shows or sessions. **Discover the Desert** applies your choices. Tap outside the card or press Escape to discard edits.

The overview groups matching places by city or area. The colored icons show the most common activities and the badge counts all matching places. Hover with a mouse, focus with the keyboard or press and hold on a phone to see the full category breakdown. Tap the city once to open the individual pins. A single result shows its activity icon and opens directly. Use **Fit map** to return to the overview.

Use the magnifier to search within your filters by place, city or activity. Search results open the place directly. Tap a pin for travel time, cost, directions and a local tip. Each row in **Sources** shows what the link covers and who published it. Shared links go straight to the place. Drag to pan, pinch or scroll to zoom up to 64×, and use the middle map control to fit the valley. Tap **+** with a place selected to center its neighborhood. Nearby pins spread farther apart as you zoom in. Keyboard controls include +, −, 0, arrow keys and Escape.

Search **east dates** for date ideas in Indio, La Quinta and Coachella. Limited-run shows include the performance dates on the card.

## How to read the map

The map compresses the edges of the valley to make room for crowded areas. Area counts sit beside town names. At closer zoom levels, nearby pins spread out for easier selection. Select a pin or zoom in to see a line to its geographic anchor when it sits away from the location. **Directions** opens a driving route from a central point in the selected town. Use the pin icon to open just the destination. Travel times and miles are saved route estimates, excluding live traffic. Parking, weather and road closures can affect the actual trip.

Phones open on a broad view of the central valley. Cross streets fade in as you zoom closer. Drag in either direction to explore or use the middle zoom control to see the whole valley. Search brings off-screen destinations into view.

Use the compass to read the elevation bands. The sunrise and sunset marks indicate the directions to look on the eastern and western horizons. Their arrows follow the season for the selected town. The labels shift to avoid covering pins. The calculation assumes a level horizon, so local ridges can change where the sun first or last appears.

Daytime imagery cannot establish the view from a particular seat at night. Check posted access, parking restrictions, weather and current venue information before making a trip.

## Data and attribution

- United States 3DEP (formerly NED) and global GMTED2010 and SRTM terrain data courtesy of the U.S. Geological Survey. Elevation values are derived from [Mapzen Terrain Tiles on AWS](https://registry.opendata.aws/terrain-tiles/).
- Selected highway alignments are simplified from [2024 U.S. Census Bureau TIGER/Line California primary and secondary roads](https://www2.census.gov/geo/tiger/TIGER2024/PRISECROADS/tl_2024_06_prisecroads.zip).
- Selected local roads are simplified from [2025 U.S. Census Bureau TIGER/Line Riverside County roads](https://www2.census.gov/geo/tiger/TIGER2025/ROADS/tl_2025_06065_roads.zip).
- Place cards link to their individual sources, maps and available Street View panoramas.
- Driving estimates come from the [OSRM table service](https://project-osrm.org/) using data from [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright). Each pair gives minutes and miles for a driving route.
- Sun directions use [NOAA solar calculations](https://gml.noaa.gov/grad/solcalc/solareqns.PDF) and the Pacific calendar date. Bearings are clockwise from true north.

## Adding places

Add a record to the place data in `index.html`. Give it a unique ID, name, city, category, destination coordinates and optional Street View link. Add the corresponding portrait and landscape positions and geographic anchors. Keep the main view selective. Use Tennis only for a confirmed public court or a documented way for nonmembers to play. Leave out resident-only courts and school facilities without a public program. Use optional tags for search terms that visitors might use.

Use `kind` for a short activity label such as “Viewpoint” or “Night golf”. Set `free` to true only for a free outing and name its conditions in the cost or tip. Flag confirmed 21+ limits with `age21`. Keep other age and access restrictions visible. Include cost units, the last turn or entrance in `via`, a visit tip in `tip` and caveats in `notes`. Each entry in `sources` is a three-item array of purpose, HTTPS link and publisher. Include the route estimates from each town. Run `python check_places.py` before publishing.

For a limited run, set `until` to the last performance date in `YYYY-MM-DD` format. After that day in Pacific time the event disappears from pins, counts, search and direct links.

## Local use

Keep `index.html` and `wordmark.png` together and open the HTML file in a modern browser. The map requires no build step, API keys or third-party JavaScript. External destinations require a connection.
