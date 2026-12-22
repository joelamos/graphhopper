"""Draw the upstream and patched route for one request on OpenStreetMap tiles.

usage: make_map.py <places.json> <relation id> <routes.json> <zoom> <out.png>
routes.json: {"a": [lon, lat], "b": [lon, lat], "upstream": [[lon, lat], ...], "patch": [...], "labels": [upstream, patch]}
"""
import io, json, math, pathlib, sys, time, urllib.request
from PIL import Image, ImageDraw, ImageFont

places, rel, routes, zoom, out = sys.argv[1], int(sys.argv[2]), json.load(open(sys.argv[3])), int(sys.argv[4]), sys.argv[5]
trail = next(r for r in json.load(open(places)) if r["id"] == rel)
S = 2  # draw lines at twice the size, then scale down
CACHE = pathlib.Path(__file__).resolve().parent.parent / "tiles"
CACHE.mkdir(exist_ok=True)


def px(p):
    n = 256 * 2 ** zoom
    return (p[0] + 180) / 360 * n, (1 - math.asinh(math.tan(math.radians(p[1]))) / math.pi) / 2 * n


def tile(x, y):
    f = CACHE / f"{zoom}-{x}-{y}.png"
    if not f.exists():
        req = urllib.request.Request(f"https://tile.openstreetmap.org/{zoom}/{x}/{y}.png", headers={"User-Agent": "route-comparison-map/1.0"})
        f.write_bytes(urllib.request.urlopen(req, timeout=30).read())
        time.sleep(0.2)
    return Image.open(io.BytesIO(f.read_bytes())).convert("RGB")


pts = [px(p) for p in routes["upstream"] + routes["patch"]]
pad = 45
x0, y0 = min(p[0] for p in pts) - pad, min(p[1] for p in pts) - pad
w, h = int(max(p[0] for p in pts) - x0 + pad), int(max(p[1] for p in pts) - y0 + pad)
if w < 430:  # room for the label
    x0, w = x0 - (430 - w) / 2, 430
base = Image.new("RGB", (w, h))
for x in range(int(x0 // 256), int((x0 + w) // 256) + 1):
    for y in range(int(y0 // 256), int((y0 + h) // 256) + 1):
        base.paste(tile(x, y), (int(x * 256 - x0), int(y * 256 - y0)))
base = Image.blend(base, base.convert("L").convert("RGB"), 0.7)
base = Image.blend(base, Image.new("RGB", (w, h), "white"), 0.35).resize((w * S, h * S))
font = lambda n: ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", n * S)
panels = []
for key, color, label in (("upstream", (213, 94, 0), routes["labels"][0]), ("patch", (0, 90, 181), routes["labels"][1])):
    img = base.copy()
    over = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(over)
    loc = lambda p: ((px(p)[0] - x0) * S, (px(p)[1] - y0) * S)
    for line in trail["lines"]:
        d.line([loc(p) for p in line], fill=(0, 158, 115, 120), width=11 * S, joint="curve")
    d.line([loc(p) for p in routes[key]], fill=color + (255,), width=4 * S, joint="curve")
    for p, t in ((routes["a"], "A"), (routes["b"], "B")):
        x, y = loc(p)
        r = 11 * S
        d.ellipse((x - r, y - r, x + r, y + r), fill="black", outline="white", width=2 * S)
        d.text((x, y), t, fill="white", font=font(14), anchor="mm")
    img.paste(over, (0, 0), over)
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, img.width, 30 * S), fill="white")
    d.text((10 * S, 15 * S), label, fill=color, font=font(16), anchor="lm")
    d.text((img.width - 5 * S, img.height - 4 * S), "© OpenStreetMap contributors", fill="black", font=font(10), anchor="rs")
    panels.append(img.resize((w, h), Image.LANCZOS))
wide = w <= h * 1.4
sheet = Image.new("RGB", (w * 2 + 10, h) if wide else (w, h * 2 + 10), "white")
sheet.paste(panels[0], (0, 0))
sheet.paste(panels[1], (w + 10, 0) if wide else (0, h + 10))
sheet.save(out, optimize=True)
print(out, sheet.size)
