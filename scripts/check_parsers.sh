#!/usr/bin/env bash
# Compare and time the two versions of the parsers without the rest of openrouteservice: check_parsers.sh region...
set -euo pipefail
source scripts/env.sh > /dev/null 2>&1
parsers() { java -Xmx2g -cp "jars/$1-core/*:jars/tools:jars/lib/*" ParserCheck "${@:2}"; }
parsers patched list > patched-lists.txt &
parsers upstream list > upstream-lists.txt &
parsers upstream separate > separate.txt &
wait
differences() { paste -d '#' "$1" "$2" | awk -F '#' '$1 != $2' | wc -l; }
single() { grep -vE '^[^>]*;' "$1"; }
echo "ordered combinations of up to three values for route and up to three for network: $(wc -l < separate.txt)"
echo "patched parsers with a list and upstream parsers with separate relations differ in: $(differences patched-lists.txt separate.txt)"
echo "upstream parsers with a list and upstream parsers with separate relations differ in: $(differences upstream-lists.txt separate.txt)"
echo "combinations with single values: $(single separate.txt | wc -l), different between upstream and patched: $(differences <(single upstream-lists.txt) <(single patched-lists.txt))"
rm patched-lists.txt upstream-lists.txt separate.txt
echo
echo "Every way membership of the route relations in an extract, sent through both parsers:"
for region in "$@"; do
  for variant in upstream patched patched upstream upstream patched; do
    echo "$region, $variant: $(parsers $variant time "data/$region/route-members.tsv")"
  done
done
