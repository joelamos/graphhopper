#!/bin/sh
# bench_import.sh <extract> <pairs> <offset> <out dir> [java options]: timed imports, alternating which build goes first
pbf=$1 pairs=$2 offset=$3 out=$4
shift 4
for i in $(seq 1 "$pairs"); do
  if [ $(((i + offset) % 2)) = 1 ]; then order="upstream patch"; else order="patch upstream"; fi
  for v in $order; do
    cat "$pbf" > /dev/null
    echo "runner $offset pair $i $v"
    sh "$(dirname "$0")/import.sh" jars/$v.jar "$pbf" graphs/bench "$out/import-$offset-$i-$v.log" "$@" || exit 1
    rm -rf graphs/bench
  done
done
