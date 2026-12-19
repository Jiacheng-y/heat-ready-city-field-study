"""Build the two coding frames from the collected text and draw a seeded random sample from each.

Frame A (heat+movement): comments/posts that mention heat AND a way of getting around on foot, bike or transit.
Frame B (transit): comments/posts that mention bus, light rail or Valley Metro, heat not required.
Pets, hiking and sport are removed because the question is how people travel."""
import importlib.util, json, pathlib, random, re
ROOT = pathlib.Path(__file__).parents[1]
s = importlib.util.spec_from_file_location("s", ROOT / "src/01_scrape_reddit.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
HEAT = re.compile(r"\b(heat|hot|hottest|summers?|11\d|12\d|degrees|shaded?|sun|sweat\w*)\b", re.I)
MOVE = re.compile(r"\b(bus|buses|light ?rail|valley metro|transit|walk|walking|walkable|bik(?:e|es|ing)|bicycle|e-?bike|scooter|commut\w+|waymo|uber|lyft|sidewalks?|without a car|no car)\b", re.I)
TRANSIT = re.compile(r"\b(bus|buses|light ?rail|valley metro|public trans\w+)\b", re.I)
OFF = re.compile(r"\b(dogs?|pups?|puppy|paws?|cats?|hik(?:e|es|ing|ers?)|trails?|golf|school bus|tour bus|greyhound|flixbus)\b", re.I)
posts = {p["id"]: p for p in m.select()}
units = [dict(id="p_" + p["id"], post=p["id"], text=f"{p['title']}. {p.get('selftext') or ''}", t=p["created_utc"]) for p in posts.values()]
for l in (m.RAW / "comments.jsonl").open():
    r = json.loads(l)
    units += [dict(id="c_" + c["id"], post=r["post"], text=c["body"], t=c["created_utc"]) for c in r["comments"]]
units = [u for u in units if 50 <= len(u["text"]) <= 1500 and "[removed]" not in u["text"] and "[deleted]" not in u["text"] and not OFF.search(u["text"])
         and m.START.timestamp() <= u["t"] < m.END.timestamp()]
A = [u for u in units if HEAT.search(u["text"]) and MOVE.search(u["text"])]
ida = {u["id"] for u in A}
B = [u for u in units if TRANSIT.search(u["text"]) and u["id"] not in ida]
rng = random.Random(2025)
sample = [dict(u, frame="A") for u in rng.sample(A, 150)] + [dict(u, frame="B") for u in rng.sample(B, 150)]
(m.RAW / "sample.json").write_text(json.dumps(sample))
(ROOT / "data/processed/reddit_frames.json").write_text(json.dumps(dict(posts_screened=len(json.loads((m.RAW / "posts_all.json").read_text())), posts_selected=len(posts),
    threads_with_comments=sum(1 for _ in (m.RAW / "comments.jsonl").open()), units_scanned=len(units), frame_A=len(A), frame_B=len(B), sample_A=150, sample_B=150), indent=1))
print(len(units), len(A), len(B))
