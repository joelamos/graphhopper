"""Compare routes from request_routes.py: compare_routes.py upstream.json.gz patched.json.gz [live.json.gz]"""
import gzip
import json
import sys
from statistics import median

runs = []
for name in sys.argv[1:]:
    with gzip.open(name, "rt") as f:
        data = json.load(f)
    runs.append({(r["variant"], r["id"]): r for r in data["routes"]})
profile = data["profile"]
upstream, patched = runs[:2]


def same(x, y):
    return x.get("error") == y.get("error") and x.get("geometry") == y.get("geometry")


groups = sorted({(r["kind"], r["variant"]) for r in upstream.values()})
print("| profile | trips | options | routes | without a route | changed by the patch | median change of length in those |")
print("| --- | --- | --- | ---: | ---: | ---: | ---: |")
for kind, variant in groups:
    keys = [k for k, r in upstream.items() if (r["kind"], r["variant"]) == (kind, variant)]
    changed = [k for k in keys if not same(upstream[k], patched[k])]
    lengths = [patched[k]["distance"] / upstream[k]["distance"] - 1 for k in changed
               if "error" not in upstream[k] and "error" not in patched[k] and upstream[k]["distance"]]
    print(f"| {profile} | {kind} | {variant} | {len(keys)} | {sum('error' in upstream[k] for k in keys)} | {len(changed)} | "
          f"{f'{median(lengths):+.1%}' if lengths else ''} |")
print()
for name, run in (("upstream", upstream), ("patched", patched)):
    times = sorted(r["ms"] for r in run.values() if "error" not in r)
    if times:
        print(f"{profile} {name}: median response {median(times):.1f} ms, 95th percentile {times[int(len(times) * .95)]:.1f} ms")
if len(runs) > 2:
    live = runs[2]
    keys = [k for k in live if k in upstream]
    table = {}
    for k in keys:
        key = ("live = upstream" if same(live[k], upstream[k]) else "live differs from upstream",
               "patched = upstream" if same(upstream[k], patched[k]) else "patched differs from upstream")
        table[key] = table.get(key, 0) + 1
    for key, count in sorted(table.items()):
        print(f"{profile} {key[0]}, {key[1]}: {count}")
