#!/bin/bash
# bash store/build.sh work_dir version_name version_number ; work_dir: sdk, app/node_modules (@capacitor/* 8), upload.jks, upload.txt (never in the repository)
set -e; R=$(cd "$(dirname "$0")/.." && pwd); W=$(cd "$1" && pwd); A=$W/app; rm -rf "$A/www"; mkdir -p "$A/www" "$W/out"
cp -r "$R"/{index.html,game.js,art.js,credits.js,ui.js,fonts,img,snd} "$A/www/"; cd "$A"
echo '{"appId":"com.riy.skywar","appName":"Рій: Війна в небі","webDir":"www","backgroundColor":"#0c1c27"}' > capacitor.config.json
[ -d android ] || npx cap add android; npx cap sync android; python3 "$R/store/patch.py" "$A" "$2" "$3" "$R/store/icon512.png"
export ANDROID_HOME=$W/sdk; P=$(cat "$W/upload.txt"); cd android; /opt/gradle/bin/gradle --no-daemon -q bundleRelease assembleRelease -PKS="$W/upload.jks" -PKP="$P"
cp app/build/outputs/bundle/release/app-release.aab "$W/out/Riy-$2-GooglePlay.aab"; cp app/build/outputs/apk/release/app-release.apk "$W/out/Riy-$2-Android.apk"; ls -l "$W/out"
