"""Summarise the logs of bench_import.sh. Relations is the part of the import that calls the changed parsers.

usage: import_summary.py <directory with import-<runner>-<pair>-<version>.log files>
"""
import collections, pathlib, re, statistics, sys


def seconds(clock):
    total = 0.0
    for part in clock.split(":"):
        total = total * 60 + float(part)
    return total


def parse(path):
    text = path.read_text()
    get = lambda p: re.search(p, text)[1]
    stamp = lambda p: seconds(re.search(r"^(\d+:\d+:[\d.]+) .*" + p, text, re.M)[1])
    live = [int(m) for m in re.findall(r"->(\d+)M\(", pathlib.Path(str(path) + ".gc").read_text())]
    return {
        "import, wall time (s)": seconds(get(r"\(h:mm:ss or m:ss\): ([\d:.]+)")),
        "import, CPU time (s)": float(get(r"User time \(seconds\): ([\d.]+)")) + float(get(r"System time \(seconds\): ([\d.]+)")),
        "relations in pass 1 (s)": (stamp("pass1 - finished") - stamp("pass1 - start reading OSM relations")) % 86400,
        "peak resident memory (MB)": int(get(r"Maximum resident set size \(kbytes\): (\d+)")) / 1024,
        "peak heap after a collection (MB)": max(live),
        "graph size (bytes)": int(get(r"graph bytes: (\d+)")),
    }


runs = collections.defaultdict(dict)
for f in sorted(pathlib.Path(sys.argv[1]).rglob("import-*-*-*.log")):
    _, runner, pair, version = f.stem.split("-")
    runs[int(runner), int(pair)][version] = parse(f)
pairs = [runs[k] for k in sorted(runs) if len(runs[k]) == 2]
print(f"{len(pairs)} pairs on {len({k[0] for k in runs})} runners. Median (min to max), and median of the change within a pair (min to max)")
for key in pairs[0]["upstream"]:
    a, b = ([p[v][key] for p in pairs] for v in ("upstream", "patch"))
    d = [100 * (y / x - 1) for x, y in zip(a, b)]
    n = 0 if max(a) > 1000 else 2
    print(f"{key}: {statistics.median(a):.{n}f} ({min(a):.{n}f} to {max(a):.{n}f}) -> {statistics.median(b):.{n}f} ({min(b):.{n}f} to {max(b):.{n}f}), "
          f"{statistics.median(d):+.2f}% ({min(d):+.2f}% to {max(d):+.2f}%)")
