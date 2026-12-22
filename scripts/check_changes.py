"""Check that every changed edge belongs to a relation with a list: check_changes.py changed-edges.tsv trips.json"""
import csv
import gzip
import json
import sys
from collections import Counter

relations = json.load(open(sys.argv[2]))["relations"]
members = {w for r in relations.values() for w in r["ways"]}
changed, networks = set(), Counter()
with gzip.open(sys.argv[1], "rt") as f:
    for row in csv.DictReader(f, delimiter="\t"):
        changed.add(int(row["way"]))
        if row["value"].endswith("_network"):
            networks[int(row["way"])] += 1
others = changed - members
print(f"{len(changed)} changed ways, {len(others)} of them outside the {len(relations)} relations with a list {sorted(others)[:20]}")
print(f"{len(changed - set(networks))} changed ways have the same network as before")
if others:
    sys.exit(1)
print("relation\troute\tnetwork\tchanged ways\tway members\tname")
for rid, r in relations.items():
    ways = set(r["ways"])
    print(rid, r["route"], r["network"], len(ways & changed), len(ways), r["name"], sep="\t")
