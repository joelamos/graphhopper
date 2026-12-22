#!/usr/bin/env bash
# Download a dated extract and its elevation tiles, and make the version with separate relations.
set -euo pipefail
source scripts/env.sh
region=$1 pairs="6 200 20"
case $region in
  germany) url=https://download.geofabrik.de/europe/germany/germany-261221.osm.pbf
    tiles="50,5 50,10 50,15 45,5 45,10 45,15 55,5 55,10 55,15" pairs="3 200 50" ;;
  utah) url=https://download.geofabrik.de/north-america/us/utah-261221.osm.pbf tiles="35,-115 35,-110 40,-115 40,-110" ;;
  new-hampshire) url=https://download.geofabrik.de/north-america/us/new-hampshire-261221.osm.pbf tiles="40,-75 45,-75 40,-70 45,-70" ;;
esac
mkdir -p data/elevation
cd data
curl -fsSL --retry 5 -o "$region.osm.pbf" "$url"
echo "$(curl -fsSL "$url.md5" | cut -d' ' -f1)  $region.osm.pbf" | md5sum -c
cd ..
python3 -m venv venv && venv/bin/pip install -q osmium==4.4.0
venv/bin/python scripts/list_relations.py "data/$region.osm.pbf" > data/relations.tsv
head -1 data/relations.tsv
venv/bin/python scripts/route_members.py "data/$region.osm.pbf" > data/route-members.tsv
venv/bin/python scripts/split_relations.py "data/$region.osm.pbf" "data/$region-separate.osm.pbf"
venv/bin/python scripts/trips.py "data/$region.osm.pbf" data/trips.json $pairs
java -cp "jars/tools:jars/upstream-core/*:jars/lib/*" Elevation data/elevation $tiles
rm -f data/elevation/*.zip
ls -la data data/elevation
