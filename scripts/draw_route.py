"""Draw one route before and after the patch, on a map made from the extract.

usage: draw_route.py extract trips.json routes-upstream.json.gz routes-patched.json.gz trip-id variant out.png [title]
"""
import gzip
import json
import math
import sys

import matplotlib
import osmium

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection, PolyCollection

extract, trips, upstream, patched, trip_id, variant, out = sys.argv[1:8]
title = sys.argv[8] if len(sys.argv) > 8 else ""
data = json.load(open(trips))
trip = next(t for t in data["trips"] if t["id"] == int(trip_id))


def route(path):
    with gzip.open(path, "rt") as f:
        return next(r for r in json.load(f)["routes"] if r["id"] == trip["id"] and r["variant"] == variant)


routes = [route(upstream), route(patched)]
points = [p for r in routes for p in r["geometry"]] + trip["points"]
lon0, lon1 = min(p[0] for p in points), max(p[0] for p in points)
lat0, lat1 = min(p[1] for p in points), max(p[1] for p in points)
stretch = 1 / math.cos(math.radians((lat0 + lat1) / 2))
half = max((lon1 - lon0) / stretch, lat1 - lat0) * 0.56 + 0.0008  # a square map with a margin
lon, lat = (lon0 + lon1) / 2, (lat0 + lat1) / 2
box = osmium.osm.Box(lon - half * stretch, lat - half, lon + half * stretch, lat + half)

wide = {"motorway", "trunk", "primary", "secondary"}
middle = {"tertiary", "unclassified", "residential", "living_street", "motorway_link", "trunk_link", "primary_link", "secondary_link"}
roads, streets, paths, trail, water, streams, green = [], [], [], [], [], [], []
members = {w for r in data["relations"].values() for w in r["ways"]}
labels = {}
for w in osmium.FileProcessor(extract, osmium.osm.NODE | osmium.osm.WAY).with_locations().with_filter(osmium.filter.EntityFilter(osmium.osm.WAY)) \
        .with_filter(osmium.filter.KeyFilter("highway", "waterway", "natural", "leisure", "landuse")):
    line = [(n.lon, n.lat) for n in w.nodes if n.location.valid()]
    if len(line) < 2 or not any(box.contains(osmium.osm.Location(*p)) for p in line):
        continue
    t = w.tags
    if "highway" in t:
        (roads if t["highway"] in wide else streets if t["highway"] in middle else paths).append(line)
        if w.id in members:
            trail.append(line)
        if t["highway"] in wide | {"tertiary", "residential", "unclassified"} and "name" in t:
            inside = [p for p in line if box.contains(osmium.osm.Location(*p))]
            if len(inside) > len(labels.get(t["name"], ())):
                labels[t["name"]] = inside
    elif t.get("natural") == "water" and line[0] == line[-1]:
        water.append(line)
    elif "waterway" in t:
        streams.append(line)
    elif (t.get("leisure") in ("park", "nature_reserve", "golf_course") or t.get("landuse") in ("forest", "grass", "meadow")
          or t.get("natural") == "wood") and line[0] == line[-1]:
        green.append(line)

fig, axes = plt.subplots(1, 2, figsize=(14, 7.9), facecolor="white")
for ax, r, name, colour in zip(axes, routes, ("Before", "After"), ("#c2410c", "#1d4ed8")):
    ax.set_facecolor("#f6f4ef")
    ax.add_collection(PolyCollection(green, facecolors="#dfead6", edgecolors="none", zorder=1))
    ax.add_collection(PolyCollection(water, facecolors="#b9d6e8", edgecolors="none", zorder=1))
    for lines, c, width, style in ((streams, "#b9d6e8", 1.2, "-"), (paths, "#b5ab9b", 0.8, (0, (3, 2))), (streets, "#cfc9bf", 1.6, "-"),
                                   (roads, "#b3aca0", 3, "-"), (trail, "#86c98b", 7, "-")):
        ax.add_collection(LineCollection(lines, colors=c, linewidths=width, linestyles=style, capstyle="round", zorder=1))
    xs, ys = zip(*r["geometry"])
    ax.plot(xs, ys, color="white", lw=6, solid_capstyle="round", solid_joinstyle="round")
    ax.plot(xs, ys, color=colour, lw=3.6, solid_capstyle="round", solid_joinstyle="round")
    for (x, y), text in zip(trip["points"], "AB"):
        ax.plot(x, y, "o", ms=17, mfc="white", mec="#222", mew=1.6, zorder=5)
        ax.text(x, y, text, ha="center", va="center", fontsize=10, weight="bold", zorder=6)
    ax.set_xlim(box.bottom_left.lon, box.top_right.lon)
    ax.set_ylim(box.bottom_left.lat, box.top_right.lat)
    ax.set_aspect(stretch)
    ax.set_xticks([]), ax.set_yticks([])
    ax.set_title(f"{name}: {r['distance'] / 1000:.1f} km", fontsize=14, loc="left", color=colour, weight="bold")
for name, line in sorted(labels.items(), key=lambda x: -len(x[1]))[:14]:
    i = len(line) // 2
    (x0, y0), (x1, y1) = line[max(i - 1, 0)], line[min(i + 1, len(line) - 1)]
    angle = math.degrees(math.atan2(y1 - y0, (x1 - x0) / stretch))
    for ax in axes:
        ax.text(*line[i], name, fontsize=7, color="#5c564c", rotation=(angle + 90) % 180 - 90, ha="center", va="center", clip_on=True, zorder=1.5,
                bbox={"boxstyle": "square,pad=0.1", "fc": "#f6f4ef", "ec": "none", "alpha": 0.75})
fig.text(0.01, 0.975, title, fontsize=13, va="top")
fig.text(0.01, 0.015, "Green: the trail with lists in its route relation. A to B, openrouteservice before and after the change.", fontsize=10, color="#444")
fig.text(0.99, 0.015, "Map data © OpenStreetMap contributors, ODbL", fontsize=10, color="#444", ha="right")
fig.subplots_adjust(left=0.01, right=0.99, top=0.90, bottom=0.05, wspace=0.02)
fig.savefig(out, dpi=110)
