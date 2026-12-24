# Coachella Gems

[Explore the map](https://fireball-7777.github.io/coachella-gems/)

An illustrated field guide to car views, tucked-away lounges, desert walks and other outings around the Coachella Valley.

Choose **Driving from** to plan a trip from one of 11 towns. The map starts in Indio and remembers your choice in this browser. Tap a pin for travel time, cost, directions and a local tip. Expand **Sources** for venue pages, menus, community posts and access notes.

Search by place or city using the magnifier below the compass. Choose a category from the side toolbar or open the filter button on smaller screens. Select the same category again to return to the main picks. Drag to pan, pinch or scroll to zoom, and use the middle map control to fit the valley. Keyboard controls include +, −, 0, arrow keys and Escape.

**Tennis** is off by default. Choose the tennis ball to see one pin per venue. The pin targets the approach, gate or parking area. Cards explain how to get on court, including guest bookings and lessons. Search for free tennis or night tennis to narrow the results. Searching for golf finds the golf dates in **Experiences**.

Search **east dates** for date ideas in Indio, La Quinta and Coachella. Limited-run shows include the performance dates on the card.

## How to read the map

The map compresses the edges of the valley to make room for crowded areas. At a distance, nearby pins spread out for easier selection. Select a pin or zoom in to see a line to its geographic anchor when it sits away from the location. **Directions** opens a driving route from a central point in the selected town. Use the pin icon to open just the destination. Travel times and miles are saved route estimates, excluding live traffic. Parking, weather and road closures can affect the actual trip.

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

Keep the cost short and state the unit, such as a drink, group or admission. Describe the last turn or entrance in `via` and put the one thing worth knowing in `tip`. Store caveats in `notes` and direct links in `sources`. Keep any access restriction that changes whether a visitor can go in the visible card. Include the route estimates from each town. Run `python check_places.py` before publishing.

For a limited run, set `until` to the last performance date in `YYYY-MM-DD` format. After that day in Pacific time the event disappears from pins, counts, search and direct links.

## Local use

Keep `index.html` and `wordmark.png` together and open the HTML file in a modern browser. The map requires no build step, API keys or third-party JavaScript. External destinations require a connection.
