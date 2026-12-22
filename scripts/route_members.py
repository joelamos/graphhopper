"""Print route, network and the number of way members of every type=route relation: route_members.py extract"""
import sys

import osmium

for r in osmium.FileProcessor(sys.argv[1], osmium.osm.RELATION):
    if r.tags.get("type") == "route":
        print(r.tags.get("route", ""), r.tags.get("network", ""), sum(m.type == "w" for m in r.members), sep="\t")
