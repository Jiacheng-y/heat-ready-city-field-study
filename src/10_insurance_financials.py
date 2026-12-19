"""Illustrative economics for the three insurance ideas. NOT a quote: every input marked ASSUMPTION is ours to test.

Expected payout comes from replaying 2015-2025 Sky Harbor weather. Premium = expected payout / loss ratio.
65% loss ratio is the example basis in a CAS reinsurance pricing study note (Clark); 50% is our cautious case for a new product."""
import io, json, pathlib
import pandas as pd, requests
OUT = pathlib.Path(__file__).parents[1] / "data/processed"
r = requests.get("https://www.ncei.noaa.gov/access/services/data/v1", timeout=90, headers={"User-Agent": "heat-research-script/0.1"}, params=dict(
    dataset="daily-summaries", stations="USW00023183", startDate="2015-01-01", endDate="2025-12-31", dataTypes="TMAX,TMIN", units="standard", format="csv"))
d = pd.read_csv(io.StringIO(r.text), parse_dates=["DATE"], index_col="DATE"); roll = ((d.TMAX + d.TMIN) / 2).rolling(10).mean()
yr = lambda s: s.groupby(s.index.year).sum()
res = {}

# 6. City cover. ASSUMPTION: $50,000 a trigger day, $1M yearly limit.
DAY, LIMIT = 50_000, 1_000_000
rows = []
for t in (102, 101, 100, 99, 98):
    n = yr(roll > t); pay = (n * DAY).clip(upper=LIMIT)
    rows.append(dict(trigger_10day_avg_F=t, years_paid=int((pay > 0).sum()), avg_payout=pay.mean(), avg_payout_2021_25=pay.loc[2021:].mean(),
                     premium_65=pay.mean() / .65, premium_50=pay.mean() / .5, premium_65_recent=pay.loc[2021:].mean() / .65))
city = pd.DataFrame(rows).round(0); city.to_csv(OUT / "insurance_city_cover.csv", index=False); print(city.to_string())

# 7. Worker cover. ASSUMPTION: $100 a paid day.
rows = []
for name, n in {"every day at 110F+": yr(d.TMAX >= 110), "every day at 115F+": yr(d.TMAX >= 115), "115F+, capped at 5 days": yr(d.TMAX >= 115).clip(upper=5)}.items():
    rows.append(dict(rule=name, paid_days=n.mean(), payout=100 * n.mean(), premium_65=100 * n.mean() / .65, premium_50=100 * n.mean() / .5))
work = pd.DataFrame(rows).round(1); work.to_csv(OUT / "insurance_worker_cover.csv", index=False); print(work.to_string())
# Employer's injury saving: 2.3 recordable cases/100 full-time workers (BLS 2024), $50,076 per claim (NCCI via NSC; lost-time claims, so this overstates),
# 15% higher risk above 100F (Park et al., top of range). ASSUMPTION: 250 work days, and a paid day off removes ALL injury risk that day.
daily = 2.3 / 100 / 250 * 1.15 * 50_076; days = work.paid_days.iloc[2]
res["injury_saving_per_worker_year_5day_cap"] = daily * days

# 8. Prevention. Extra yearly health spending linked to extreme heat per member (Romine et al., Health Affairs 2026, as reported).
HEAT = dict(medicare_advantage=34.21, medicaid_adult=25.77, commercial_adult=15.95); CUT = .05          # ASSUMPTION: 5% reduction
res["plan_100k_members"] = {k: dict(heat_cost=v * 1e5, saving_at_5pct=v * 1e5 * CUT) for k, v in HEAT.items()}
save = HEAT["medicare_advantage"] * 1e5 * CUT; low, high = 10_000 * 100, 4_126_520 / 81 * 100
res["shelters_100_stops"] = dict(cost_low=low, cost_high=high, payback_low=low / save, payback_high=high / save)

# What $1M buys in extra bus service. Phoenix FY2025: $131.4M of fixed-route bus operations over about 21.4M miles (T2050 report).
per_mile = (124_642_620 + 3_283_941 + 3_437_976) / 21.4e6; miles = 1e6 / per_mile
res["extra_service"] = dict(cost_per_mile=per_mile, miles=miles, pct_more_for_20_days=100 * miles / (21.4e6 / 365 * 20))
(OUT / "insurance_financials.json").write_text(json.dumps(res, indent=1)); print(json.dumps(res, indent=1))
