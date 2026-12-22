#!/bin/sh
# split_extract.sh <in.osm.pbf> <out.osm.pbf>: same nodes and ways, but route relations with lists become separate relations
set -e
tmp=$(mktemp -d -p .)
osmium cat --no-progress -t node -t way "$1" -o "$tmp/ways.osm.pbf"
osmium cat --no-progress -t relation "$1" -o "$tmp/relations.osm.pbf"
venv/bin/python "$(dirname "$0")/split_relations.py" "$tmp/relations.osm.pbf" "$tmp/split.osm.pbf"
osmium cat --no-progress "$tmp/ways.osm.pbf" "$tmp/split.osm.pbf" -o "$2" --overwrite
rm -r "$tmp"
