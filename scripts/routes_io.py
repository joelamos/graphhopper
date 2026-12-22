"""Read stored routes. The ones of the public service are stored as encoded polylines, because they are part of this branch.

usage: routes_io.py folder-with-routes out-folder     (packs them)
"""
import gzip
import json
import sys
from pathlib import Path


def encode(line):
    out, last = [], (0, 0)
    for lon, lat in line:
        point = round(lat * 1e6), round(lon * 1e6)
        for now, before in zip(point, last):
            v = (now - before) << 1
            v = ~v if now < before else v
            while v >= 0x20:
                out.append(chr((0x20 | v & 0x1F) + 63))
                v >>= 5
            out.append(chr(v + 63))
        last = point
    return "".join(out)


def decode(text):
    line, values, shift, result = [], [0, 0], 0, 0
    which = 0
    for c in text:
        b = ord(c) - 63
        result |= (b & 0x1F) << shift
        shift += 5
        if b < 0x20:
            values[which] += ~(result >> 1) if result & 1 else result >> 1
            if which:
                line.append([values[1] / 1e6, values[0] / 1e6])
            which, shift, result = 1 - which, 0, 0
    return line


def load(path):
    with gzip.open(path, "rt") as f:
        data = json.load(f)
    for r in data["routes"]:
        if "polyline" in r:
            r["geometry"] = decode(r.pop("polyline"))
    return data


def public(live_folder, results, region):
    """The answers of the public service that have a local result, each request once: (file content, {request: answer}, folder)."""
    seen = set()
    for path in sorted(Path(live_folder).glob(f"{region}-*.json.gz")):
        live = load(path)
        folder = Path(results) / f"result-{region}-{live['profile']}-compare"
        if not (folder / "routes-upstream.json.gz").exists():
            continue
        local = {(r["variant"], r["id"]) for r in load(folder / "routes-upstream.json.gz")["routes"]}
        answers = {}
        for r in live["routes"]:
            request = r["variant"], r["id"]
            if request in local and (live["profile"], *request) not in seen:
                seen.add((live["profile"], *request))
                answers[request] = r
        yield live, answers, folder


if __name__ == "__main__":
    out = Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    for path in sorted(Path(sys.argv[1]).glob("*.json.gz")):
        original, data = load(path), load(path)
        for r in data["routes"]:
            if "geometry" in r:
                r["polyline"] = encode(r.pop("geometry"))
        with gzip.GzipFile(out / path.name, "wb", mtime=0) as f:
            f.write(json.dumps(data, separators=(",", ":")).encode())
        assert load(out / path.name) == original, path
