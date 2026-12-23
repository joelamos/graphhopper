# Lists in route relations: evidence for GraphHopper

This branch compares GraphHopper [772dded](https://github.com/joelamos/graphhopper/commit/772ddedf264eea2f11d046e94c88236af807ee1c) (master on 2026-12-17) with the change on [`multi-value-routes`](https://github.com/joelamos/graphhopper/tree/multi-value-routes). [versions.env](versions.env) has both commits. The commit on that branch now differs from the measured one only in two line breaks and in the new test class. Its production classes are identical when both are compiled without debug information, which contains line numbers. Nothing here is part of the pull request.

The change makes the bike, MTB and foot network parsers read semicolon-separated lists, so that one relation with `route=bicycle;foot` and `network=rcn;rwn` counts like a `bicycle`/`rcn` and a `foot`/`rwn` relation.

## Setup

Everything ran on GitHub's `ubuntu-24.04-arm` runners (4 cores, 16 GB of memory) with Temurin 25. The [workflows](.github/workflows) start when they change on this branch, so the runs are public under Actions. Both versions are built from source with the same tools. The comparisons and routes use this [configuration](scripts/config.yml): the bundled `bike.json`, `mtb.json`, `racingbike.json` and `hike.json` with their elevation models, SRTM elevation, and no CH or LM. The import cost was measured earlier, with an [older configuration](https://github.com/joelamos/graphhopper/blob/88f63afda80e66c729ecd6016e51b95deef349e7/scripts/config.yml) without racing bike. The routing-speed measurement has its own settings, described there.

| Geofabrik extract | MD5 |
| --- | --- |
| germany-261221 | `17591bb773aa03d1c04af577ba5b3d37` |
| utah-261221 | `b1093dce5c686d705cbc9890f2efb552` |
| new-hampshire-261221 | `e95295fe6a35680243046c4864170f3a` |

Geofabrik removes dated files after a while. With a newer extract the counts will differ, but the checks still apply.

## Every edge

[CompareGraphs.java](scripts/CompareGraphs.java) compares nodes, distance, geometry, name and all 33 encoded values of every edge, in both directions where a value has two.

| | Germany | Utah | New Hampshire |
| --- | ---: | ---: | ---: |
| Edges | 32,219,745 | 1,829,227 | 764,409 |
| Edges with a different value | 1,233 | 4,114 | 228 |
| of these, not on a way in a relation with a list | 0 | 0 | 0 |
| Relations with a list and a cycling or walking mode | 23 | 59 | 29 |
| of these, with at least one changed edge | 20 | 59 | 29 |
| Different values compared with separate relations | 0 | 0 | 0 |
| Networks that differ from what the extract says | 0 | 0 | 0 |
| Results | [changes](results/germany/compare.txt), [separate](results/germany/separate.txt), [relations](results/germany/relations.txt) | [changes](results/utah/compare.txt), [separate](results/utah/separate.txt), [relations](results/utah/relations.txt) | [changes](results/new-hampshire/compare.txt), [separate](results/new-hampshire/separate.txt), [relations](results/new-hampshire/relations.txt) |

- **Separate relations:** [split_relations.py](scripts/split_relations.py) replaces each route relation that has a list and a cycling or walking mode with one relation per mode and network. Other lists, such as `bus;trolleybus`, stay as they are. Master imports that file, and the graph is compared with the patched graph from the original file.
- **What the extract says:** [check_networks.py](scripts/check_networks.py) works out the three networks of every way from the relations and `lcn=yes` tags with separate Python code, then checks every edge of the patched graph.
- **Files:** `nodes`, `geometry`, `edgekv_keys`, `edgekv_vals` and `location_index` are byte-identical between the two versions. Only `edges` and the properties differ.
- **Speeds:** apart from the networks, only `bike_average_speed`, `mtb_average_speed` and `racingbike_average_speed` change. `BikeCommonAverageSpeedParser` treats a way with a `bike_network` as designated for bikes. Separate relations have the same effect.
- **Three lists in Germany change nothing:** [1661796](https://www.openstreetmap.org/relation/1661796) is `bicycle` with `lcn;lwn`, which is local before and after. The only way of [13325348](https://www.openstreetmap.org/relation/13325348), which has no `network`, is already on an [`rcn`](https://www.openstreetmap.org/relation/9940335) and an [`lwn`](https://www.openstreetmap.org/relation/17933174) route. [11498201](https://www.openstreetmap.org/relation/11498201) has no ways.

## Real routes

[compare_routes.py](scripts/compare_routes.py) sends the same requests to a server of each version. "Near" requests go between named places within 500 m of the same relation with a list. Control requests go between random named places that are more than 20 km from the first point of every way in these relations.

| | Requests | Different route |
| --- | ---: | ---: |
| Utah, near, bike / mtb / racingbike / hike | 895 each | 254 / 319 / 68 / 578 |
| New Hampshire, near, bike / mtb / racingbike / hike | 40 each | 7 / 13 / 0 / 22 |
| Both states, control | 2,400 | 0 |

20 control requests in Utah had no route in either version. No request had a route in only one version. Most changed routes follow more of the trails, and none follows less. Here, "the trails" are all relations of the extract with a list and a cycling or walking mode. In Utah the median changed route is 1 to 2% longer for bike, mtb and hike and 1% shorter for racingbike. The largest increase is 42%, because the models accept a detour for a route network. The samples show that the models respond. They aren't a measure of how often users would see a difference. [Utah](results/utah/routes.txt), [New Hampshire](results/new-hampshire/routes.txt), and each request in `routes.jsonl` next to them.

| Example | Request |
| --- | --- |
| ![Provo](images/provo-hike.png) | Hike, Canyon Glen to the trail sign above Orem, near the [Bonneville Shoreline Trail](https://www.openstreetmap.org/relation/10657432), `bicycle;foot` + `rcn;rwn`. 40.3302326,−111.6188087 to 40.3420967,−111.6773353 |
| ![Park City](images/park-city-bike.png) | Bike, along State Route 224 near Park City, next to the [Millennium Trail](https://www.openstreetmap.org/relation/11721467), `bicycle;foot`. 40.7250623,−111.5489099 to 40.6959906,−111.5446999 |
| ![Warner](images/warner-hike.png) | Hike, Warner to Contoocook, near the [Concord – Lake Sunapee Rail Trail](https://www.openstreetmap.org/relation/7300836), `foot;bicycle` + `rcn;rwn`. 43.280092,−71.8154978 to 43.2240003,−71.7197406 |
| ![Snow Canyon](images/snow-canyon-hike.png) | Hike, Chuckawalla Trailhead to Snow Canyon North Trailhead, next to the [SR-18 Bike Path](https://www.openstreetmap.org/relation/11207094), `bicycle;foot` + `lcn`. 37.1383296,−113.6046762 to 37.2306053,−113.6343968 |

Green marks the relation. Total lengths include the climb, as in GraphHopper's response. The length on the trail is the part within 5 m of this one relation, from [trail_share.py](scripts/trail_share.py) and the [routes](results/examples).

## Import cost

[bench_import.sh](scripts/bench_import.sh) imports Germany three times with each version on three runners, alternating which one goes first. Swap was off.

| Median of 9 imports each (min to max) | master | patch | Median change within a pair (min to max) |
| --- | ---: | ---: | ---: |
| Import, wall time (s) | 637.09 (452.16 to 690.21) | 642.64 (447.30 to 686.55) | +0.17% (−1.75% to +3.39%) |
| Import, CPU time (s) | 889.91 (660.34 to 949.06) | 890.88 (649.87 to 955.36) | +0.02% (−2.05% to +1.65%) |
| Relations in pass 1 (s) | 3.28 (2.47 to 3.76) | 3.59 (2.65 to 4.16) | +7.50% (+3.19% to +14.40%) |
| Peak resident memory (MB) | 11,959 (11,793 to 11,979) | 11,935 (11,012 to 11,977) | −0.36% (−7.95% to +1.51%) |
| Peak heap after a collection (MB) | 8,430 (7,664 to 8,748) | 8,408 (7,524 to 8,701) | −0.24% (−6.13% to +11.33%) |
| Graph size (bytes) | 2,641,416,462 (2,641,416,462 to 2,641,416,462) | 2,641,416,462 (2,641,416,462 to 2,641,416,462) | +0.00% (+0.00% to +0.00%) |

[Logs](results/germany/import-cost) · [summary script](scripts/import_summary.py)

The step that reads the relations is the only one that calls the changed code, and it was slower in all nine pairs. `handleRelationTags` runs once for each of the [15,445,478 way members](results/germany/members.txt) of route relations in Germany, nearly all without a list. [ParserBench.java](scripts/ParserBench.java) measures one call for all three parsers, as the median of 35 rounds in 5 processes:

| `route` / `network` | master | patch |
| --- | ---: | ---: |
| `bus` / `Local` | 55 ns | 76 ns |
| `bicycle` / `rcn` | 82 ns | 113 ns |
| `hiking` / `lwn` | 73 ns | 110 ns |
| `bicycle;foot` / `rcn;rwn` | 54 ns | 704 ns |

[Samples](results/germany/parser.tsv). For Germany that adds up to about 0.4 s, which fits the measured 0.3 s.

Resident memory is close to the 11 GB heap limit in every run, so it can't show a small difference. The change stores nothing new. The planet doesn't fit on these runners, so it wasn't tested.

## Routing speed

[measure.sh](scripts/measure.sh) runs GraphHopper's `Measurement` tool on Germany with the settings of the outdoor run in `benchmark/benchmark.sh`. Instead of the default foot profile it uses the bundled `bike.json` and `hike.json`, because these read the networks. There is no elevation. CH is node-based, LM uses 16 landmarks, and the graph is in memory. Each graph is prepared once. Then one runner per model measures both versions in turn, with the same random points and without swap. A run has 5,000 queries for the CH rows and 250 for each LM row.

| Mean time per query, median of all runs (min to max) | master | patch | Median change within a pair (min to max) |
| --- | ---: | ---: | ---: |
| Bike, CH | 8.88 ms (8.82 to 8.96) | 8.70 ms (8.61 to 9.00) | −2.1% (−2.6% to +0.5%) |
| Bike, CH with simplification and path details | 13.47 ms (13.27 to 13.79) | 13.46 ms (13.38 to 13.59) | −0.3% (−2.9% to +2.1%) |
| Bike, LM with 4 active landmarks | 539 ms (519 to 579) | 520 ms (496 to 561) | −7.7% (−10.7% to +8.0%) |
| Bike, LM with 8 active landmarks | 500 ms (494 to 524) | 512 ms (477 to 536) | +2.3% (−8.3% to +8.1%) |
| Bike, LM with 12 active landmarks | 517 ms (508 to 549) | 527 ms (484 to 554) | −4.0% (−4.8% to +8.7%) |
| Hike, CH | 8.12 ms (8.03 to 8.28) | 8.06 ms (7.95 to 8.26) | −0.1% (−4.0% to +1.0%) |
| Hike, CH with simplification and path details | 12.45 ms (12.24 to 12.70) | 12.31 ms (12.20 to 12.53) | −0.9% (−3.7% to +1.9%) |
| Hike, LM with 4 active landmarks | 338 ms (319 to 343) | 339 ms (323 to 353) | +2.9% (−4.5% to +5.3%) |
| Hike, LM with 8 active landmarks | 327 ms (315 to 335) | 337 ms (311 to 369) | +3.3% (−5.4% to +11.2%) |
| Hike, LM with 12 active landmarks | 347 ms (343 to 359) | 359 ms (340 to 378) | +3.9% (−1.6% to +6.1%) |

Bike has five pairs and hike six. A sixth bike round would not have fit into the time limit of the job. [All rows](results/germany/routing-speed.txt) · [each run](results/germany/routing-speed)

There is no measurable difference in these rows: the changes within the pairs lie on both sides of zero. The three hike LM medians are 3 to 4% higher with the patch, but these queries visit almost the same number of nodes (within 0.03%), and the change adds no work to a query. Of all 28 rows, only alternative bike routes with CH, with 50 queries per run, differ in the same direction in every pair. They are faster with the patch and visit 4% fewer nodes. Different weights change the CH a little, so this isn't a general speedup.

## Tests

`mvn clean test verify` on the patch: [4,009 tests, no failures, 227 skipped](results/tests/full-suite.txt) by the project's own settings. On master, the new test class [fails for lists and passes for single values](results/tests/new-tests-on-upstream.txt).

## Duplicate relations

The Schuylkill River Trail was one relation with `route=bicycle;foot` from August to December 2022. It was then split into a [bicycle](https://www.openstreetmap.org/relation/1541998) and a [foot](https://www.openstreetmap.org/relation/15062447) relation with the same 324 ways. [relation_drift.py](scripts/relation_drift.py) compares them on 2026-12-22. 64 ways are only in the bicycle relation and 15 only in the foot relation. Many of these can differ on purpose, for example where cyclists use the street and walkers the sidewalk. But two sections of the trail that are open to both, 789 m and 367 m long, were only added to the bicycle relation. [Result](results/duplicates/schuylkill-river-trail.txt)

## Reproduce

```sh
git clone -b multi-value-routes-evidence https://github.com/joelamos/graphhopper.git evidence && cd evidence
```

Follow the steps in [states.yml](.github/workflows/states.yml) and [germany-edges.yml](.github/workflows/germany-edges.yml) for the comparisons, the [earlier germany.yml](https://github.com/joelamos/graphhopper/blob/88f63afda80e66c729ecd6016e51b95deef349e7/.github/workflows/germany.yml) with its configuration for the import cost and [routing.yml](.github/workflows/routing.yml) for the routing speed, on Linux with JDK 25, Maven, Python 3 with `osmium`, and `osmium-tool`. The jars are built by [this action](.github/actions/jars/action.yml). Germany needs about 14 GB of memory and 40 GB of disk.

## Data

The files in `results` and `images` contain data from [OpenStreetMap](https://www.openstreetmap.org/copyright), © OpenStreetMap contributors, under the [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/). They include no contributor names or changesets. The map images use the OpenStreetMap standard tiles. The separate relations exist only in the local test files, with made-up IDs. Never upload them.
