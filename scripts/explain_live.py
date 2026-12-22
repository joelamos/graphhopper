"""Look for the reason why routes of the public openrouteservice differ from the upstream build with the same request.

For every such route: where the two leave each other, and whether a way, node or relation there was edited after the
date of the public service's map data, or the public route follows a line that isn't on any way now.

usage: explain_live.py extract live-folder results-folder region
"""
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

import osmium

from routes_io import load

extract, live_folder, results, region = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]), sys.argv[4]
TOLERANCE = 6e-7  # degrees: openrouteservice stores and prints coordinates less exactly than OpenStreetMap


def pairs(route, ends=True):  # the ends of a route are usually between two nodes of a way
    line = [tuple(round(c, 5) for c in p) for p in route.get("geometry", [])]
    line = line if ends else line[1:-1]
    return {frozenset(p) for p in zip(line, line[1:]) if p[0] != p[1]}


def keys(location):  # the rounded coordinates that this node can have in a route
    lon, lat = location.lon, location.lat
    return {(round(lon + dx, 5), round(lat + dy, 5)) for dx in (-TOLERANCE, TOLERANCE) for dy in (-TOLERANCE, TOLERANCE)}


def cell(lon, lat):
    return int(lon * 1000), int(lat * 1000)


cases, gone = [], []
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
            cases.append((live["profile"], r["variant"], r["id"], date, r, u))
            gone.append(pairs(r, ends=False) - pairs(u))
wanted = defaultdict(lambda: defaultdict(set))  # point -> the points before and after it -> routes
for i, c in enumerate(cases):
    for a, b in map(tuple, pairs(c[4]) ^ pairs(c[5])):
        wanted[a][b].add(i)
        wanted[b][a].add(i)
cells = {cell(lon + dx, lat + dy) for lon, lat in wanted for dx in (-1e-5, 1e-5) for dy in (-1e-5, 1e-5)}  # to skip most nodes quickly
first = min(c[3] for c in cases)
edited = defaultdict(set)
members = defaultdict(set)  # way -> routes that use it only on one side
for o in osmium.FileProcessor(extract, osmium.osm.NODE | osmium.osm.WAY | osmium.osm.RELATION).with_locations("sparse_mem_array"):
    if o.is_node():
        if o.timestamp > first and cell(o.lon, o.lat) in cells:
            for i in {i for key in keys(o.location) if key in wanted for routes in wanted[key].values() for i in routes}:
                if o.timestamp > cases[i][3]:
                    edited[i].add("node")
    elif o.is_relation():
        if o.timestamp > first and o.tags.get("type") in ("route", "restriction"):
            for i in {i for m in o.members if m.type == "w" for i in members.get(m.ref, ())}:
                if o.timestamp > cases[i][3]:
                    edited[i].add(f"r{o.id}")
    elif any(k in o.tags for k in ("highway", "route", "railway", "man_made")):  # everything openrouteservice can use
        line = {key for n in o.nodes if n.location.valid() and cell(n.lon, n.lat) in cells for key in keys(n.location) if key in wanted}
        for a in line:
            for b in wanted[a].keys() & line:  # not always neighbours on the way, because openrouteservice simplifies lines
                for i in wanted[a][b]:
                    gone[i].discard(frozenset((a, b)))
                    members[o.id].add(i)
        for i in members.get(o.id, ()):
            if o.timestamp > cases[i][3]:
                edited[i].add(f"w{o.id}")
total = Counter()
print("profile\toptions\ttrip\tmap data of the public service\tpublic km\tupstream km\tpublic error\tupstream error\tedited since then where the routes differ")
for i, (profile, variant, trip, date, r, u) in enumerate(cases):
    ways, relations = (sum(x.startswith(kind) for x in edited[i]) for kind in ("w", "r"))
    reason = ", ".join(t for t in (ways and f"{ways} ways", relations and f"{relations} relations", "node" in edited[i] and "nodes",
                                   gone[i] and f"{len(gone[i])} segments that no way has now") if t) or "nothing"
    total["nothing" if reason == "nothing" else "an edit"] += 1
    print(f"{profile}\t{variant}\t{trip}\t{date:%Y-%m-%d}\t{r.get('distance', 0) / 1000:.1f}\t{u.get('distance', 0) / 1000:.1f}\t"
          f"{r.get('error', '')}\t{u.get('error', '')}\t{reason}")
print(dict(total))
