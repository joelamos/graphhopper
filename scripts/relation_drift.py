"""How two relations of the same trail have drifted apart.

Compares when each way joined the relations, and lists the parts of the trail that are open to walking and cycling but
are only in one of them. Sidewalks, crossings and roads are left out, because there the two routes can differ on purpose.

for r in 1541998 15062447; do for f in full history; do
  curl -so $r-$f.json https://api.openstreetmap.org/api/0.6/relation/$r/$f.json; done; done
usage: relation_drift.py <bicycle relation> <foot relation>
"""
import json, math, sys

ids = sys.argv[1:3]
history = {r: json.load(open(f"{r}-history.json"))["elements"] for r in ids}
nodes, ways = {}, {}
for r in ids:
    for e in json.load(open(f"{r}-full.json"))["elements"]:
        if e["type"] == "node":
            nodes[e["id"]] = (e["lon"], e["lat"])
        elif e["type"] == "way":
            ways[e["id"]] = e
k = math.cos(math.radians(next(iter(nodes.values()))[1])) * 111320
line = lambda w: [(nodes[n][0] * k, nodes[n][1] * 110574) for n in ways[w]["nodes"]]
length = lambda w: sum(math.dist(a, b) for a, b in zip(line(w), line(w)[1:]))
members = lambda version: {m["ref"] for m in version.get("members", []) if m["type"] == "way"}


def distance(p, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = max(0, min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / ((dx * dx + dy * dy) or 1)))
    return math.dist(p, (a[0] + t * dx, a[1] + t * dy))


def shared_trail(tags):
    return (tags["highway"] in ("footway", "cycleway", "path", "track") and tags.get("footway") not in ("sidewalk", "crossing")
            and tags.get("foot") in ("yes", "designated") and (tags["highway"] == "cycleway" or tags.get("bicycle") in ("yes", "designated")))


created = history[ids[1]][0]
before = [v for v in history[ids[0]] if v["timestamp"] <= created["timestamp"]]
print(f"{ids[1]} was created on {created['timestamp'][:10]} with {len(members(created))} ways,",
      "the same as" if members(created) == members(before[-1]) else "different from", ids[0])
print(f"{ids[0]} had route={before[-2]['tags']['route']} until then, and route={before[-1]['tags']['route']} from then on")
for r, other in (ids, ids[::-1]):
    now, there = members(history[r][-1]), members(history[other][-1])
    segments = [s for w in there for s in zip(line(w), line(w)[1:])]
    print(f"{r} version {history[r][-1]['version']} of {history[r][-1]['timestamp'][:10]}: {len(now)} ways, {len(now - there)} not in {other}")
    for w in sorted(now - there, key=length, reverse=True):
        away = sorted(min(distance(p, a, b) for a, b in segments) for p in line(w))
        if shared_trail(ways[w]["tags"]) and away[len(away) // 2] > 100:
            joined = next(v["timestamp"][:10] for v in history[r] if w in members(v))
            print(f"  shared trail missing from {other}: way {w}, {length(w):.0f} m, in {r} since {joined},",
                  "never" if not any(w in members(v) for v in history[other]) else "earlier", f"in {other}, median distance of its nodes from {other}: {away[len(away) // 2]:.0f} m")
