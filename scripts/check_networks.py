"""Check the networks of every edge against the route relations and lcn=yes tags read directly from the extract.

usage: java ... DumpNetworks.java <graph> | check_networks.py <extract.osm.pbf>
"""
import collections, sys
import osmium

RANK = ["international", "national", "regional", "local", "missing"]  # best first
OWN = {"bicycle": ("bike", "cn"), "mtb": ("mtb", "cn"), "foot": ("foot", "wn"), "hiking": ("foot", "wn")}
LEVEL = {"i": 0, "n": 1, "r": 2, "l": 3}
expected = {"bike": {}, "mtb": {}, "foot": {}}
from_list = set()
for r in osmium.FileProcessor(sys.argv[1], osmium.osm.RELATION):
    if r.tags.get("type") != "route":
        continue
    route, network = r.tags.get("route", ""), r.tags.get("network", "").lower()
    nets = [t.strip() for t in network.split(";")]
    for mode in {t.strip() for t in route.split(";")} & OWN.keys():
        kind, suffix = OWN[mode]
        level = min([LEVEL[n[0]] for n in nets if len(n) == 3 and n[1:] == suffix and n[0] in LEVEL], default=3)
        for m in r.members:
            if m.type == "w":
                expected[kind][m.ref] = min(level, expected[kind].get(m.ref, 4))
                if ";" in route or ";" in network:
                    from_list.add(m.ref)
lcn = {w.id for w in osmium.FileProcessor(sys.argv[1], osmium.osm.WAY).with_filter(osmium.filter.KeyFilter("lcn")) if w.tags["lcn"] == "yes"}
for w in lcn:
    expected["bike"].setdefault(w, 3)

edges, wrong, on_lists = 0, collections.Counter(), 0
examples = []
for line in sys.stdin:
    way, *actual = line.rstrip("\n").split("\t")
    way = int(way)
    edges += 1
    on_lists += way in from_list
    want = [RANK[expected[k].get(way, 4)] for k in ("bike", "mtb", "foot")]
    if want != actual:
        wrong["on a way in a relation with a list" if way in from_list else "elsewhere"] += 1
        if len(examples) < 5:
            examples.append((way, want, actual))
print(f"{edges} edges, {on_lists} on ways in relations with lists, differences from the extract: {dict(wrong) or 0}")
for e in examples:
    print("  way %d expected %s, graph has %s" % e)
