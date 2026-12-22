#!/bin/sh
# measure.sh <upstream|patch> <bike|hike> <extract> <count> <out dir> <dataaccess type> <heap>
# GraphHopper's Measurement tool with the settings of the outdoor run in benchmark/benchmark.sh, but with the bundled
# bike or hike model, which use the network values. The graph is kept, so only the first call prepares it.
v=$1 model=$2 pbf=$3 count=$4 out=$5 type=$6 heap=$7
if [ "$model" = bike ]; then
  vehicle=bike
  values=bike_priority,bike_network,roundabout,bike_road_access,foot_road_access,barrier,mtb_rating,hike_rating,country,road_class,road_environment,ferry_speed,max_speed
else
  vehicle=foot
  values=foot_priority,foot_network,foot_road_access,hike_rating,country,road_class,road_environment,ferry_speed,max_speed
fi
[ -f "$model.json" ] || unzip -p "jars/$v.jar" "com/graphhopper/custom_models/$model.json" > "$model.json"
java -XX:+UseParallelGC "-Xmx$heap" -cp "jars/$v-tools.jar" com.graphhopper.tools.Measurement \
  "datareader.file=$pbf" "measurement.name=$v" "measurement.folder=$out" "measurement.filename=$v-$model-$(date +%s).json" \
  measurement.clean=false measurement.stop_on_error=true measurement.json=true "measurement.count=$count" measurement.repeats=1 \
  measurement.run_slow_routing=false measurement.ch.node=true measurement.ch.edge=false measurement.lm=true \
  "measurement.lm.active_counts=[4,8,12]" measurement.lm.edge_based=false measurement.turn_costs=false \
  "measurement.vehicle=$vehicle" measurement.weighting=custom "measurement.custom_model_file=$model.json" \
  "graph.encoded_values=$values" import.osm.ignored_highways= "graph.location=graphs/measure-$v" \
  prepare.min_network_size=10000 "graph.dataaccess.default_type=$type" 2>&1 | grep -vE "duplicate|OSM_WARN" | tail -400
