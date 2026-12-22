"""Compare the public openrouteservice with both local versions, for the same requests.

usage: compare_live.py live-folder results-folder > live.md

A route of the public service can differ for reasons that have nothing to do with the patch, such as the age of its map
data. The upstream build tells them apart: it has the same map data as the patched one.
"""
import gzip
import json
import math
import sys
from collections import Counter
from pathlib import Path

live_folder, results = map(Path, sys.argv[1:3])


def load(path):
    with gzip.open(path, "rt") as f:
        return json.load(f)


def same(x, y):
    return x.get("error") == y.get("error") and x.get("geometry") == y.get("geometry")


def shared(x, y):  # share of the length of x that y uses too
    if "error" in x or "error" in y:
        return float(same(x, y))
    line, other = ([tuple(round(c, 5) for c in p) for p in r["geometry"]] for r in (x, y))
    other = {frozenset(pair) for pair in zip(other, other[1:])}
    length = {True: 0.0, False: 0.0}
    for a, b in zip(line, line[1:]):
        length[frozenset((a, b)) in other] += math.hypot((b[0] - a[0]) * math.cos(math.radians(a[1])), b[1] - a[1])
    total = sum(length.values())
    return length[True] / total if total else 1.0


print("| extract | profile | options | map data of the public service | routes | public = upstream | at least 95% shared | "
      "public ≠ upstream, patched = upstream | patched ≠ upstream |")
print("| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |")
total = Counter()
different = []
for path in sorted(live_folder.glob("*.json.gz")):
    live = load(path)
    region = "utah" if path.name.startswith("utah") else "germany"
    folder = results / f"result-{region}-{live['profile']}-compare"
    if not (folder / "routes-patched.json.gz").exists():
        continue
    local = [{(r["variant"], r["id"]): r for r in load(folder / f"routes-{name}.json.gz")["routes"]} for name in ("upstream", "patched")]
    if path.name.startswith("germany-foot-hiking"):  # its "fastest" routes are in a file of their own
        live["routes"] = [r for r in live["routes"] if r["variant"] != "fastest"]
    for variant in dict.fromkeys(r["variant"] for r in live["routes"]):
        n = Counter()
        for r in live["routes"]:
            if r["variant"] != variant or (variant, r["id"]) not in local[0]:
                continue
            upstream, patched = (x[variant, r["id"]] for x in local)
            n["routes"] += 1
            n["same"] += same(r, upstream)
            n["close"] += shared(r, upstream) >= 0.95
            n["not the patch"] += not same(r, upstream) and same(upstream, patched)
            n["patch"] += not same(upstream, patched)
            if not same(upstream, patched):
                different.append((region, live["profile"], variant, r["id"], same(r, upstream), shared(r, upstream), shared(r, patched)))
        total += n
        print(f"| {region} | {live['profile']} | {variant} | {live['engine'].get('osm_date', '')[:10]} | {n['routes']} | {n['same']} | "
              f"{n['close']} | {n['not the patch']} | {n['patch']} |")
print(f"| **total** | | | | {total['routes']} | {total['same']} | {total['close']} | {total['not the patch']} | {total['patch']} |")
print("\nRoutes that the patch changes:\n")
print("| extract | profile | options | trip | public = upstream | public route shared with upstream | with patched |\n| --- | --- | --- | ---: | --- | ---: | ---: |")
for region, profile, variant, trip, equal, a, b in different:
    print(f"| {region} | {profile} | {variant} | {trip} | {'yes' if equal else 'no'} | {a:.0%} | {b:.0%} |")
