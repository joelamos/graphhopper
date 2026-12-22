"""Rewrite an extract so that every route relation with a list becomes the equivalent separate relations.

Each cycling or walking mode gets one relation per network of its own kind, or one relation without a network when the
list has none. The original relation is dropped. The new IDs are made up, so never upload the result.

usage: split_relations.py <in.osm.pbf> <out.osm.pbf>
"""
import sys
import osmium

OWN = {"bicycle": "lcn rcn ncn icn", "mtb": "lcn rcn ncn icn", "foot": "lwn rwn nwn iwn", "hiking": "lwn rwn nwn iwn"}
added = []


def tokens(value):
    return list(dict.fromkeys(t.strip() for t in value.split(";") if t.strip()))


with osmium.SimpleWriter(sys.argv[2], overwrite=True) as writer:
    next_id, replaced = 90_000_000_000, 0
    for obj in osmium.FileProcessor(sys.argv[1]):
        if obj.is_relation() and obj.tags.get("type") == "route":
            route, network = obj.tags.get("route", ""), obj.tags.get("network", "")
            modes = [t for t in tokens(route) if t in OWN]
            if modes and (";" in route or ";" in network):
                replaced += 1
                members = [(m.type, m.ref, m.role) for m in obj.members]
                for mode in modes:
                    own = [n for n in tokens(network.lower()) if n in OWN[mode].split()]
                    for n in own or [None]:
                        tags = {"type": "route", "route": mode}
                        if n:
                            tags["network"] = n
                        added.append(osmium.osm.mutable.Relation(id=next_id, version=1, tags=tags, members=members))
                        next_id += 1
                continue
        writer.add(obj)
    for r in added:
        writer.add_relation(r)
print(f"replaced {replaced} relations with {len(added)}")
