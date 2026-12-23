"""Ask an upstream and a patched GraphHopper server for the same routes and compare the answers.

near:    pairs of named places near the same trail (relation with a list)
control: pairs of random places that are both more than 20 km from every such trail

usage: compare_routes.py <places.json> <extract name> <out.jsonl> [upstream port] [patch port]
"""
import collections, concurrent.futures, itertools, json, math, random, sys, urllib.parse, urllib.request

places_file, extract, out = sys.argv[1:4]
PORTS = (sys.argv[4] if len(sys.argv) > 4 else 8989, sys.argv[5] if len(sys.argv) > 5 else 8991)
PROFILES = ("bike", "mtb", "racingbike", "hike")
rnd = random.Random(1)
relations = json.load(open(places_file))
trail_ways = {w for r in relations for w in r["ways"]}


def dist(a, b):
    k = math.cos(math.radians((a[1] + b[1]) / 2)) * 111320
    return math.hypot((a[0] - b[0]) * k, (a[1] - b[1]) * 110574)


def route(port, profile, a, b):
    q = [("point", f"{a[1]},{a[0]}"), ("point", f"{b[1]},{b[0]}"), ("profile", profile), ("points_encoded", "false"),
         ("instructions", "false"), ("details", "osm_way_id"), ("details", "bike_network"), ("details", "foot_network")]
    try:
        with urllib.request.urlopen(f"http://localhost:{port}/route?{urllib.parse.urlencode(q)}", timeout=60) as resp:
            return json.load(resp)["paths"][0]
    except urllib.error.HTTPError as e:
        return {"error": json.load(e).get("message", str(e))}


def on_trail(path):
    pts = path["points"]["coordinates"]
    return sum(dist(pts[i], pts[i + 1]) for x, y, w in path["details"]["osm_way_id"] if w in trail_ways for i in range(x, y))


def compare(job):
    kind, name, profile, a, b = job
    u, p = (route(port, profile, a, b) for port in PORTS)
    row = {"kind": kind, "trail": name, "profile": profile, "from": a[2:4], "to": b[2:4], "a": a[:2], "b": b[:2]}
    if "error" in u or "error" in p:
        return {**row, "error": [u.get("error"), p.get("error")]}
    return {**row, "changed": u["points"] != p["points"], "km": [round(x["distance"] / 1000, 2) for x in (u, p)],
            "min": [round(x["time"] / 60000, 1) for x in (u, p)], "trail_km": [round(on_trail(x) / 1000, 2) for x in (u, p)],
            "lines": [x["points"]["coordinates"] for x in (u, p)] if u["points"] != p["points"] else None}


jobs = []
for r in relations:
    pairs = [(a, b) for a, b in itertools.combinations(r["places"], 2) if 1500 < dist(a, b) < 15000]
    for a, b in rnd.sample(pairs, min(40, len(pairs))):
        jobs += [("near", r["name"], p, a, b) for p in PROFILES]
trail_points = [line[0] for r in relations for line in r["lines"] if line]
everywhere = json.load(open(places_file.replace("trails", "everywhere")))
far = [p for p in everywhere if min(dist(p, t) for t in trail_points) > 20000]
rnd.shuffle(far)
controls = [(a, b) for a, b in itertools.islice(itertools.combinations(far[:400], 2), 80000) if 1500 < dist(a, b) < 15000][:300]
jobs += [("control", "", p, a, b) for a, b in controls for p in PROFILES]

with concurrent.futures.ThreadPoolExecutor(3) as pool, open(out, "w") as f:
    rows = list(pool.map(compare, jobs))
    for row in rows:
        f.write(json.dumps(row) + "\n")
stat = collections.defaultdict(collections.Counter)
for row in rows:
    s = stat[row["kind"], row["profile"]]
    s["pairs"] += 1
    if "error" in row:
        s["no route" if row["error"][0] == row["error"][1] else "DIFFERENT ERROR"] += 1
        continue
    s["changed"] += row["changed"]
    if row["changed"]:
        d = row["trail_km"][1] - row["trail_km"][0]
        s["more trail" if d > 0.05 else "less trail" if d < -0.05 else "same trail length"] += 1
for (kind, profile), s in stat.items():
    print(extract, kind, profile, dict(s))
