"""Leave out the relations that the parsers don't read, such as bus lines with a list of networks, and their trips.

usage: select_trips.py trips.json out.json
"""
import json
import sys

MODES = {"bicycle", "mtb", "foot", "hiking", "inline_skates", "ferry"}
data = json.load(open(sys.argv[1]))
every = len(data["relations"])
data["relations"] = {k: r for k, r in data["relations"].items() if MODES & {v.strip() for v in r["route"].split(";")}}
data["trips"] = [t for t in data["trips"] if t["kind"] != "trail" or str(t["relation"]) in data["relations"]]
json.dump(data, open(sys.argv[2], "w"))
print(f"{len(data['relations'])} of the {every} relations with a list have a mode that the parsers read; {len(data['trips'])} trips")
