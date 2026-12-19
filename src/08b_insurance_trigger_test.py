"""Back-test: how often would simple heat-insurance triggers have paid out in Phoenix, 2015-2025, and did payouts track harm?

Weather: NOAA GHCN-Daily, Sky Harbor. Deaths: Maricopa County 2025 Heat-Related Deaths Report, deaths by year.
Daily average = (high + low) / 2. Deaths are countywide and driven by much more than weather (housing, drugs, response),
so a weak match shows the risk of a payout missing the harm ("basis risk"); it does not price a policy."""
import io, json, pathlib
import pandas as pd, requests
from scipy import stats
OUT = pathlib.Path(__file__).parents[1] / "data/processed"
DEATHS = dict(zip(range(2015, 2026), [84, 154, 179, 182, 199, 323, 339, 425, 645, 608, 430]))
r = requests.get("https://www.ncei.noaa.gov/access/services/data/v1", timeout=90, headers={"User-Agent": "heat-research-script/0.1"}, params=dict(
    dataset="daily-summaries", stations="USW00023183", startDate="2015-01-01", endDate="2025-12-31", dataTypes="TMAX,TMIN", units="standard", format="csv"))
d = pd.read_csv(io.StringIO(r.text), parse_dates=["DATE"], index_col="DATE"); d["avg"] = (d.TMAX + d.TMIN) / 2
T = {"10-day average above 102F": d.avg.rolling(10).mean() > 102,
     "High of 115F or more": d.TMAX >= 115,
     "High of 110F or more": d.TMAX >= 110,
     "Low of 90F or more": d.TMIN >= 90}
t = pd.DataFrame({k: v.groupby(v.index.year).sum() for k, v in T.items()}); t["heat deaths"] = pd.Series(DEATHS)
t.index.name = "year"; t.to_csv(OUT / "insurance_trigger_backtest.csv"); print(t.to_string())
res = {k: dict(years_triggered=int((t[k] > 0).sum()), of=len(t), spearman_with_deaths=round(stats.spearmanr(t[k], t["heat deaths"]).statistic, 2)) for k in T}
(OUT / "insurance_trigger_backtest.json").write_text(json.dumps(res, indent=1)); print(json.dumps(res, indent=1))
