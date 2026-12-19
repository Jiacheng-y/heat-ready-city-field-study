"""Attach the hand-assigned codes to comment links and count them, with 95% Wilson intervals.
Coding was done by one coder (an AI assistant reading every sampled item), multiple codes allowed.
There was no second coder, so treat shares as indicative."""
import csv, json, pathlib
from statsmodels.stats.proportion import proportion_confint
ROOT = pathlib.Path(__file__).parents[1]
BOOK = {"P1": "Too hot to walk or ride", "P2": "Waiting at unshaded stops", "P3": "Late, early or skipped buses", "P4": "Slow trips and coverage gaps",
        "P5": "Feeling unsafe around other people", "P6": "Dangerous traffic and crossings", "P7": "AC or phone failing in the heat", "P8": "Fare and payment problems",
        "P9": "Low mood from being stuck inside", "A1": "Shift trips to dawn or night", "A2": "Water, sun clothing, umbrellas", "A3": "Switch to car or ride-hail",
        "A4": "Switch to an e-bike", "A5": "Stop going out on foot or bike in summer", "A6": "Seek out shade", "A7": "Track the bus live to cut waiting", "A8": "Acclimatise and push through",
        "A9": "Use transit or shops to cool down", "B1": "Transit as a lifeline without a car", "D": "Calls for shade, trees or denser design"}
sample = json.loads((ROOT / "data/raw/reddit/sample.json").read_text())
codes = {}
for l in (ROOT / "data/processed/reddit_codes_raw.txt").read_text().splitlines():
    if l and l[0] != "#":
        i, c = l.split(":"); codes[int(i)] = [x for x in c.split() if x != "-"]
assert all(x in BOOK for c in codes.values() for x in c)
with (ROOT / "data/processed/reddit_coded_sample.csv").open("w", newline="") as f:
    w = csv.writer(f); w.writerow(["n", "frame", "month", "link", "on_topic", "codes"])
    import datetime as dt
    for i, u in enumerate(sample):
        link = f"https://www.reddit.com/r/phoenix/comments/{u['post']}/" + ("" if u["id"][0] == "p" else f"_/{u['id'][2:]}/")
        w.writerow([i, u["frame"], dt.datetime.fromtimestamp(u["t"], dt.timezone.utc).strftime("%Y-%m"), link, int(i in codes), " ".join(codes.get(i, []))])
out = {"codebook": BOOK}
for fr, lo in (("A", 0), ("B", 150)):
    on = [codes[i] for i in codes if lo <= i < lo + 150]; n = len(on)
    out[fr] = dict(on_topic=n, counts={k: dict(n=(c := sum(k in x for x in on)), pct=round(100 * c / n, 1), ci=[round(100 * v, 1) for v in proportion_confint(c, n, method="wilson")]) for k in BOOK})
    print(fr, n); [print("  ", k, BOOK[k], v) for k, v in sorted(out[fr]["counts"].items(), key=lambda t: -t[1]["n"])]
(ROOT / "data/processed/reddit_code_summary.json").write_text(json.dumps(out, indent=1))
