# Product directions

## ★ The shortlist

Chosen by the team on 19 December 2026. Each has its own file with the business model, data requirements and technical specifications.

| Concept | What it does | Who pays first | First test |
|---|---|---|---|
| [**Ride Trigger with phone alerts**](shortlist/ride-trigger.md) | Tells people which nearby transit to take when a walk becomes dangerous, and funds a short ride when none is safe | City heat programs, and health plans for high-risk members | 50 riders, two frequent routes, four weeks |
| [**Heat Minutes with Wait Button**](shortlist/heat-minutes-wait-button.md) | Shows agencies where riders wait in dangerous heat, using a post that also lets riders wait in the shade | Transit agencies | 30 site visits, then 10 stops for eight weeks |
| [**Cool Swap**](shortlist/cool-swap.md) | Lends chilled packs that people swap during a shift or trip | Outdoor employers | 30 workers, one site, two weeks |

**How they connect.** All three use heat minutes. The posts measure them, the alerts help people avoid them, and the packs reduce the harm from those that remain. Build the shared heat and transit data service once.

**Suggested order.** Start recording the live bus feed now, because the first two need it and nobody archives it. Then run the Heat Minutes site visits. Cool Swap needs no software, so its trial can run alongside.

Every other idea stays below. The "pick" notes in those sections are from before the shortlist.

# All 25 ideas

## Our pick

**Start with Heat Minutes, a planning tool for transit agencies.** It has a clear buyer, uses data we already checked, and produces the number every other idea here needs.

**What to avoid:** a consumer app that finds shady walking routes. Arizona State University released [Cool Routes](https://news.asu.edu/20260610-environment-and-sustainability-new-cool-routes-app-maps-shadiest-routes-your-walk) in June 2026. It is open source, covers the Tempe campus and is built to extend to other cities. Use it as a building block instead.

| Idea | Who pays | Strength of evidence | Speed to a first test |
|---|---|---|---|
| 1. Heat Minutes | Transit agencies and cities | Strong | Weeks |
| 2. Leave Now | Agencies, universities, employers | Strong | One summer |
| 3. Cool Waits | Businesses and sponsors | Medium | One summer |
| 4. Ride Trigger | Cities, health plans, funders | Medium | One summer, needs a funder |
| 5. Commute-Aware Shifts | Employers | Medium, and rules are changing | Months |

Prices below are our starting guesses to test, not market research, except where a source is linked.

## 1. Heat Minutes: show agencies where riders wait in dangerous heat

> ★ **Shortlisted.** See [the full concept](shortlist/heat-minutes-wait-button.md).

**Problem.** Phoenix adds about 80 shade structures a year and lists 1,120 stops without a shelter. The order decides who waits 14 years.

**Product.** For each stop and hour, multiply riders by expected wait, heat and lack of shade. The result is person-minutes of dangerous heat. Planners then test options: a shelter here, a bus every 15 minutes instead of 30 there, or a timed transfer. Each gets a cost per heat minute avoided.

**What is new.** Schedules and shelters are compared in the same unit. Published modeling suggests why that matters: [rerouting 10% of Phoenix's bus fleet could cut riders' heat exposure by 35%](https://ioes.ucla.edu/article/changing-bus-schedules-can-protect-riders-from-deadly-heat-study-finds).

**Business model.** Yearly subscription for agencies, priced by fleet size, plus a one-time setup fee. Comparable planning software gives a range: Fresno approved up to [$197,000 over five years](https://agendas.fresno.gov/en/legislation/id-24-1308-18595) for Remix, and San Francisco paid about [$138,000 a year](https://sfmta.com/media/18892/download). Later, sell verified before-and-after reports for grant applications.

**Riskiest assumption.** Planners will change a decision because of the number.

**First test.** Rank Phoenix stops with public data, then compare the top 80 with the city's own list. If they match, the tool adds little. If they differ, ask planners why.

## 2. Leave Now: wait inside until the bus is really close

**Problem.** Riders describe buses that come early, pass them by, or vanish from the app. In summer, each error is extra time in the sun. The trip home is worst: 87% of 5 pm readings in summer 2025 were at or above 100°F.

**Product.** A text message or app alert that says when to leave, using the live bus position, the walk and the heat. It names an open indoor place to wait if the bus is late, and it warns before the morning trip if the return will be dangerous.

**What is new.** It plans the round trip and works by text. One resident described a phone overheating in the sun.

**Business model.** Free for riders. Agencies, universities and large employers pay per active rider per month, or license it inside an app riders already use.

**Riskiest assumption.** The live feed is accurate enough to trust. A wrong "leave now" is worse than none.

**First test.** Record the live feed for four weeks and measure how often it would have been wrong by more than five minutes.

## 3. Cool Waits: turn nearby businesses into waiting rooms

**Problem.** Building shelters is slow, and standard shelters [do not make stops comfortable](https://pmc.ncbi.nlm.nih.gov/articles/PMC8807448) in a Phoenix summer.

**Product.** Cafes, clinics and libraries near busy stops join as places to wait. Each gets a screen or tablet showing live arrivals and when to walk out. Riders see which are open.

**What is new.** It adds cool waiting space in weeks, with rooms that are already air-conditioned.

**Business model.** Businesses pay a small monthly fee for foot traffic, or a sponsor such as a utility, bank or hospital pays for a corridor. The city can fund sites where no business will pay.

**Riskiest assumption.** Businesses will welcome everyone who waits, including people without housing. Without clear rules, this could exclude those most at risk.

**First test.** Ten sites on one busy route for a month. Count visits, purchases and any conflicts.

## 4. Ride Trigger: automatic rides when the walk becomes dangerous

> ★ **Shortlisted.** See [the full concept](shortlist/ride-trigger.md).

**Problem.** In the hottest areas 8.2% of households have no vehicle, against 3.2% in the coolest. Residents who can afford it already switch to ride-hail in summer. Alerts alone miss many dangerous days: 58% of 2025 heat deaths fell outside an excessive heat warning.

**Product.** When heat on someone's route passes a limit set with health experts, a ride credit to the nearest transit hub or clinic switches on. No application is needed that day.

**What is new.** The trigger is the trip, not a countywide alert.

**Business model.** Cities, health plans and foundations pay a program fee plus the cost of each ride. If a trial shows fewer missed appointments or emergency visits, move to payment by results. Arizona's Medicaid program already has [federal approval for some non-medical transport](https://azahcccs.gov/Resources/Downloads/Federal/CMSApprovalLetterforReentryandNMT.pdf) for long-term care members, but we found no heat benefit in it.

**Riskiest assumption.** Health payers will fund it before there is local proof of savings.

**First test.** One clinic, 100 patients without cars, one summer. Compare missed visits with the summer before.

## 5. Commute-Aware Shifts: count the trip as part of the heat load

**Problem.** The average Maricopa County outdoor worker could lose [41 working days a year by 2065](https://www.frbsf.org/research-and-insights/blog/community-development/2024/03/26/extreme-heats-impact-on-a-local-economy-phoenix-arizona/). Someone who walks and waits for a bus may arrive already overheated, or finish a shift and face the hottest hours.

**Product.** A scheduling add-on that suggests start and end times, shuttle pickups and rest breaks using forecast heat and typical commutes.

**What is new.** Workplace heat tools usually start when the shift does.

**Business model.** Employers pay per worker per month in the hot season. Insurers could subsidize it.

**Why now.** Arizona approved [workplace heat guidelines in 2026](https://cronkitenews.azpbs.org/2026/04/20/arizona-workplace-heat-safety-guidelines/), and advocates report that a binding standard is being drafted. Check the current status before relying on this.

**Riskiest assumption.** Workers will share commute details with an employer. Collect only a ZIP code and travel mode, and show employers group results only.

**First test.** Interview ten contractors and twenty workers before building anything.

## How they fit together

Heat Minutes supplies the measurement. Leave Now gives it to riders. Cool Waits and Ride Trigger act where it is worst. Building in that order means each step is tested on the one before.

## Talk to people next

Our evidence from residents comes from Reddit, which underrepresents the people most at risk. Before choosing, interview riders at stops in Maryvale and downtown in the late afternoon, in English and Spanish, along with bus operators and city transit planners.

# More ideas: insurance and AI

Added 19 December 2026. The five ideas above are unchanged. These eight take bigger risks.

| Idea | Type | Who pays | What is new | Speed to a first test |
|---|---|---|---|---|
| 6. Exposure Cover | Insurance | Cities, agencies, insurers | Pays on how long people are in the heat, not on airport temperature | Weeks to back-test; a year or more to sell |
| 7. Cool Day Pay | Insurance | Employers, gig platforms, funders | Replaces part of a day's pay when a shift or route is dangerous | One summer, with a licensed insurer |
| 8. Shade Dividend | Insurance | Health plans, injury insurers | Insurers fund cooling and share the savings | Long |
| 9. Heat Dispatcher | AI | Transit agencies | Buses are held and sent to cut waiting in the heat | Weeks in simulation |
| 10. Shade Twin | AI | Cities, agencies, mapping firms | Knows the shade at each stop for each hour | Weeks |
| 11. Heat Line | AI | Agencies, health plans | A phone line that also calls you first | One summer |
| 12. Cool Hours | AI | Clinics, courts, benefit offices | Moves the appointment instead of cooling the trip | One summer |
| 13. Heat Rehearsal | AI | Emergency managers, utilities | Practices the disaster on a simulated city | Months |

## Is there a product in insurance?

**Yes. The opening is the trigger.** Parametric insurance pays a fixed sum when a measurement crosses a line, with no claim to file. For heat, that measurement is usually air temperature at one station.

It has already reached Arizona. The Insurer reported in September 2026 that Swiss Re covers [an Arizona city it did not name](https://www.theinsurer.com/parametric-insurer/reinsurancemonth/insurance-industry-can-play-a-role-in-extreme-heat-adaptation-and-risk-transfer-2026-09-07/), paying when the 10-day average at the city's airport passes 102°F.

We ran that same rule on Phoenix's airport record for 2015 to 2025:

| Year | Days above the trigger | Heat deaths in Maricopa County |
|---|---|---|
| 2020 | 0 | 323 |
| 2021 | 0 | 339 |
| 2022 | 0 | 425 |
| 2023 | 19 | 645 |
| 2024 | 7 | 608 |
| 2025 | 0 | 430 |

It would have paid in two of eleven years, and not in 2022 or 2025, when more than 400 people died each year. Rare payouts keep premiums low, so this is not a flaw in that policy. It does show that airport temperature misses much of the harm. The test uses Phoenix's weather with another city's reported rule, and deaths depend on housing, drugs and emergency response as well as heat. The code is in [`src/08b_insurance_trigger_test.py`](../src/08b_insurance_trigger_test.py).

## Can AI be a multiplier?

**Yes, in four places:** seeing shade, deciding where buses go, talking with riders, and moving appointments. In each, AI makes the buses, shelters and staff a city already has go further.

**It adds least in forecasting temperature.** One review found that [98% of the AI and heat papers it covered](https://axios.com/2026/10/14/ai-extreme-heat-weather-forecast-protection) dealt with prediction and only about 10% with response. That gap is where a new product has room. (We saw this figure in a search summary and have not read the review itself.)

**Financial check, added later on 19 December 2026.** We modeled ideas 6, 7 and 8 in [insurance financials](insurance-financials.md). Idea 6 works best as an add-on to software, idea 7 needs a subsidy or a funder, and idea 8 does not pay back as first designed.

## 6. Exposure Cover: insurance that pays on human exposure

**Problem.** A city can have a deadly summer and no payout, as the table shows. Money also tends to arrive after the danger.

**Product.** A daily index of how many minutes people spend walking and waiting in dangerous heat, built from Heat Minutes. A licensed insurer writes the policy and we supply the index. A payout goes straight to pre-agreed action that day, such as extra buses, ride credits or longer cooling center hours.

**What is new.** If buses break down on a 108°F day, exposure rises and the index moves, while the airport reading does not.

**Business model.** Insurers pay a fee to license the index, plus a share of premium. Cities and agencies pay a yearly monitoring fee. We do not hold the insurance risk.

**Riskiest assumption.** Insurers will price an index with little history, and one the policyholder can partly influence by running worse service. The index needs an independent auditor and rules that remove that incentive.

**First test.** Rebuild the index for past summers from weather, schedules and ridership. Check whether it tracks heat-related medical calls better than airport temperature. If it does not, stop.

**Watch for.** Rules are still forming: [New York now authorizes parametric insurance by law](https://www.willkie.com/publications/2026/11/parametric-insurance-recent-updates-to-the-regulatory-landscape), and we found no matching Arizona rule. [Everbridge](https://www.everbridge.com/newsroom/article/everbridge-launches-everbridge-insurance-services-llc-to-help-organizations-respond-faster-to-extreme-weather-and-emerging-operational-disruptions/) already sells temperature-based cover to organizations.

## 7. Cool Day Pay: get paid not to make a dangerous trip

**Problem.** Hourly, gig and street workers lose money when they stay home, so they go out.

**Product.** When a worker's own shift and route pass a safety limit, part of the day's pay arrives on their phone automatically. Workers can see the day before whether cover is likely.

**What is new.** Similar cover exists in India, where [one scheme's 2023 trigger was set too high, so members got nothing despite severe heat](https://www.npr.org/sections/goats-and-soda/2025/07/16/g-s1-76948/hot-temperatures-insurance-gig-workers-india). After changes, it paid [about $94,000 to 18,000 members in summer 2026](https://reasonstobecheerful.world/heat-insurance-india-workers). Ours would set the limit per route and shift, and include the trip to work.

**Business model.** Employers, gig platforms, cities or foundations pay the premium as a group. We earn a service fee per worker. Workers should not pay.

**Why an employer might.** Across 11 million California injury claims, [risk was 10% to 15% higher on days above 100°F](https://newsroom.ucla.edu/releases/high-temperatures-worker-injury-risk).

**Riskiest assumption.** In Phoenix, heat is so common that payouts could be too frequent to insure. Cover may need to be limited to the worst 5 to 10 days. Being paid may also not change behavior: in India, some members keep working after a payout.

**First test.** Price it on paper: use past weather to count payout days at several limits, then ask one insurer and five employers for a reaction.

## 8. Shade Dividend: let insurers pay for prevention

**Problem.** The city pays for shade, while health plans and injury insurers keep much of the savings.

**Product.** A contract in which insurers fund shade, frequency or cooling on chosen corridors. We measure the drop in heat minutes, and an independent evaluator measures the drop in claims. Savings repay the insurers, and any extra funds the next corridor.

**What is new.** We found no insurer funding shade in return for a share of savings. Blue Shield of California has [paid for a large shade structure in Los Angeles](https://newsroom.ucla.edu/releases/shadela-marks-one-year-shade-policies-world-cup-beyond) as philanthropy. Health plans do already act on heat: [Aetna contacts at-risk members when dangerous heat is forecast](https://www.cvshealth.com/news/sustainability/cvs-health-study-shows-weather-based-outreach-can-help-reach-vulnerable-patients.html), and Cigna has covered [rides to cooling centers](https://newsroom.cigna.com/2022-07-29-As-Temperatures-Rise,-Cigna-Offers-Medicare-Advantage-Customers-Rides-To-Cooling-Centers-at-No-Extra-Cost).

**Business model.** A fee for measurement, plus a success fee when savings are confirmed.

**Riskiest assumption.** Savings can be traced to one corridor and one insurer. Members change plans, and other insurers benefit for free.

**First test.** Ask two Arizona health plans which heat-related costs they can already see by ZIP code.

## 9. Heat Dispatcher: run buses to cut waiting in the heat

**Problem.** A late bus costs more at an unshaded stop at 5 pm than at a shaded one at 8 am. Dispatch treats them the same.

**Product.** Software that advises dispatchers in real time: hold this bus two minutes, send the spare there, protect this transfer. It aims to cut total heat minutes rather than average lateness, and learns from each day's results.

**How AI multiplies.** The same buses and drivers produce less exposure. Nothing has to be built in the street.

**What is new.** Researchers already use [AI to hold buses so they stay evenly spaced](https://arxiv.org/abs/2508.20784). Our one search found none that counts heat.

**Business model.** Yearly software subscription per bus, with part of the fee tied to measured reduction.

**Riskiest assumption.** Dispatchers and drivers have enough slack to follow the advice. Some riders on cooler routes may wait longer, so the trade must be visible and agreed.

**First test.** Simulate one busy route with recorded bus positions. Drop the idea if heat minutes fall by less than about 10%.

## 10. Shade Twin: know the shade at every stop, every hour

**Problem.** Valley Metro's public stop file has a "Shade" field, and it is empty. A shelter roof can throw its shadow into the road at 5 pm.

**Product.** AI reads street photos to find roofs, trees, walls and benches. Sun position then gives the shade where people actually stand, for each hour of the year. New photos from buses or city trucks flag a dead tree or a broken panel.

**How AI multiplies.** A few hundred stops checked by hand can train a model that covers about 8,000.

**What is new.** Researchers have mapped [shelters in 20 US cities from photos](https://usa.streetsblog.org/2024/03/07/how-tech-can-find-americas-missing-bus-shelters). We add the hour, the heat and the upkeep.

**Business model.** Sell the data by city per year, and license it to route planners, ad-shelter operators and insurers. It also feeds ideas 1, 6 and 9.

**Riskiest assumption.** Photos are recent enough, and their license allows this use.

**First test.** Photograph 100 Phoenix stops at 5 pm and compare them with the model's answer.

## 11. Heat Line: a helper that calls you first

**Problem.** Apps fail when a phone overheats, and they leave out people without a data plan or who do not read English.

**Product.** Call or text one number in English or Spanish and ask when the bus is coming and where to cool down nearby. People who opt in get a call when their usual bus fails on a hot day. The line recognizes signs of heat illness and connects to a person or 911.

**How AI multiplies.** One small team can speak with thousands of riders at once. Each call also becomes data: "the bus passed me" or "the AC is out" is logged by stop and hour.

**What is new.** Transit agencies already use [AI phone agents for booking](https://www.metro-magazine.com/news/spare-introduces-ai-voice). This one knows the heat, calls out, and turns complaints into a live map.

**Business model.** Agencies pay a yearly fee, and health plans pay per enrolled member.

**Riskiest assumption.** It is safe in an emergency. It must never diagnose, and a human must always be reachable.

**First test.** Run it with people answering and AI only drafting replies, on two routes for a month.

## 12. Cool Hours: move the appointment, not the person

**Problem.** In summer 2025 no 6 to 8 am reading reached 100°F, but 87% of 5 pm readings did. Clinics, courts and benefit offices still hand out afternoon slots to people who will walk and wait.

**Product.** An AI scheduling assistant that offers cooler slots first to people who travel without a car, and arranges swaps when a dangerous day is coming. It checks the return trip too.

**How AI multiplies.** It handles thousands of small negotiations that staff have no time for.

**What is new.** It treats time as the cooling tool. No shade, bus or ride has to be added.

**Business model.** Clinics pay per month or per missed visit avoided. Public offices buy a yearly license.

**Riskiest assumption.** Enough early slots exist, and people can take them around work and childcare.

**First test.** One clinic, one summer. Offer half of patients without cars the cooler slots and compare missed visits.

## 13. Heat Rehearsal: practice the worst day before it comes

**Problem.** Cities plan for hot days. They rarely practice a hot day with a blackout, broken buses and a closed cooling center at once.

**Product.** A simulated Phoenix with AI-driven residents who differ in income, car access, health and work. Managers test a plan and see who is stranded, where and when.

**How AI multiplies.** Teams can try hundreds of bad days and responses in an afternoon.

**What is new.** Most tools map who is vulnerable. This shows what they would do next.

**Business model.** Paid exercises first, then a yearly license for cities, utilities and hospitals. Insurers could use it to stress-test idea 6.

**Riskiest assumption.** Simulated people behave like real ones. Until it reproduces a past summer, it is a training aid, not evidence.

**First test.** Feed it summer 2023 conditions and see whether it places the harm in the right ZIP codes.

## If we could pick one bold direction

**Exposure Cover with Heat Dispatcher.** Heat Minutes measures the danger. Insurance pays out when it rises. The dispatcher spends that money on the buses that cut it most. Measurement, money and action run on one number, and we found nobody offering that loop.

Heat Minutes is still the first thing to build, because both depend on it. The cheapest bold idea to try alone is **Cool Hours**: it needs no new infrastructure and one willing clinic.

Our checks for competitors were short web searches, so do a proper review before claiming any of these is first.

# Hardware ideas

Added 19 December 2026. The 13 ideas above stay. Physical products suit this problem because the heat is physical: an app cannot shade anyone, and phones fail in the sun.

| Idea | Who pays | What is new | Cost to prototype (our guess) |
|---|---|---|---|
| 14. Wait Button | Transit agencies | Lets riders wait in nearby shade without missing the bus | Under $1,000 each |
| 15. Body-Heat Meter | Cities, insurers | Measures what a waiting person feels, and how many are waiting | About $200 to $500 each |
| 16. Afternoon Panel | Cities, shelter owners | Fixes existing shelters for the low evening sun | $1,000 to $3,000 each |
| 17. Cool Swap | Employers, agencies, sponsors | Cooling packs shared like power banks | $10,000 for a small station |
| 18. Roaming Shade | Cities, event hosts | Shade that moves to where the danger is each week | $5,000 to $15,000 each |
| 19. Night-Charged Bench | Cities, research funders | Makes cold overnight and gives it back at 5 pm | $10,000 or more each |

## 14. Wait Button: shade yourself, and the bus still stops

> ★ **Shortlisted.** See [the full concept](shortlist/heat-minutes-wait-button.md).

**Problem.** Riders stand in full sun at the pole because drivers pass people they cannot see. At least three of the 63 general transit comments we coded describe being passed or skipped. Often there is shade from a wall or tree a few steps away.

**Product.** A solar post with a large button, a bright light facing traffic and a sunlight-readable screen. Press it, step into the shade, and the light tells the driver someone is waiting. The screen and a chime give the real arrival time. No phone is needed.

**What is new.** Simple [press-to-flash beacons](https://carmanah.com/uncategorized/investor-solar-lights-help-buses-find-riders/) have existed for about 20 years, made to help drivers see riders in the dark. One early pilot listed them at $400 each. Ours is built for daytime heat, shows live arrivals, and records each press. That gives agencies something they lack: how long people waited, and every time a bus drove past a lit button.

**Business model.** Sell or lease the post, plus a monthly fee per stop for the data. At a guessed $3,000 each, all 1,120 unsheltered Phoenix stops would cost about $3.4 million, against $11 to $57 million for shelters. It complements shelters and does not replace them.

**Riskiest assumption.** There is usable shade within a few steps, and drivers respond to the light.

**First test.** Ten stops with nearby shade, one month. Count where people stand and how often buses pass them, before and after.

## 15. Body-Heat Meter: measure what a person feels

**Problem.** Airport temperature misses sun and hot pavement, which matter most to someone standing still.

**Product.** A small solar unit on the stop pole that measures heat from all directions, plus humidity and wind. It counts people without keeping images, and sends heat minutes every few minutes.

**What is new.** The science exists. Researchers at Arizona State University built [MaRTiny](https://www.frontiersin.org/articles/10.3389/fenvs.2022.866240/full) for under $200 in parts, and it counts people in sun and shade. We would work with them to make it tough, easy to maintain and accurate enough to audit.

**Why it matters.** It supplies independent evidence for Exposure Cover (idea 6) and before-and-after proof for every shade project.

**Business model.** Yearly fee per sensor, including upkeep. Insurers and grant programs pay for verified reports.

**Riskiest assumption.** Cheap sensors stay accurate through dust, theft and 115°F days, and the public accepts people counting.

**First test.** Place five units beside a research-grade station through one summer.

## 16. Afternoon Panel: fix the shelters already there

**Problem.** About 3,200 Phoenix stops have a shelter. A roof helps at noon, but the low evening sun comes in from the side, just when people travel home.

**Product.** A bolt-on side panel matched to each stop's direction, made of angled slats that block late sun, let wind through and keep the driver's view clear. Shade Twin (idea 10) picks the shape.

**What is new.** It upgrades a shelter in an hour or so, with no new foundation. The software designs each panel from a few standard parts.

**Business model.** Sell panels and fitting to cities and to the companies that run ad shelters. A sponsor's name can pay for some.

**Riskiest assumption.** Panels keep sightlines, wheelchair access and personal safety. Many riders already feel unsafe at stops.

**First test.** Ten cardboard-and-mesh mock-ups in late afternoon, with heat readings and rider feedback.

## 17. Cool Swap: borrow cold, return it at the next stop

> ★ **Shortlisted.** See [the full concept](shortlist/cool-swap.md).

**Problem.** Riders and outdoor workers have no way to carry cooling for the length of a trip or shift.

**Product.** Stations at transit hubs lend neck wraps or vest packs that stay cool for a set time. Tap a transit card, take one, and return it at any station, where it is cleaned and chilled again.

**What is new.** It works like shared power banks, but for cold. Swapping matters: in one small trial, [replacing a spent cooling vest reduced strain, while keeping it on could make strain worse](https://www.frontiersin.org/journals/physiology/articles/10.3389/fphys.2020.573521/full). That trial involved bomb disposal suits, not bus riders.

**Business model.** Employers pay per worker, which is the stronger market. Agencies or sponsors fund free use for riders.

**Riskiest assumption.** People return the packs and trust that they are clean.

**First test.** One construction site, 30 workers, two weeks, with an ice chest in place of a machine.

## 18. Roaming Shade: move shade to where it is needed this week

**Problem.** At 80 structures a year, some stops wait 14 years. Construction, detours and events also create new hot waits overnight.

**Product.** A towable shade canopy with seats, water and solar power that sets up without digging. Each week Heat Minutes picks where it goes.

**What is new.** Portable shade exists. Phoenix tested [nine temporary installations](https://www.phoenix.gov/newsroom/arts-news/phoenix-office-of-arts-and-culture-shares-isombra--experiments-i.html), some held by ground screws instead of foundations, with surface cooling of up to 46°F. The new part is moving it by data and using each stay to learn where permanent shade should go.

**Business model.** Lease a fleet by the season, including moves and upkeep. Rent to events out of season.

**Riskiest assumption.** Permits, storm winds and sidewalk space. Monsoon gusts make anchoring the hard engineering problem.

**First test.** Rent two ordinary canopies and move them weekly between six stops.

## 19. Night-Charged Bench: store the cold of 5 am for 5 pm

**Problem.** Cooling outdoor air takes water for misting or a lot of power, and air-conditioned stops are costly to run.

**Product.** A bench with an insulated tank that chills at night, when power demand is low. In late afternoon it cools the seat and backrest, so riders lose heat by touch.

**What is new.** Most shelter work cools the roof. A Tempe trial of [roof film with Arizona State University](https://www.abc15.com/weather/impact-earth/asu-testing-new-material-to-make-tempe-bus-stops-cooler) is one example. This cools the person directly.

**Business model.** Early units need a research grant. Later, sell to cities, campuses, hospitals and theme parks, and earn from the utility for using power at night.

**Riskiest assumption.** It cools people enough to justify the price and upkeep. This is the least proven idea here.

**First test.** One bench with ice water in hidden tubing, compared with a normal bench at 5 pm. Measure skin temperature and comfort with volunteers and a health adviser.

## Hardware pick

**Start with Wait Button, with the Body-Heat Meter inside the same post.** The button helps riders from the first day. The meter collects the data that Heat Minutes, Heat Dispatcher and Exposure Cover need, including the stop-level waits that no public dataset has. It also gives the company something hard to copy: its own data.

**What hardware costs us.** It needs cash up front, city permits, repairs, and parts that survive 115°F and vandalism. Agencies buy slowly. Keep it to one simple post, lease it, and prove it at ten stops before making more. All costs in this section without a link are our guesses.

# Ideas for hot nights

Added 19 December 2026. The 19 ideas above stay.

## Why night needs its own products

Phoenix nights are warming about two and a half times as fast as its days. In summer 2025, 79% of midnight readings were still at or above 90°F. As the heat stays, most of the help goes home:

| Hour | Summer 2025 readings at 90°F or more | Scheduled transit stop departures | Listed cooling sites open |
|---|---|---|---|
| 5 pm | 98% | 23,751 | 42 of 59 |
| 8 pm | 96% | 16,539 | 0 of 59 |
| Midnight | 79% | 1,001 | 0 of 59 |
| 2 am | 65% | 15 | 0 of 59 |
| 5 am | 35% | 14,852 | 2 of 59 |

Transit is the November 2026 Wednesday schedule, and cooling sites are from the regional public list for 2026. **That list is incomplete.** It leaves out at least the city's [24-hour center at 20 W. Jackson St.](https://www.phoenix.gov/newsroom/heat-news/city-of-phoenix-unveils-robust-2026-heat-response-plan.html), so some help exists that the list does not show. Someone searching at midnight would not find it there either. The code is in [`src/11_night_gap.py`](../src/11_night_gap.py).

Two more facts shape these ideas:

- **Indoors, the failure is the air conditioner.** In 2025, 94% of people who died of heat indoors had a unit, and [72% of those units were not working](https://www.maricopa.gov/ArchiveCenter/ViewFile/Item/6510).
- **Emergencies continue after closing time.** City officials found that [about a third of heat-related 911 calls came when most relief sites were closed](https://www.kunc.org/2024-05-21/phoenix-is-making-changes-to-cooling-centers-to-protect-more-people-from-heat). That was reported in 2024, before later changes to hours.

| Idea | Type | Who pays | What is new |
|---|---|---|---|
| 20. AC Guardian | Sensor and AI | Utilities, health plans, landlords | Spots a failing AC before bedtime and sends help that night |
| 21. Night Fleet | Service and AI | Transit agency, city | Parked buses become moving cool rooms |
| 22. Cool Room Tonight | Marketplace | City, health plans, insurance | Unsold hotel rooms become emergency bedrooms |
| 23. Sleep Cool Kit | Hardware | Health plans, aid groups | Cools the bed instead of the home |
| 24. After-Dark Routes | App and street lights | City, agencies, employers | Makes the cooler hours safer to walk |
| 25. Heat Harvester | Hardware | Utilities, building owners | Turns AC waste heat into hot water instead of street heat |

## 20. AC Guardian: catch the failure before bedtime

**Problem.** A broken AC at 9 pm can be deadly by morning, and nobody else knows. Nearly half of 2025's indoor heat deaths were found during a welfare check.

**Product.** A plug-in sensor, or smart meter data shared with consent, watches how the home cools. When it sees the AC struggling, it calls the resident. If nobody fixes it by evening, it sends a loaner unit, a repair, or a ride to a cool room that night.

**What is new.** Utilities run [smart thermostat programs to protect the grid](https://www.canarymedia.com/articles/grid-edge/smart-thermostats-are-helping-arizonas-grid-ride-out-brutal-heat). We found none in Arizona that watches for failure to protect the person.

**Business model.** Health plans or utilities pay per home per summer. Landlords pay for whole buildings. Repair firms pay for confirmed jobs.

**Riskiest assumption.** The signal is clear enough. An AC that is off to save money looks like one that is broken, and both need help, but different help.

**First test.** Sensors in 50 homes of older adults for one summer, through a community group. Count failures found and how many hours' warning it gave.

## 21. Night Fleet: cool rooms that move

**Problem.** Departures fall 96% between 5 pm and midnight. Many air-conditioned buses sit in yards while people sleep outside or in hot homes.

**Product.** A few buses run slow loops overnight with dim lights, water and a trained attendant. Riders can rest, cool down or get to a 24-hour center. AI picks each night's loop from heat, calls and requests.

**What is new.** Phoenix has [parked a bus downtown as a cooling center by day](https://www.abc15.com/news/local-news/city-of-phoenix-using-buses-as-cooling-center-during-extreme-heat-days). We found no overnight version that travels to people and also carries them somewhere.

**Business model.** A contract with the city or transit agency per night of service. Exposure Cover (idea 6) could pay for extra nights. At Phoenix's average of about $6 a mile, five buses covering 70 miles a night would cost roughly $2,100 a night before attendants and night pay.

**Riskiest assumption.** Drivers and attendants can be found at night, and riders and staff feel safe. Buses also need nightly cleaning and charging or fueling.

**First test.** Two buses, ten of the hottest nights, one loop between places with many late heat calls.

## 22. Cool Room Tonight: use empty hotel rooms

**Problem.** Families whose AC fails at night have few options. Cooling centers are mostly for daytime, and some people avoid shelters.

**Product.** Hotels list unsold rooms each evening at a set low rate. When AC Guardian, a clinic or a 911 nurse line confirms a need, the system books the nearest room and a ride in minutes.

**What is new.** It matches summer's empty rooms with summer's need. Arizona hotels were [about 56% full in July 2025](https://tourism.az.gov/wp-content/uploads/2025/08/Arizona-Lodging-July-2025.pdf) statewide. Phoenix's own figure still needs checking.

**Business model.** A booking fee per night, paid by the city, health plan or insurance payout. Guests pay nothing.

**Riskiest assumption.** Hotels will accept referrals without turning people away unfairly. Clear rules and damage cover are needed.

**First test.** Three hotels and one referral partner for July.

## 23. Sleep Cool Kit: cool the bed, not the house

**Problem.** Some people cannot afford to run AC all night, and mobile homes are hard to keep cool.

**Product.** A water-cooled pad, a fan and a battery that run through a power cut. It tracks room temperature and tells the user to leave when the room gets too hot for the kit to be safe.

**What is new.** Lab tests with a heated test dummy found that [simple sleep cooling cut heat exposure by 69% to 91%](https://doaj.org/article/73d00ff0ef984746a2893c21244d90ec), using far less energy than AC. The new part is lending it as health equipment, with a built-in limit.

**Business model.** Health plans and aid groups lease kits by the season. Cool Swap (idea 17) can handle cleaning and returns.

**Riskiest assumption.** It is safe. Fans can harm people in very hot rooms, and a kit could persuade someone to stay when they should leave.

**First test.** A supervised sleep lab study before any home use.

## 24. After-Dark Routes: make the cooler hours usable

**Problem.** People move trips to dawn or night to avoid heat, but the streets can feel unsafe then. In our sample, safety was one of the three most common complaints in general transit comments.

**Product.** It shows when each route has cooled enough to walk, and picks lit, busier streets with working crossings. Street lights brighten as someone approaches, then dim.

**What is new.** Shade tools stop being useful at sunset, when pavement and walls are still giving off heat. This works on the heat that remains, plus light.

**Business model.** Cities pay for lighting control, which can save energy. Employers with night shifts pay for staff access.

**Riskiest assumption.** It improves safety and does not just shift risk or label neighborhoods as dangerous. Use light and traffic data, not crime scores.

**First test.** Walk six routes near one light rail station at 9 pm and midnight with a heat meter and a light meter.

## 25. Heat Harvester: stop the AC from heating the street

**Problem.** AC moves heat from homes to the air outside. In one model of a Phoenix heat wave, that [raised night temperatures by more than 1°C (about 2°F) in some areas](https://news.asu.edu/20140514-ac-nighttime-temps).

**Product.** An add-on that sends AC waste heat into a building's hot water tank or pool, with software that runs a whole block together.

**What is new.** Heat recovery is an old idea, usually sold to save energy. This measures and sells the cooler street.

**Business model.** Utilities pay rebates for lower demand, and owners save on water heating. A city could pay per block cooled.

**Riskiest assumption.** Enough heat has somewhere to go. On a July night a home makes far more waste heat than its hot water needs, so laundries, hotels and pools are better first customers.

**First test.** One apartment building with shared hot water. Measure energy saved first, then street temperature.

## Night pick

**AC Guardian has the strongest evidence**, because a unit that was not working was present in about two-thirds of 2025 indoor heat deaths. **Night Fleet fits our movement question best.** Together with Cool Room Tonight they form one service: notice the failure, send the ride, open a cool bed.

**A free first step:** put accurate overnight hours and the 24-hour center on the regional cooling map, and ask 911 for heat calls by hour.

Night should also count in Heat Minutes and Exposure Cover. In our test of 2015 to 2025, the number of nights that stayed at 90°F or above followed yearly deaths slightly more closely than the airport trigger did. Eleven years is too short to prove it.
