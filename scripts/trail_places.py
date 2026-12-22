"""For every route relation with a list, collect its geometry and the named places near it.

usage: trail_places.py <extract.osm.pbf> <trails-x.json> [max distance in m, default 500]

Also writes every named place to everywhere-x.json.
"""
import json, math, sys
import osmium

MODES = {"bicycle", "mtb", "foot", "hiking"}
PLACE_KEYS = ("place", "amenity", "tourism", "leisure", "shop", "railway", "highway", "public_transport", "information")
pbf, out, limit = sys.argv[1], sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 500

relations, members = [], {}
for r in osmium.FileProcessor(pbf, osmium.osm.RELATION):
    route, network = r.tags.get("route", ""), r.tags.get("network", "")
    if r.tags.get("type") == "route" and (";" in route or ";" in network) and {t.strip() for t in route.split(";")} & MODES:
        ways = [m.ref for m in r.members if m.type == "w"]
        relations.append({"id": r.id, "name": r.tags.get("name", ""), "route": route, "network": network, "ways": ways})
        for w in ways:
            members[w] = None
for w in osmium.FileProcessor(pbf, osmium.osm.WAY).with_filter(osmium.filter.IdFilter(members)):
    members[w.id] = [n.ref for n in w.nodes]
needed = {n for nodes in members.values() if nodes for n in nodes}
coords, places = {}, []
for n in osmium.FileProcessor(pbf, osmium.osm.NODE):
    if n.id in needed:
        coords[n.id] = (n.location.lon, n.location.lat)
    if "name" in n.tags and any(k in n.tags for k in PLACE_KEYS):
        kind = next(k + "=" + n.tags[k] for k in PLACE_KEYS if k in n.tags)
        places.append((n.location.lon, n.location.lat, n.tags["name"], kind))

CELL = 0.01
grid = {}
for i, (lon, lat, *_) in enumerate(places):
    grid.setdefault((int(lon // CELL), int(lat // CELL)), []).append(i)
for r in relations:
    r["lines"] = [[coords[n] for n in members[w] if n in coords] for w in r["ways"] if members[w]]
    near = {}
    for line in r["lines"]:
        for lon, lat in line:
            kx = math.cos(math.radians(lat)) * 111320
            cx, cy = int(lon // CELL), int(lat // CELL)
            for x in range(cx - 1, cx + 2):
                for y in range(cy - 1, cy + 2):
                    for i in grid.get((x, y), ()):
                        d = math.hypot((places[i][0] - lon) * kx, (places[i][1] - lat) * 110574)
                        if d <= limit and d < near.get(i, 1e9):
                            near[i] = d
    r["places"] = [[*places[i], round(d)] for i, d in near.items()]
json.dump(relations, open(out, "w"))
json.dump(places, open(out.replace("trails", "everywhere"), "w"))
print(len(relations), "relations,", sum(len(r["places"]) for r in relations), "places")
