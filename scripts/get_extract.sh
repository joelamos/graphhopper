#!/bin/sh
# get_extract.sh <Geofabrik path without date> <out dir>: download the extract of 2026-12-21 and check its MD5
set -e
name=$(basename "$1")-261221.osm.pbf
mkdir -p "$2" && cd "$2"
[ -f "$name" ] || curl -fsSL --retry 5 -o "$name" "https://download.geofabrik.de/$(dirname "$1")/$name"
curl -fsSL --retry 5 "https://download.geofabrik.de/$(dirname "$1")/$name.md5" | md5sum -c -
