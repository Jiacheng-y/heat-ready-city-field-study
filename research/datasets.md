# Datasets for heat-ready movement

**The question:** how can a heat-ready city help its people move?

The findings narrow that to four smaller questions. Each dataset below is here because it answers one of them. We opened every source marked "checked" on 19 December 2026.

1. **Trips:** where and when are people outside, walking or waiting?
2. **Heat on the trip:** how hot is it there, in shade and in sun?
3. **Relief:** where can someone cool down on the way?
4. **Harm:** where is heat already hurting people?

## Start with these six

They are free, they join on location and time, and together they can estimate how many minutes riders spend waiting in dangerous heat at each stop.

| Dataset | Answers | Detail and period | Why it matters here | Watch out for |
|---|---|---|---|---|
| [Valley Metro schedule (GTFS)](https://www.phoenixopendata.com/dataset/valley-metro-bus-schedule) | Trips | About 8,100 stops; current schedule 26 Oct 2026 to 24 Jan 2027. Checked | Gives the scheduled wait at every stop and hour | Covers only the current schedule. Start saving copies now; 2025 versions need a request to Phoenix Public Transit |
| [Valley Metro live feed (GTFS-RT)](https://www.phoenixopendata.com/dataset/general-transit-feed-specification) | Trips | Vehicle positions, trip updates, alerts. Checked: 393 vehicles, typical position 16 seconds old. No crowding data | Residents' top transit complaint is late, early or missing buses. This measures it | No public archive, so it must be recorded from today |
| [Stop-level bus ridership](https://services2.arcgis.com/2t1927381mhTgWNC/arcgis/rest/services/BusStopQuarterlyRidership/FeatureServer/0) | Trips | Average boardings per stop and quarter, fiscal 2021 to 2024. Checked | Turns waits into people | Ends in mid-2024. Request 2025 and daily counts |
| [Bus stops with amenities](https://services2.arcgis.com/2t1927381mhTgWNC/arcgis/rest/services/BusStopsWAmenities/FeatureServer/0) | Heat on the trip | Shelter yes or no per stop, October 2026. Checked | 1,120 Phoenix stops are listed without a shelter | The "Shade" field is empty, and a shelter does not mean shade at 5 pm |
| [National Weather Service forecast API](https://www.weather.gov/documentation/services-web-api) | Heat on the trip | Hourly, 2.5 km grid: temperature, wet bulb globe temperature, HeatRisk. Checked | Live heat for each place and hour | Too coarse to see one street's shade |
| [Heat Relief Network sites](https://services1.arcgis.com/MdyCMZnX1raZ7TS3/arcgis/rest/services/HRN_Public_view/FeatureServer/0) | Relief | 122 sites with type and opening hours by day. Checked | Shows whether relief is open when the evening trip happens | Seasonal; the list changes each year. It is missing at least the city's 24-hour center, so check it before relying on it |

## Add these next

| Dataset | Answers | Use it for | Watch out for |
|---|---|---|---|
| [USGS 3DEP lidar](https://www.usgs.gov/3d-elevation-program) | Heat on the trip | Building and tree heights, to model shade by hour on each sidewalk | Heavy processing; check the flight year for Phoenix |
| [OpenStreetMap](https://www.openstreetmap.org) | Trips | Walking routes to stops | Sidewalk coverage is uneven |
| [ECOSTRESS](https://ecostress.jpl.nasa.gov/) surface temperature | Heat on the trip | About 70 m detail at different hours, including evenings | Irregular passes; ground heat, not air heat |
| [LODES commuting flows](https://lehd.ces.census.gov/data/) | Trips | Home-to-work pairs by block, up to 2024. Checked | Says nothing about travel mode or time of day |
| [ACS 1-year and 5-year](https://www.census.gov/programs-surveys/acs) | Trips | Homes without vehicles, departure time, income | Tract data pools five years |
| [Tree Equity Score](https://www.treeequityscore.org/) | Heat on the trip | Neighborhood canopy and priority | Canopy across an area is not shade on a route |
| [Phoenix fire and medical calls](https://www.phoenixopendata.com/dataset/calls-for-service-fire) | Harm | 2025 calls with time and block. Checked | Medical calls have their cause removed, so heat calls cannot be picked out without a request |
| [Maricopa County heat reports](https://www.maricopa.gov/1858/Heat-Surveillance) | Harm | Deaths by ZIP code and place of injury, 2025 | Small counts are hidden; no link to a trip |

## Ask for these

These would improve the work most, and none of them is public:

- **Daily boardings by stop, 2023 to 2026** (Valley Metro). This is what would show whether heat drives the summer dip.
- **Heat-coded medical calls by hour and block** (Phoenix Fire), grouped to protect privacy.
- **The city's ranked list of stops for new shade** (Phoenix Public Transit), to compare with a ranking based on exposure.
- **Regional travel survey and rider survey microdata** (Maricopa Association of Governments, Valley Metro). We could not confirm the latest year available.

## Not recommended first

- **Commercial phone-location data.** It is costly, raises privacy concerns, and can miss the people most at risk, such as those without a steady phone plan.
- **Another surface temperature map.** Good ones exist. The missing piece is time spent in the heat.
