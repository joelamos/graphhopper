"""Request every trip from a running openrouteservice and store the routes.

usage: request_routes.py base-url trips.json profile out.json.gz [--threads 4] [--per-minute N] [--kinds trail,long]
                         [--every N]
A key for the public service is read from the file named in ORS_KEY_FILE and is never written anywhere.
"""
import argparse
import gzip
import json
import os
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

p = argparse.ArgumentParser()
for name in ("url", "trips", "profile", "out"):
    p.add_argument(name)
p.add_argument("--threads", type=int, default=4)
p.add_argument("--per-minute", type=float)
p.add_argument("--kinds", default="trail,medium,long")
p.add_argument("--every", type=int, default=1)
p.add_argument("--variants")
a = p.parse_args()

VARIANTS = {
    "recommended": {"preference": "recommended"},
    "shortest": {"preference": "shortest"},
    "fastest": {"preference": "fastest"},
    "avoid": {"preference": "recommended", "options": {"avoid_features": ["ferries", "steps"]}},
}
if a.profile.startswith("cycling"):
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


def route(job):
    trip, variant = job
    body = {"coordinates": trip["points"], "instructions": False, **VARIANTS[variant]}
    start = time.time()
    try:
        request = urllib.request.Request(f"{a.url}/v2/directions/{a.profile}/geojson", json.dumps(body).encode(), headers)
        feature = json.load(urllib.request.urlopen(request, timeout=300))["features"][0]
        summary = feature["properties"]["summary"]
        result = {"distance": summary.get("distance", 0), "duration": summary.get("duration", 0),
                  "geometry": [c[:2] for c in feature["geometry"]["coordinates"]]}
    except urllib.error.HTTPError as e:
        text = e.read().decode(errors="replace")
        try:
            result = {"error": json.loads(text)["error"]["code"]}
        except (ValueError, KeyError, TypeError):
            result = {"error": f"HTTP {e.code}"}
    return {"id": trip["id"], "kind": trip["kind"], "variant": variant, "ms": round((time.time() - start) * 1000, 1), **result}


trips = [t for t in json.load(open(a.trips))["trips"] if t["kind"] in a.kinds.split(",") and t["id"] % a.every == 0]
jobs = [(t, v) for v in VARIANTS for t in trips]
if a.per_minute:
    rows = []
    for job in jobs:
        rows.append(route(job))
        time.sleep(60 / a.per_minute)
else:
    with ThreadPoolExecutor(a.threads) as pool:
        rows = list(pool.map(route, jobs))
with gzip.open(a.out, "wt") as f:
    json.dump({"profile": a.profile, "routes": rows}, f)
print(f"{a.profile}: {len(rows)} routes, {sum('error' in r for r in rows)} errors")
