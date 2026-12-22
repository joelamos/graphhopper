"""List the routes of the public openrouteservice that leave the area of the extract, which ends at a border.

usage: outside_extract.py outline.poly live-folder results-folder region live-differences.tsv

The outline is the one that Geofabrik cuts the extract with, such as https://download.geofabrik.de/europe/germany.poly.
"""
import csv
import sys

from matplotlib.path import Path as Outline

from routes_io import public

outline, live_folder, results, region, differences = sys.argv[1:6]
rings, ring = [], None
for line in open(outline).read().splitlines()[1:]:
    values = line.split()
    if values == ["END"]:
        if ring:
            rings.append((hole, Outline(ring)))
        ring = None
    elif len(values) == 1:
        hole, ring = values[0].startswith("!"), []
    elif values:
        ring.append(tuple(map(float, values)))


def outside(points):
    inside = [False] * len(points)
    for hole, area in rings:
        inside = [(i and not x) if hole else (i or x) for i, x in zip(inside, area.contains_points(points))]
    return inside.count(False)


with open(differences) as f:
    rows = csv.DictReader((line for line in f if "\t" in line), delimiter="\t")
    found = {(r["profile"], r["options"], int(r["trip"])): r["edited since then where the routes differ"] for r in rows}
print("profile\toptions\ttrip\tpoints of the public route\toutside the extract\tedited where it differs from the upstream build")
for live, answers, _ in public(live_folder, results, region):
    for (variant, trip), r in answers.items():
        count = outside(r["geometry"]) if "geometry" in r else 0
        if count:
            print(f"{live['profile']}\t{variant}\t{trip}\t{len(r['geometry'])}\t{count}\t{found.get((live['profile'], variant, trip), 'the same route')}")
