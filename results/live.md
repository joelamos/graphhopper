Public service and upstream build:

| extract | profile | options | map data of the public service | requests | no route from either | a route from only one | a route from both | the same route | at least 95% shared | patched ≠ upstream |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| germany | cycling-electric | recommended | 2026-12-13 | 50 | 0 | 0 | 50 | 8 | 46 | 1 |
| germany | cycling-electric | shortest | 2026-12-13 | 50 | 0 | 0 | 50 | 13 | 48 | 0 |
| germany | cycling-electric | avoid | 2026-12-13 | 50 | 0 | 0 | 50 | 7 | 46 | 1 |
| germany | cycling-mountain | recommended | 2026-12-13 | 50 | 0 | 0 | 50 | 8 | 44 | 0 |
| germany | cycling-mountain | shortest | 2026-12-13 | 50 | 0 | 0 | 50 | 13 | 48 | 0 |
| germany | cycling-mountain | avoid | 2026-12-13 | 50 | 0 | 0 | 50 | 9 | 43 | 0 |
| germany | cycling-regular | recommended | 2026-12-06 | 50 | 0 | 0 | 50 | 3 | 45 | 1 |
| germany | cycling-regular | shortest | 2026-12-06 | 50 | 0 | 0 | 50 | 6 | 48 | 0 |
| germany | cycling-regular | avoid | 2026-12-06 | 50 | 0 | 0 | 50 | 3 | 45 | 1 |
| germany | cycling-road | recommended | 2026-12-20 | 50 | 0 | 0 | 50 | 23 | 45 | 0 |
| germany | cycling-road | shortest | 2026-12-20 | 50 | 0 | 0 | 50 | 25 | 47 | 0 |
| germany | cycling-road | avoid | 2026-12-20 | 50 | 0 | 0 | 50 | 23 | 45 | 0 |
| germany | cycling-electric | fastest | 2026-12-13 | 10 | 0 | 0 | 10 | 2 | 10 | 0 |
| germany | cycling-mountain | fastest | 2026-12-13 | 10 | 0 | 0 | 10 | 0 | 9 | 0 |
| germany | cycling-regular | fastest | 2026-12-06 | 10 | 0 | 0 | 10 | 0 | 9 | 0 |
| germany | cycling-road | fastest | 2026-12-20 | 10 | 0 | 0 | 10 | 5 | 10 | 0 |
| germany | foot-hiking | fastest | 2026-12-20 | 10 | 0 | 0 | 10 | 7 | 10 | 0 |
| germany | foot-walking | fastest | 2026-12-13 | 10 | 0 | 0 | 10 | 2 | 10 | 0 |
| germany | foot-hiking | recommended | 2026-12-20 | 50 | 0 | 0 | 50 | 33 | 49 | 0 |
| germany | foot-hiking | shortest | 2026-12-20 | 50 | 0 | 0 | 50 | 38 | 49 | 0 |
| germany | foot-hiking | avoid | 2026-12-20 | 50 | 0 | 0 | 50 | 34 | 49 | 0 |
| germany | foot-walking | recommended | 2026-12-13 | 50 | 0 | 0 | 50 | 17 | 49 | 0 |
| germany | foot-walking | shortest | 2026-12-13 | 50 | 0 | 0 | 50 | 17 | 45 | 0 |
| germany | foot-walking | avoid | 2026-12-13 | 50 | 0 | 0 | 50 | 17 | 47 | 0 |
| germany | cycling-electric | easy slopes | 2026-12-13 | 23 | 0 | 0 | 23 | 16 | 18 | 0 |
| germany | cycling-mountain | easy slopes | 2026-12-13 | 23 | 0 | 0 | 23 | 14 | 17 | 2 |
| germany | cycling-regular | easy slopes | 2026-12-06 | 23 | 0 | 0 | 23 | 16 | 17 | 3 |
| germany | cycling-road | easy slopes | 2026-12-20 | 23 | 0 | 0 | 23 | 17 | 17 | 1 |
| germany | wheelchair | recommended | 2026-12-13 | 10 | 0 | 1 | 9 | 1 | 7 | 0 |
| germany | wheelchair | shortest | 2026-12-13 | 10 | 0 | 0 | 10 | 0 | 9 | 0 |
| germany | wheelchair | avoid | 2026-12-13 | 10 | 0 | 0 | 10 | 1 | 8 | 0 |
| germany | wheelchair | restrictions | 2026-12-13 | 10 | 4 | 0 | 6 | 1 | 5 | 0 |
| utah | cycling-electric | recommended | 2026-12-13 | 26 | 1 | 0 | 25 | 22 | 22 | 4 |
| utah | cycling-mountain | recommended | 2026-12-13 | 25 | 1 | 0 | 24 | 22 | 22 | 2 |
| utah | cycling-regular | recommended | 2026-12-06 | 25 | 1 | 0 | 24 | 21 | 21 | 3 |
| utah | cycling-road | recommended | 2026-12-13 | 25 | 2 | 0 | 23 | 20 | 20 | 2 |
| utah | foot-hiking | recommended | 2026-12-20 | 26 | 1 | 0 | 25 | 24 | 24 | 9 |
| utah | foot-walking | recommended | 2026-12-13 | 25 | 1 | 0 | 24 | 22 | 22 | 7 |
| utah | wheelchair | recommended | 2026-12-13 | 25 | 11 | 6 | 8 | 7 | 7 | 0 |
| **total** | | | | 1269 | 22 | 7 | 1240 | 517 | 1132 | 37 |

Routes that the patch changes:

| extract | profile | options | trip | public = upstream | public route shared with upstream | with patched |
| --- | --- | --- | ---: | --- | ---: | ---: |
| germany | cycling-electric | recommended | 14812 | no | 5% | 35% |
| germany | cycling-electric | avoid | 14812 | no | 5% | 35% |
| germany | cycling-regular | recommended | 14812 | no | 66% | 99% |
| germany | cycling-regular | avoid | 14812 | no | 66% | 99% |
| germany | cycling-mountain | easy slopes | 912 | no | 52% | 62% |
| germany | cycling-mountain | easy slopes | 9484 | no | 98% | 96% |
| germany | cycling-regular | easy slopes | 2236 | no | 99% | 100% |
| germany | cycling-regular | easy slopes | 2484 | no | 34% | 18% |
| germany | cycling-regular | easy slopes | 7056 | yes | 100% | 99% |
| germany | cycling-road | easy slopes | 9484 | yes | 100% | 66% |
| utah | cycling-electric | recommended | 0 | no | 13% | 23% |
| utah | cycling-electric | recommended | 112 | yes | 100% | 69% |
| utah | cycling-electric | recommended | 240 | yes | 100% | 74% |
| utah | cycling-mountain | recommended | 0 | yes | 100% | 51% |
| utah | cycling-mountain | recommended | 144 | no | 43% | 54% |
| utah | cycling-regular | recommended | 0 | no | 13% | 23% |
| utah | cycling-regular | recommended | 112 | yes | 100% | 69% |
| utah | cycling-regular | recommended | 240 | yes | 100% | 74% |
| utah | cycling-road | recommended | 112 | yes | 100% | 87% |
| utah | cycling-road | recommended | 288 | yes | 100% | 97% |
| utah | cycling-electric | recommended | 291 | yes | 100% | 33% |
| utah | foot-hiking | recommended | 4 | yes | 100% | 36% |
| utah | foot-hiking | recommended | 0 | yes | 100% | 27% |
| utah | foot-hiking | recommended | 112 | yes | 100% | 95% |
| utah | foot-hiking | recommended | 144 | yes | 100% | 100% |
| utah | foot-hiking | recommended | 272 | yes | 100% | 77% |
| utah | foot-hiking | recommended | 320 | yes | 100% | 72% |
| utah | foot-hiking | recommended | 336 | yes | 100% | 24% |
| utah | foot-hiking | recommended | 352 | yes | 100% | 52% |
| utah | foot-hiking | recommended | 384 | yes | 100% | 12% |
| utah | foot-walking | recommended | 0 | no | 79% | 78% |
| utah | foot-walking | recommended | 112 | yes | 100% | 98% |
| utah | foot-walking | recommended | 144 | yes | 100% | 100% |
| utah | foot-walking | recommended | 288 | yes | 100% | 58% |
| utah | foot-walking | recommended | 320 | yes | 100% | 73% |
| utah | foot-walking | recommended | 336 | yes | 100% | 80% |
| utah | foot-walking | recommended | 352 | yes | 100% | 72% |
