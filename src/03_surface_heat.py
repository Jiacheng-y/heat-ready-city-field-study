"""Summer-2025 land surface temperature (LST) and greenness where people live, by census area (PUMA).

Landsat 8/9 Collection 2 Level 2 (USGS/NASA), Jun-Aug 2025, scenes <10% cloud, ~11:00 local time.
MODIS Aqua MYD11A2 v6.1 (NASA) night LST, ~01:30 local time, composites starting 25 May - 26 Jun 2025
(the archive used holds no later 2025 composites).
Both via Microsoft Planetary Computer. Surface temperature is NOT air temperature.
Values are averaged over 2020 census block-group population centres (weight = population), so
empty desert and mountain parks inside a PUMA do not drive the result."""
import io, json, pathlib
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd, requests, rasterio
from rasterio.enums import Resampling
from rasterio.transform import from_origin
from rasterio.vrt import WarpedVRT
from pyproj import Transformer
from shapely.geometry import shape, Point
from shapely.strtree import STRtree
ROOT = pathlib.Path(__file__).parents[1]; OUT = ROOT / "data/processed"
PC = "https://planetarycomputer.microsoft.com/api"
BBOX = [-112.85, 33.05, -111.45, 33.95]
RES = 120
T = Transformer.from_crs(4326, 32612, always_xy=True)
x0, y0 = T.transform(BBOX[0], BBOX[1]); x1, y1 = T.transform(BBOX[2], BBOX[3])
W, H = int((x1 - x0) / RES), int((y1 - y0) / RES)
GRID = dict(crs="EPSG:32612", transform=from_origin(x0, y1, RES, RES), width=W, height=H)
rasterio.Env(GDAL_DISABLE_READDIR_ON_OPEN="EMPTY_DIR", GDAL_HTTP_MAX_RETRY=4, GDAL_HTTP_RETRY_DELAY=1).__enter__()

def search(coll, dates, **kw):
    body = dict(collections=[coll], bbox=BBOX, datetime=dates, limit=100, **kw)
    return requests.post(f"{PC}/stac/v1/search", json=body, timeout=60).json()["features"]
def token(coll): return requests.get(f"{PC}/sas/v1/token/{coll}", timeout=60).json()["token"]
def read(href, tok, rs):
    with rasterio.Env(GDAL_DISABLE_READDIR_ON_OPEN="EMPTY_DIR", GDAL_HTTP_MAX_RETRY=4):
        with rasterio.open(f"{href}?{tok}") as src, WarpedVRT(src, resampling=rs, **GRID) as v:
            return v.read(1)

tok = token("landsat-c2-l2")
scenes = search("landsat-c2-l2", "2025-06-01/2025-08-31", query={"eo:cloud_cover": {"lt": 10}, "platform": {"in": ["landsat-8", "landsat-9"]}})
scenes = [s for s in scenes if s["properties"]["landsat:wrs_path"] in ("036", "037") and s["properties"]["landsat:wrs_row"] in ("036", "037")]
def scene(s):
    a = s["assets"]
    qa = read(a["qa_pixel"]["href"], tok, Resampling.nearest)
    ok = (qa > 1) & ((qa & 0b11110) == 0)          # not fill, dilated cloud, cirrus, cloud, shadow
    st = read(a["lwir11"]["href"], tok, Resampling.average).astype("f4")
    lst = np.where(ok & (st > 0), (st * 0.00341802 + 149.0 - 273.15) * 9 / 5 + 32, np.nan)
    r, n = (read(a[k]["href"], tok, Resampling.average).astype("f4") * 2.75e-5 - 0.2 for k in ("red", "nir08"))
    ndvi = np.where(ok & (r + n > 0.02), (n - r) / (n + r), np.nan)
    return lst.astype("f4"), ndvi.astype("f4")
CACHE = ROOT / "data/raw/landsat2025.npz"
if CACHE.exists():
    z = np.load(CACHE); lst, ndvi = z["lst"], z["ndvi"]
else:
    with ThreadPoolExecutor(8) as ex: layers = list(ex.map(scene, scenes))
    lst = np.nanmedian(np.stack([l[0] for l in layers]), axis=0); ndvi = np.nanmedian(np.stack([l[1] for l in layers]), axis=0)
    del layers
    np.savez_compressed(CACHE, lst=lst, ndvi=ndvi)

def sign(href): return requests.get(f"{PC}/sas/v1/sign", params=dict(href=href), timeout=60).json()["href"].split("?", 1)[1]
night = [s for s in search("modis-11A2-061", "2025-05-25/2025-08-31") if s["id"].startswith("MYD")]
def mod(s):
    href = s["assets"]["LST_Night_1km"]["href"]
    d = read(href, sign(href), Resampling.nearest).astype("f4")
    return np.where(d > 7500, (d * 0.02 - 273.15) * 9 / 5 + 32, np.nan)
with ThreadPoolExecutor(5) as ex: nlst = np.nanmean(np.stack(list(ex.map(mod, night))), axis=0)

geo = requests.get("https://tigerweb.geo.census.gov/arcgis/rest/services/TIGERweb/PUMA_TAD_TAZ_UGA_ZCTA/MapServer/6/query", timeout=90, params=dict(
    where="STATE='04' AND GEOID LIKE '04001%'", outFields="GEOID,NAME", outSR=4326, geometryPrecision=4, maxAllowableOffset=0.002, f="geojson")).json()
polys = [shape(f["geometry"]) for f in geo["features"]]; ids = [f["properties"]["GEOID"] for f in geo["features"]]
(OUT / "puma_2025.geojson").write_text(json.dumps(geo))
bg = pd.read_csv(io.StringIO(requests.get("https://www2.census.gov/geo/docs/reference/cenpop2020/blkgrp/CenPop2020_Mean_BG04.txt", timeout=60).content.decode("utf-8-sig")), dtype={"COUNTYFP": str, "TRACTCE": str})
bg = bg[bg.COUNTYFP == "013"].copy()
tree = STRtree(polys)
def which(p):
    hit = [i for i in tree.query(p) if polys[i].contains(p)]
    return ids[hit[0]] if hit else ids[tree.nearest(p)]
bg["puma"] = [which(Point(a, b)) for a, b in zip(bg.LONGITUDE, bg.LATITUDE)]
px, py = T.transform(bg.LONGITUDE.values, bg.LATITUDE.values)
cc, rr = ((px - x0) / RES).astype(int), ((y1 - py) / RES).astype(int)
def around(a, r, c, k):
    if not (k <= r < H - k and k <= c < W - k): return np.nan
    w = a[r - k:r + k + 1, c - k:c + k + 1]
    return np.nanmean(w) if np.isfinite(w).any() else np.nan
for name, arr, k in (("lst_day", lst, 3), ("ndvi", ndvi, 3), ("lst_night", nlst, 0)):   # 840 m box for Landsat
    bg[name] = [around(arr, r, c, k) for r, c in zip(rr, cc)]
bg = bg[bg.POPULATION > 0]
wm = lambda g, c: np.average(g[c][g[c].notna()], weights=g.POPULATION[g[c].notna()])
pu = pd.DataFrame([{"puma": p, "pop2020_bg": g.POPULATION.sum(), **{c: wm(g, c) for c in ("lst_day", "ndvi", "lst_night")}} for p, g in bg.groupby("puma")])
pu.round(3).to_csv(OUT / "surface_heat_2025_by_puma.csv", index=False)
bg[["COUNTYFP", "TRACTCE", "BLKGRPCE", "POPULATION", "LATITUDE", "LONGITUDE", "puma", "lst_day", "ndvi", "lst_night"]].round(4).to_csv(OUT / "surface_heat_2025_blockgroups.csv", index=False)
meta = dict(landsat_scenes=[s["id"] for s in scenes], modis=[s["id"] for s in night], bbox=BBOX, coverage=float(np.isfinite(lst).mean()),
            county_day=float(wm(bg, "lst_day")), county_night=float(wm(bg, "lst_night")))
(OUT / "surface_heat_meta.json").write_text(json.dumps(meta, indent=1))
np.savez_compressed(ROOT / "data/raw/lst2025.npz", lst=lst.astype("f2"), ndvi=ndvi.astype("f2"), night=nlst.astype("f2"))
print(len(scenes), len(night), meta["coverage"], len(pu), bg[["lst_day", "ndvi", "lst_night"]].isna().sum().to_dict()); print(pu.round(2).to_string())
