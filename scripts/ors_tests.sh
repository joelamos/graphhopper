#!/usr/bin/env bash
# Run the unit and API tests of openrouteservice, which build all graphs of the Heidelberg extract: ors_tests.sh upstream|patched
set -euo pipefail
source scripts/env.sh
fetch() { git init -q "$3" && git -C "$3" fetch -q --depth 1 "https://github.com/$1" "$2" && git -C "$3" checkout -q FETCH_HEAD; }
if [ "$1" = upstream ]; then fetch GIScience/graphhopper "$GRAPHHOPPER_UPSTREAM" work/gh; else fetch joelamos/graphhopper "$GRAPHHOPPER_PATCHED" work/gh; fi
fetch GIScience/openrouteservice "$OPENROUTESERVICE" work/ors
(cd work/gh && mvn -B -ntp -q -DskipTests -pl core,web-api,reader-gtfs,map-matching -am install)
mkdir -p out
cd work/ors
mvn -B -ntp verify -Papitests -DCI=true -Dgraphhopper.version=4.17-SNAPSHOT -pl ors-api -am > ../../out/tests.log 2>&1 && code=0 || code=$?
grep -E "Tests run:.*[0-9]$|BUILD|^\[ERROR\]" ../../out/tests.log | head -60 | tee ../../out/summary.txt
exit $code
