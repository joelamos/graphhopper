#!/usr/bin/env bash
# Build openrouteservice once, against graphhopper-core from the base commit. The patched ors.jar is the same file with
# graphhopper-core from the patched commit, so nothing else can differ.
set -euo pipefail
source scripts/env.sh
fetch() { # repository commit folder
  git init -q "$3" && git -C "$3" fetch -q --depth 1 "https://github.com/$1" "$2" && git -C "$3" checkout -q FETCH_HEAD
}
mvn_() { mvn -B -ntp -q -DskipTests "$@"; }
modules=core,web-api,reader-gtfs,map-matching
fetch GIScience/graphhopper "$GRAPHHOPPER_UPSTREAM" work/gh-upstream
fetch joelamos/graphhopper "$GRAPHHOPPER_PATCHED" work/gh-patched
fetch GIScience/openrouteservice "$OPENROUTESERVICE" work/ors
(cd work/gh-upstream && mvn_ -pl $modules -am install)
(cd work/gh-patched && mvn_ -pl core -am package)
(cd work/ors && mvn_ -Dgraphhopper.version=4.17-SNAPSHOT -pl ors-api -am package)
core=graphhopper-core-4.17-SNAPSHOT.jar
mkdir -p jars/tools work/swap/BOOT-INF/lib
cp work/ors/ors-api/target/ors.jar jars/ors-upstream.jar
cp work/ors/ors-api/target/ors.jar jars/ors-patched.jar
cp work/gh-patched/core/target/$core work/swap/BOOT-INF/lib/
(cd work/swap && jar -u -0 -f ../../jars/ors-patched.jar BOOT-INF/lib/$core)
python3 - <<'PY'
import io, zipfile
a, b = zipfile.ZipFile("jars/ors-upstream.jar"), zipfile.ZipFile("jars/ors-patched.jar")
assert sorted(a.namelist()) == sorted(b.namelist())
changed = [n for n in a.namelist() if a.read(n) != b.read(n)]
print("different in ors.jar:", changed)
x, y = (zipfile.ZipFile(io.BytesIO(z.read(changed[0]))) for z in (a, b))
print("different in graphhopper-core:", sorted(n for n in set(x.namelist()) | set(y.namelist())
      if n not in x.namelist() or n not in y.namelist() or x.read(n) != y.read(n)))
PY
(cd jars && unzip -q ors-upstream.jar 'BOOT-INF/lib/*' && mv BOOT-INF/lib lib && rmdir BOOT-INF)
mkdir jars/upstream-core jars/patched-core
mv jars/lib/$core jars/upstream-core/
cp work/gh-patched/core/target/$core jars/patched-core/
javac -cp "jars/upstream-core/*:jars/lib/*" -d jars/tools scripts/*.java
