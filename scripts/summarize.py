"""Turn the results of all jobs into Markdown tables: summarize.py results-folder > results/summary.md

results-folder has one folder per job, named result-<region>-<profile>-<name>.
"""
import gzip
import json
import re
import sys
from collections import defaultdict
from pathlib import Path
from statistics import median

REGIONS = ["utah", "new-hampshire", "germany"]
PROFILES = ["cycling-regular", "cycling-mountain", "cycling-road", "cycling-electric", "foot-walking", "foot-hiking", "wheelchair"]
jobs = []
for folder in Path(sys.argv[1]).glob("result-*"):
    region = next(r for r in REGIONS if folder.name.startswith(f"result-{r}-"))
    rest = folder.name.removeprefix(f"result-{region}-")
    profile = next(p for p in PROFILES if rest.startswith(p))
    jobs.append((REGIONS.index(region), PROFILES.index(profile), folder.name, region, profile, folder))
jobs.sort()


def report(path):  # the lines that CompareGraphs prints
    text = path.read_text()
    edges = int(re.search(r"edges (\d+), encoded", text)[1])
    changed, ways = map(int, re.search(r"changed edges (\d+) on (\d+) ways", text).groups())
    values = re.search(r"changes per value \{(.*)\}", text)[1]
    files = re.search(r"different files \[(.*)\]", text)[1]
    return edges, changed, ways, values, files


print("## Encoded values on every edge\n")
print("| extract | profile | edges | changed by the patch | ways changed | of these outside a relation with a list | "
      "patched graph and graph with separate relations: edges that differ | files that differ |")
print("| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |")
for *_, region, profile, f in jobs:
    if not (f / "equivalence.txt").exists():
        continue
    edges, changed, ways, _, _ = report(f / "changes.txt")
    _, different, _, _, files = report(f / "equivalence.txt")
    outside = re.search(r"changed ways, (\d+) of them outside", (f / "changed-ways.txt").read_text())[1]
    print(f"| {region} | {profile} | {edges:,} | {changed:,} | {ways:,} | {outside} | {different} | {files} |")

print("\n## Values that changed\n")
print("| extract | profile | changed values | network before → after (edges) |\n| --- | --- | --- | --- |")
for *_, region, profile, f in jobs:
    if (f / "changes.txt").exists():
        text = (f / "changes.txt").read_text()
        steps = re.findall(r"(\w+_network \w+ -> \w+)=(\d+)", re.search(r"transitions \{(.*)\}", text)[1])
        print(f"| {region} | {profile} | {report(f / 'changes.txt')[3]} | "
              + "<br>".join(f"{s.replace('->', '→')}: {int(n):,}" for s, n in steps) + " |")

print("\n## Builds\n")
print("| extract | profile | job | build | wall s | CPU s | peak heap after GC, MB | peak RSS, MB | graph bytes | swapped pages |")
print("| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |")
times = defaultdict(list)
for *_, region, profile, f in jobs:
    if not (f / "costs.jsonl").exists():
        continue
    name = f.name.removeprefix(f"result-{region}-{profile}-")
    for line in (f / "costs.jsonl").read_text().splitlines():
        r = json.loads(line)
        print(f"| {region} | {profile} | {name} | {r['label']} | {r['wall_s']:,} | {r['cpu_s']:,} | {r['peak_heap_after_gc_mb']:,} | "
              f"{r['peak_rss_mb']:,} | {r['graph_bytes']:,} | {r['swapped_pages']} |")
        if name.startswith("timing"):  # the other jobs start with an upstream build, and the first build is always slower
            times[region, profile, r["label"].removesuffix("-again")].append(r)

print("\n## Build cost, medians\n")
print("| extract | profile | builds each | wall s, upstream | wall s, patched | difference | range of the difference between two builds "
      "of the same version | peak heap after GC, upstream / patched, MB |")
print("| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |")
for (region, profile, label), rows in times.items():
    other = times.get((region, profile, "patched"), [])
    if label != "upstream" or len(rows) < 2 or len(other) < 2:
        continue
    a, b = (median(r["wall_s"] for r in x) for x in (rows, other))
    spread = max((max(r["wall_s"] for r in x) - min(r["wall_s"] for r in x)) / median(r["wall_s"] for r in x) for x in (rows, other))
    heap = [median(r["peak_heap_after_gc_mb"] for r in x) for x in (rows, other)]
    print(f"| {region} | {profile} | {len(rows)} | {a:,.0f} | {b:,.0f} | {b / a - 1:+.1%} | up to {spread:.1%} | {heap[0]:,.0f} / {heap[1]:,.0f} |")

print("\n## Repeated builds\n")
for *_, region, profile, f in jobs:
    for path in sorted(f.glob("repeat-*.txt")):
        _, changed, _, _, files = report(path)
        print(f"- {region} {profile} {path.stem.removeprefix('repeat-')}: {changed} edges differ, files that differ: {files or 'none'}")

print("\n## Routes\n")
header = True
for *_, f in jobs:
    if (f / "routes.md").exists():
        lines = [x for x in (f / "routes.md").read_text().splitlines() if x.startswith("|")]
        region = f.name.removeprefix("result-").split("-cycling")[0].split("-foot")[0].split("-wheel")[0]
        for x in lines[0 if header else 2:]:
            first = x.startswith("| profile")
            print(("| extract " if first else "| --- " if x.startswith("| ---") else f"| {region} ") + x)
        header = False

print("\n## Response times of recommended routes, ms\n")
print("| extract | profile | routes | median, upstream | median, patched | range over the rounds, upstream | patched |")
print("| --- | --- | ---: | ---: | ---: | ---: | ---: |")
for *_, region, profile, f in jobs:
    if not f.name.endswith("response-times"):
        continue
    runs = {}
    for name in ("upstream", "patched"):
        rounds = []
        for path in sorted(f.glob(f"times-{name}-*.json.gz")):
            with gzip.open(path, "rt") as g:
                rounds.append([r["ms"] for r in json.load(g)["routes"] if "error" not in r])
        if rounds:
            runs[name] = [median(x) for x in rounds], len(rounds[0])
    if len(runs) == 2:
        (u, n), (p, _) = runs["upstream"], runs["patched"]
        print(f"| {region} | {profile} | {n} | {median(u):.1f} | {median(p):.1f} | {min(u):.1f}–{max(u):.1f} | {min(p):.1f}–{max(p):.1f} |")
