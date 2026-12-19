# Cool Swap

**In one line:** borrow a chilled pack and vest or neck wrap at one station, swap it when it warms up, and return it at any other.

Figures marked † are our assumptions to test. Model: [`src/12_shortlist_models.py`](../../src/12_shortlist_models.py).

## Start with workers, then riders

| | Outdoor workers | Transit riders |
|---|---|---|
| Who pays | Employer | Agency or sponsor |
| Time in heat | Hours | Usually under an hour |
| Returns | Same site each day, easy | Many places, harder |
| Demand | Predictable by shift | Unclear |
| Role | First market, proves the service | Second market, at hubs with Wait Button |

Employers have a reason to act. Arizona adopted [workplace heat guidelines in 2026](https://cronkitenews.azpbs.org/2026/04/20/arizona-workplace-heat-safety-guidelines/). Cool Swap supports water, rest and shade, and never replaces them.

## How it works

1. A worker taps a badge and takes a chilled set from a locker.
2. The wrap or vest goes on in under a minute.
3. After about an hour they swap the packs during a break.
4. Used packs are wiped, scanned and chilled again. Fabric is washed after each person.

## What the physics allows

The packs use a wax-like material that melts at about 58°F and soaks up body heat as it does.

| Question | Answer |
|---|---|
| How much cooling in 1 kg? | About 56 watt-hours |
| How long at a useful 50 watts†? | About 67 minutes |
| What do others report? | One maker claims [up to 2 to 3 hours](https://www.occunomix.com/phasechangecooling-vest). A US government note says [up to 2 hours](https://dhs.gov/sites/default/files/publications/PCS-TN_0813-508.pdf), depending on conditions |
| How long to recharge? | [30 to 45 minutes](https://www.occunomix.com/phasechangecooling-vest) in a freezer or ice water, by the maker's claim |

**So the swap is the product.** One pack cannot cover a shift. An 8-hour shift would need several. In one small trial, [a spent vest left on could increase heat strain](https://www.frontiersin.org/journals/physiology/articles/10.3389/fphys.2020.573521/full), while replacing it helped. Reminding people to swap is a safety feature.

## Business model

**Price†:** $3 per worker per shift, all included, with a season minimum.

**One site: 100 workers, 100 shifts a summer†**

| Item | Amount |
|---|---|
| 300 pack sets at $45 | $13,500 |
| Cooler, lockers and scanners | $10,000 |
| **Set-up cost** | **$23,500** |
| Labor, washing and power at $100 a day | $10,000 a year |
| Replace 30% of packs | $4,050 a year |
| **Running cost** | **$14,050 a year** |
| Yearly cost with set-up spread over 3 years | $21,883 |
| Break-even price | **$2.19 per worker per shift** |
| Income at $3 | $30,000 |
| Left to cover sales, insurance and the company | About $8,100 |

**What this says:** one site can cover its own costs, but the margin is thin. The biggest risk is use. If only 60 of 100 workers take part and pay, income falls to $18,000 and the site loses money, so contracts need a minimum.

**Other income:** sponsors' names on lockers, event rentals, and off-season use by food or medical delivery firms.

**For riders:** a deposit on a transit card or free loans paid by a sponsor. Do not model this as profitable until return rates are known.

## Data requirements

| Data | Source | Use |
|---|---|---|
| Shift times, headcount, site | Employer | Stock and staffing |
| Hourly heat by site | National Weather Service | How many packs to chill |
| Pack ID, time out, time in, charge cycles | Tag on each pack | Swap reminders, loss and wear |
| Pack temperature | Sensor in cooler, sample of packs | Proof the pack is ready |
| Cleaning record | Station scan | Hygiene |
| Rider demand by hub | Valley Metro ridership | Later station placement |
| Comfort and symptoms | Voluntary survey | Does it help? |

**Do not give employers individual body or health data.** Report totals by site.

## Technical specifications (design targets)

| Part | Target |
|---|---|
| Pack | 58°F melt point, about 1 kg per set, non-toxic, leak-tested, tagged |
| Neck wrap | Under 0.5 kg, quick release, for riders and light work |
| Vest | Under 2.5 kg loaded, high-visibility, fits under a harness |
| Cooling | 300 packs, twice a day, is about 33 kWh of heat to remove, or about 13 kWh of electricity† |
| Recharge | Under 60 minutes in the station |
| Ready check | Light turns green only when the pack is fully solid |
| Swap reminder | Color strip on the pack plus an optional text at 50 minutes |
| Cleaning | Wipe-down packs; washable fabric used once between washes |
| Station | Locks, tap-to-open, works offline for a day |
| First version | Chest freezer, numbered packs and a spreadsheet |

## Risks and first test

| Risk | How we would find out |
|---|---|
| It makes people feel safe and work too long | Keep rest rules, with a safety officer on site |
| Too heavy or awkward | Try three designs in week one |
| Hygiene worries | Ask, and watch who stops using it |
| Losses | Count packs daily |
| Humid monsoon days | Compare results on dry and humid days |

Cooling gear can be unsafe for some health conditions. Get an occupational health adviser before any trial, and never offer it as treatment for heat illness.

**First test:** one construction site, 30 workers, two weeks in June, using a freezer and 90 packs. **Continue if** 70% of workers still use it in week two, fewer than 2% of packs are lost each week, and the employer agrees to a paid month.
