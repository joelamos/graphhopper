#!/usr/bin/env bash
# Collect the results of all jobs in plan.json, and write the tables and the small raw files to summary/.
set -euo pipefail
source scripts/env.sh
python3 -m venv venv && venv/bin/pip install -q osmium==4.4.0
download() { # artifact folder
  for _ in 1 2 3; do # the connection can break during the 4 GB of Germany
    gh run download "$(scripts/find_artifact.sh "$1")" --repo "$GITHUB_REPOSITORY" -n "$1" -D "$2" && return
    rm -rf "$2"
  done
  return 1
}
mkdir -p raw summary/jobs
for name in $(jq -r '.compare[] | "result-\(.region)-\(.profile)-\(.name)"' plan.json) $(jq -r '.tests[] | "tests-\(.)"' plan.json); do
  download "$name" "raw/$name"
  mkdir -p "summary/jobs/$name"
  find "raw/$name" -maxdepth 1 -type f \( -name 'chang*' -o -name 'equivalence.txt' -o -name 'repeat-*.txt' -o -name 'costs.jsonl' -o -name 'r*.txt' \
    -o -name 'summary.txt' -o -name 'routes.md' \) -exec cp {} "summary/jobs/$name/" \;
done
python3 scripts/summarize.py raw > summary/summary.md
python3 scripts/compare_live.py results/live raw > summary/live.md
for region in $(jq -r '.regions[]' plan.json); do # one script at a time, as each needs about 9 GB for Germany
  download "data-$region" "data/$region"
  cp "data/$region/relations.tsv" "summary/relations-$region.tsv"
  first=$(find raw -maxdepth 1 -name "result-$region-*-compare" | sort | head -1)
  venv/bin/python scripts/examples.py "data/$region/$region.osm.pbf" "$first/trips.json" recommended raw/result-"$region"-*-compare > "summary/trails-$region.tsv"
  if compgen -G "results/live/$region-*" > /dev/null; then
    venv/bin/python scripts/explain_live.py "data/$region/$region.osm.pbf" results/live raw "$region" > "summary/live-differences-$region.tsv"
  fi
done
download "$JARS" jars
scripts/check_parsers.sh $(jq -r '.regions[]' plan.json) | tee summary/parsers.txt
gzip -9 summary/relations-germany.tsv
tail -n 12 summary/trails-*.tsv summary/live-differences-*.tsv
