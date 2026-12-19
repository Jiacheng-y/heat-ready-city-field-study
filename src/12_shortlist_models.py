"""First-pass numbers for the three shortlisted products. PROTOTYPE, not part of the matched-2025 findings.

Waiting minutes mix periods because no single-period public source exists: average weekday boardings per stop (Apr-Jun 2024),
the Wednesday 18 Nov 2026 schedule, and the Oct 2026 shelter list. Expected wait = half the gap between buses on the rider's
route, 2-8 pm, capped at 30 minutes (people check the schedule when service is rare)."""
import io, json, pathlib, zipfile
import numpy as np, pandas as pd, requests
OUT = pathlib.Path(__file__).parents[1] / "data/processed"; UA = {"User-Agent": "heat-research-script/0.1"}
VM = "https://services2.arcgis.com/2t1927381mhTgWNC/arcgis/rest/services/{}/FeatureServer/0/query"
def layer(name, where, fields):
    rows, off = [], 0
    while True:
        j = requests.get(VM.format(name), timeout=60, params=dict(where=where, outFields=fields, returnGeometry="false", f="json", resultOffset=off, resultRecordCount=2000)).json()
        rows += [f["attributes"] for f in j["features"]]; off = len(rows)
        if not j.get("exceededTransferLimit") or not j["features"]: return pd.DataFrame(rows)
rid = layer("BusStopQuarterlyRidership", "Juris='Phoenix' AND Day_Category='Weekday'", "StopID,Location,F2024_4").dropna()
rid = rid.groupby("StopID").agg(loc=("Location", "first"), board=("F2024_4", "sum")); rid.index = rid.index.astype(int).astype(str)
am = layer("BusStopsWAmenities", "Juris='Phoenix' AND Status='Active'", "stop_id,Shelter"); am["stop_id"] = am.stop_id.astype(str); am = am.drop_duplicates("stop_id").set_index("stop_id").Shelter

z = zipfile.ZipFile(io.BytesIO(requests.get("https://www.phoenixopendata.com/dataset/3eae9a4a-98b9-40c8-8df7-8c00c1756235/resource/28ccc0a5-49c8-495c-b91f-193de5ce2cb7/download/googletransit.zip", headers=UA, timeout=90).content))
R = lambda f, c: pd.read_csv(z.open(f), dtype=str, usecols=c, skipinitialspace=True)
cd = R("calendar_dates.txt", ["service_id", "date", "exception_type"]); svc = set(cd[(cd.date == "20261118") & (cd.exception_type == "1")].service_id)
tr = R("trips.txt", ["route_id", "service_id", "trip_id", "direction_id"]); tr = tr[tr.service_id.isin(svc)].set_index("trip_id")
st = R("stop_times.txt", ["trip_id", "departure_time", "stop_id"]); st = st[st.trip_id.isin(tr.index)].dropna(); st["h"] = st.departure_time.str.split(":").str[0].astype(int)
st = st.join(tr[["route_id", "direction_id"]], on="trip_id"); pm = st[(st.h >= 14) & (st.h < 20)]
g = pm.groupby(["stop_id", "route_id", "direction_id"]).size().rename("n").reset_index(); g["wait"] = (360 / g.n / 2).clip(upper=30)
wait = g.groupby("stop_id").apply(lambda x: np.average(x.wait, weights=x.n), include_groups=False).rename("wait")
t = rid.join(wait, how="inner").join(am.rename("shelter"), how="left"); t["wait_minutes_per_weekday"] = t.board * t.wait
name = R("stops.txt", ["stop_id", "stop_name", "stop_desc", "stop_lat", "stop_lon"]).set_index("stop_id"); t = t.join(name)
print("phoenix stops with ridership", len(rid), "joined", len(t), t.shelter.value_counts(dropna=False).to_dict())
no = t[t.shelter == "No"].sort_values("wait_minutes_per_weekday", ascending=False); tot = no.wait_minutes_per_weekday.sum()
cum = {k: round(100 * no.wait_minutes_per_weekday.head(k).sum() / tot) for k in (10, 50, 80, 100, 200)}
no.head(100)[["stop_name", "stop_desc", "stop_lat", "stop_lon", "board", "wait", "wait_minutes_per_weekday"]].round(1).to_csv(OUT / "wait_button_candidate_stops.csv")
print(no.head(12)[["stop_name", "stop_desc", "board", "wait", "wait_minutes_per_weekday"]].round(1).to_string()); print(cum)
res = dict(stops_ranked=len(no), boardings_unsheltered_pct=round(100 * no.board.sum() / t.board.sum(), 1), cumulative_share_pct=cum, unsheltered_wait_hours_per_weekday=round(tot / 60), median_wait=round(float(no.wait.median()), 1))

# Ride Trigger: who could use the nearest transit at 5-6 pm? Straight-line distance from 2020 census block-group centres.
bg = pd.read_csv(OUT / "surface_heat_2025_blockgroups.csv"); s5 = st[st.h == 17].groupby(["stop_id", "route_id", "direction_id"]).size().rename("n").reset_index().groupby("stop_id").n.max()
p = name.join(s5, how="inner"); la, lo = p.stop_lat.astype(float).values, p.stop_lon.astype(float).values
d = np.sqrt(((bg.LATITUDE.values[:, None] - la) * 69) ** 2 + ((bg.LONGITUDE.values[:, None] - lo) * 57.6) ** 2); W = bg.POPULATION.values
sh = lambda m: round(100 * W[m].sum() / W.sum())
res["access_5pm"] = dict(any_stop_half_mile=sh((d <= .5).any(axis=1)), every15_half_mile=sh(((d <= .5) & (p.n.values >= 4)).any(axis=1)), stop_half_to_3_miles=sh((d > .5).all(axis=1) & (d <= 3).any(axis=1)), beyond_3_miles=sh((d > 3).all(axis=1)))

# ---- Unit economics: every number below is an ASSUMPTION to test ----
E = {}
for k, (prompt, take, fare) in dict(low=(.10, .10, 10), base=(.20, .15, 12), high=(.30, .25, 15)).items():   # share of members due to travel in danger / of those taking a ride / $ per ride
    days, N = 37, 1000                                                                                       # 37 days at 110F+ in 2025; 1,000 enrolled
    rides = N * days * prompt * take; E[k] = dict(rides=round(rides), ride_cost=round(rides * fare), platform=30_000, per_member=round((rides * fare + 30_000) / N, 1))
res["ride_trigger"] = E
res["wait_button"] = {f"{n}_stops": dict(hardware=n * 3000, data_per_year=n * 300, five_year=n * 3000 + n * 300 * 5) for n in (10, 80, 1120)}
workers, shifts = 100, 100; packs = 300
cap = packs * 45 + 10_000; run = 100 * shifts + packs * 45 * .3                                            # $45 a pack set; $10k cooler and lockers; $100 a day for labour, washing and power; 30% of packs replaced a year
res["cool_swap_site"] = dict(capital=cap, yearly_running=round(run), yearly_cost_3yr=round(run + cap / 3), breakeven_per_worker_shift=round((run + cap / 3) / (workers * shifts), 2), revenue_at_3_dollars=3 * workers * shifts)
pcm = 200 * 1.0 / 3.6                                                                                      # Wh in 1 kg at about 200 kJ/kg latent heat
res["cool_pack_physics"] = dict(wh_per_kg=round(pcm, 1), minutes_at_50W_per_kg=round(pcm / 50 * 60), kwh_heat_per_300kg_day=round(pcm * 300 * 2 / 1000, 1))
(OUT / "shortlist_models.json").write_text(json.dumps(res, indent=1, default=float)); print(json.dumps(res, indent=1, default=float))
