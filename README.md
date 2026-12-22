# Semicolon lists in route relations: evidence for openrouteservice

This branch holds the scripts, raw results and images behind the pull request that makes openrouteservice's GraphHopper fork read lists such as `route=bicycle;foot` with `network=rcn;rwn` in route relations. It isn't meant to be merged.

- **Upstream**: `GIScience/graphhopper` `ors_4.0` at `23a9a4429`, which is also the tag `v4.17.0` that openrouteservice uses.
- **Patched**: the same commit plus `bf759402c`.
- **openrouteservice**: `main` at `72d30dd20`. It was built once. The patched `ors.jar` is the same file with only `graphhopper-core` replaced, and in that only the two parser classes and the build stamp differ.

@@RESULTS@@

## How it was tested

Everything ran on GitHub's hosted runners with [one workflow](.github/workflows/ors-evidence.yml): 4 cores and 16 GB of RAM, `ubuntu-24.04-arm`. openrouteservice's own tests ran on `ubuntu-24.04`, because two of them start a PostGIS container that only exists for x86. The defaults of openrouteservice were used, including elevation and the preparation for the `recommended` and `shortest` weightings. The two settings that differ are the higher limits for the length of a route, and `osm_way_id` as an additional encoded value, which connects each edge to its way.

For each extract and profile, a job builds three graphs:

1. **upstream**: the unmodified extract with the upstream code
2. **patched**: the unmodified extract with the patch
3. **separate**: the upstream code with an extract in which every route relation with a list was replaced by the equivalent separate relations ([split_relations.py](scripts/split_relations.py))

[CompareGraphs.java](scripts/CompareGraphs.java) then compares every encoded value on every edge, and all files of the graphs byte by byte. If the patch is right, *patched* and *separate* are the same, and *upstream* and *patched* differ only on members of relations with a list.

After that, both versions of the server answer the same requests ([trips.py](scripts/trips.py), [request_routes.py](scripts/request_routes.py)): along the trails and near them, between random streets 15–80 km apart, and between random streets 80–300 km apart, with several preferences and options.

## Reproduce it

Fork `GIScience/graphhopper`, push this branch to the fork, and the workflow runs. [plan.json](plan.json) lists the extracts, profiles and builds.

To run a part of it on Linux with JDK 25, Maven and Python 3:

```sh
scripts/build_jars.sh                 # both versions of ors.jar, in jars/
scripts/prepare_data.sh utah          # extract, elevation, separate relations and trips, in data/
REGION=utah PROFILE=cycling-regular HEAP=4g DATA_ACCESS=RAM_STORE STEPS="u p s compare routes" scripts/evaluate.sh
scripts/ors_tests.sh patched          # the unit and API tests of openrouteservice
```

The extracts are the dated ones from Geofabrik of 2026-12-21 (`utah-261221`, `new-hampshire-261221`, `germany-261221`). Geofabrik deletes dated extracts after a while. With a newer one the counts will differ, but not the conclusions.

`ParserCheck.java` runs without openrouteservice. It gives both versions of the parsers every combination of up to three `route` and three `network` values, and times them on the relations of an extract.

## Licence of the data

The files in `results/` and `images/` contain data from OpenStreetMap, © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), available under the [Open Database License](https://opendatacommons.org/licenses/odbl/1-0/). They contain no names of contributors and no changeset data. The extracts themselves come from [Geofabrik](https://download.geofabrik.de/).
