# Do the insurance ideas work financially?

**Short answer:** insurers have a reason to sell two of the three ideas, because someone else pays the premium. They have little reason to fund extra buses or shade from their own money.

| Idea | Who pays | Does the insurer gain? | Does the payer gain? | Verdict |
|---|---|---|---|---|
| 6. Exposure Cover | City or transit agency | Yes, if priced for a warming city | Only for rare, very bad summers | Workable, as an add-on |
| 7. Cool Day Pay | Employer, platform or funder | Yes, if paid days are capped | Not from fewer injuries alone | Needs a subsidy or another benefit |
| 8. Shade Dividend | Health plan or injury insurer | Weak | Savings are spread too thin | Not as designed |

These are illustrations, not quotes. They replay Phoenix airport weather from 2015 to 2025 and use round-number assumptions marked below. The code is in [`src/10_insurance_financials.py`](../src/10_insurance_financials.py).

## How an insurer makes money

An insurer sets the premium above the payouts it expects. The gap covers running costs, the capital held for bad years, and profit. An [actuarial study note](https://www.casact.org/sites/default/files/2021-03/8_Clark.pdf) uses 65 cents of expected payout per premium dollar as its example. We use that, and 50 cents as a cautious case for a new product.

So **the insurer is not covering an extra cost. The premium is.** Over many years the buyer pays in more than it gets back. What it buys is fast cash in a terrible year.

## 6. Exposure Cover

**Our assumptions:** $50,000 for each day the trigger is met, up to $1 million a year. Our exposure measure has no history yet, so this uses the 10-day average temperature in its place.

| Pays when the 10-day average passes | Years with a payout, of 11 | Average yearly payout | Yearly premium (65 to 50 cents) |
|---|---|---|---|
| 102°F | 2 | $118,000 | $182,000 to $236,000 |
| 101°F | 5 | $259,000 | $399,000 to $518,000 |
| 100°F | 7 | $386,000 | $594,000 to $773,000 |
| 99°F | 11 | $555,000 | $853,000 to $1,109,000 |

- **A trigger that pays every year is a budget item.** At 99°F the city would pay about $1.54 or more for each $1 it got back. Ordinary hot summers belong in the city budget, and insurance suits the rare extreme ones.
- **Warming raises the price.** Using only 2021 to 2025, the 102°F cover would need a premium of about $400,000, more than double. An insurer will price on recent years.
- **What a full payout buys.** $1 million is about 163,000 miles of Phoenix bus service, or 14% more service for 20 days, if spare buses and drivers exist. That is a big if.
- **The size is realistic.** One California flood program for cities lists [limits of $1 to $10 million and a minimum premium of $65,000](https://www.amwins.com/products/atmospheric-river-flood-insurance-program).

**What our company would earn.** At 10% of premium (our assumption), one such policy brings in $18,000 to $40,000 a year. Reaching $1 million would take roughly 25 to 55 cities. The index cannot carry a company alone. Software can: San Francisco paid about [$138,000 a year](https://sfmta.com/media/18892/download) for transit planning software.

## 7. Cool Day Pay

**Our assumption:** $100 for each paid day.

| Rule | Paid days a year | Yearly premium per worker (65 to 50 cents) |
|---|---|---|
| Every day at 110°F or more | 35 | $5,385 to $7,000 |
| Every day at 115°F or more | 7.2 | $1,105 to $1,436 |
| 115°F or more, up to 5 days | 3.9 | $601 to $782 |

- **Only the capped version is plausible.** Phoenix is hot too often to insure every dangerous day.
- **Fewer injuries do not pay for it.** Even if a paid day off removed all injury risk that day, the saving is about $21 per worker a year, against a premium of $601 or more. This uses [2.3 recordable injuries per 100 full-time workers](https://www.bls.gov/news.release/osh.nr0.htm), [$50,076 per claim](https://injuryfacts.nsc.org/work/costs/workers-compensation-costs/) and [15% higher risk above 100°F](https://newsroom.ucla.edu/releases/high-temperatures-worker-injury-risk). Outdoor jobs carry more risk than this average, but not 29 times more.
- **So who would pay?** A city or foundation protecting incomes, or an employer who values keeping staff and avoiding shutdowns. We have no Phoenix figures for those benefits.
- **A cheaper design:** shift the hours and insure only the days when no safe shift exists.

## 8. Shade Dividend

One study of a national insurer's members puts the extra yearly cost of heat at about [$34 per Medicare Advantage member](https://www.healthaffairs.org/doi/abs/10.1377/hlthaff.2025.01665), $26 per adult on Medicaid and $16 per adult with private cover. We took these from summaries, which define heat differently, and have not read the full paper.

**For a plan with 100,000 Medicare Advantage members:**

- Heat costs it about $3.4 million a year.
- A program that cut this by 5% (our assumption) would save about $171,000.
- Shelters at 100 stops cost $1.0 to $5.1 million, so they would take 6 to 30 years to pay back.

That is generous, because it assumes 100 stops could help all 100,000 members. Members also change plans, and rival insurers would benefit for free. In 2025 Maricopa County residents had 705 hospital admissions and 2,272 emergency visits [coded as heat illness](https://www.azdhs.gov/documents/preparedness/epidemiology-disease-control/extreme-weather/pubs/heat-related-illness-emergency-department-and-inpatient-admissions-in-arizona-by-year-2021-2025.pdf), across all insurers. Injury insurers have even less reason: workers' compensation paid for only 3.4% of the state's heat emergency visits.

Goodwill is a separate route. Blue Shield of California [donated a large shade structure in Los Angeles](https://newsroom.ucla.edu/releases/shadela-marks-one-year-shade-policies-world-cup-beyond), so an insurer may sponsor shade even when the savings do not cover it.

**A better version.** Public money builds the shade. Health plans pay for targeted help, such as rides and check-in calls for their highest-risk members, where they keep the savings.

## What would give insurers a stronger reason

1. **Proof the measure tracks harm.** It must predict claims or emergency calls better than airport temperature.
2. **Customers beyond Phoenix.** One bad summer would hit every Phoenix policy at once. An insurer needs other regions, or a reinsurer, to balance that.
3. **An independent measure.** Nobody who receives the payout should be able to move the number.
4. **A payer with a reason.** A grant, a state program or a workplace heat rule could do this.

## What this changes

- Keep Exposure Cover, but sell **Heat Minutes and Heat Dispatcher first**. Add insurance once the measure has a track record.
- Narrow Cool Day Pay to the worst days and look for a funder before an insurer.
- Redesign Shade Dividend around high-risk members, not shelters.

**Next step:** show the Exposure Cover table to one parametric insurance broker and ask two questions. Would you quote this? What history would you need? Their answer is worth more than a better model.
