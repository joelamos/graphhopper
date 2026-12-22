"""routing_summary.py <artifact dir>...: compare the Measurement results of both versions, one table per model

Each directory holds <version>-<model>-<time>.json files. Rounds are the measurements in order of time, one of each version.
"""
import json, pathlib, statistics as st, sys

for folder in sys.argv[1:]:
    runs = {}
    for f in sorted(pathlib.Path(folder).rglob("*-*-*.json")):
        version, model, time = f.stem.rsplit("-", 2)
        m = json.loads(f.read_text())["metrics"]
        if m["measurement.count"] >= 5000:
            runs.setdefault(model, {}).setdefault(version, []).append((int(time), m))
    for model, by in runs.items():
        pairs = [(a[1], b[1]) for a, b in zip(sorted(by["upstream"], key=lambda x: x[0]), sorted(by["patch"], key=lambda x: x[0]))]
        assert len(by["upstream"]) == len(by["patch"]), {v: len(x) for v, x in by.items()}
        print(f"\n{model}: {len(pairs)} pairs\n")
        print("| Mean time per query (ms) | master | patch | Median change within a pair (min to max) |\n| --- | ---: | ---: | ---: |")
        names = [k[:-5] for k in pairs[0][0] if k.endswith(".mean") and k.startswith("routing")]
        for n in names:
            a, b = ([p[i][n + ".mean"] for p in pairs] for i in (0, 1))
            d = [100 * (y / x - 1) for x, y in zip(a, b)]
            span = lambda v: f"{st.median(v):.3f} ({min(v):.3f} to {max(v):.3f})"
            print(f"| {n} | {span(a)} | {span(b)} | {st.median(d):+.1f}% ({min(d):+.1f}% to {max(d):+.1f}%) |")
        print("\n| Values over all runs | master | patch |\n| --- | ---: | ---: |")
        for n in names:
            for k in ("visited_nodes_mean", "distance_mean", "failed_count"):
                a, b = ({p[i].get(f"{n}.{k}") for p in pairs} for i in (0, 1))
                print(f"| {n}.{k} | {', '.join(map(str, a))} | {', '.join(map(str, b))} |")
        for k in ("prepare.ch.node.shortcuts", "graph.edges", "graph.size_in_MB"):
            print(f"| {k} |", " | ".join(", ".join(str(x) for x in {p[i].get(k) for p in pairs}) for i in (0, 1)), "|")
