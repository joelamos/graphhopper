"""Pick start and end points for the route comparison and write them as JSON.

trail:  for every relation with a list, its two farthest member nodes, and random pairs of points up to 600 m
        off the trail, so that a route can use the trail or avoid it
medium: random pairs of streets in the extract, 15 to 80 km apart
long:   the same, 80 to 300 km apart

usage: trips.py extract out.json [trail pairs per relation] [medium] [long]
"""
import json
import math
import random
import sys

import osmium

extract, out = sys.argv[1:3]
per_relation, medium, long = map(int, sys.argv[3:] or (6, 200, 20))
rng = random.Random(735)


def metres(a, b):
    x = math.radians(b[0] - a[0]) * math.cos(math.radians((a[1] + b[1]) / 2))
    return 6371000 * math.hypot(x, math.radians(b[1] - a[1]))


relations, ways_wanted = {}, set()
for r in osmium.FileProcessor(extract, osmium.osm.RELATION):
    t = r.tags
    if t.get("type") == "route" and ";" in t.get("route", "") + t.get("network", ""):
        ways = [m.ref for m in r.members if m.type == "w"]
        relations[r.id] = {"name": t.get("name", ""), "route": t.get("route", ""), "network": t.get("network", ""), "ways": ways}
        ways_wanted.update(ways)

way_nodes, streets = {}, []
for w in osmium.FileProcessor(extract, osmium.osm.WAY).with_filter(osmium.filter.IdFilter(ways_wanted)):
    way_nodes[w.id] = [n.ref for n in w.nodes]
tags = osmium.filter.TagFilter(*(("highway", v) for v in ("residential", "tertiary", "unclassified")))
for w in osmium.FileProcessor(extract, osmium.osm.WAY).with_filter(tags):
    if w.id % 199 == 0:
        streets.append(w.nodes[0].ref)
rng.shuffle(streets)
streets = streets[:20000]
location = {}
nodes_wanted = {n for nodes in way_nodes.values() for n in nodes} | set(streets)
for n in osmium.FileProcessor(extract, osmium.osm.NODE).with_filter(osmium.filter.IdFilter(nodes_wanted)):
    location[n.id] = (n.location.lon, n.location.lat)

trips = []
for rid, r in sorted(relations.items()):
    points = [location[n] for w in r["ways"] for n in way_nodes.get(w, []) if n in location]
    if len(points) < 2:
        continue
    a = max(points, key=lambda p: metres(points[0], p))
    b = max(points, key=lambda p: metres(a, p))
    pairs = [(a, b)]
    for _ in range(per_relation):
        pair = []
        for lon, lat in rng.sample(points, 2):
            d, angle = rng.uniform(0, 600), rng.uniform(0, 2 * math.pi)
            pair.append((lon + math.degrees(d * math.sin(angle) / 6371000 / math.cos(math.radians(lat))),
                         lat + math.degrees(d * math.cos(angle) / 6371000)))
        pairs.append(tuple(pair))
    trips += [{"kind": "trail", "relation": rid, "points": [p, q]} for p, q in pairs if 200 < metres(p, q) < 100000]
places = [location[n] for n in streets if n in location]
for kind, wanted, low, high in (("medium", medium, 15000, 80000), ("long", long, 80000, 300000)):
    while wanted:
        p, q = rng.sample(places, 2)
        if low < metres(p, q) < high:
            trips.append({"kind": kind, "points": [p, q]})
            wanted -= 1
for i, t in enumerate(trips):
    t["id"] = i
    t["points"] = [[round(c, 6) for c in p] for p in t["points"]]
json.dump({"relations": relations, "trips": trips}, open(out, "w"))
print(len(relations), "relations,", {k: sum(t["kind"] == k for t in trips) for k in ("trail", "medium", "long")})
