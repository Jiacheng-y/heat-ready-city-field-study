# Heat Minutes with Wait Button

**In one line:** software that shows an agency where riders spend the most time in dangerous heat, fed by a solar post that lets riders wait in the shade without being passed.

Figures marked † are our assumptions to test. Model: [`src/12_shortlist_models.py`](../../src/12_shortlist_models.py).

## Why they belong together

- **The post helps riders now.** They press a button, step into shade, and a light tells the driver someone is waiting.
- **The post measures what nobody records:** how long people wait, how hot it is for them, and when a bus drives past.
- **The software turns that into decisions:** which stop to shade, which route needs more buses, and whether a change worked.

## What our first ranking shows

We combined public data on 3,986 Phoenix stops. It mixes periods (ridership from spring 2024, the November 2026 schedule, shelters from October 2026), so treat it as a prototype.

| Finding | Number |
|---|---|
| Waiting at unsheltered stops, 2 to 8 pm service | About 770 rider-hours each weekday, if every boarding faced the afternoon wait |
| Share of that waiting at the top 80 stops | 57% |
| Share at the top 200 stops | 79% |
| Share of all boardings that happen at unsheltered stops | 9% |

**Three lessons**

1. **Order matters.** One year of the city's shade program, about 80 stops, could reach over half of unsheltered waiting if it picked the right ones. We have not seen the city's own list, so it may already do this.
2. **Most riders already board at a stop with a shelter.** The next question is whether those shelters shade people at 5 pm. Heat Minutes must cover them too.
3. **The busiest stops are not the best places for a button.** Drivers usually stop there anyway. Busy stops need the meter. Quieter stops, where drivers may not see someone, need the button.

The top 100 are in [`wait_button_candidate_stops.csv`](../../data/processed/wait_button_candidate_stops.csv). Several are bays at transit centers that may have other shade, so each needs a site visit.

## How heat minutes are calculated

**Version 1, public data:** riders × expected wait × share of hours above the heat limit × (1 if no shelter, lower if sheltered).

**Version 2, with posts:** measured people × measured wait × measured heat at the stop.

Expected wait is half the gap between buses, up to 30 minutes. Measured data will replace that guess first, because it matters most.

## Business model

**Buyer:** transit agencies and cities. **Users:** service planners and the teams that place shelters.

| Revenue | Starting price† |
|---|---|
| Heat Minutes software | $60,000 to $140,000 a year by fleet size |
| Wait Button post | $3,000 installed, or leased |
| Post data and upkeep | $25 a month per stop |
| Before-and-after report for a grant | $10,000 to $25,000 |

San Francisco paid about [$138,000 a year](https://sfmta.com/media/18892/download) for comparable planning software, which is the top of our range.

| Posts† | Hardware | Data per year | Five-year total |
|---|---|---|---|
| 10 (trial) | $30,000 | $3,000 | $45,000 |
| 80 (one year of stops) | $240,000 | $24,000 | $360,000 |
| 1,120 (every listed stop without a shelter) | $3.4 million | $336,000 | $5.0 million |

**Our view:** 80 well-chosen posts are a better offer than 1,120. An agency could start with software and ten posts for roughly $100,000 to $170,000 in the first year.

**What protects the business:** the record of real waits and passed riders. Software alone can be copied.

## Data requirements

| Data | Source | Status |
|---|---|---|
| Schedule and stops | Valley Metro GTFS | Open, tested |
| Live positions and predictions | Valley Metro GTFS-RT | Open, tested. No archive, so record it from now |
| Boardings by stop | Valley Metro | Open to mid-2024. **Request 2025 and 2026, by hour** |
| Shelters | Valley Metro stop list | Open. Shade is not recorded |
| Planned shade stops | Phoenix Public Transit | **Request** |
| Shade by hour | Lidar, street photos, site visits | To build |
| Hourly heat | National Weather Service and airport | Open, tested |
| Button presses, waits, passes, stop heat | Our posts | New, owned under the agency contract |

## Technical specifications

### Wait Button post (design targets, not yet engineered)

| Part | Target |
|---|---|
| Button | Large, works with a closed fist, 5 pounds of force or less, 15 to 48 inches high ([US Access Board guide](https://www.access-board.gov/ada/guides/chapter-3-operable-parts/)) |
| Signal light | Visible to a driver 500 feet away in full sun; turns off when the bus leaves or after a set time |
| Screen | Sunlight-readable e-paper, next two arrivals, English and Spanish, plus a spoken option |
| Heat sensor | Black globe, air temperature, humidity and wind, shaded from the post itself |
| People counting | Radar or low-resolution thermal sensor. No camera images, faces or phone tracking |
| Bus passes | Compare button state with the live bus position near the stop |
| Connection | Low-power cellular (LTE-M), a reading each minute, stores 7 days if offline |
| Power | About 45 watt-hours a day†, so a 20-watt panel and battery for 3 cloudy days |
| Heat tolerance | Runs at 125°F air temperature; battery shaded, vented and rated for high heat |
| Security | Tamper alarm, encrypted data, swappable parts, 15-minute repair |
| Installation | Clamps to an existing stop pole where the city allows |

### Heat Minutes software

| Part | Target |
|---|---|
| Data store | PostgreSQL with PostGIS; raw feed kept for audit |
| Update | Nightly ranking; live view every minute where posts exist |
| Planner tools | Map, ranked list, and "what if" for a shelter, a post or more frequent buses |
| Outputs | Spreadsheet, map file and API |
| Honesty | Shows a range and the age of each input, not a single score |

## Rules to clear first

- **The light.** Flashing lights beside a road fall under federal and city traffic control rules. Phoenix must approve the color, flash and position. We have not confirmed which rule applies, so ask before designing it.
- **Accessibility.** New transit stops must meet [federal accessibility standards](https://www.govinfo.gov/content/pkg/FR-2024-12-18/html/2024-29990.htm). The post cannot block the boarding area.
- **Ownership.** Phoenix owns its stops, and some shelters belong to advertising contractors.
- **Driver rules.** Drivers must still stop for anyone waiting, pressed or not. The light adds a signal and never removes a duty.

## Risks and first test

| Risk | How we would find out |
|---|---|
| No usable shade near the stop | Visit 30 candidate stops at 5 pm |
| Drivers ignore the light | Count passes before and after |
| Theft or damage | Two months outdoors before any larger order |
| Planners ignore the ranking | Ask them to choose 80 stops with and without it |

**First test:** rank stops and visit 30. Then put simple prototypes at 10 stops for eight weeks: five busy stops for the meter and five quiet ones for the button. **Continue if** time in full sun falls by a third, nobody is passed while the light is on, and the agency changes at least one decision.
