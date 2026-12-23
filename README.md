# Semicolon lists in route relations: evidence for openrouteservice

This branch holds the scripts, raw results and images behind the pull request that makes openrouteservice's GraphHopper fork read lists such as `route=bicycle;foot` with `network=rcn;rwn` in route relations. It isn't meant to be merged.

- **Upstream**: `GIScience/graphhopper` `ors_4.0` at `23a9a4429`, which is also the tag `v4.17.0` that openrouteservice uses.
- **Patched**: the same commit plus `1b14c1c3e`. The results come from `bf759402c`, which has the same code and a different commit message.
- **openrouteservice**: `main` at `72d30dd20`. It was built once. The patched `ors.jar` is the same file with only `graphhopper-core` replaced, and in that only the two parser classes and the build stamp differ.

## Results

![An e-bike route near the Bonneville Shoreline Trail before and after the change. Before, it takes streets through Logan for 6.5 km. After, it follows the trail for 5.2 km.](images/bonneville-cycling-electric.png)

### The patch does the same as separate relations

| extract | profiles | edges per profile | edges whose values change | of these, on ways outside a relation with a list | edges that differ between *patched* and *separate* |
| --- | --- | ---: | ---: | ---: | ---: |
| Utah | all 7 | 1.6 million | 2,523–3,312 | 0 | 0 |
| New Hampshire | all 7 | 0.65 million | 169–214 | 0 | 0 |
| Germany | all 7 | 24–28 million | 583–1,078 | 0 | 0 |

The graphs of *patched* and *separate* are the same byte for byte, except for `graph_build_info.yml`, `properties` and `stamp.txt`, which contain the date of the build.

Germany has 205,662 route relations. 3,754 have a list, but most of those are bus and train routes with several fare networks. Only 25 have a list and a mode that openrouteservice reads.

The parsers alone gave the same result for 854,976 combinations of up to three `route` and three `network` values, sent once as lists and once as separate relations ([parsers.txt](results/parsers.txt)). The 96 combinations of single values also gave the same result before and after.

### What it changes for routes

`recommended` routes in Utah and New Hampshire:

| profile | how it rates cycling or hiking routes | routes | changed by the patch | follow the trails for a larger share | for a smaller share |
| --- | --- | ---: | ---: | ---: | ---: |
| `foot-hiking` | prefers them | 1,009 | 183 | 138 | 3 |
| `cycling-regular` | prefers them | 1,004 | 36 | 21 | 5 |
| `cycling-electric` | prefers them | 1,004 | 49 | 23 | 7 |
| `cycling-road` | prefers them | 996 | 24 | 16 | 3 |
| `cycling-mountain` | prefers them, but less than the paths it likes most | 1,005 | 149 | 9 | 71 |
| `foot-walking` | neutral, which replaces the bonus for footpaths | 1,005 | 235 | 9 | 155 |
| `wheelchair` | ignores them | 532 | 0 | 0 | 0 |

The ratings are the ones openrouteservice already has for every cycling and hiking route. The patch only applies them to trails that were left out. So `foot-walking` treats the trails with lists like all other hiking routes now, which means that it follows them less often than before.

- More than half of the requests were chosen to be along or near these trails, so the share of changed routes says nothing about ordinary requests. Between random streets in Germany, 0 of 1,393 `recommended` routes changed for places 15–80 km apart, and 2 of 310 for places 80–300 km apart. The longest was 407 km.
- `shortest` routes never change: 0 of 8,827 in the three extracts.
- Some requests have no route, for example because `wheelchair` finds no suitable way within 50 m. They fail with both versions and aren't counted here.
- The share on the trails is an estimate, because openrouteservice simplifies the lines of its routes. A difference under 0.5 percentage points counts as neither larger nor smaller. Where relations share their ways, the tables name only one of them.
- Routes by options and distance: [summary.md](results/summary.md). Each changed route with its length on the trails: [Utah](results/trails-utah.tsv), [New Hampshire](results/trails-new-hampshire.tsv), [Germany](results/trails-germany.tsv).

### Cost

No measurable difference in build time, memory, graph size or response time. Medians of four builds with each version, in alternating order:

| what | profile | processor | upstream | patched | difference | spread within one version |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| import, Germany | `cycling-regular` | Neoverse-N2 | 638 s | 631 s | -1.1% | 5.4% |
| import, Germany | `cycling-regular` | Neoverse-N2 | 635 s | 643 s | +1.3% | 3.9% |
| import, Germany | `foot-hiking` | Neoverse-V3 | 444 s | 438 s | -1.3% | 7.1% |
| import, Germany | `foot-hiking` | Neoverse-N2 | 572 s | 572 s | +0.1% | 6.8% |
| whole build, Utah | `cycling-regular` | Neoverse-V3 | 98 s | 94 s | -4.5% | 9.8% |
| whole build, Utah | `cycling-regular` | Neoverse-N2 | 125 s | 125 s | -0.2% | 1.8% |
| whole build, Utah | `foot-hiking` | Neoverse-V3 | 104 s | 103 s | -1.1% | 4.3% |
| whole build, Utah | `foot-hiking` | Neoverse-N2 | 135 s | 136 s | +0.5% | 2.2% |

- Each row is another runner. None of these builds swapped.
- Peak heap after garbage collection for the import of Germany was 5.4–6.3 GB with both versions.
- The graphs have the same size to the byte, for example 5,218,798,143 bytes for Germany with `cycling-regular`.
- Median response time of `recommended` routes in Utah, upstream and patched: `cycling-regular` 1.9 and 1.9 ms, `cycling-electric` 1.6 and 1.8 ms, `foot-walking` 3.0 and 2.8 ms, `foot-hiking` 3.0 and 3.0 ms. The rounds of each version vary by more than that.
- Repeated builds of the same version were identical, so the order of the builds had no influence on the graphs.
- Measured alone, the new parsers took 742 and 747 ms in two of three runs for all 15.4 million way memberships of Germany's route relations, and 554 ms in the third. The old ones took 689 to 699 ms. So they can be 7% slower, which is 0.05 s of an import of 7 to 11 minutes. In Utah they took 4.3 to 4.7 ms instead of 4.1 to 4.6 ms, and in New Hampshire 2.4 to 2.5 ms instead of 2.8 to 2.9 ms ([parsers.txt](results/parsers.txt)).

### Comparison with the public service

The public openrouteservice (version 10.2.0) got 1,269 of the same requests: 1,092 in Germany, most of them for places 80–300 km apart, and 177 along the trails in Utah.

- **Routes that the patch changes in Utah:** the public service gives exactly the old route for 23 of 27, including both routes in [images](images). So these trails are missing there too.
- **All requests:** the public service and the upstream build both have a route for 1,240. 517 of them are the same to the last coordinate, and 1,132 share at least 95% of their length. For 22 requests neither has a route, and for 7 only one has.
- **The differences don't come from the patch**, because they are between the public service and the *upstream* build. For all but 37 of the 1,269 requests, the patched build gives the same answer as the upstream build.

What can explain the differences between the public service and the upstream build:

- **Map data.** The public service has data from 6 to 20 December, depending on the profile, and this test has data from 21 December. In the profiles with newer data, more routes are the same: 3 of 50 long `recommended` routes for `cycling-regular` (6 December), 17 for `foot-walking` (13 December) and 33 for `foot-hiking` (20 December). In 627 of the 731 different answers, a way, node or relation was edited in between where the two part. Whether that edit is the reason wasn't checked one by one.
- **Area.** The public service covers the whole world, and this test's extract ends at the German border. 32 public routes leave it ([list](results/live-outside-germany.tsv)). For 6 of them, no edit was found where the routes part, only a line that isn't on any way in the extract.
- **Elevation.** The public service returned elevations with fractions of a metre for 230 of the 351 points of a test route, while a build with the default configuration has whole metres. So it processes them differently. Elevation influences the lengths of the ways, the speeds of some cycling profiles, and above all the option `easy slopes`.
- **Snapping.** 6 `wheelchair` requests in Utah start or end 52–144 m from the nearest suitable way. The public service answers them, and the default configuration allows 50 m.

For the other 98 different answers, neither an edit nor such a line was found. 6 are the `wheelchair` requests above, 21 used `easy slopes`, and 66 others share at least 95% of their length. The remaining 5 have no explanation: trip 192 with `foot-hiking` in Utah, and in Germany trips 14813 (twice) and 14801 with `cycling-road` and trip 14810 with `wheelchair`, for which both report an error, but not the same one.

Every different answer with the edits found there: [Germany](results/live-differences-germany.tsv), [Utah](results/live-differences-utah.tsv). The numbers by profile: [live.md](results/live.md).

### openrouteservice's own tests

With the unmodified and with the patched `graphhopper-core`: 1,038 unit tests and 457 API tests on the Heidelberg extract, 0 failures, 5 skipped. Their summaries are in [tests-upstream](results/jobs/tests-upstream) and [tests-patched](results/jobs/tests-patched). Without the patch, 35 of the 62 new test cases for the parsers fail. All 35 have a list.

### Not tested

- Extracts larger than Germany.
- The public service with the patch. The comparison above only shows that this setup gives the same kind of routes.

## How it was tested

Everything ran on GitHub's hosted runners with [one workflow](.github/workflows/ors-evidence.yml): 4 cores and 16 GB of RAM, `ubuntu-24.04-arm`. openrouteservice's own tests ran on `ubuntu-24.04`, because two of them start a PostGIS container that only exists for x86. The defaults of openrouteservice were used, including elevation and the preparation for the `recommended` and `shortest` weightings. These settings differ: higher limits for the length of a route and the number of visited nodes, `osm_way_id` as an additional encoded value, which connects each edge to its way, and for Germany a server that reads the graph from disk instead of loading it into memory.

For each extract and profile, a job builds three graphs:

1. **upstream**: the unmodified extract with the upstream code
2. **patched**: the unmodified extract with the patch
3. **separate**: the upstream code with an extract in which every route relation with a list was replaced by the equivalent separate relations ([split_relations.py](scripts/split_relations.py))

[CompareGraphs.java](scripts/CompareGraphs.java) then compares every encoded value on every edge, and all files of the graphs byte by byte. If the patch is right, *patched* and *separate* are the same, and *upstream* and *patched* differ only on members of relations with a list.

After that, both versions of the server answer the same requests ([trips.py](scripts/trips.py), [request_routes.py](scripts/request_routes.py)): along the trails and near them, between random streets 15–80 km apart, and between random streets 80–300 km apart (as the crow flies), with several preferences and options.

**Timing** ran in jobs of its own, without swap. Each job builds with both versions in alternating order (u p p u u p p u or the reverse, u = upstream, p = patched) after one build that isn't counted. For Utah it is the whole build. For Germany it is the import, which contains everything the patch can influence, without the preparation for the `recommended` and `shortest` weightings. Response times come from eight rounds over the same requests, in which the version that goes first changes every time.

**The public service** got a sample of the same requests from a normal account, at most 38 per minute. [compare_live.py](scripts/compare_live.py) compares its routes with both local versions, and [explain_live.py](scripts/explain_live.py) looks for map edits where they differ, and [outside_extract.py](scripts/outside_extract.py) for routes that leave the extract.

## Reproduce it

Fork `GIScience/graphhopper`, enable Actions in the fork, and push this branch with one more commit on top (`git commit --allow-empty -m "Run everything"`). The commits with the results say `[skip ci]`, so they don't start the workflow. [plan.json](plan.json) lists the extracts, profiles and builds. A complete run takes most of a day. `only: timing` in the commit message runs only the jobs whose name starts with `timing`, and `only: summary` only evaluates the newest results. The files in `results/` are the output of that last job, except `results/live`, which holds the answers of the public service, and `results/live-outside-germany.tsv`. All routes of the local servers and the logs are in the artifacts of the runs, which GitHub deletes after 30 days.

To run a part of it on Linux with JDK 25, Maven and Python 3:

```sh
scripts/build_jars.sh                 # both versions of ors.jar, in jars/
scripts/prepare_data.sh utah          # extract, separate relations and trips, in data/
scripts/prepare_elevation.sh utah     # elevation tiles, in elevation/
mv elevation data/
REGION=utah PROFILE=cycling-regular HEAP=4g DATA_ACCESS=RAM_STORE STEPS="u p s compare routes" scripts/evaluate.sh
```

The unit and API tests of openrouteservice need a clone of their own and Docker: `scripts/ors_tests.sh patched`.

The extracts are the dated ones from Geofabrik of 2026-12-21 (`utah-261221`, `new-hampshire-261221`, `germany-261221`). Geofabrik deletes dated extracts after a while. With a newer one the counts will differ, but not the conclusions.

[check_parsers.sh](scripts/check_parsers.sh) runs the parsers without the rest of openrouteservice. It gives both versions of the parsers every combination of up to three `route` and three `network` values, and times them on the relations of an extract.

## Licence of the data

The files in `results/` and `images/` contain data from OpenStreetMap, © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), available under the [Open Database License](https://opendatacommons.org/licenses/odbl/1-0/). They contain no names of contributors and no changeset data. The extracts themselves come from [Geofabrik](https://download.geofabrik.de/).
