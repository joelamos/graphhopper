#!/bin/sh
# import.sh <jar> <extract> <graph> <log> [java options]: import, with wall time and peak memory from GNU time
jar=$1 pbf=$2 graph=$3 log=$4
shift 4
rm -rf "$graph"
/usr/bin/time -v java "$@" -Xlog:gc:file="$log.gc" -Ddw.graphhopper.datareader.file="$pbf" -Ddw.graphhopper.graph.location="$graph" \
  -jar "$jar" import "$(dirname "$0")/config.yml" > "$log" 2>&1
code=$?
[ $code -eq 0 ] || { tail -40 "$log"; exit $code; }
echo "graph bytes: $(cat "$graph"/* | wc -c)" >> "$log"
grep -E "graph bytes|Elapsed|Maximum resident" "$log"
