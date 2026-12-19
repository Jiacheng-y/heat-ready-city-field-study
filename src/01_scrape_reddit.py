"""Collect r/phoenix posts and comments about heat and getting around.

Source: Arctic Shift, a public research archive of Reddit
(https://github.com/ArthurHeitmann/arctic_shift). Reddit's own site refuses
unauthenticated scripts, so this does not touch reddit.com.

Step 1 lists EVERY r/phoenix post in the window, then filters locally, so the
sample does not depend on a search engine's ranking.
Step 2 fetches comments for the matching threads.

Usernames are never requested or stored. Raw text goes to data/raw/, which is
git-ignored; only ids, links and codes are published.

Usage: python src/01_scrape_reddit.py posts | comments
"""
import concurrent.futures as cf, datetime as dt, json, pathlib, re, sys, time
import requests

API = "https://arctic-shift.photon-reddit.com/api"
START, END = dt.datetime(2023, 12, 19, tzinfo=dt.timezone.utc), dt.datetime(2026, 12, 19, tzinfo=dt.timezone.utc)
RAW = pathlib.Path(__file__).parents[1] / "data/raw/reddit"
RAW.mkdir(parents=True, exist_ok=True)
WORKERS = 3          # stay gentle on a volunteer-run service
MIN_COMMENTS = 3
S = requests.Session()
S.headers["User-Agent"] = "heat-research-script/0.1"

HEAT = re.compile(r"\b(heat|heatwave|hot|hottest|hotter|summer|summers|1[012]\d ?(?:°|degrees|f\b)|triple digits?|sunburn|dehydrat\w*|shade|shaded|cooling cent\w+|monsoon|a/?c)\b", re.I)
MOVE = re.compile(r"\b(bus|buses|bus stop|light ?rail|valley metro|public trans\w+|transit|waymo|bike|biking|cycling|bicycle|walk|walking|walkable|commut\w+|scooter|pedestrian|sidewalks?|car[- ]?free|without a car|no car|crosswalk)\b", re.I)
TRANSIT = re.compile(r"\b(bus|buses|light ?rail|valley metro|public trans\w+|transit)\b", re.I)


def get(path, **params):
    for attempt in range(6):
        try:
            r = S.get(f"{API}/{path}", params=params, timeout=40)
            if r.ok and r.json().get("data") is not None:
                return r.json()["data"]
        except (requests.RequestException, ValueError):
            pass
        time.sleep(2 * 2 ** attempt)
    raise RuntimeError(f"gave up on {path} {params}")


def posts_between(a, b):
    out, cur = [], int(a.timestamp())
    while True:
        page = get("posts/search", subreddit="phoenix", after=cur, before=int(b.timestamp()), limit=100, sort="asc",
                   fields="id,title,selftext,created_utc,score,num_comments,link_flair_text")
        out += page
        if len(page) < 100:
            return out
        cur = page[-1]["created_utc"]


def scrape_posts():
    edges, t = [], START
    while t < END:
        edges.append((t, min(t + dt.timedelta(days=14), END))); t += dt.timedelta(days=14)
    rows = {}
    with cf.ThreadPoolExecutor(WORKERS) as ex:
        for i, page in enumerate(ex.map(lambda e: posts_between(*e), edges)):
            rows.update({p["id"]: p for p in page})
            print(i + 1, "/", len(edges), len(rows), flush=True)
    (RAW / "posts_all.json").write_text(json.dumps(sorted(rows.values(), key=lambda p: p["created_utc"])))


def select():
    keep = []
    for p in json.loads((RAW / "posts_all.json").read_text()):
        text = f"{p['title']} {p.get('selftext') or ''}"
        p["heat"], p["move"], p["transit"] = (bool(rx.search(text)) for rx in (HEAT, MOVE, TRANSIT))
        if p["transit"] or (p["heat"] and p["move"]) or HEAT.search(p["title"]):
            keep.append(p)
    return keep


def scrape_comments():
    done_file = RAW / "comments.jsonl"
    done = {json.loads(l)["post"] for l in done_file.open()} if done_file.exists() else set()
    # Comments are fetched only where the post is about getting around (transit, or heat + movement);
    # heat-only posts (AC repair, pets, monsoon photos) are off the research question.
    todo = [p for p in select() if p["num_comments"] >= MIN_COMMENTS and p["id"] not in done
            and (p["transit"] or (p["heat"] and p["move"]))]
    print(len(todo), "threads to fetch", flush=True)
    def one(p):
        c = get("comments/search", link_id=p["id"], limit=100, fields="id,body,created_utc,score")
        return {"post": p["id"], "comments": c}
    with cf.ThreadPoolExecutor(WORKERS) as ex, done_file.open("a") as f:
        for i, r in enumerate(ex.map(one, todo)):
            f.write(json.dumps(r) + "\n"); f.flush()
            if i % 50 == 0: print(i, flush=True)


if __name__ == "__main__":
    {"posts": scrape_posts, "comments": scrape_comments}[sys.argv[1]]()
