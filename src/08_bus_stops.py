"""Shelter inventory of active City of Phoenix bus stops, Valley Metro GIS (live layer; last edited 27 Oct 2026).
A 2026 snapshot: reported on its own and never joined to the 2025 datasets."""
import json, pathlib, requests
OUT = pathlib.Path(__file__).parents[1] / "data/processed"
U = "https://services2.arcgis.com/2t1927381mhTgWNC/arcgis/rest/services/BusStopsWAmenities/FeatureServer/0"
r = requests.get(U + "/query", timeout=60, params=dict(where="Juris='Phoenix' AND Status='Active'", groupByFieldsForStatistics="Shelter", f="json",
    outStatistics='[{"statisticType":"count","onStatisticField":"OBJECTID","outStatisticFieldName":"n"}]')).json()
c = {str(f["attributes"]["Shelter"]): f["attributes"]["n"] for f in r["features"]}
edit = requests.get(U + "?f=json", timeout=60).json()["editingInfo"]["dataLastEditDate"]
import datetime as dt
out = dict(counts=c, data_last_edited=str(dt.datetime.fromtimestamp(edit / 1000, dt.timezone.utc).date()), source=U)
(OUT / "phoenix_stop_shelters.json").write_text(json.dumps(out, indent=1)); print(out)
