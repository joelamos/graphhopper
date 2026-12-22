| extract | profile | options | map data of the public service | routes | public = upstream | at least 95% shared | public ≠ upstream, patched = upstream | patched ≠ upstream |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| germany | cycling-electric | recommended | 2026-12-13 | 50 | 8 | 46 | 41 | 1 |
| germany | cycling-electric | shortest | 2026-12-13 | 50 | 13 | 48 | 37 | 0 |
| germany | cycling-electric | avoid | 2026-12-13 | 50 | 7 | 46 | 42 | 1 |
| germany | cycling-mountain | recommended | 2026-12-13 | 50 | 8 | 44 | 42 | 0 |
| germany | cycling-mountain | shortest | 2026-12-13 | 50 | 13 | 48 | 37 | 0 |
| germany | cycling-mountain | avoid | 2026-12-13 | 50 | 9 | 43 | 41 | 0 |
| germany | cycling-regular | recommended | 2026-12-06 | 50 | 3 | 45 | 46 | 1 |
| germany | cycling-regular | shortest | 2026-12-06 | 50 | 6 | 48 | 44 | 0 |
| germany | cycling-regular | avoid | 2026-12-06 | 50 | 3 | 45 | 46 | 1 |
| germany | cycling-road | recommended | 2026-12-20 | 50 | 23 | 45 | 27 | 0 |
| germany | cycling-road | shortest | 2026-12-20 | 50 | 25 | 47 | 25 | 0 |
| germany | cycling-road | avoid | 2026-12-20 | 50 | 23 | 45 | 27 | 0 |
| germany | cycling-electric | fastest | 2026-12-13 | 10 | 2 | 10 | 8 | 0 |
| germany | cycling-mountain | fastest | 2026-12-13 | 10 | 0 | 9 | 10 | 0 |
| germany | cycling-regular | fastest | 2026-12-06 | 10 | 0 | 9 | 10 | 0 |
| germany | cycling-road | fastest | 2026-12-20 | 10 | 5 | 10 | 5 | 0 |
| germany | foot-hiking | fastest | 2026-12-20 | 10 | 7 | 10 | 3 | 0 |
| germany | foot-walking | fastest | 2026-12-13 | 10 | 2 | 10 | 8 | 0 |
| germany | foot-hiking | recommended | 2026-12-20 | 50 | 33 | 49 | 17 | 0 |
| germany | foot-hiking | shortest | 2026-12-20 | 50 | 38 | 49 | 12 | 0 |
| germany | foot-hiking | avoid | 2026-12-20 | 50 | 34 | 49 | 16 | 0 |
| germany | foot-walking | recommended | 2026-12-13 | 50 | 17 | 49 | 33 | 0 |
| germany | foot-walking | shortest | 2026-12-13 | 50 | 17 | 45 | 33 | 0 |
| germany | foot-walking | avoid | 2026-12-13 | 50 | 17 | 47 | 33 | 0 |
| germany | cycling-electric | easy slopes | 2026-12-13 | 23 | 16 | 18 | 7 | 0 |
| germany | cycling-mountain | easy slopes | 2026-12-13 | 23 | 14 | 17 | 7 | 2 |
| germany | cycling-regular | easy slopes | 2026-12-06 | 23 | 16 | 17 | 5 | 3 |
| germany | cycling-road | easy slopes | 2026-12-20 | 23 | 17 | 17 | 6 | 1 |
| germany | wheelchair | recommended | 2026-12-13 | 10 | 1 | 7 | 9 | 0 |
| germany | wheelchair | shortest | 2026-12-13 | 10 | 0 | 9 | 10 | 0 |
| germany | wheelchair | avoid | 2026-12-13 | 10 | 1 | 8 | 9 | 0 |
| germany | wheelchair | restrictions | 2026-12-13 | 10 | 4 | 8 | 6 | 0 |
| utah | cycling-electric | recommended | 2026-12-13 | 25 | 22 | 22 | 2 | 3 |
| utah | cycling-mountain | recommended | 2026-12-13 | 25 | 23 | 23 | 1 | 2 |
| utah | cycling-regular | recommended | 2026-12-06 | 25 | 22 | 22 | 2 | 3 |
| utah | cycling-road | recommended | 2026-12-13 | 25 | 22 | 22 | 3 | 2 |
| utah | cycling-electric | recommended | 2026-12-13 | 1 | 1 | 1 | 0 | 1 |
| utah | foot-hiking | recommended | 2026-12-20 | 1 | 1 | 1 | 0 | 1 |
| utah | foot-hiking | recommended | 2026-12-20 | 25 | 24 | 24 | 1 | 8 |
| utah | foot-walking | recommended | 2026-12-13 | 25 | 23 | 23 | 1 | 7 |
| utah | wheelchair | recommended | 2026-12-13 | 25 | 18 | 18 | 7 | 0 |
| **total** | | | | 1269 | 538 | 1153 | 719 | 37 |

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
