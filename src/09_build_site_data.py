"""Gather processed results into site/data.json for the webpage. Computes nothing new except the ratios noted."""
import csv, json, pathlib
R = pathlib.Path(__file__).parents[1]; P = R / "data/processed"
J = lambda f: json.loads((P / f).read_text())
C = lambda f: list(csv.DictReader((P / f).open()))
num = lambda v: None if v in ("", "nan") else float(v)
geo = J("puma_2025.geojson"); rows = {r["puma"]: r for r in C("puma_2025_joined.csv")}
keep = ["lst_day", "lst_night", "ndvi", "median_income", "poverty_pct", "hispanic_pct", "no_vehicle_hh_pct", "transit_pct", "population"]
def fix(c): return [fix(x) for x in c] if isinstance(c[0], list) else [round(c[0], 3), round(c[1], 3)]
feats = []
for f in geo["features"]:
    r = rows[f["properties"]["GEOID"]]; g = f["geometry"]
    polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
    # d3 expects clockwise exterior rings; Census GeoJSON may differ, so the page draws with a planar projection
    feats.append(dict(type="Feature", properties=dict(name=r["name"], phx=r["in_phoenix"] == "True", **{k: num(r[k]) for k in keep}), geometry=dict(type="MultiPolygon", coordinates=fix(polys))))
fares, ops, dar = 14638313 + 3045747, 258802389, 23747819          # fixed-route fares; Dial-a-Ride is exempt from the state target
no, known = J("phoenix_stop_shelters.json")["counts"]["No"], sum(J("phoenix_stop_shelters.json")["counts"][k] for k in ("Yes", "No"))
out = dict(
    temp=[dict(y=int(r["year"]), pn=num(r["jja_tmin_phx"]), cn=num(r["jja_tmin_cg"]), pd=num(r["jja_tmax_phx"]), cd=num(r["jja_tmax_cg"])) for r in C("summer_temperature_by_year.csv")],
    days110=[dict(y=int(r["year"]), d=int(r["days110"]), n=int(r["nights90"])) for r in C("phoenix_annual.csv")],
    hourly=[[num(r[str(h)]) for h in range(24)] for r in C("hourly_mean_2025.csv")],
    weather=J("weather_summary.json"), people=J("people_transit_summary.json"), geo=dict(type="FeatureCollection", features=feats),
    dip=[dict(city=r["uza_name"], v=num(r["summer_vs_spring_pct"])) for r in C("summer_dip_2025_top40.csv")], dipyears=J("summer_dip_by_year.json"),
    insurance=[dict(y=int(r["year"]), days=int(r["10-day average above 102F"]), deaths=int(r["heat deaths"])) for r in C("insurance_trigger_backtest.csv")],
    reddit=J("reddit_code_summary.json"), frames=J("reddit_frames.json"),
    finance=dict(fixed_fares=fares, fixed_ops=ops - dar, recovery=100 * fares / (ops - dar), gap20=0.2 * (ops - dar) - fares, no_shelter=no, known_stops=known,
                 years_at_80=no / 80, low=no * 10000, high=no * 4126520 / 81))
(R / "site/data.json").write_text(json.dumps(out, separators=(",", ":"))); print((R / "site/data.json").stat().st_size, out["finance"])
