#!/usr/bin/env bash
# Build the graphs of one profile and compare them. STEPS lists the builds in order: u = upstream, p = patched,
# s = upstream with separate relations, w = a build that is thrown away, because the first one on a runner is always
# slower. "compare", "routes" and "times" (response times) follow the builds when they are listed too.
set -euo pipefail
source scripts/env.sh
mkdir -p out graphs
cp data/relations.tsv out/
python3 scripts/select_trips.py data/trips.json out/trips.json | tee out/trips.txt
{ echo "runner: $(nproc) x $(lscpu | sed -n 's/^Model name: *//p' | head -1)"; free -m; df -h .; } | tee out/runner.txt
if [[ $STEPS == w* ]]; then # a build that swaps can't be used for timing
  sudo swapoff -a
elif [ "$REGION" = germany ]; then # only a safety net: build_graph.py reports whether it was used
  sudo fallocate -l 16G /evidence-swap && sudo chmod 600 /evidence-swap && sudo mkswap /evidence-swap >/dev/null && sudo swapon /evidence-swap
  sudo sysctl -q vm.swappiness=1 vm.max_map_count=1000000
fi
build() { # variant extract folder
  python3 scripts/build_graph.py --jar "jars/ors-$1.jar" --extract "data/$2.osm.pbf" --graphs "graphs/$3" --profile "$PROFILE" \
    --elevation data/elevation --data-access "$DATA_ACCESS" --heap "$HEAP" --label "$3" --report out/costs.jsonl ${IMPORT_ONLY:+--import-only}
  cp "graphs/$3/ors.log" "out/$3.log"
}
compare() {
  java -Xmx2g --enable-native-access=ALL-UNNAMED --add-opens=java.base/java.nio=ALL-UNNAMED \
    --sun-misc-unsafe-memory-access=allow -cp "jars/tools:jars/upstream-core/*:jars/lib/*" CompareGraphs "graphs/$1/$PROFILE" "graphs/$2/$PROFILE" "out/$3.tsv"
  gzip -9 "out/$3.tsv"
}
cat "data/$REGION.osm.pbf" data/elevation/* > /dev/null
declare -A count=()
for step in $STEPS; do
  case $step in
    u) variant=upstream extract=$REGION name=upstream ;;
    p) variant=patched extract=$REGION name=patched ;;
    s) variant=upstream extract=$REGION-separate name=separate ;;
    w) build upstream "$REGION" warm-up; rm -rf graphs/warm-up; continue ;;
    *) continue ;;
  esac
  count[$name]=$((${count[$name]:-0} + 1))
  if [ "${count[$name]}" -gt 1 ]; then # a repetition for the timing: the graph has to be the same
    build $variant "$extract" "$name-again"
    compare $name "$name-again" "repeat-$name-${count[$name]}" | tee "out/repeat-$name-${count[$name]}.txt" | cut -c1-600
    rm -rf "graphs/$name-again"
  else
    build $variant "$extract" $name
  fi
done
if [[ $STEPS == *compare* ]]; then
  compare upstream patched changed-edges | tee out/changes.txt
  python3 scripts/check_changes.py out/changed-edges.tsv.gz out/trips.json | tee out/changed-ways.txt | head -3
  compare patched separate equivalence | tee out/equivalence.txt
  grep -q "^changed edges 0 " out/equivalence.txt
  rm -rf graphs/separate
fi
if [[ $STEPS == *routes* || $STEPS == *times* ]]; then
  port=8081
  for name in upstream patched; do
    python3 - "$name" "$port" <<'PY'
import os, sys
sys.path.insert(0, "scripts")
import ors_config
name, port = sys.argv[1:]
cwd = os.getcwd()
ors_config.write(f"graphs/{name}-server.yml", f"{cwd}/data/{os.environ['REGION']}.osm.pbf", f"{cwd}/graphs/{name}", os.environ["PROFILE"],
                 port=port, elevation=f"{cwd}/data/elevation", data_access="MMAP" if os.environ["REGION"] == "germany" else "RAM_STORE")
PY
    ORS_CONFIG_LOCATION=graphs/$name-server.yml java -Xmx3g -jar "jars/ors-$name.jar" > "out/server-$name.log" 2>&1 &
    port=$((port + 1))
  done
  for port in 8081 8082; do
    timeout 900 bash -c "until curl -fs localhost:$port/ors/v2/health | grep -q ready; do sleep 2; done"
  done
  request() { python3 scripts/request_routes.py "http://localhost:$1/ors" out/trips.json "$PROFILE" "$2" --threads 1 "${@:3}"; }
  if [[ $STEPS == *routes* ]]; then
    request 8081 out/routes-upstream.json.gz
    request 8082 out/routes-patched.json.gz
    python3 scripts/compare_routes.py out/routes-upstream.json.gz out/routes-patched.json.gz | tee out/routes.md
  else
    recommended() { request "$1" "$2" --variants recommended --kinds trail,medium; }
    for port in 8081 8082 8082 8081; do recommended $port out/warm-up.json.gz; done
    rm out/warm-up.json.gz
    for round in 1 2 3 4 5 6 7 8; do # the one that goes first changes in every round
      if ((round % 2)); then
        recommended 8081 "out/times-upstream-$round.json.gz"
        recommended 8082 "out/times-patched-$round.json.gz"
      else
        recommended 8082 "out/times-patched-$round.json.gz"
        recommended 8081 "out/times-upstream-$round.json.gz"
      fi
    done
  fi
  kill $(jobs -p)
fi
