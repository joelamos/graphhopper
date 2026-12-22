"""Check that every changed edge belongs to a way in a route relation with a list, and count the changes per relation.

usage: explain_changes.py <extract.osm.pbf> <changed-edges.tsv from CompareGraphs>
"""
import collections, sys
import osmium

MODES = {"bicycle", "mtb", "foot", "hiking"}
lists, info = collections.defaultdict(list), {}
for r in osmium.FileProcessor(sys.argv[1], osmium.osm.RELATION):
    route, network = r.tags.get("route", ""), r.tags.get("network", "")
    if r.tags.get("type") == "route" and (";" in route or ";" in network) and {t.strip() for t in route.split(";")} & MODES:
        info[r.id] = (route, network, r.tags.get("name", ""))
        for m in r.members:
            if m.type == "w":
                lists[m.ref].append(r.id)
edges, metres, unexplained, other_values = collections.Counter(), collections.Counter(), 0, 0
total = 0
for line in open(sys.argv[2]):
    way, length, *changes = line.rstrip("\n").split("\t")
    total += 1
    unexplained += int(way) not in lists
    other_values += any(not c.split("=")[0].endswith("_network") for c in changes)
    for r in lists[int(way)]:
        edges[r] += 1
        metres[r] += int(length)
print(f"{total} changed edges, {unexplained} not on a way in a relation with a list, {other_values} with a change outside the network values")
print(f"{len(edges)} of {len(info)} relations with a list changed at least one edge")
for r, n in edges.most_common():
    print(r, *info[r], f"{n} edges", f"{metres[r] / 1000:.1f} km", sep="\t")
