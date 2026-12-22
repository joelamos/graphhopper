"""Length of the upstream and patched route that lies within 5 m of one relation.

usage: trail_share.py <trails-x.json> <relation id> <routes.json>
"""
import json, math, sys

trail = next(r for r in json.load(open(sys.argv[1])) if r["id"] == int(sys.argv[2]))
routes = json.load(open(sys.argv[3]))
k = math.cos(math.radians(routes["a"][1])) * 111320
xy = lambda p: (p[0] * k, p[1] * 110574)
segments = [(xy(a), xy(b)) for line in trail["lines"] for a, b in zip(line, line[1:])]


def near(p):
    for (ax, ay), (bx, by) in segments:
        dx, dy = bx - ax, by - ay
        t = max(0, min(1, ((p[0] - ax) * dx + (p[1] - ay) * dy) / ((dx * dx + dy * dy) or 1)))
        if math.hypot(p[0] - ax - t * dx, p[1] - ay - t * dy) <= 5:
            return True
    return False


for key in ("upstream", "patch"):
    total = on = 0
    for a, b in zip(routes[key], routes[key][1:]):
        (ax, ay), (bx, by) = xy(a), xy(b)
        length = math.hypot(bx - ax, by - ay)
        steps = max(1, round(length / 5))
        total += length
        on += length / steps * sum(near((ax + (bx - ax) * (i + .5) / steps, ay + (by - ay) * (i + .5) / steps)) for i in range(steps))
    print(f"{key}: {on / 1000:.2f} of {total / 1000:.2f} km (2D)")
