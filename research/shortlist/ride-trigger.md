# Ride Trigger with phone alerts

**In one line:** when someone's planned walk becomes dangerous, their phone tells them the safest nearby transit to take instead, and pays for a short ride when no transit trip is safe.

Figures marked † are our assumptions to test. Model: [`src/12_shortlist_models.py`](../../src/12_shortlist_models.py).

## How it works for a rider

1. They sign up by app or text and save a few regular trips. They can also ask about a trip at any time.
2. Before each trip, the system adds up **heat minutes**: time walking and waiting in dangerous heat, counted for the trip there and back.
3. If walking is dangerous, they get one clear instruction.

> "Too hot to walk to the clinic at 3:10. Take Route 70 from 24th St, a 3-minute walk. Leave at 3:02. The bus is on time."

The system works down this list and stops at the first safe answer:

| Step | Advice | When |
|---|---|---|
| 1 | Take the closest transit | Walk plus wait stays under the person's limit |
| 2 | Take a slightly farther stop | The closest stop means a longer or sunnier wait |
| 3 | Leave at another time | A cooler or better-connected departure exists |
| 4 | Use a ride credit to a transit hub | No safe way to reach transit |
| 5 | Use a ride credit all the way, or postpone | The whole trip is unsafe |

**The closest stop is the starting point, not always the answer.** A stop two minutes away with a 25-minute wait in the sun is worse than one six minutes away with a bus arriving now.

## Can transit do this job in Phoenix?

Partly. We measured straight-line distance from where county residents live to stops served between 5 and 6 pm on a November 2026 weekday.

| Situation at 5 to 6 pm | Share of residents | What the product does |
|---|---|---|
| A stop within half a mile | 61% | Alerts can point to transit |
| A route every 15 minutes or better within half a mile | 29% | Transit advice works well |
| Nearest stop half a mile to three miles away | 25% | Ride credit to a hub |
| No stop within three miles | 14% | Full ride, or a different time |

Real walking distances are longer, so the first two shares are somewhat high. The service should start on the frequent routes.

## Business model

**Who pays:** city heat programs, health plans for high-risk members, large employers and universities. Riders pay nothing beyond their fare.

| Revenue | Starting price† |
|---|---|
| Program fee per city or plan | $30,000 a season |
| Ride credits | Passed through at cost, plus 5% to 10% |
| Transit app license | Yearly fee to add alerts to an existing app |

**Cost for 1,000 enrolled people over one summer.** Based on the 37 days at 110°F or more in 2025.

| Case† | Members with an unsafe trip that day | Of those, take a ride | Cost per ride | Rides | Total cost | Per person |
|---|---|---|---|---|---|---|
| Low | 10% | 10% | $10 | 370 | $33,700 | $34 |
| Base | 20% | 15% | $12 | 1,110 | $43,320 | $43 |
| High | 30% | 25% | $15 | 2,775 | $71,625 | $72 |

**Why transit comes first.** Each person sent to a bus instead of a car saves the sponsor about $12† and adds a boarding for the agency.

**The hard part.** An average Medicare Advantage member costs only about [$34 a year more because of heat](../insurance-financials.md). The product pays for itself only with people at much higher risk, or when a city funds it as a safety service. One trial also found that [offering free rides did not reduce missed appointments](https://jamanetwork.com/journals/jamainternalmedicine/fullarticle/2671405), mainly because few people used them. Good timing and simple advice must raise that use.

## Data requirements

| Data | Source | Status | Use |
|---|---|---|---|
| Stops, routes, schedule | Valley Metro GTFS | Open, tested | Find options |
| Live buses, delays, alerts | Valley Metro GTFS-RT | Open, tested 19 Dec 2026: 393 vehicles, typical position 16 seconds old | Avoid sending people to a late bus |
| Hourly heat and HeatRisk | National Weather Service | Open, tested | Danger level |
| Walking paths | OpenStreetMap | Open | Walk time |
| Shade by hour | City lidar and tree data, or ASU's Cool Routes method | Needs work | Better heat minutes |
| Stop shelter | Valley Metro stop list | Open, 2026 | Wait exposure |
| Cooling sites and hours | Regional list | Open but incomplete | Safe places to wait |
| Saved trips, risk level, language | The user | With consent | Personal limit |
| Ride booking | Uber, Lyft, Waymo or Valley Metro RideChoice | Needs a contract | Credits |

**Missing:** how full each bus is. The live feed has no crowding data.

## Technical specifications

| Part | First version | Target |
|---|---|---|
| Channels | Text message in English and Spanish, simple web page | App notifications and a plug-in for existing transit apps |
| Trip engine | OpenTripPlanner with a heat cost added to walking and waiting | Answer in under 2 seconds |
| Live data | Poll the feed every 30 seconds | Re-check each trip until boarding |
| Trigger | HeatRisk level plus heat minutes | Limits set with clinicians, stricter for high-risk users |
| Alert timing | Evening before, 45 minutes before, and if the bus fails | No more than 2 a day unless the plan changes |
| Ride credits | Staff approve and book | Booked automatically, capped per person and per day |
| Reliability | If live data is over 2 minutes old, say so and use the schedule | 99.5% uptime from May to October |
| Hosting | One small cloud server and a PostGIS database | Scales by city |

**Send advice before the trip.** Apple rates iPhones for [use up to 95°F](https://support.apple.com/118431), so a phone may fail during the walk.

**Privacy.** Keep saved places, not a location trail. Delete trip details after 30 days. Sponsors see totals only. Health data needs separate legal review.

**Safety.** The service gives travel advice, not medical advice. Every alert includes how to call 911, and it never tells someone a trip is "safe", only "lower heat".

## Risks and first test

| Risk | How we would find out |
|---|---|
| People ignore alerts | Compare advice given with trips taken |
| The bus does not come | Record the live feed for four weeks before launch |
| Ride credits are misused | Cap them and limit destinations |
| It misses people without phones | Work with clinics and housing groups; pair with Wait Button |

**First test:** 50 people on two frequent routes for four weeks in June. Staff send the texts by hand using the trip engine. **Continue if** at least a third of alerts change a trip and fewer than 1 in 20 send someone to a bus that does not come.
