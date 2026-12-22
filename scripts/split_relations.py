"""Rewrite an extract so that every route relation with a list becomes the equivalent separate relations.

One relation per value of route, each with the networks that belong to that mode. A mode with several networks
gets one relation per network, and a mode without a network of its own gets no network tag. Everything else,
including the members, is copied unchanged.

usage: split_relations.py in.osm.pbf out.osm.pbf
"""
import sys

import osmium

NETWORKS = {
    "bicycle": {"icn", "ncn", "rcn", "lcn", "mtb", "deprecated"},
    "mtb": {"icn", "ncn", "rcn", "lcn", "mtb"},
    "foot": {"iwn", "nwn", "rwn", "lwn"},
    "hiking": {"iwn", "nwn", "rwn", "lwn"},
}


def values(text):
    return list(dict.fromkeys(v.strip() for v in text.split(";") if v.strip()))


next_id = 10_000_000_000
split = made = 0
with osmium.SimpleWriter(sys.argv[2]) as writer:
    # nodes and ways go straight to the writer without passing through Python
    relations = osmium.FileProcessor(sys.argv[1]).with_filter(osmium.filter.EntityFilter(osmium.osm.RELATION)) \
        .handler_for_filtered(writer)
    for obj in relations:
        tags = obj.tags
        if tags.get("type") != "route" or ";" not in tags.get("route", "") + tags.get("network", ""):
            writer.add(obj)
            continue
        split += 1
        for route in values(tags.get("route", "")):
            own = [n for n in values(tags.get("network", "")) if n.lower() in NETWORKS.get(route, ())]
            for network in own or [None]:
                new_tags = {t.k: t.v for t in tags if t.k not in ("route", "network")}
                new_tags["route"] = route
                if network:
                    new_tags["network"] = network
                writer.add(obj.replace(id=next_id, tags=new_tags))
                next_id += 1
                made += 1
print(f"replaced {split} relations with {made}")
