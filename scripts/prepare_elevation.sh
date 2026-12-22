#!/usr/bin/env bash
# Download the elevation tiles of an extract, so that no build has to do it.
set -euo pipefail
source scripts/env.sh
case $1 in
  germany) tiles="50,5 50,10 50,15 45,5 45,10 45,15 55,5 55,10 55,15" ;;
  utah) tiles="35,-115 35,-110 40,-115 40,-110" ;;
  new-hampshire) tiles="40,-75 45,-75 40,-70 45,-70" ;;
esac
mkdir -p elevation
java -cp "jars/tools:jars/upstream-core/*:jars/lib/*" Elevation elevation $tiles
rm -f elevation/*.zip
ls -la elevation
# GraphHopper uses sea level if a download fails, and then the file is tiny
[ "$(find elevation -name '*.gh' -size +10M | wc -l)" -eq "$(wc -w <<< "$tiles")" ]
