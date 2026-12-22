"""List route relations with a semicolon in route or network, and count single values with outer whitespace.

usage: scan_relations.py <extract.osm.pbf>
"""
import collections, json, sys
import osmium

MODES = {"bicycle", "mtb", "foot", "hiking"}
stats = collections.Counter()
lists = []
for r in osmium.FileProcessor(sys.argv[1], osmium.osm.RELATION):
    if r.tags.get("type") != "route":
        continue
    stats["route relations"] += 1
    route, network = r.tags.get("route", ""), r.tags.get("network", "")
    modes = {t.strip() for t in route.split(";")} & MODES
    if modes:
        stats["with a cycling or walking mode"] += 1
        for v in (route, network):
            if ";" not in v and v != v.strip():
                stats["single value with outer whitespace"] += 1
    if ";" in route or ";" in network:
        stats["with a list"] += 1
        if modes:
            stats["with a list and a cycling or walking mode"] += 1
            lists.append([r.id, route, network, sum(m.type == "w" for m in r.members), r.tags.get("name", "")])
print(json.dumps(stats, indent=1))
for row in sorted(lists, key=lambda x: -x[3]):
    print(*row, sep="\t")
