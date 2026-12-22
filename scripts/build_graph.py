"""Build one graph with a finished ors.jar in preparation mode, the way a deployment does, and report the cost.

usage: build_graph.py --jar ors.jar --extract x.osm.pbf --graphs folder --profile p [--elevation folder]
                      [--data-access MMAP] [--heap 3g] [--label text] [--report costs.jsonl] [--import-only]
"""
import argparse
import json
import os
import re
import resource
import shutil
import subprocess
import sys
import time
from pathlib import Path

import ors_config

p = argparse.ArgumentParser()
for name in ("jar", "extract", "graphs", "profile"):
    p.add_argument("--" + name, required=True)
p.add_argument("--elevation")
p.add_argument("--data-access", default="RAM_STORE")
p.add_argument("--heap", default="3g")
p.add_argument("--label", default="")
p.add_argument("--report")
p.add_argument("--import-only", action="store_true", help="without the preparation of landmarks, which takes most of the time in Germany")
a = p.parse_args()


def swapped():
    try:
        return sum(int(line.split()[1]) for line in open("/proc/vmstat") if line.startswith(("pswpin ", "pswpout ")))
    except FileNotFoundError:
        return None


graphs = Path(a.graphs).absolute()
shutil.rmtree(graphs, ignore_errors=True)
graphs.mkdir(parents=True)
config = graphs / "config.yml"
ors_config.write(config, Path(a.extract).absolute(), graphs, a.profile, preparation=True,
                 elevation=a.elevation and Path(a.elevation).absolute(), data_access=a.data_access,
                 landmarks=not a.import_only)
before, start = swapped(), time.time()
with open(graphs / "stdout.log", "w") as out:
    code = subprocess.run(["java", f"-Xmx{a.heap}", f"-Xlog:gc:file={graphs}/gc.log", "-jar", a.jar], stdout=out,
                          stderr=subprocess.STDOUT, env={**os.environ, "ORS_CONFIG_LOCATION": str(config)}).returncode
wall = time.time() - start
usage = resource.getrusage(resource.RUSAGE_CHILDREN)
log = (graphs / "ors.log").read_text() if (graphs / "ors.log").exists() else ""
if code or "Total time" not in log:
    sys.exit(f"build failed with exit code {code}\n" + log[-3000:] + (graphs / "stdout.log").read_text()[-3000:])
gc = (graphs / "gc.log").read_text()
files = {f.name: f.stat().st_size for f in sorted((graphs / a.profile).iterdir()) if f.is_file()}
row = {
    "label": a.label, "profile": a.profile, "extract": Path(a.extract).name, "wall_s": round(wall, 1),
    "cpu_s": round(usage.ru_utime + usage.ru_stime, 1),
    "peak_rss_mb": round(usage.ru_maxrss / (2 ** 20 if sys.platform == "darwin" else 2 ** 10)),
    "peak_heap_after_gc_mb": max(int(m) for m in re.findall(r"->(\d+)M\(", gc)),
    "graph_bytes": sum(files.values()), "swapped_pages": None if before is None else swapped() - before,
    "pass_1": re.findall(r"pass1 - finished, took: (\S+)", log), "data_access": a.data_access, "heap": a.heap,
    "files": files,
}
print(json.dumps({k: v for k, v in row.items() if k != "files"}), flush=True)
if a.report:
    with open(a.report, "a") as f:
        f.write(json.dumps(row) + "\n")
