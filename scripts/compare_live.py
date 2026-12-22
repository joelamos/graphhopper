"""Compare the public openrouteservice with both local versions, for the same requests.

usage: compare_live.py live-folder results-folder > live.md

A route of the public service can differ for reasons that have nothing to do with the patch, such as the age of its map
data. The upstream build tells them apart: it has the same map data as the patched one.
"""
import math
import sys
from collections import Counter

from routes_io import load, public

live_folder, results = sys.argv[1:3]


def same(x, y):
    return x.get("error") == y.get("error") and x.get("geometry") == y.get("geometry")


def shared(x, y):  # share of the length of x that y uses too
    line, other = ([tuple(round(c, 5) for c in p) for p in r["geometry"]] for r in (x, y))
    other = {frozenset(pair) for pair in zip(other, other[1:])}
    length = {True: 0.0, False: 0.0}
    for a, b in zip(line, line[1:]):
        length[frozenset((a, b)) in other] += math.hypot((b[0] - a[0]) * math.cos(math.radians(a[1])), b[1] - a[1])
    total = sum(length.values())
    return length[True] / total if total else 1.0


COLUMNS = ("requests", "no route from either", "a route from only one", "a route from both", "the same route", "at least 95% shared")
print("Public service and upstream build:\n")
print(f"| extract | profile | options | map data of the public service | {' | '.join(COLUMNS)} | patched ≠ upstream |")
print("| --- | --- | --- | --- |" + " ---: |" * (len(COLUMNS) + 1))
total = Counter()
different = []
for region in ("germany", "utah"):
    table = {}
    for live, answers, folder in public(live_folder, results, region):
        upstream, patched = ({(r["variant"], r["id"]): r for r in load(f"{folder}/routes-{name}.json.gz")["routes"]} for name in ("upstream", "patched"))
        for (variant, trip), r in answers.items():
            u, p = upstream[variant, trip], patched[variant, trip]
            n = table.setdefault((live["profile"], variant, live["engine"].get("osm_date", "")[:10]), Counter())
            n["requests"] += 1
            routes = ("error" not in r) + ("error" not in u)
            n[("no route from either", "a route from only one", "a route from both")[routes]] += 1
            if routes == 2:
                n["the same route"] += same(r, u)
                n["at least 95% shared"] += shared(r, u) >= 0.95
            if not same(u, p):
                n["patch"] += 1
                different.append((region, live["profile"], variant, trip, r, u, p))
    for (profile, variant, date), n in table.items():
        print(f"| {region} | {profile} | {variant} | {date} | {' | '.join(str(n[c]) for c in COLUMNS)} | {n['patch']} |")
        total += n
print(f"| **total** | | | | {' | '.join(str(total[c]) for c in COLUMNS)} | {total['patch']} |")
print("\nRoutes that the patch changes:\n")
print("| extract | profile | options | trip | public = upstream | public route shared with upstream | with patched |\n| --- | --- | --- | ---: | --- | ---: | ---: |")
for region, profile, variant, trip, r, u, p in different:
    print(f"| {region} | {profile} | {variant} | {trip} | {'yes' if same(r, u) else 'no'} | {shared(r, u):.0%} | {shared(r, p):.0%} |")
