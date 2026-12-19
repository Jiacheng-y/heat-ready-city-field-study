"""What happens after dark: share of summer-2025 readings at 90F+, scheduled transit by hour, and cooling sites open by hour.

Heat: ASOS PHX hourly, June-August 2025. Transit: Valley Metro GTFS, Wednesday 18 Nov 2026 (current schedule).
Cooling: MAG Heat Relief Network, cooling and respite centers, 2026 season, Wednesday hours; hydration-only sites left out.
The last two are 2026 snapshots shown beside 2025 heat for context; they are not combined with it."""
import collections, io, json, pathlib, re, zipfile
import pandas as pd, requests
OUT = pathlib.Path(__file__).parents[1] / "data/processed"; UA = {"User-Agent": "heat-research-script/0.1"}
r = requests.get("https://mesonet.agron.iastate.edu/cgi-bin/request/asos.py", headers=UA, timeout=90, params=dict(station="PHX", data="tmpf", year1=2025, month1=6, day1=1, year2=2025, month2=9, day2=1,
    tz="America/Phoenix", format="onlycomma", latlon="no", missing="empty", trace="T", direct="no", report_type=3))
h = pd.read_csv(io.StringIO(r.text), parse_dates=["valid"]).dropna(); h["t"] = h.valid + pd.Timedelta(minutes=9)
hot = h.groupby(h.t.dt.hour).tmpf.agg(lambda s: round(100 * (s >= 90).mean()))

z = zipfile.ZipFile(io.BytesIO(requests.get("https://www.phoenixopendata.com/dataset/3eae9a4a-98b9-40c8-8df7-8c00c1756235/resource/28ccc0a5-49c8-495c-b91f-193de5ce2cb7/download/googletransit.zip", headers=UA, timeout=90).content))
cd = pd.read_csv(z.open("calendar_dates.txt"), dtype=str); svc = set(cd[(cd.date == "20261118") & (cd.exception_type == "1")].service_id); assert svc
tr = pd.read_csv(z.open("trips.txt"), dtype=str, usecols=["trip_id", "service_id"]); tr = set(tr[tr.service_id.isin(svc)].trip_id)
dep = collections.Counter()
for c in pd.read_csv(z.open("stop_times.txt"), dtype=str, usecols=["trip_id", "departure_time"], chunksize=500_000):
    c = c[c.trip_id.isin(tr)]; dep.update(c.departure_time.str.strip().str.split(":").str[0].dropna().astype(int) % 24)

f = requests.get("https://services1.arcgis.com/MdyCMZnX1raZ7TS3/arcgis/rest/services/HRN_Public_view/FeatureServer/0/query", timeout=60, params=dict(where="1=1", outFields="*", returnGeometry="false", f="json")).json()["features"]
s = pd.DataFrame([x["attributes"] for x in f]); s = s[s.HeatRelief_Type.isin(["Cooling Center", "Respite Center"])]
def t(v):
    m = re.match(r"(\d+):(\d+) (AM|PM)", str(v)); return None if not m else int(m[1]) % 12 + 12 * (m[3] == "PM") + int(m[2]) / 60
def opens(x, hour):
    if re.search(r"24/7|24 ?hours", str(x.Hours), re.I): return True
    a, b = t(x.WednesdayOpen), t(x.WednesdayClose)
    if a is None or b is None: return False
    return a <= hour < b if b > a else hour >= a or hour < b
print(s[s.WednesdayClose.isna() | s.HeatRelief_Type.eq("Respite Center")][["Organization", "City", "HeatRelief_Type", "Hours", "WednesdayOpen", "WednesdayClose"]].to_string())
o = pd.DataFrame(dict(hour=range(24), pct_readings_90F=[int(hot[i]) for i in range(24)], transit_stop_departures=[dep[i] for i in range(24)], cooling_sites_open=[int(sum(opens(x, i) for x in s.itertuples())) for i in range(24)]))
o.to_csv(OUT / "night_gap.csv", index=False); print(len(s)); print(o.to_string(index=False))
