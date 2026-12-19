"""Temperature evolution. NOAA GHCN-Daily (Sky Harbor, Casa Grande Natl Monument) and
hourly ASOS observations for PHX in 2025 (Iowa Environmental Mesonet).
Casa Grande Natl Monument is a small-town/desert station ~40 miles SE, used as the
less-urban comparison."""
import io, json, pathlib
import numpy as np, pandas as pd, requests
from scipy import stats
OUT = pathlib.Path(__file__).parents[1] / "data/processed"
UA = {"User-Agent": "heat-research-script/0.1"}

def ghcn(sid):
    r = requests.get("https://www.ncei.noaa.gov/access/services/data/v1", headers=UA, timeout=90, params=dict(
        dataset="daily-summaries", stations=sid, startDate="1948-01-01", endDate="2025-12-31",
        dataTypes="TMAX,TMIN", units="standard", format="csv"))
    d = pd.read_csv(io.StringIO(r.text), parse_dates=["DATE"])
    d["year"], d["month"] = d.DATE.dt.year, d.DATE.dt.month
    return d

def annual(d):
    jja = d[d.month.isin([6, 7, 8])]
    g = jja.groupby("year")
    a = pd.DataFrame(dict(jja_tmax=g.TMAX.mean(), jja_tmin=g.TMIN.mean(), n=g.TMIN.count()))
    y = d.groupby("year")
    a["days110"] = y.TMAX.apply(lambda s: int((s >= 110).sum()))
    a["days100"] = y.TMAX.apply(lambda s: int((s >= 100).sum()))
    a["nights90"] = y.TMIN.apply(lambda s: int((s >= 90).sum()))
    a["nights80"] = y.TMIN.apply(lambda s: int((s >= 80).sum()))
    a["annual_days"] = y.TMAX.count()
    return a[a.n >= 80]          # need 80 of 92 summer days

phx, cg = annual(ghcn("USW00023183")), annual(ghcn("USC00021314"))
both = phx.join(cg, how="inner", lsuffix="_phx", rsuffix="_cg")
trend = {}
for n, s in dict(phx_night=phx.jja_tmin, phx_day=phx.jja_tmax, cg_night=cg.jja_tmin, cg_day=cg.jja_tmax).items():
    r = stats.linregress(s.index, s); trend[n] = dict(f_per_decade=r.slope * 10, se=r.stderr * 10, p=r.pvalue, years=len(s))
both[["jja_tmin_phx", "jja_tmin_cg", "jja_tmax_phx", "jja_tmax_cg", "days110_phx", "days100_phx", "nights80_phx", "nights90_phx"]].round(2).to_csv(OUT / "summer_temperature_by_year.csv")
phx.round(2).to_csv(OUT / "phoenix_annual.csv")

r = requests.get("https://mesonet.agron.iastate.edu/cgi-bin/request/asos.py", headers=UA, timeout=90, params=dict(
    station="PHX", data="tmpf", year1=2025, month1=1, day1=1, year2=2026, month2=1, day2=1,
    tz="America/Phoenix", format="onlycomma", latlon="no", missing="empty", trace="T", direct="no", report_type=3))
h = pd.read_csv(io.StringIO(r.text), parse_dates=["valid"]).dropna()
h = h[h.valid.dt.year == 2025]
# METARs are taken at :51, so label each with the hour it closes
h["t"] = h.valid + pd.Timedelta(minutes=9)
grid = h.groupby([h.t.dt.month, h.t.dt.hour]).tmpf.mean().unstack().round(1)
grid.to_csv(OUT / "hourly_mean_2025.csv")
jja = h[h.t.dt.month.isin([6, 7, 8])]
share100 = jja.groupby(jja.t.dt.hour).tmpf.apply(lambda s: (s >= 100).mean()).round(3)
res = dict(trend=trend, hours_over_100=int((h.tmpf >= 100).sum()), hours_obs=len(h),
           share_summer_hours_over_100=share100.to_dict(),
           y2025=phx.loc[2025].to_dict(),
           decade={int(k): v for k, v in phx.groupby(phx.index // 10 * 10)[["jja_tmin", "jja_tmax", "days110", "nights90"]].mean().round(2).T.to_dict().items()},
           cg_2025=cg.loc[2025].to_dict() if 2025 in cg.index else None, n_both=len(both))
(OUT / "weather_summary.json").write_text(json.dumps(res, indent=1, default=float))
print(json.dumps(res, indent=1, default=float))
