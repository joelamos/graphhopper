"""Look for the reason why routes of the public openrouteservice differ from the upstream build with the same request.

For every such route: where the two leave each other, and whether a way, node or relation there was edited after the
date of the public service's map data.

usage: explain_live.py extract live-folder results-folder region
"""
import gzip
import json
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

import osmium

extract, live_folder, results, region = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]), sys.argv[4]


def load(path):
    with gzip.open(path, "rt") as f:
        return json.load(f)


def pairs(route):
    line = [tuple(round(c, 5) for c in p) for p in route.get("geometry", [])]
    return {frozenset(p) for p in zip(line, line[1:])}


cases = []
for path in sorted(live_folder.glob(f"{region}-*.json.gz")):
    live = load(path)
    folder = results / f"result-{region}-{live['profile']}-compare"
    if not (folder / "routes-upstream.json.gz").exists():
        continue
    upstream = {(r["variant"], r["id"]): r for r in load(folder / "routes-upstream.json.gz")["routes"]}
    date = datetime.fromisoformat(live["engine"]["osm_date"].replace("Z", "+00:00"))
    for r in live["routes"]:
        u = upstream.get((r["variant"], r["id"]))
        if u and (r.get("error"), r.get("geometry")) != (u.get("error"), u.get("geometry")):
            cases.append((live["profile"], r["variant"], r["id"], date, r, u, pairs(r) ^ pairs(u)))
wanted = defaultdict(list)
points = defaultdict(list)
for i, c in enumerate(cases):
    for pair in c[6]:
        wanted[pair].append(i)
        for point in pair:
            points[point].append(i)
edited = defaultdict(set)
first = min(c[3] for c in cases)
new_nodes = {}
members = defaultdict(set)  # way -> routes that use it only on one side
for o in osmium.FileProcessor(extract, osmium.osm.NODE | osmium.osm.WAY | osmium.osm.RELATION).with_locations():
    if o.is_node():
        if o.timestamp > first:
            key = (round(o.lon, 5), round(o.lat, 5))
            if key in points:
                new_nodes[key] = max(o.timestamp, new_nodes.get(key, o.timestamp))
        continue
    if o.is_relation():
        if o.timestamp > first and o.tags.get("type") in ("route", "restriction"):
            for i in {i for m in o.members if m.type == "w" for i in members.get(m.ref, ())}:
                if o.timestamp > cases[i][3]:
                    edited[i].add(f"r{o.id}")
        continue
    if "highway" not in o.tags:
        continue
    line = [(round(n.lon, 5), round(n.lat, 5)) for n in o.nodes if n.location.valid()]
    for pair in zip(line, line[1:]):
        for i in wanted.get(frozenset(pair), ()):
            members[o.id].add(i)
            if o.timestamp > cases[i][3]:
                edited[i].add(f"w{o.id}")
for key, when in new_nodes.items():
    for i in points[key]:
        if when > cases[i][3]:
            edited[i].add("node")
total = Counter()
print("profile\toptions\ttrip\tmap data of the public service\tpublic km\tupstream km\tpublic error\tupstream error\tedited since then where the routes differ")
for i, (profile, variant, trip, date, r, u, _) in enumerate(cases):
    ways, relations = (sum(x.startswith(kind) for x in edited[i]) for kind in ("w", "r"))
    reason = " and ".join(t for t in (ways and f"{ways} ways", relations and f"{relations} relations", "node" in edited[i] and "nodes") if t) or "nothing"
    total["an edit" if edited[i] else "nothing"] += 1
    print(f"{profile}\t{variant}\t{trip}\t{date:%Y-%m-%d}\t{r.get('distance', 0) / 1000:.1f}\t{u.get('distance', 0) / 1000:.1f}\t"
          f"{r.get('error', '')}\t{u.get('error', '')}\t{reason}")
print(dict(total))
