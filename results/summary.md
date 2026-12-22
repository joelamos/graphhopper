## Encoded values on every edge

| extract | profile | edges | changed by the patch | ways changed | of these outside a relation with a list | patched graph and graph with separate relations: edges that differ | files that differ |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| utah | cycling-regular | 1,618,794 | 2,993 | 1,176 | 0 | 0 | graph_build_info.yml, properties, stamp.txt |
| utah | cycling-mountain | 1,620,509 | 3,069 | 1,184 | 0 | 0 | graph_build_info.yml, properties, stamp.txt |
| utah | cycling-road | 1,614,440 | 2,523 | 1,009 | 0 | 0 | graph_build_info.yml, properties, stamp.txt |
| utah | cycling-electric | 1,618,794 | 2,993 | 1,176 | 0 | 0 | graph_build_info.yml, properties, stamp.txt |
| utah | foot-walking | 1,618,507 | 3,228 | 1,319 | 0 | 0 | graph_build_info.yml, properties, stamp.txt |
| utah | foot-hiking | 1,621,172 | 3,312 | 1,328 | 0 | 0 | graph_build_info.yml, properties, stamp.txt |
| utah | wheelchair | 1,554,265 | 2,766 | 1,188 | 0 | 0 | graph_build_info.yml, properties, stamp.txt |
| new-hampshire | cycling-regular | 654,607 | 214 | 138 | 0 | 0 | graph_build_info.yml, properties, stamp.txt |
| new-hampshire | cycling-mountain | 654,989 | 214 | 138 | 0 | 0 | graph_build_info.yml, properties, stamp.txt |
| new-hampshire | cycling-road | 654,039 | 212 | 137 | 0 | 0 | graph_build_info.yml, properties, stamp.txt |
| new-hampshire | cycling-electric | 654,607 | 214 | 138 | 0 | 0 | graph_build_info.yml, properties, stamp.txt |
| new-hampshire | foot-walking | 657,661 | 214 | 138 | 0 | 0 | graph_build_info.yml, properties, stamp.txt |
| new-hampshire | foot-hiking | 658,372 | 214 | 138 | 0 | 0 | graph_build_info.yml, properties, stamp.txt |
| new-hampshire | wheelchair | 635,628 | 169 | 113 | 0 | 0 | graph_build_info.yml, properties, stamp.txt |
| germany | cycling-regular | 27,490,123 | 591 | 290 | 0 | 0 | graph_build_info.yml, properties, stamp.txt |
| germany | cycling-mountain | 27,526,190 | 591 | 290 | 0 | 0 | graph_build_info.yml, properties, stamp.txt |
| germany | cycling-road | 27,316,983 | 583 | 288 | 0 | 0 | graph_build_info.yml, properties, stamp.txt |
| germany | cycling-electric | 27,490,123 | 591 | 290 | 0 | 0 | graph_build_info.yml, properties, stamp.txt |
| germany | foot-walking | 27,962,531 | 1,078 | 536 | 0 | 0 | graph_build_info.yml, properties, stamp.txt |
| germany | foot-hiking | 28,010,627 | 1,078 | 536 | 0 | 0 | graph_build_info.yml, properties, stamp.txt |
| germany | wheelchair | 24,118,165 | 917 | 498 | 0 | 0 | graph_build_info.yml, properties, stamp.txt |

## Values that changed

| extract | profile | changed values | network before → after (edges) |
| --- | --- | --- | --- |
| utah | cycling-regular | bike_network=2993, bike_ors$priority=1490, bike_ors$waytype=649 | bike_network LOCAL → REGIONAL: 44<br>bike_network MISSING → LOCAL: 1,368<br>bike_network MISSING → OTHER: 77<br>bike_network MISSING → REGIONAL: 1,440<br>bike_network OTHER → REGIONAL: 64 |
| utah | cycling-mountain | bike_network=3069, mtb_ors$priority=1235, mtb_ors$waytype=778 | bike_network LOCAL → REGIONAL: 44<br>bike_network MISSING → LOCAL: 1,368<br>bike_network MISSING → OTHER: 85<br>bike_network MISSING → REGIONAL: 1,508<br>bike_network OTHER → REGIONAL: 64 |
| utah | cycling-road | bike_network=2523, roadbike_ors$priority=1450 | bike_network LOCAL → REGIONAL: 44<br>bike_network MISSING → LOCAL: 1,366<br>bike_network MISSING → OTHER: 38<br>bike_network MISSING → REGIONAL: 1,051<br>bike_network OTHER → REGIONAL: 24 |
| utah | cycling-electric | bike_network=2993, electrobike$priority=1490, electrobike$waytype=649 | bike_network LOCAL → REGIONAL: 44<br>bike_network MISSING → LOCAL: 1,368<br>bike_network MISSING → OTHER: 77<br>bike_network MISSING → REGIONAL: 1,440<br>bike_network OTHER → REGIONAL: 64 |
| utah | foot-walking | foot_network=3228, pedestrian_ors$priority=2746 | foot_network LOCAL → REGIONAL: 113<br>foot_network MISSING → LOCAL: 1,311<br>foot_network MISSING → REGIONAL: 1,435<br>foot_network OTHER → LOCAL: 319<br>foot_network OTHER → REGIONAL: 50 |
| utah | foot-hiking | foot_network=3312, hiking_ors$priority=2540 | foot_network LOCAL → REGIONAL: 113<br>foot_network MISSING → LOCAL: 1,320<br>foot_network MISSING → REGIONAL: 1,510<br>foot_network OTHER → LOCAL: 319<br>foot_network OTHER → REGIONAL: 50 |
| utah | wheelchair | foot_network=2766 | foot_network LOCAL → REGIONAL: 53<br>foot_network MISSING → LOCAL: 1,226<br>foot_network MISSING → REGIONAL: 1,134<br>foot_network OTHER → LOCAL: 309<br>foot_network OTHER → REGIONAL: 44 |
| new-hampshire | cycling-regular | bike_network=214, bike_ors$priority=51, bike_ors$waytype=4 | bike_network MISSING → LOCAL: 29<br>bike_network MISSING → OTHER: 147<br>bike_network MISSING → REGIONAL: 38 |
| new-hampshire | cycling-mountain | bike_network=214, mtb_ors$priority=127, mtb_ors$waytype=14 | bike_network MISSING → LOCAL: 29<br>bike_network MISSING → OTHER: 147<br>bike_network MISSING → REGIONAL: 38 |
| new-hampshire | cycling-road | bike_network=212, roadbike_ors$priority=65 | bike_network MISSING → LOCAL: 27<br>bike_network MISSING → OTHER: 147<br>bike_network MISSING → REGIONAL: 38 |
| new-hampshire | cycling-electric | bike_network=214, electrobike$priority=51, electrobike$waytype=4 | bike_network MISSING → LOCAL: 29<br>bike_network MISSING → OTHER: 147<br>bike_network MISSING → REGIONAL: 38 |
| new-hampshire | foot-walking | foot_network=214, pedestrian_ors$priority=202 | foot_network MISSING → LOCAL: 176<br>foot_network MISSING → REGIONAL: 38 |
| new-hampshire | foot-hiking | foot_network=214, hiking_ors$priority=171 | foot_network MISSING → LOCAL: 176<br>foot_network MISSING → REGIONAL: 38 |
| new-hampshire | wheelchair | foot_network=169 | foot_network MISSING → LOCAL: 134<br>foot_network MISSING → REGIONAL: 35 |
| germany | cycling-regular | bike_network=591, bike_ors$priority=240, bike_ors$waytype=449 | bike_network MISSING → LOCAL: 591 |
| germany | cycling-mountain | bike_network=591, mtb_ors$priority=213, mtb_ors$waytype=472 | bike_network MISSING → LOCAL: 591 |
| germany | cycling-road | bike_network=583, roadbike_ors$priority=317 | bike_network MISSING → LOCAL: 583 |
| germany | cycling-electric | bike_network=591, electrobike$priority=240, electrobike$waytype=449 | bike_network MISSING → LOCAL: 591 |
| germany | foot-walking | foot_network=1078, pedestrian_ors$priority=892 | foot_network MISSING → LOCAL: 589<br>foot_network OTHER → LOCAL: 489 |
| germany | foot-hiking | foot_network=1078, hiking_ors$priority=829 | foot_network MISSING → LOCAL: 589<br>foot_network OTHER → LOCAL: 489 |
| germany | wheelchair | foot_network=917 | foot_network MISSING → LOCAL: 474<br>foot_network OTHER → LOCAL: 443 |

## Builds

| extract | profile | job | build | wall s | CPU s | peak heap after GC, MB | peak RSS, MB | graph bytes | swapped pages |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| utah | cycling-regular | compare | upstream | 180.3 | 238.8 | 1,554 | 3,040 | 328,239,677 | 0 |
| utah | cycling-regular | compare | patched | 157.5 | 229.7 | 1,902 | 2,732 | 328,239,677 | 0 |
| utah | cycling-regular | compare | separate | 154.7 | 225.1 | 1,448 | 3,004 | 328,239,677 | 0 |
| utah | cycling-regular | response-times | upstream | 127.6 | 173.8 | 1,679 | 3,436 | 328,239,677 | 0 |
| utah | cycling-regular | response-times | patched | 107.4 | 161.8 | 2,300 | 3,542 | 328,239,677 | 0 |
| utah | cycling-regular | timing-1 | warm-up | 119.3 | 162.9 | 2,253 | 3,443 | 328,239,677 | 0 |
| utah | cycling-regular | timing-1 | upstream | 94.7 | 142.6 | 2,304 | 3,449 | 328,239,677 | 0 |
| utah | cycling-regular | timing-1 | patched | 92.2 | 142.9 | 2,040 | 3,274 | 328,239,677 | 0 |
| utah | cycling-regular | timing-1 | patched-again | 92.9 | 146.2 | 1,604 | 2,862 | 328,239,677 | 0 |
| utah | cycling-regular | timing-1 | upstream-again | 98.4 | 152.2 | 2,081 | 3,258 | 328,239,677 | 0 |
| utah | cycling-regular | timing-1 | upstream-again | 98.5 | 150.6 | 2,174 | 3,393 | 328,239,677 | 0 |
| utah | cycling-regular | timing-1 | patched-again | 101.4 | 154.2 | 1,627 | 2,947 | 328,239,677 | 0 |
| utah | cycling-regular | timing-1 | patched-again | 95.2 | 145.4 | 2,315 | 3,479 | 328,239,677 | 0 |
| utah | cycling-regular | timing-1 | upstream-again | 99.7 | 151.6 | 1,605 | 3,243 | 328,239,677 | 0 |
| utah | cycling-regular | timing-2 | warm-up | 142.0 | 195.0 | 1,998 | 3,214 | 328,239,677 | 0 |
| utah | cycling-regular | timing-2 | patched | 124.3 | 185.3 | 2,269 | 3,094 | 328,239,677 | 0 |
| utah | cycling-regular | timing-2 | upstream | 124.6 | 183.8 | 2,085 | 3,239 | 328,239,677 | 0 |
| utah | cycling-regular | timing-2 | upstream-again | 124.6 | 186.6 | 1,646 | 3,017 | 328,239,677 | 0 |
| utah | cycling-regular | timing-2 | patched-again | 125.7 | 187.3 | 1,741 | 2,666 | 328,239,677 | 0 |
| utah | cycling-regular | timing-2 | patched-again | 123.6 | 185.4 | 2,076 | 2,850 | 328,239,677 | 0 |
| utah | cycling-regular | timing-2 | upstream-again | 125.8 | 188.9 | 2,169 | 3,278 | 328,239,677 | 0 |
| utah | cycling-regular | timing-2 | upstream-again | 125.8 | 186.7 | 1,869 | 2,962 | 328,239,677 | 0 |
| utah | cycling-regular | timing-2 | patched-again | 125.9 | 187.0 | 1,522 | 2,693 | 328,239,677 | 0 |
| utah | cycling-mountain | compare | upstream | 154.0 | 210.4 | 1,821 | 3,231 | 328,239,678 | 0 |
| utah | cycling-mountain | compare | patched | 134.5 | 197.4 | 1,738 | 2,890 | 328,239,678 | 0 |
| utah | cycling-mountain | compare | separate | 134.3 | 197.6 | 2,203 | 3,337 | 328,239,678 | 0 |
| utah | cycling-road | compare | upstream | 120.9 | 168.5 | 2,195 | 3,209 | 326,142,522 | 0 |
| utah | cycling-road | compare | patched | 104.5 | 153.8 | 2,472 | 3,685 | 326,142,522 | 0 |
| utah | cycling-road | compare | separate | 108.8 | 162.7 | 1,947 | 3,181 | 326,142,522 | 0 |
| utah | cycling-electric | compare | upstream | 159.2 | 216.0 | 1,726 | 2,996 | 328,239,678 | 0 |
| utah | cycling-electric | compare | patched | 141.3 | 206.6 | 2,186 | 3,457 | 328,239,678 | 0 |
| utah | cycling-electric | compare | separate | 136.1 | 199.4 | 2,337 | 3,531 | 328,239,678 | 0 |
| utah | cycling-electric | response-times | upstream | 118.7 | 161.7 | 1,647 | 3,493 | 328,239,678 | 0 |
| utah | cycling-electric | response-times | patched | 103.8 | 156.2 | 1,624 | 3,173 | 328,239,678 | 0 |
| utah | foot-walking | compare | upstream | 151.6 | 213.1 | 2,333 | 3,896 | 327,190,844 | 0 |
| utah | foot-walking | compare | patched | 134.6 | 198.2 | 1,919 | 3,184 | 327,190,844 | 0 |
| utah | foot-walking | compare | separate | 128.7 | 192.8 | 1,914 | 2,940 | 327,190,844 | 0 |
| utah | foot-walking | response-times | upstream | 160.2 | 211.0 | 1,868 | 3,001 | 327,190,844 | 0 |
| utah | foot-walking | response-times | patched | 137.8 | 202.9 | 2,202 | 3,301 | 327,190,844 | 0 |
| utah | foot-hiking | compare | upstream | 135.8 | 189.0 | 1,881 | 3,151 | 328,239,419 | 0 |
| utah | foot-hiking | compare | patched | 122.4 | 185.1 | 1,483 | 3,110 | 328,239,419 | 0 |
| utah | foot-hiking | compare | separate | 121.5 | 182.8 | 1,633 | 3,111 | 328,239,419 | 0 |
| utah | foot-hiking | response-times | upstream | 169.3 | 230.3 | 2,092 | 3,218 | 328,239,419 | 0 |
| utah | foot-hiking | response-times | patched | 149.2 | 220.7 | 2,143 | 3,147 | 328,239,419 | 0 |
| utah | foot-hiking | timing-1 | warm-up | 115.1 | 157.8 | 2,629 | 3,596 | 328,239,419 | 0 |
| utah | foot-hiking | timing-1 | upstream | 104.2 | 160.7 | 1,617 | 3,175 | 328,239,419 | 0 |
| utah | foot-hiking | timing-1 | patched | 103.3 | 157.8 | 2,152 | 3,400 | 328,239,419 | 0 |
| utah | foot-hiking | timing-1 | patched-again | 102.0 | 159.3 | 2,050 | 3,201 | 328,239,419 | 0 |
| utah | foot-hiking | timing-1 | upstream-again | 103.8 | 158.6 | 2,436 | 3,425 | 328,239,419 | 0 |
| utah | foot-hiking | timing-1 | upstream-again | 103.8 | 156.1 | 2,360 | 3,540 | 328,239,419 | 0 |
| utah | foot-hiking | timing-1 | patched-again | 104.9 | 158.3 | 1,766 | 3,272 | 328,239,419 | 0 |
| utah | foot-hiking | timing-1 | patched-again | 100.5 | 152.2 | 2,464 | 3,692 | 328,239,419 | 0 |
| utah | foot-hiking | timing-1 | upstream-again | 100.6 | 153.6 | 2,422 | 3,590 | 328,239,419 | 0 |
| utah | foot-hiking | timing-2 | warm-up | 153.9 | 214.9 | 1,733 | 2,902 | 328,239,419 | 0 |
| utah | foot-hiking | timing-2 | patched | 134.4 | 196.1 | 1,763 | 2,904 | 328,239,419 | 0 |
| utah | foot-hiking | timing-2 | upstream | 135.2 | 198.7 | 1,945 | 2,931 | 328,239,419 | 0 |
| utah | foot-hiking | timing-2 | upstream-again | 133.8 | 198.0 | 2,131 | 2,870 | 328,239,419 | 0 |
| utah | foot-hiking | timing-2 | patched-again | 134.8 | 197.6 | 2,309 | 3,369 | 328,239,419 | 0 |
| utah | foot-hiking | timing-2 | patched-again | 137.4 | 200.9 | 2,191 | 3,162 | 328,239,419 | 0 |
| utah | foot-hiking | timing-2 | upstream-again | 136.6 | 200.7 | 1,716 | 2,842 | 328,239,419 | 0 |
| utah | foot-hiking | timing-2 | upstream-again | 135.4 | 200.8 | 2,338 | 3,151 | 328,239,419 | 0 |
| utah | foot-hiking | timing-2 | patched-again | 137.1 | 200.1 | 1,815 | 2,805 | 328,239,419 | 0 |
| utah | wheelchair | compare | upstream | 193.1 | 257.4 | 2,064 | 3,555 | 307,268,114 | 0 |
| utah | wheelchair | compare | patched | 167.5 | 239.2 | 1,430 | 2,774 | 307,268,114 | 0 |
| utah | wheelchair | compare | separate | 162.9 | 232.5 | 2,000 | 3,205 | 307,268,114 | 0 |
| new-hampshire | cycling-regular | compare | upstream | 61.3 | 92.9 | 1,604 | 2,236 | 144,738,876 | 0 |
| new-hampshire | cycling-regular | compare | patched | 55.8 | 92.3 | 1,800 | 2,313 | 144,738,876 | 0 |
| new-hampshire | cycling-regular | compare | separate | 55.2 | 89.9 | 1,562 | 2,215 | 144,738,876 | 0 |
| new-hampshire | cycling-mountain | compare | upstream | 63.4 | 95.9 | 1,480 | 1,994 | 144,738,877 | 0 |
| new-hampshire | cycling-mountain | compare | patched | 59.6 | 95.5 | 1,732 | 2,293 | 144,738,877 | 0 |
| new-hampshire | cycling-mountain | compare | separate | 61.2 | 99.0 | 1,627 | 2,186 | 144,738,877 | 0 |
| new-hampshire | cycling-road | compare | upstream | 65.1 | 101.6 | 1,263 | 1,874 | 143,690,297 | 0 |
| new-hampshire | cycling-road | compare | patched | 64.9 | 105.2 | 1,765 | 2,364 | 143,690,297 | 0 |
| new-hampshire | cycling-road | compare | separate | 61.6 | 99.2 | 1,745 | 2,184 | 143,690,297 | 0 |
| new-hampshire | cycling-electric | compare | upstream | 41.1 | 64.3 | 1,895 | 2,536 | 144,738,877 | 0 |
| new-hampshire | cycling-electric | compare | patched | 39.1 | 66.3 | 1,689 | 2,316 | 144,738,877 | 0 |
| new-hampshire | cycling-electric | compare | separate | 37.4 | 63.9 | 2,067 | 2,591 | 144,738,877 | 0 |
| new-hampshire | foot-walking | compare | upstream | 51.5 | 81.2 | 2,044 | 2,614 | 144,738,619 | 0 |
| new-hampshire | foot-walking | compare | patched | 48.1 | 79.8 | 1,509 | 2,295 | 144,738,619 | 0 |
| new-hampshire | foot-walking | compare | separate | 48.7 | 79.6 | 1,930 | 2,401 | 144,738,619 | 0 |
| new-hampshire | foot-hiking | compare | upstream | 38.9 | 63.4 | 1,647 | 2,445 | 144,738,618 | 0 |
| new-hampshire | foot-hiking | compare | patched | 36.8 | 63.4 | 1,670 | 2,418 | 144,738,618 | 0 |
| new-hampshire | foot-hiking | compare | separate | 38.1 | 64.7 | 1,689 | 2,388 | 144,738,618 | 0 |
| new-hampshire | wheelchair | compare | upstream | 54.1 | 79.7 | 1,790 | 2,405 | 139,495,953 | 0 |
| new-hampshire | wheelchair | compare | patched | 51.7 | 81.3 | 1,970 | 2,505 | 139,495,953 | 0 |
| new-hampshire | wheelchair | compare | separate | 51.8 | 82.0 | 2,079 | 2,687 | 139,495,953 | 0 |
| germany | cycling-regular | compare | upstream | 2,907.5 | 4,017.4 | 13,309 | 14,719 | 5,218,798,143 | 4267 |
| germany | cycling-regular | compare | patched | 2,997.5 | 4,088.4 | 13,312 | 14,272 | 5,218,798,143 | 13553 |
| germany | cycling-regular | compare | separate | 2,830.4 | 3,958.8 | 13,304 | 14,296 | 5,218,798,143 | 1134 |
| germany | cycling-regular | timing-import-1 | warm-up | 683.7 | 1,099.1 | 5,459 | 11,793 | 2,419,099,824 | 0 |
| germany | cycling-regular | timing-import-1 | upstream | 621.4 | 1,071.0 | 6,117 | 10,986 | 2,419,099,824 | 0 |
| germany | cycling-regular | timing-import-1 | patched | 631.7 | 1,080.9 | 6,123 | 11,026 | 2,419,099,824 | 0 |
| germany | cycling-regular | timing-import-1 | patched-again | 633.3 | 1,083.6 | 5,370 | 11,011 | 2,419,099,824 | 0 |
| germany | cycling-regular | timing-import-1 | upstream-again | 646.0 | 1,103.4 | 5,363 | 10,983 | 2,419,099,824 | 0 |
| germany | cycling-regular | timing-import-1 | upstream-again | 629.7 | 1,103.2 | 6,113 | 10,959 | 2,419,099,824 | 0 |
| germany | cycling-regular | timing-import-1 | patched-again | 630.6 | 1,091.1 | 6,270 | 10,965 | 2,419,099,824 | 0 |
| germany | cycling-regular | timing-import-1 | patched-again | 630.3 | 1,056.5 | 6,188 | 10,971 | 2,419,099,824 | 0 |
| germany | cycling-regular | timing-import-1 | upstream-again | 655.6 | 1,150.0 | 6,167 | 10,963 | 2,419,099,824 | 0 |
| germany | cycling-regular | timing-import-2 | warm-up | 682.2 | 1,106.2 | 6,185 | 11,829 | 2,419,099,824 | 0 |
| germany | cycling-regular | timing-import-2 | patched | 650.7 | 1,088.9 | 5,732 | 11,042 | 2,419,099,824 | 0 |
| germany | cycling-regular | timing-import-2 | upstream | 638.3 | 1,097.7 | 6,002 | 11,015 | 2,419,099,824 | 0 |
| germany | cycling-regular | timing-import-2 | upstream-again | 620.5 | 1,068.0 | 6,134 | 11,041 | 2,419,099,824 | 0 |
| germany | cycling-regular | timing-import-2 | patched-again | 633.9 | 1,056.6 | 5,818 | 10,973 | 2,419,099,824 | 0 |
| germany | cycling-regular | timing-import-2 | patched-again | 634.7 | 1,080.2 | 6,038 | 10,951 | 2,419,099,824 | 0 |
| germany | cycling-regular | timing-import-2 | upstream-again | 641.4 | 1,104.4 | 5,800 | 10,996 | 2,419,099,824 | 0 |
| germany | cycling-regular | timing-import-2 | upstream-again | 630.7 | 1,069.0 | 5,584 | 10,977 | 2,419,099,824 | 0 |
| germany | cycling-regular | timing-import-2 | patched-again | 658.9 | 1,135.5 | 6,246 | 10,960 | 2,419,099,824 | 0 |
| germany | cycling-mountain | compare | upstream | 3,160.7 | 4,281.8 | 13,307 | 14,727 | 5,226,138,176 | 36482 |
| germany | cycling-mountain | compare | patched | 3,200.7 | 4,432.2 | 13,268 | 14,195 | 5,226,138,176 | 15567 |
| germany | cycling-mountain | compare | separate | 2,992.0 | 4,209.1 | 13,310 | 14,209 | 5,226,138,176 | 2029 |
| germany | cycling-road | compare | upstream | 3,105.5 | 4,226.7 | 13,310 | 14,736 | 5,187,340,860 | 4156 |
| germany | cycling-road | compare | patched | 2,955.0 | 4,016.5 | 13,308 | 14,186 | 5,187,340,860 | 1448 |
| germany | cycling-road | compare | separate | 3,006.5 | 4,105.5 | 13,232 | 14,220 | 5,187,340,860 | 689 |
| germany | cycling-electric | compare | upstream | 3,817.1 | 5,186.5 | 13,266 | 14,822 | 5,218,798,144 | 4779 |
| germany | cycling-electric | compare | patched | 3,804.3 | 5,223.1 | 13,000 | 14,271 | 5,218,798,144 | 26982 |
| germany | cycling-electric | compare | separate | 3,939.4 | 5,295.5 | 12,560 | 14,173 | 5,218,798,144 | 4411 |
| germany | foot-walking | compare | upstream | 3,073.8 | 4,244.0 | 13,263 | 14,732 | 5,285,906,750 | 6516 |
| germany | foot-walking | compare | patched | 2,786.6 | 3,915.0 | 13,312 | 14,213 | 5,285,906,750 | 2191 |
| germany | foot-walking | compare | separate | 2,863.0 | 4,050.2 | 13,304 | 14,302 | 5,285,906,750 | 22 |
| germany | foot-hiking | compare | upstream | 3,715.3 | 5,038.2 | 13,220 | 14,804 | 5,293,246,781 | 842 |
| germany | foot-hiking | compare | patched | 3,819.9 | 5,217.2 | 13,304 | 14,248 | 5,293,246,781 | 31160 |
| germany | foot-hiking | compare | separate | 3,771.3 | 5,159.7 | 13,088 | 14,180 | 5,293,246,781 | 4237 |
| germany | foot-hiking | timing-import-1 | warm-up | 481.2 | 825.6 | 5,421 | 11,796 | 2,457,896,878 | 0 |
| germany | foot-hiking | timing-import-1 | upstream | 468.0 | 888.7 | 5,659 | 11,043 | 2,457,896,878 | 0 |
| germany | foot-hiking | timing-import-1 | patched | 436.5 | 812.8 | 5,875 | 10,992 | 2,457,896,878 | 0 |
| germany | foot-hiking | timing-import-1 | patched-again | 437.7 | 826.6 | 5,831 | 11,051 | 2,457,896,878 | 0 |
| germany | foot-hiking | timing-import-1 | upstream-again | 436.4 | 811.9 | 6,046 | 11,007 | 2,457,896,878 | 0 |
| germany | foot-hiking | timing-import-1 | upstream-again | 446.1 | 832.6 | 5,805 | 10,978 | 2,457,896,878 | 0 |
| germany | foot-hiking | timing-import-1 | patched-again | 437.7 | 817.8 | 6,019 | 10,981 | 2,457,896,878 | 0 |
| germany | foot-hiking | timing-import-1 | patched-again | 439.5 | 830.6 | 5,840 | 10,972 | 2,457,896,878 | 0 |
| germany | foot-hiking | timing-import-1 | upstream-again | 441.1 | 831.9 | 5,986 | 10,977 | 2,457,896,878 | 0 |
| germany | foot-hiking | timing-import-2 | warm-up | 623.7 | 1,066.6 | 5,519 | 11,804 | 2,457,896,878 | 0 |
| germany | foot-hiking | timing-import-2 | patched | 562.3 | 1,030.3 | 5,819 | 11,025 | 2,457,896,878 | 0 |
| germany | foot-hiking | timing-import-2 | upstream | 576.7 | 1,063.9 | 6,131 | 10,970 | 2,457,896,878 | 0 |
| germany | foot-hiking | timing-import-2 | upstream-again | 605.3 | 1,120.1 | 6,303 | 11,010 | 2,457,896,878 | 0 |
| germany | foot-hiking | timing-import-2 | patched-again | 587.7 | 1,112.4 | 5,812 | 10,991 | 2,457,896,878 | 0 |
| germany | foot-hiking | timing-import-2 | patched-again | 566.9 | 1,048.0 | 5,839 | 10,982 | 2,457,896,878 | 0 |
| germany | foot-hiking | timing-import-2 | upstream-again | 567.4 | 1,039.5 | 6,064 | 11,021 | 2,457,896,878 | 0 |
| germany | foot-hiking | timing-import-2 | upstream-again | 566.2 | 1,055.9 | 6,114 | 10,971 | 2,457,896,878 | 0 |
| germany | foot-hiking | timing-import-2 | patched-again | 577.8 | 1,076.3 | 5,594 | 10,963 | 2,457,896,878 | 0 |
| germany | wheelchair | compare | upstream | 3,773.5 | 5,146.5 | 13,312 | 14,754 | 4,674,587,156 | 3207 |
| germany | wheelchair | compare | patched | 3,780.2 | 5,146.4 | 13,312 | 14,217 | 4,674,587,156 | 26166 |
| germany | wheelchair | compare | separate | 3,488.1 | 4,820.9 | 13,308 | 14,194 | 4,674,587,156 | 5102 |

## Build times in alternating order

Each row is one runner. The order was u p p u u p p u (u = upstream, p = patched) or the reverse, after a build that isn't counted.

| extract | profile | what | processor | upstream, s | patched, s | difference of the medians | spread within one version | peak heap after GC, upstream / patched, MB |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| utah | cycling-regular | whole build | 4 x Neoverse-V3 | 95, 98, 98, 100 | 92, 93, 101, 95 | -4.5% | 9.8% | 2,128 / 1,834 |
| utah | cycling-regular | whole build | 4 x Neoverse-N2 | 125, 125, 126, 126 | 124, 126, 124, 126 | -0.2% | 1.8% | 1,977 / 1,908 |
| utah | foot-hiking | whole build | 4 x Neoverse-V3 | 104, 104, 104, 101 | 103, 102, 105, 100 | -1.1% | 4.3% | 2,391 / 2,101 |
| utah | foot-hiking | whole build | 4 x Neoverse-N2 | 135, 134, 137, 135 | 134, 135, 137, 137 | +0.5% | 2.2% | 2,038 / 2,003 |
| germany | cycling-regular | import only | 4 x Neoverse-N2 | 621, 646, 630, 656 | 632, 633, 631, 630 | -1.1% | 5.4% | 6,115 / 6,156 |
| germany | cycling-regular | import only | 4 x Neoverse-N2 | 638, 620, 641, 631 | 651, 634, 635, 659 | +1.3% | 3.9% | 5,901 / 5,928 |
| germany | foot-hiking | import only | 4 x Neoverse-V3 | 468, 436, 446, 441 | 436, 438, 438, 440 | -1.3% | 7.1% | 5,896 / 5,858 |
| germany | foot-hiking | import only | 4 x Neoverse-N2 | 577, 605, 567, 566 | 562, 588, 567, 578 | +0.1% | 6.8% | 6,122 / 5,816 |

## Repeated builds

- utah cycling-regular patched-2: 0 edges differ, files that differ: graph_build_info.yml, properties
- utah cycling-regular patched-3: 0 edges differ, files that differ: graph_build_info.yml, properties
- utah cycling-regular patched-4: 0 edges differ, files that differ: graph_build_info.yml, properties
- utah cycling-regular upstream-2: 0 edges differ, files that differ: graph_build_info.yml, properties
- utah cycling-regular upstream-3: 0 edges differ, files that differ: graph_build_info.yml, properties
- utah cycling-regular upstream-4: 0 edges differ, files that differ: graph_build_info.yml, properties
- utah cycling-regular patched-2: 0 edges differ, files that differ: graph_build_info.yml, properties
- utah cycling-regular patched-3: 0 edges differ, files that differ: graph_build_info.yml, properties
- utah cycling-regular patched-4: 0 edges differ, files that differ: graph_build_info.yml, properties
- utah cycling-regular upstream-2: 0 edges differ, files that differ: graph_build_info.yml, properties
- utah cycling-regular upstream-3: 0 edges differ, files that differ: graph_build_info.yml, properties
- utah cycling-regular upstream-4: 0 edges differ, files that differ: graph_build_info.yml, properties
- utah foot-hiking patched-2: 0 edges differ, files that differ: graph_build_info.yml, properties
- utah foot-hiking patched-3: 0 edges differ, files that differ: graph_build_info.yml, properties
- utah foot-hiking patched-4: 0 edges differ, files that differ: graph_build_info.yml, properties
- utah foot-hiking upstream-2: 0 edges differ, files that differ: graph_build_info.yml, properties
- utah foot-hiking upstream-3: 0 edges differ, files that differ: graph_build_info.yml, properties
- utah foot-hiking upstream-4: 0 edges differ, files that differ: graph_build_info.yml, properties
- utah foot-hiking patched-2: 0 edges differ, files that differ: graph_build_info.yml, properties
- utah foot-hiking patched-3: 0 edges differ, files that differ: graph_build_info.yml, properties
- utah foot-hiking patched-4: 0 edges differ, files that differ: graph_build_info.yml, properties
- utah foot-hiking upstream-2: 0 edges differ, files that differ: graph_build_info.yml, properties
- utah foot-hiking upstream-3: 0 edges differ, files that differ: graph_build_info.yml, properties
- utah foot-hiking upstream-4: 0 edges differ, files that differ: graph_build_info.yml, properties
- germany cycling-regular patched-2: 0 edges differ, files that differ: graph_build_info.yml, properties
- germany cycling-regular patched-3: 0 edges differ, files that differ: graph_build_info.yml, properties
- germany cycling-regular patched-4: 0 edges differ, files that differ: graph_build_info.yml, properties
- germany cycling-regular upstream-2: 0 edges differ, files that differ: graph_build_info.yml, properties
- germany cycling-regular upstream-3: 0 edges differ, files that differ: graph_build_info.yml, properties
- germany cycling-regular upstream-4: 0 edges differ, files that differ: graph_build_info.yml, properties
- germany cycling-regular patched-2: 0 edges differ, files that differ: graph_build_info.yml, properties
- germany cycling-regular patched-3: 0 edges differ, files that differ: graph_build_info.yml, properties
- germany cycling-regular patched-4: 0 edges differ, files that differ: graph_build_info.yml, properties
- germany cycling-regular upstream-2: 0 edges differ, files that differ: graph_build_info.yml, properties
- germany cycling-regular upstream-3: 0 edges differ, files that differ: graph_build_info.yml, properties
- germany cycling-regular upstream-4: 0 edges differ, files that differ: graph_build_info.yml, properties
- germany foot-hiking patched-2: 0 edges differ, files that differ: graph_build_info.yml, properties
- germany foot-hiking patched-3: 0 edges differ, files that differ: graph_build_info.yml, properties
- germany foot-hiking patched-4: 0 edges differ, files that differ: graph_build_info.yml, properties
- germany foot-hiking upstream-2: 0 edges differ, files that differ: graph_build_info.yml, properties
- germany foot-hiking upstream-3: 0 edges differ, files that differ: graph_build_info.yml, properties
- germany foot-hiking upstream-4: 0 edges differ, files that differ: graph_build_info.yml, properties
- germany foot-hiking patched-2: 0 edges differ, files that differ: graph_build_info.yml, properties
- germany foot-hiking patched-3: 0 edges differ, files that differ: graph_build_info.yml, properties
- germany foot-hiking patched-4: 0 edges differ, files that differ: graph_build_info.yml, properties
- germany foot-hiking upstream-2: 0 edges differ, files that differ: graph_build_info.yml, properties
- germany foot-hiking upstream-3: 0 edges differ, files that differ: graph_build_info.yml, properties
- germany foot-hiking upstream-4: 0 edges differ, files that differ: graph_build_info.yml, properties

## Routes

| extract | profile | trips | options | routes | without a route | changed by the patch | median change of length in those |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| utah | cycling-regular | long | avoid | 20 | 0 | 1 | -0.2% |
| utah | cycling-regular | long | fastest | 4 | 0 | 0 |  |
| utah | cycling-regular | long | recommended | 20 | 0 | 1 | -0.2% |
| utah | cycling-regular | long | shortest | 20 | 0 | 0 |  |
| utah | cycling-regular | medium | avoid | 200 | 2 | 4 | -0.3% |
| utah | cycling-regular | medium | easy slopes | 17 | 1 | 1 | +0.0% |
| utah | cycling-regular | medium | fastest | 200 | 2 | 4 | -0.3% |
| utah | cycling-regular | medium | recommended | 200 | 2 | 4 | -0.3% |
| utah | cycling-regular | medium | shortest | 200 | 2 | 0 |  |
| utah | cycling-regular | trail | avoid | 396 | 13 | 26 | -0.6% |
| utah | cycling-regular | trail | easy slopes | 379 | 12 | 36 | -0.4% |
| utah | cycling-regular | trail | fastest | 396 | 13 | 26 | -0.6% |
| utah | cycling-regular | trail | recommended | 396 | 13 | 26 | -0.6% |
| utah | cycling-regular | trail | shortest | 396 | 13 | 0 |  |
| utah | cycling-mountain | long | avoid | 20 | 0 | 4 | -0.0% |
| utah | cycling-mountain | long | fastest | 4 | 0 | 1 | -0.0% |
| utah | cycling-mountain | long | recommended | 20 | 0 | 4 | -0.0% |
| utah | cycling-mountain | long | shortest | 20 | 0 | 0 |  |
| utah | cycling-mountain | medium | avoid | 200 | 2 | 53 | -0.0% |
| utah | cycling-mountain | medium | easy slopes | 17 | 1 | 4 | -0.1% |
| utah | cycling-mountain | medium | fastest | 200 | 2 | 53 | -0.0% |
| utah | cycling-mountain | medium | recommended | 200 | 2 | 53 | -0.0% |
| utah | cycling-mountain | medium | shortest | 200 | 2 | 0 |  |
| utah | cycling-mountain | trail | avoid | 396 | 12 | 54 | -0.9% |
| utah | cycling-mountain | trail | easy slopes | 379 | 12 | 49 | +0.0% |
| utah | cycling-mountain | trail | fastest | 396 | 12 | 54 | -0.9% |
| utah | cycling-mountain | trail | recommended | 396 | 12 | 54 | -0.9% |
| utah | cycling-mountain | trail | shortest | 396 | 12 | 0 |  |
| utah | cycling-road | long | avoid | 20 | 0 | 0 |  |
| utah | cycling-road | long | fastest | 4 | 0 | 0 |  |
| utah | cycling-road | long | recommended | 20 | 0 | 0 |  |
| utah | cycling-road | long | shortest | 20 | 0 | 0 |  |
| utah | cycling-road | medium | avoid | 200 | 2 | 6 | +0.1% |
| utah | cycling-road | medium | easy slopes | 17 | 1 | 1 | +1.6% |
| utah | cycling-road | medium | fastest | 200 | 2 | 6 | +0.1% |
| utah | cycling-road | medium | recommended | 200 | 2 | 6 | +0.1% |
| utah | cycling-road | medium | shortest | 200 | 2 | 0 |  |
| utah | cycling-road | trail | avoid | 396 | 21 | 16 | -0.1% |
| utah | cycling-road | trail | easy slopes | 379 | 17 | 19 | -1.2% |
| utah | cycling-road | trail | fastest | 396 | 21 | 16 | -0.1% |
| utah | cycling-road | trail | recommended | 396 | 21 | 16 | -0.1% |
| utah | cycling-road | trail | shortest | 396 | 21 | 0 |  |
| utah | cycling-electric | long | avoid | 20 | 0 | 1 | -0.2% |
| utah | cycling-electric | long | fastest | 4 | 0 | 0 |  |
| utah | cycling-electric | long | recommended | 20 | 0 | 1 | -0.2% |
| utah | cycling-electric | long | shortest | 20 | 0 | 0 |  |
| utah | cycling-electric | medium | avoid | 200 | 2 | 8 | -0.4% |
| utah | cycling-electric | medium | easy slopes | 17 | 1 | 0 |  |
| utah | cycling-electric | medium | fastest | 200 | 2 | 8 | -0.4% |
| utah | cycling-electric | medium | recommended | 200 | 2 | 8 | -0.4% |
| utah | cycling-electric | medium | shortest | 200 | 2 | 0 |  |
| utah | cycling-electric | trail | avoid | 396 | 13 | 35 | -0.6% |
| utah | cycling-electric | trail | easy slopes | 379 | 12 | 38 | -0.4% |
| utah | cycling-electric | trail | fastest | 396 | 13 | 35 | -0.6% |
| utah | cycling-electric | trail | recommended | 396 | 13 | 35 | -0.6% |
| utah | cycling-electric | trail | shortest | 396 | 13 | 0 |  |
| utah | foot-walking | long | avoid | 20 | 0 | 5 | -0.9% |
| utah | foot-walking | long | fastest | 4 | 0 | 1 | -0.9% |
| utah | foot-walking | long | recommended | 20 | 0 | 5 | -0.9% |
| utah | foot-walking | long | shortest | 20 | 0 | 0 |  |
| utah | foot-walking | medium | avoid | 200 | 2 | 88 | +0.0% |
| utah | foot-walking | medium | fastest | 200 | 2 | 87 | +0.0% |
| utah | foot-walking | medium | recommended | 200 | 2 | 87 | +0.0% |
| utah | foot-walking | medium | shortest | 200 | 2 | 0 |  |
| utah | foot-walking | trail | avoid | 396 | 12 | 113 | +0.5% |
| utah | foot-walking | trail | fastest | 396 | 12 | 116 | +0.5% |
| utah | foot-walking | trail | recommended | 396 | 12 | 116 | +0.5% |
| utah | foot-walking | trail | shortest | 396 | 12 | 0 |  |
| utah | foot-hiking | long | avoid | 20 | 0 | 5 | +0.0% |
| utah | foot-hiking | long | fastest | 4 | 0 | 0 |  |
| utah | foot-hiking | long | recommended | 20 | 0 | 5 | +0.0% |
| utah | foot-hiking | long | shortest | 20 | 0 | 0 |  |
| utah | foot-hiking | medium | avoid | 200 | 2 | 49 | +0.0% |
| utah | foot-hiking | medium | fastest | 200 | 2 | 45 | -0.0% |
| utah | foot-hiking | medium | recommended | 200 | 2 | 45 | -0.0% |
| utah | foot-hiking | medium | shortest | 200 | 2 | 0 |  |
| utah | foot-hiking | trail | avoid | 396 | 8 | 113 | -0.8% |
| utah | foot-hiking | trail | fastest | 396 | 8 | 115 | -0.8% |
| utah | foot-hiking | trail | recommended | 396 | 8 | 115 | -0.8% |
| utah | foot-hiking | trail | shortest | 396 | 8 | 0 |  |
| utah | wheelchair | long | avoid | 4 | 1 | 0 |  |
| utah | wheelchair | long | fastest | 4 | 1 | 0 |  |
| utah | wheelchair | long | recommended | 4 | 1 | 0 |  |
| utah | wheelchair | long | restrictions | 4 | 3 | 0 |  |
| utah | wheelchair | long | shortest | 4 | 1 | 0 |  |
| utah | wheelchair | medium | avoid | 200 | 16 | 0 |  |
| utah | wheelchair | medium | fastest | 200 | 16 | 0 |  |
| utah | wheelchair | medium | recommended | 200 | 16 | 0 |  |
| utah | wheelchair | medium | restrictions | 200 | 28 | 0 |  |
| utah | wheelchair | medium | shortest | 200 | 16 | 0 |  |
| utah | wheelchair | trail | avoid | 396 | 261 | 0 |  |
| utah | wheelchair | trail | fastest | 396 | 261 | 0 |  |
| utah | wheelchair | trail | recommended | 396 | 261 | 0 |  |
| utah | wheelchair | trail | restrictions | 396 | 308 | 0 |  |
| utah | wheelchair | trail | shortest | 396 | 261 | 0 |  |
| new-hampshire | cycling-regular | long | avoid | 20 | 0 | 0 |  |
| new-hampshire | cycling-regular | long | fastest | 4 | 0 | 0 |  |
| new-hampshire | cycling-regular | long | recommended | 20 | 0 | 0 |  |
| new-hampshire | cycling-regular | long | shortest | 20 | 0 | 0 |  |
| new-hampshire | cycling-regular | medium | avoid | 200 | 1 | 0 |  |
| new-hampshire | cycling-regular | medium | easy slopes | 7 | 0 | 0 |  |
| new-hampshire | cycling-regular | medium | fastest | 200 | 1 | 0 |  |
| new-hampshire | cycling-regular | medium | recommended | 200 | 1 | 0 |  |
| new-hampshire | cycling-regular | medium | shortest | 200 | 1 | 0 |  |
| new-hampshire | cycling-regular | trail | avoid | 186 | 2 | 5 | -10.0% |
| new-hampshire | cycling-regular | trail | easy slopes | 184 | 2 | 4 | -11.5% |
| new-hampshire | cycling-regular | trail | fastest | 186 | 2 | 5 | -10.0% |
| new-hampshire | cycling-regular | trail | recommended | 186 | 2 | 5 | -10.0% |
| new-hampshire | cycling-regular | trail | shortest | 186 | 2 | 0 |  |
| new-hampshire | cycling-mountain | long | avoid | 20 | 0 | 1 | +0.0% |
| new-hampshire | cycling-mountain | long | fastest | 4 | 0 | 0 |  |
| new-hampshire | cycling-mountain | long | recommended | 20 | 0 | 1 | +0.0% |
| new-hampshire | cycling-mountain | long | shortest | 20 | 0 | 0 |  |
| new-hampshire | cycling-mountain | medium | avoid | 200 | 1 | 9 | +0.0% |
| new-hampshire | cycling-mountain | medium | easy slopes | 7 | 0 | 0 |  |
| new-hampshire | cycling-mountain | medium | fastest | 200 | 1 | 9 | +0.0% |
| new-hampshire | cycling-mountain | medium | recommended | 200 | 1 | 9 | +0.0% |
| new-hampshire | cycling-mountain | medium | shortest | 200 | 1 | 0 |  |
| new-hampshire | cycling-mountain | trail | avoid | 186 | 2 | 28 | -2.5% |
| new-hampshire | cycling-mountain | trail | easy slopes | 184 | 2 | 22 | -0.2% |
| new-hampshire | cycling-mountain | trail | fastest | 186 | 2 | 28 | -2.5% |
| new-hampshire | cycling-mountain | trail | recommended | 186 | 2 | 28 | -2.5% |
| new-hampshire | cycling-mountain | trail | shortest | 186 | 2 | 0 |  |
| new-hampshire | cycling-road | long | avoid | 20 | 0 | 0 |  |
| new-hampshire | cycling-road | long | fastest | 4 | 0 | 0 |  |
| new-hampshire | cycling-road | long | recommended | 20 | 0 | 0 |  |
| new-hampshire | cycling-road | long | shortest | 20 | 0 | 0 |  |
| new-hampshire | cycling-road | medium | avoid | 200 | 1 | 0 |  |
| new-hampshire | cycling-road | medium | easy slopes | 7 | 0 | 0 |  |
| new-hampshire | cycling-road | medium | fastest | 200 | 1 | 0 |  |
| new-hampshire | cycling-road | medium | recommended | 200 | 1 | 0 |  |
| new-hampshire | cycling-road | medium | shortest | 200 | 1 | 0 |  |
| new-hampshire | cycling-road | trail | avoid | 186 | 2 | 2 | -22.9% |
| new-hampshire | cycling-road | trail | easy slopes | 184 | 2 | 3 | -17.5% |
| new-hampshire | cycling-road | trail | fastest | 186 | 2 | 2 | -22.9% |
| new-hampshire | cycling-road | trail | recommended | 186 | 2 | 2 | -22.9% |
| new-hampshire | cycling-road | trail | shortest | 186 | 2 | 0 |  |
| new-hampshire | cycling-electric | long | avoid | 20 | 0 | 0 |  |
| new-hampshire | cycling-electric | long | fastest | 4 | 0 | 0 |  |
| new-hampshire | cycling-electric | long | recommended | 20 | 0 | 0 |  |
| new-hampshire | cycling-electric | long | shortest | 20 | 0 | 0 |  |
| new-hampshire | cycling-electric | medium | avoid | 200 | 1 | 0 |  |
| new-hampshire | cycling-electric | medium | easy slopes | 7 | 0 | 0 |  |
| new-hampshire | cycling-electric | medium | fastest | 200 | 1 | 0 |  |
| new-hampshire | cycling-electric | medium | recommended | 200 | 1 | 0 |  |
| new-hampshire | cycling-electric | medium | shortest | 200 | 1 | 0 |  |
| new-hampshire | cycling-electric | trail | avoid | 186 | 2 | 5 | -10.0% |
| new-hampshire | cycling-electric | trail | easy slopes | 184 | 2 | 5 | -10.0% |
| new-hampshire | cycling-electric | trail | fastest | 186 | 2 | 5 | -10.0% |
| new-hampshire | cycling-electric | trail | recommended | 186 | 2 | 5 | -10.0% |
| new-hampshire | cycling-electric | trail | shortest | 186 | 2 | 0 |  |
| new-hampshire | foot-walking | long | avoid | 20 | 0 | 0 |  |
| new-hampshire | foot-walking | long | fastest | 4 | 0 | 0 |  |
| new-hampshire | foot-walking | long | recommended | 20 | 0 | 0 |  |
| new-hampshire | foot-walking | long | shortest | 20 | 0 | 0 |  |
| new-hampshire | foot-walking | medium | avoid | 200 | 1 | 5 | +1.9% |
| new-hampshire | foot-walking | medium | fastest | 200 | 1 | 5 | +1.9% |
| new-hampshire | foot-walking | medium | recommended | 200 | 1 | 5 | +1.9% |
| new-hampshire | foot-walking | medium | shortest | 200 | 1 | 0 |  |
| new-hampshire | foot-walking | trail | avoid | 186 | 2 | 23 | -3.2% |
| new-hampshire | foot-walking | trail | fastest | 186 | 2 | 22 | -3.6% |
| new-hampshire | foot-walking | trail | recommended | 186 | 2 | 22 | -3.6% |
| new-hampshire | foot-walking | trail | shortest | 186 | 2 | 0 |  |
| new-hampshire | foot-hiking | long | avoid | 20 | 0 | 0 |  |
| new-hampshire | foot-hiking | long | fastest | 4 | 0 | 0 |  |
| new-hampshire | foot-hiking | long | recommended | 20 | 0 | 1 | -0.1% |
| new-hampshire | foot-hiking | long | shortest | 20 | 0 | 0 |  |
| new-hampshire | foot-hiking | medium | avoid | 200 | 1 | 7 | +2.0% |
| new-hampshire | foot-hiking | medium | fastest | 200 | 1 | 8 | +1.0% |
| new-hampshire | foot-hiking | medium | recommended | 200 | 1 | 8 | +1.0% |
| new-hampshire | foot-hiking | medium | shortest | 200 | 1 | 0 |  |
| new-hampshire | foot-hiking | trail | avoid | 186 | 2 | 8 | -2.8% |
| new-hampshire | foot-hiking | trail | fastest | 186 | 2 | 9 | -4.1% |
| new-hampshire | foot-hiking | trail | recommended | 186 | 2 | 9 | -4.1% |
| new-hampshire | foot-hiking | trail | shortest | 186 | 2 | 0 |  |
| new-hampshire | wheelchair | long | avoid | 4 | 1 | 0 |  |
| new-hampshire | wheelchair | long | fastest | 4 | 1 | 0 |  |
| new-hampshire | wheelchair | long | recommended | 4 | 1 | 0 |  |
| new-hampshire | wheelchair | long | restrictions | 4 | 2 | 0 |  |
| new-hampshire | wheelchair | long | shortest | 4 | 1 | 0 |  |
| new-hampshire | wheelchair | medium | avoid | 200 | 46 | 0 |  |
| new-hampshire | wheelchair | medium | fastest | 200 | 46 | 0 |  |
| new-hampshire | wheelchair | medium | recommended | 200 | 46 | 0 |  |
| new-hampshire | wheelchair | medium | restrictions | 200 | 66 | 0 |  |
| new-hampshire | wheelchair | medium | shortest | 200 | 46 | 0 |  |
| new-hampshire | wheelchair | trail | avoid | 186 | 133 | 0 |  |
| new-hampshire | wheelchair | trail | fastest | 186 | 133 | 0 |  |
| new-hampshire | wheelchair | trail | recommended | 186 | 133 | 0 |  |
| new-hampshire | wheelchair | trail | restrictions | 186 | 174 | 0 |  |
| new-hampshire | wheelchair | trail | shortest | 186 | 133 | 0 |  |
| germany | cycling-regular | long | avoid | 50 | 0 | 1 | -1.1% |
| germany | cycling-regular | long | fastest | 10 | 0 | 0 |  |
| germany | cycling-regular | long | recommended | 50 | 0 | 1 | -1.1% |
| germany | cycling-regular | long | shortest | 50 | 0 | 0 |  |
| germany | cycling-regular | medium | avoid | 200 | 1 | 0 |  |
| germany | cycling-regular | medium | easy slopes | 7 | 0 | 0 |  |
| germany | cycling-regular | medium | fastest | 200 | 1 | 0 |  |
| germany | cycling-regular | medium | recommended | 200 | 1 | 0 |  |
| germany | cycling-regular | medium | shortest | 200 | 1 | 0 |  |
| germany | cycling-regular | trail | avoid | 88 | 1 | 7 | -0.9% |
| germany | cycling-regular | trail | easy slopes | 88 | 0 | 13 | +0.3% |
| germany | cycling-regular | trail | fastest | 88 | 0 | 8 | -2.2% |
| germany | cycling-regular | trail | recommended | 88 | 0 | 8 | -2.2% |
| germany | cycling-regular | trail | shortest | 88 | 0 | 0 |  |
| germany | cycling-mountain | long | avoid | 50 | 0 | 0 |  |
| germany | cycling-mountain | long | fastest | 10 | 0 | 0 |  |
| germany | cycling-mountain | long | recommended | 50 | 0 | 0 |  |
| germany | cycling-mountain | long | shortest | 50 | 0 | 0 |  |
| germany | cycling-mountain | medium | avoid | 200 | 1 | 0 |  |
| germany | cycling-mountain | medium | easy slopes | 7 | 0 | 0 |  |
| germany | cycling-mountain | medium | fastest | 200 | 1 | 0 |  |
| germany | cycling-mountain | medium | recommended | 200 | 1 | 0 |  |
| germany | cycling-mountain | medium | shortest | 200 | 1 | 0 |  |
| germany | cycling-mountain | trail | avoid | 88 | 1 | 7 | -0.9% |
| germany | cycling-mountain | trail | easy slopes | 88 | 0 | 6 | -0.8% |
| germany | cycling-mountain | trail | fastest | 88 | 0 | 7 | -0.9% |
| germany | cycling-mountain | trail | recommended | 88 | 0 | 7 | -0.9% |
| germany | cycling-mountain | trail | shortest | 88 | 0 | 0 |  |
| germany | cycling-road | long | avoid | 50 | 0 | 0 |  |
| germany | cycling-road | long | fastest | 10 | 0 | 0 |  |
| germany | cycling-road | long | recommended | 50 | 0 | 0 |  |
| germany | cycling-road | long | shortest | 50 | 0 | 0 |  |
| germany | cycling-road | medium | avoid | 200 | 1 | 0 |  |
| germany | cycling-road | medium | easy slopes | 7 | 0 | 2 | +0.1% |
| germany | cycling-road | medium | fastest | 200 | 1 | 0 |  |
| germany | cycling-road | medium | recommended | 200 | 1 | 0 |  |
| germany | cycling-road | medium | shortest | 200 | 1 | 0 |  |
| germany | cycling-road | trail | avoid | 88 | 1 | 2 | -2.0% |
| germany | cycling-road | trail | easy slopes | 88 | 0 | 1 | +1.5% |
| germany | cycling-road | trail | fastest | 88 | 0 | 2 | -2.0% |
| germany | cycling-road | trail | recommended | 88 | 0 | 2 | -2.0% |
| germany | cycling-road | trail | shortest | 88 | 0 | 0 |  |
| germany | cycling-electric | long | avoid | 50 | 0 | 1 | -1.1% |
| germany | cycling-electric | long | fastest | 10 | 0 | 0 |  |
| germany | cycling-electric | long | recommended | 50 | 0 | 1 | -1.1% |
| germany | cycling-electric | long | shortest | 50 | 0 | 0 |  |
| germany | cycling-electric | medium | avoid | 200 | 1 | 0 |  |
| germany | cycling-electric | medium | easy slopes | 7 | 0 | 0 |  |
| germany | cycling-electric | medium | fastest | 200 | 1 | 0 |  |
| germany | cycling-electric | medium | recommended | 200 | 1 | 0 |  |
| germany | cycling-electric | medium | shortest | 200 | 1 | 0 |  |
| germany | cycling-electric | trail | avoid | 88 | 1 | 8 | -0.9% |
| germany | cycling-electric | trail | easy slopes | 88 | 0 | 9 | -0.9% |
| germany | cycling-electric | trail | fastest | 88 | 0 | 8 | -0.9% |
| germany | cycling-electric | trail | recommended | 88 | 0 | 8 | -0.9% |
| germany | cycling-electric | trail | shortest | 88 | 0 | 0 |  |
| germany | foot-walking | long | avoid | 50 | 0 | 0 |  |
| germany | foot-walking | long | fastest | 10 | 0 | 0 |  |
| germany | foot-walking | long | recommended | 50 | 0 | 0 |  |
| germany | foot-walking | long | shortest | 50 | 0 | 0 |  |
| germany | foot-walking | medium | avoid | 200 | 1 | 1 | +0.5% |
| germany | foot-walking | medium | fastest | 200 | 1 | 0 |  |
| germany | foot-walking | medium | recommended | 200 | 1 | 0 |  |
| germany | foot-walking | medium | shortest | 200 | 1 | 0 |  |
| germany | foot-walking | trail | avoid | 88 | 1 | 22 | +1.2% |
| germany | foot-walking | trail | fastest | 88 | 0 | 21 | +0.9% |
| germany | foot-walking | trail | recommended | 88 | 0 | 21 | +0.9% |
| germany | foot-walking | trail | shortest | 88 | 0 | 0 |  |
| germany | foot-hiking | long | avoid | 50 | 0 | 0 |  |
| germany | foot-hiking | long | fastest | 10 | 0 | 0 |  |
| germany | foot-hiking | long | recommended | 50 | 0 | 0 |  |
| germany | foot-hiking | long | shortest | 50 | 0 | 0 |  |
| germany | foot-hiking | medium | avoid | 200 | 1 | 0 |  |
| germany | foot-hiking | medium | fastest | 200 | 1 | 0 |  |
| germany | foot-hiking | medium | recommended | 200 | 1 | 0 |  |
| germany | foot-hiking | medium | shortest | 200 | 1 | 0 |  |
| germany | foot-hiking | trail | avoid | 88 | 1 | 17 | -2.7% |
| germany | foot-hiking | trail | fastest | 88 | 0 | 18 | -2.5% |
| germany | foot-hiking | trail | recommended | 88 | 0 | 18 | -2.5% |
| germany | foot-hiking | trail | shortest | 88 | 0 | 0 |  |
| germany | wheelchair | long | avoid | 10 | 0 | 0 |  |
| germany | wheelchair | long | fastest | 10 | 0 | 0 |  |
| germany | wheelchair | long | recommended | 10 | 0 | 0 |  |
| germany | wheelchair | long | restrictions | 10 | 4 | 0 |  |
| germany | wheelchair | long | shortest | 10 | 0 | 0 |  |
| germany | wheelchair | medium | avoid | 200 | 1 | 0 |  |
| germany | wheelchair | medium | fastest | 200 | 1 | 0 |  |
| germany | wheelchair | medium | recommended | 200 | 1 | 0 |  |
| germany | wheelchair | medium | restrictions | 200 | 18 | 0 |  |
| germany | wheelchair | medium | shortest | 200 | 1 | 0 |  |
| germany | wheelchair | trail | avoid | 88 | 49 | 0 |  |
| germany | wheelchair | trail | fastest | 88 | 47 | 0 |  |
| germany | wheelchair | trail | recommended | 88 | 47 | 0 |  |
| germany | wheelchair | trail | restrictions | 88 | 71 | 0 |  |
| germany | wheelchair | trail | shortest | 88 | 47 | 0 |  |

## Response times of recommended routes, ms

| extract | profile | routes | median, upstream | median, patched | range over the rounds, upstream | patched |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| utah | cycling-regular | 581 | 1.9 | 1.9 | 1.6–2.0 | 1.6–2.8 |
| utah | cycling-electric | 581 | 1.6 | 1.8 | 1.6–2.1 | 1.5–2.2 |
| utah | foot-walking | 582 | 3.0 | 2.8 | 2.8–3.5 | 2.5–3.7 |
| utah | foot-hiking | 586 | 3.0 | 3.0 | 2.8–4.4 | 2.6–3.7 |
