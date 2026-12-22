"""Count the way members of route relations: OSMParsers#handleRelationTags runs once for each of them.

usage: count_members.py <extract.osm.pbf>
"""
import collections, sys
import osmium

MODES = {"bicycle", "mtb", "foot", "hiking"}
n = collections.Counter()
for r in osmium.FileProcessor(sys.argv[1], osmium.osm.RELATION):
    if r.tags.get("type") == "route":
        route, network = r.tags.get("route", ""), r.tags.get("network", "")
        ways = sum(m.type == "w" for m in r.members)
        n["all route relations"] += ways
        if {t.strip() for t in route.split(";")} & MODES:
            n["with a cycling or walking mode"] += ways
            n["with a cycling or walking mode and a list"] += ways * (";" in route or ";" in network)
print("way members of route relations:", dict(n))
