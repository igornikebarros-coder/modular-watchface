#!/bin/bash
# Gera dist/ModularGlass-<versao>.apk (WFF, sem código) e valida.
set -euo pipefail
source ~/tools/env.sh
cd "$(dirname "$0")"
BT=$ANDROID_HOME/build-tools/36.0.0
VER=$(grep versionName app/build.gradle.kts | sed 's/.*"\(.*\)".*/\1/')
python3 tools/gen_watchface.py
V=$(java -jar ~/tools/wff/wff-validator.jar 2 app/src/main/res/raw/watchface.xml 2>&1); echo "$V" | tail -1; [[ "$V" == *PASSED* ]] || { echo "$V"; exit 1; }
./gradlew -q --offline :app:assembleRelease
mkdir -p dist; T=$(mktemp -d)
cp app/build/outputs/apk/release/app-release.apk $T/in.apk
python3 - "$T/in.apk" <<'PY'   # WFF = resource-only: remove classes.dex e assinatura antiga
import sys, zipfile, shutil
src = sys.argv[1]; tmp = src + ".tmp"
with zipfile.ZipFile(src) as zi, zipfile.ZipFile(tmp, "w") as zo:
    for it in zi.infolist():
        if it.filename == "classes.dex" or it.filename.startswith("META-INF/"):
            continue
        zo.writestr(it, zi.read(it.filename), compress_type=it.compress_type)
shutil.move(tmp, src)
PY
$BT/zipalign -f -p 4 $T/in.apk $T/al.apk
P=$(cat ~/watchface-signing/password.txt)
$BT/apksigner sign --ks ~/watchface-signing/modularglass.jks --ks-key-alias modularglass \
  --ks-pass pass:$P --key-pass pass:$P --out dist/ModularGlass-$VER.apk $T/al.apk
rm -rf $T dist/*.idsig
$BT/apksigner verify dist/ModularGlass-$VER.apk
java -jar ~/tools/wff/memory-footprint.jar --watch-face dist/ModularGlass-$VER.apk --schema-version 2 --ambient-limit-mb 10 --active-limit-mb 100
echo "OK dist/ModularGlass-$VER.apk"
