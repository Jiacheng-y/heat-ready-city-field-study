"""Is Phoenix's summer ridership dip bigger than other cities'? Boardings per day, June-August vs March-May,
for the 40 largest US transit regions. FTA National Transit Database, Monthly Modal Time Series.
Every city loses some summer riders (school, holidays), so Phoenix is compared rather than read on its own.
This is a comparison, not proof that heat causes the gap: see the year-by-year output."""
import json, pathlib
import pandas as pd, requests
OUT = pathlib.Path(__file__).parents[1] / "data/processed"
r = requests.get("https://data.transportation.gov/resource/8bui-9xvu.json", timeout=90, params={
    "$select": "uza_name,date,sum(upt) as upt", "$where": "date between '2015-01-01' and '2025-12-31' and mode not in('DR','VP','DT')",
    "$group": "uza_name,date", "$limit": 90000})
d = pd.DataFrame(r.json()); d["upt"] = d.upt.astype(float); d["date"] = pd.to_datetime(d.date)
d["daily"] = d.upt / d.date.dt.days_in_month
hot = pd.read_csv(OUT / "phoenix_annual.csv", index_col="year").days110
rows, years = None, {}
for y in (2016, 2017, 2018, 2019, 2022, 2023, 2024, 2025):        # 2020-21 left out: pandemic
    q = d[d.date.dt.year == y]
    p = q.pivot_table(index="uza_name", columns=q.date.dt.month, values="daily", aggfunc="sum").dropna()
    p = p.assign(total=p.sum(axis=1)).nlargest(40, "total")
    x = (100 * (p[[6, 7, 8]].mean(axis=1) / p[[3, 4, 5]].mean(axis=1) - 1)).sort_values()
    n = next(i for i in x.index if i.startswith("Phoenix"))
    years[y] = dict(phoenix=round(x[n], 1), rank=list(x.index).index(n) + 1, median=round(x.median(), 1), days110=int(hot[y]))
    if y == 2025:
        x.round(1).rename("summer_vs_spring_pct").to_csv(OUT / "summer_dip_2025_top40.csv")
        years["extra_lost_boardings_2025"] = int((x.median() - x[n]) / 100 * p.loc[n, [3, 4, 5]].mean() * 92)
(OUT / "summer_dip_by_year.json").write_text(json.dumps(years, indent=1)); print(json.dumps(years, indent=1))
