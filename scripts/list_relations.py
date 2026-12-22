"""List the route relations in an extract that have a semicolon or stray whitespace in route or network.

usage: list_relations.py extract.osm.pbf
"""
import sys

import osmium

total = singles = padded = 0
rows = []
for relation in osmium.FileProcessor(sys.argv[1], osmium.osm.RELATION):
    tags = relation.tags
    if tags.get("type") != "route":
        continue
    total += 1
    route, network = tags.get("route", ""), tags.get("network", "")
    ways = sum(1 for m in relation.members if m.type == "w")
    if ";" in route or ";" in network:
        rows.append((relation.id, route, network, ways, tags.get("name", "")))
    else:
        singles += 1
        padded += route != route.strip() or network != network.strip()

print(f"{total} route relations, {len(rows)} with a list, {singles} without, "
      f"{padded} of those with leading or trailing whitespace")
print("relation\troute\tnetwork\tway members\tname")
for row in sorted(rows):
    print(*row, sep="\t")
