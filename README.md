# Heat-ready city field study: getting around an overheated Phoenix

Preliminary research on one question: **how can a heat-ready city help its people move?**

**Read the findings:** https://jiacheng-y.github.io/heat-ready-city-field-study/

**Product ideas and shortlist:** https://jiacheng-y.github.io/heat-ready-city-field-study/ideas.html

## What is here

| Path | Contents |
|---|---|
| `index.html` | Research findings page (GitHub Pages, served from `main`) |
| `ideas.html` | Product ideas page, with the shortlist |
| `site/` | Shared styles, charts and data for both pages |
| `src/` | Numbered scripts that collect and analyze the data |
| `data/processed/` | Results behind every chart |
| `research/shortlist/` | The three shortlisted concepts in detail |
| `research/` | Dataset shortlist, all product ideas and insurance financials |

## Sources

Everything compared side by side is from **2025**.

| Topic | Source |
|---|---|
| Daily temperature since 1948 | NOAA GHCN-Daily, stations USW00023183 and USC00021314 |
| Hourly temperature 2025 | ASOS station PHX, Iowa Environmental Mesonet |
| Ground temperature by day | USGS Landsat 8/9 Collection 2 Level 2, June to August 2025 |
| Ground temperature at night | NASA MODIS Aqua MYD11A2 v6.1, late May to early July 2025 |
| Income, race, vehicles, commuting | US Census Bureau, ACS 2025 1-year, 35 PUMAs |
| Where people live within areas | US Census Bureau, 2020 block group population centers (weights only) |
| Transit boardings | FTA National Transit Database, monthly time series |
| Heat deaths | Maricopa County Public Health, 2025 Heat-Related Deaths Report |
| Residents' accounts | r/phoenix, Dec 2023 to Dec 2026, via the Arctic Shift research archive |
| Insurance trigger test | NOAA weather and county deaths, 2015 to 2025, in `data/processed/insurance_trigger_backtest.csv` |
| Costs and transit finance | `data/processed/economics_and_transit_finance.csv` lists each figure with its source |

## Reproduce it

```bash
pip install -r requirements.txt
```

Run the scripts in `src/` in number order. `01` takes an argument: `posts`, then `comments`. It is rate-limited and takes about an hour.

Raw Reddit text stays on your machine (`data/raw/` is git-ignored) and usernames are never collected. The hand coding in `reddit_codes_raw.txt` refers to the exact sample drawn on 19 December 2026, so re-scraping later will draw a different sample.

## Main limits

- Single-year census data comes only in areas of 100,000 people or more, so block-level differences are hidden.
- Correlations across 35 areas show overlap, not cause.
- Reddit users are not representative. One coder, an AI assistant, assigned the codes and nobody has double-checked them.
