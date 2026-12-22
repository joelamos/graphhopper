"""Request every trip from a running openrouteservice and store the routes.

usage: request_routes.py base-url trips.json profile out.json.gz [--threads 4] [--per-minute N] [--kinds trail,long]
                         [--every N] [--variants recommended,shortest]

--per-minute is for the public service. It saves every answer at once, continues where it stopped, and repeats a
request only if the service asks to wait. The key is read from the file named in ORS_KEY_FILE and is never written anywhere.
"""
import argparse
import gzip
import json
import math
import os
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

p = argparse.ArgumentParser()
for name in ("url", "trips", "profile", "out"):
    p.add_argument(name)
p.add_argument("--threads", type=int, default=4)
p.add_argument("--per-minute", type=float)
p.add_argument("--kinds", default="trail,medium,long")
p.add_argument("--every", type=int, default=1)
p.add_argument("--variants", help="separated by commas, all by default")
a = p.parse_args()

VARIANTS = {
    "recommended": {"preference": "recommended"},
    "shortest": {"preference": "shortest"},
    "fastest": {"preference": "fastest"},
    "avoid": {"preference": "recommended", "options": {"avoid_features": ["ferries", "steps"]}},
}
if a.profile.startswith("cycling"):
    # Only for trips under 20 km. With this option, a longer one can keep openrouteservice busy for minutes, with and without the patch.
    VARIANTS["easy slopes"] = {"preference": "recommended", "options": {
        "profile_params": {"weightings": {"steepness_difficulty": 1}}}}
if a.profile == "wheelchair":
    VARIANTS["restrictions"] = {"preference": "recommended", "options": {"profile_params": {"restrictions": {
        "surface_type": "cobblestone:flattened", "track_type": "grade1", "smoothness_type": "good",
        "maximum_sloped_kerb": 0.06, "maximum_incline": 6}}}}
if a.variants:
    VARIANTS = {k: v for k, v in VARIANTS.items() if k in a.variants.split(",")}

headers = {"Content-Type": "application/json"}
if os.environ.get("ORS_KEY_FILE"):
    headers["Authorization"] = open(os.environ["ORS_KEY_FILE"]).read().strip()
state = {"engine": {}, "remaining": None}  # version of openrouteservice and date of its map data; quota of the public service


def km(points):
    (x0, y0), (x1, y1) = points
    return 111.2 * math.hypot((x1 - x0) * math.cos(math.radians((y0 + y1) / 2)), y1 - y0)


def ask(body):
    request = urllib.request.Request(f"{a.url}/v2/directions/{a.profile}/geojson", json.dumps(body).encode(), headers)
    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            state["remaining"] = response.headers.get("x-ratelimit-remaining", state["remaining"])
            answer = json.load(response)
    except urllib.error.HTTPError as e:
        state["remaining"] = e.headers.get("x-ratelimit-remaining", state["remaining"])
        try:
            return {"error": json.loads(e.read())["error"]["code"]}
        except (ValueError, KeyError, TypeError):
            return {"error": f"HTTP {e.code}"}
    except (urllib.error.URLError, TimeoutError) as e:
        return {"error": "timeout" if isinstance(getattr(e, "reason", e), TimeoutError) else "no connection"}
    state["engine"].update(answer["metadata"]["engine"])
    feature = answer["features"][0]
    summary = feature["properties"]["summary"]
    return {"distance": summary.get("distance", 0), "duration": summary.get("duration", 0),
            "geometry": [c[:2] for c in feature["geometry"]["coordinates"]]}


def route(job):
    trip, variant = job
    start = time.time()
    result = ask({"coordinates": trip["points"], "instructions": False, **VARIANTS[variant]})
    return {"id": trip["id"], "kind": trip["kind"], "variant": variant, "ms": round((time.time() - start) * 1000, 1), **result}


trips = [t for t in json.load(open(a.trips))["trips"] if t["kind"] in a.kinds.split(",") and t["id"] % a.every == 0]
jobs = [(t, v) for v in VARIANTS for t in trips
        if (v != "easy slopes" or km(t["points"]) < 20)
        # openrouteservice needs up to a minute for each of these in Germany, so every fifth has to be enough
        and (t["kind"] != "long" or t["id"] % 5 == 0 or not (v == "fastest" or a.profile == "wheelchair"))]
if a.per_minute:
    partial = Path(a.out + ".partial")
    rows = [json.loads(line) for line in partial.read_text().splitlines()] if partial.exists() else []
    done = {(r["id"], r["variant"]) for r in rows}
    with open(partial, "a") as f:
        for job in jobs:
            if (job[0]["id"], job[1]) in done:
                continue
            row = route(job)
            for wait in (30, 60, 120):
                if row.get("error") != "HTTP 429":
                    break
                time.sleep(wait)
                row = route(job)
            if row.get("error") in ("HTTP 401", "HTTP 403", "HTTP 429", "no connection"):
                sys.exit(f"stopped: {row['error']}, {state['remaining']} requests left")
            row["engine"] = dict(state["engine"])
            rows.append(row)
            f.write(json.dumps(row) + "\n")
            f.flush()
            time.sleep(max(0.0, 60 / a.per_minute - row["ms"] / 1000))
    state["engine"] = next((r["engine"] for r in reversed(rows) if r["engine"]), {})
    for row in rows:
        row.pop("engine")
else:
    with ThreadPoolExecutor(a.threads) as pool:
        rows = list(pool.map(route, jobs))
with gzip.open(a.out, "wt") as f:
    json.dump({"profile": a.profile, "engine": state["engine"], "routes": rows}, f)
if a.per_minute:
    partial.unlink()
print(f"{a.profile}: {len(rows)} routes, {sum('error' in r for r in rows)} errors"
      + (f", {state['remaining']} requests left" if state["remaining"] else ""), flush=True)
