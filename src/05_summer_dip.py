"""Is Phoenix's summer ridership dip bigger than other cities'? 2025 boardings, FTA National Transit Database.
Every city loses some summer riders (school, holidays), so Phoenix is compared with the 40 largest US transit
regions rather than read on its own. This is a comparison, not proof that heat causes the gap."""
import json, pathlib
import pandas as pd, requests
OUT = pathlib.Path(__file__).parents[1] / "data/processed"
r = requests.get("https://data.transportation.gov/resource/8bui-9xvu.json", timeout=90, params={
    "$select": "uza_name,date,sum(upt) as upt", "$where": "date between '2025-01-01' and '2025-12-31' and mode not in('DR','VP','DT')",
    "$group": "uza_name,date", "$limit": 50000})
d = pd.DataFrame(r.json()); d["upt"] = d.upt.astype(float); d["date"] = pd.to_datetime(d.date)
p = d.pivot_table(index="uza_name", columns=d.date.dt.month, values="upt", aggfunc="sum").dropna()
days = {m: pd.Period(f"2025-{m:02d}").days_in_month for m in range(1, 13)}
daily = p / pd.Series(days)
t = pd.DataFrame(dict(total=p.sum(axis=1), jja_vs_spring=100 * (daily[[6, 7, 8]].mean(axis=1) / daily[[3, 4, 5]].mean(axis=1) - 1),
                      july_vs_april=100 * (daily[7] / daily[4] - 1))).nlargest(40, "total").sort_values("jja_vs_spring")
t.round(1).to_csv(OUT / "summer_dip_2025_top40.csv"); px = t[t.index.str.startswith("Phoenix")]
print(t.round(1).to_string()); print("median", t.jja_vs_spring.median(), "rank", list(t.index).index(px.index[0]) + 1)
