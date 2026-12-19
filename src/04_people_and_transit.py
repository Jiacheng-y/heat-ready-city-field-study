"""Join 2025 census data to 2025 surface heat, and pull 2025 transit ridership.

ACS 2025 1-year estimates (US Census Bureau, table-based summary file), PUMA and county level.
The 1-year file is the only true single-year 2025 source; its smallest complete geography is the PUMA
(100k+ people, 35 in Maricopa County). Tract data exists only as 5-year pools, so it is not used.
Monthly boardings: FTA National Transit Database, Monthly Modal Time Series."""
import io, json, pathlib
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd, requests
from scipy import stats
OUT = pathlib.Path(__file__).parents[1] / "data/processed"
SF = "https://www2.census.gov/programs-surveys/acs/summary_file/2025/table-based-SF/data/1YRData/acsdt1y2025-{}.dat"
TABLES = "b01003 b19013 b17001 b03002 b08301 b08201 b08141 b08121 b25034 b03003 c08301".split()
def table(t):
    d = pd.read_csv(io.StringIO(requests.get(SF.format(t), timeout=90).text), sep="|", index_col="GEO_ID")
    keep = d.index.str.startswith("795P200US04001") | (d.index == "0500000US04013") | (d.index == "1600000US0455000")
    return d[keep].apply(pd.to_numeric, errors="coerce")
with ThreadPoolExecutor(4) as ex: T = pd.concat(ex.map(table, TABLES), axis=1)
v = lambda t, *n: sum(T[f"{t.upper()}_E{i:03d}"] for i in n)
m = lambda t, n: T[f"{t.upper()}_M{n:03d}"]
D = pd.DataFrame(dict(
    population=v("b01003", 1), median_income=v("b19013", 1), median_income_moe=m("b19013", 1),
    poverty_pct=100 * v("b17001", 2) / v("b17001", 1),
    hispanic_pct=100 * v("b03003", 3) / v("b03003", 1), black_pct=100 * v("b03002", 4) / v("b03002", 1),
    white_nh_pct=100 * v("b03002", 3) / v("b03002", 1),
    no_vehicle_hh_pct=100 * v("b08201", 2) / v("b08201", 1), no_vehicle_hh=v("b08201", 2), households=v("b08201", 1),
    transit_pct=100 * v("c08301", 8) / v("c08301", 1), walk_bike_pct=100 * v("b08301", 18, 19) / v("b08301", 1),
    exposed_commuters=v("b08301", 10, 18, 19), workers=v("b08301", 1),
    drove_alone_pct=100 * v("c08301", 3) / v("c08301", 1), wfh_pct=100 * v("c08301", 11) / v("c08301", 1),
    built_1980_on_pct=100 * v("b25034", *range(2, 7)) / v("b25034", 1)))
city, county = D.loc["1600000US0455000"], D.loc["0500000US04013"]
P = D[D.index.str.startswith("795")].copy(); P["puma"] = P.index.str[-7:]
P = P.merge(pd.read_csv(OUT / "surface_heat_2025_by_puma.csv", dtype={"puma": str}), on="puma")
names = {f["properties"]["GEOID"]: f["properties"]["NAME"] for f in json.load(open(OUT / "puma_2025.geojson"))["features"]}
P["name"] = P.puma.map(names).str.replace(" PUMA", "").str.replace("Maricopa County--", "").str.replace("Phoenix City--", "").str.replace(" City", "").str.replace(" Cities", "").str.replace(" Town", "")
assert len(P) == 35, len(P)
P["in_phoenix"] = P.puma.map(names).str.contains("Phoenix")
P.round(3).to_csv(OUT / "puma_2025_joined.csv", index=False)

cor = {}
for a in ("lst_day", "lst_night", "ndvi"):
    for b in ("median_income", "poverty_pct", "hispanic_pct", "no_vehicle_hh_pct", "transit_pct", "ndvi"):
        if a != b:
            r = stats.spearmanr(P[a], P[b], nan_policy="omit"); cor[f"{a}~{b}"] = dict(rho=r.statistic, p=r.pvalue)
fit = stats.linregress(P.median_income / 1e4, P.lst_day)
q = P.sort_values("lst_day"); cool, hot = q.head(7), q.tail(7)
w = lambda g, c: float(np.average(g[c].dropna(), weights=g.population[g[c].notna()]))
cols = ["lst_day", "ndvi", "poverty_pct", "hispanic_pct", "no_vehicle_hh_pct", "transit_pct", "wfh_pct"]
groups = {k: {c: w(g, c) for c in cols} | dict(median_income=float(g.median_income.median()), population=int(g.population.sum())) for k, g in dict(hottest7=hot, coolest7=cool).items()}
co = T.loc["0500000US04013"]
vintage = {lab: float(sum(co[f"B25034_E{i:03d}"] for i in ix)) for lab, ix in {"Before 1950": (10, 11), "1950s": (9,), "1960s": (8,), "1970s": (7,), "1980s": (6,), "1990s": (5,), "2000s": (4,), "2010s": (3,), "2020 on": (2,)}.items()}
earn = {k: float(co[f"B08121_E{i:03d}"]) for k, i in dict(all=1, drove_alone=2, carpool=3, transit=4, walked=5, wfh=7).items()}
veh = {k: 100 * float(co[f"B08141_E{a:03d}"] / co[f"B08141_E{b:03d}"]) for k, a, b in (("transit_commuters_no_car", 17, 16), ("all_workers_no_car", 2, 1))}

r = requests.get("https://data.transportation.gov/resource/8bui-9xvu.json", timeout=90, params={
    "$select": "agency,mode,date,sum(upt) as upt", "$where": "uza_name like 'Phoenix%' and date>='2015-01-01'", "$group": "agency,mode,date", "$limit": 50000})
n = pd.DataFrame(r.json()); n["upt"] = pd.to_numeric(n.upt).fillna(0); n["date"] = pd.to_datetime(n.date)
n["kind"] = n["mode"].map({"LR": "Rail", "SR": "Rail", "MB": "Bus", "CB": "Bus", "RB": "Bus"}).fillna("Other")
mon = n.groupby(["date", "kind"]).upt.sum().unstack().fillna(0); mon["Total"] = mon.sum(axis=1)
mon.astype(int).to_csv(OUT / "ntd_monthly_boardings.csv")
yr = mon[mon.index.year <= 2025].groupby(lambda d: d.year).sum().astype(int)
res = dict(corr=cor, f_per_10k_income=dict(slope=fit.slope, se=fit.stderr, r2=fit.rvalue ** 2), groups=groups,
           county=county.to_dict(), city=city.to_dict(), housing_vintage_county=vintage, median_earnings_by_mode=earn, vehicles=veh,
           boardings_by_year=yr.to_dict("index"), boardings_2025_by_month=mon[mon.index.year == 2025].Total.astype(int).tolist())
(OUT / "people_transit_summary.json").write_text(json.dumps(res, indent=1, default=float)); print(json.dumps(res, indent=1, default=float))
print(P.sort_values("lst_day")[["name", "lst_day", "lst_night", "ndvi", "median_income", "median_income_moe", "hispanic_pct", "no_vehicle_hh_pct", "transit_pct"]].round(1).to_string())
