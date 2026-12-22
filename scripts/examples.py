"""Rank the routes that changed by how much more of them follows a trail whose relation has lists, and count them.

usage: examples.py extract trips.json variant result-folder...
"""
import gzip
import json
import math
import sys
from collections import defaultdict
from pathlib import Path

import osmium

extract, trips_file, variant = sys.argv[1:4]
data = json.load(open(trips_file))
trips = {t["id"]: t for t in data["trips"]}
trails = defaultdict(set)
for k, r in data["relations"].items():
    for w in r["ways"]:
        trails[w].add(k)
segments = defaultdict(set)
for w in osmium.FileProcessor(extract, osmium.osm.NODE | osmium.osm.WAY).with_locations("sparse_mem_array") \
        .with_filter(osmium.filter.EntityFilter(osmium.osm.WAY)).with_filter(osmium.filter.IdFilter(set(trails))):
    line = [(round(n.lon, 5), round(n.lat, 5)) for n in w.nodes if n.location.valid()]
    for pair in zip(line, line[1:]):
        segments[frozenset(pair)] |= trails[w.id]


def split(route):  # km on any of the trails, and on each
    line = [tuple(round(c, 5) for c in p) for p in route["geometry"]]
    on, each = 0, defaultdict(float)
    for a, b in zip(line, line[1:]):
        d = 111.2 * math.hypot((b[0] - a[0]) * math.cos(math.radians(a[1])), b[1] - a[1])
        found = segments.get(frozenset((a, b)), ())
        on += d * bool(found)
        for k in found:
            each[k] += d
    return on, each


print("profile\ttrip\tkind\tkm before\tkm after\tkm on trails before\tafter\ttrail that gained most")
rows = []
for folder in sys.argv[4:]:
    runs = []
    for name in ("upstream", "patched"):
        with gzip.open(Path(folder) / f"routes-{name}.json.gz", "rt") as f:
            content = json.load(f)
        runs.append({r["id"]: r for r in content["routes"] if r["variant"] == variant and "error" not in r})
    for i, a in runs[0].items():
        b = runs[1].get(i)
        if not b or a["geometry"] == b["geometry"]:
            continue
        (on_a, each_a), (on_b, each_b) = split(a), split(b)
        best = max(each_b, key=lambda k: each_b[k] - each_a[k], default=None)
        rows.append((1000 * (on_b / b["distance"] - on_a / a["distance"]), content["profile"], i, trips[i]["kind"], a["distance"] / 1000,
                     b["distance"] / 1000, on_a, on_b, best and f"{best} {data['relations'][best]['name']}"))
for _, profile, i, kind, a, b, on_a, on_b, best in sorted(rows, key=lambda r: -r[0]):
    print(f"{profile}\t{i}\t{kind}\t{a:.1f}\t{b:.1f}\t{on_a:.1f}\t{on_b:.1f}\t{best}")
print()
for profile in dict.fromkeys(r[1] for r in rows):
    gains = [r[0] for r in rows if r[1] == profile]
    print(f"{profile}: {len(gains)} {variant} routes changed, a larger share on the trails in {sum(g > 0.005 for g in gains)}, "
          f"a smaller one in {sum(g < -0.005 for g in gains)}")
