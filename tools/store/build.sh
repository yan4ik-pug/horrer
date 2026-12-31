#!/bin/bash
# the game for the shops: bash tools/store/build.sh work_dir [version_name] [version_number]
# work_dir holds: sdk (Android SDK), app/node_modules (@capacitor/* 8.4.3), upload.jks and upload.txt (the key; never in the repository)
set -e; R=$(cd "$(dirname "$0")/../.." && pwd); W=$(cd "$1" && pwd); VN=${2:-1.0}; VC=${3:-1}; A=$W/app
python3 "$R/tools/app/site.py" "$W/site"; rm -rf "$A/www"; mkdir -p "$A/www"; cp -r "$W/site/." "$A/www/"
rm -rf "$A/www/"{sw.js,pc.json,pc,.nojekyll,.git,app.webmanifest} "$A"/www/app/s_*.jpg
python3 - "$A/www/index.html" <<'P'
import sys,re
p=sys.argv[1];s=open(p,encoding='utf8').read()
assert s.count('<script>window.SITE=1</script>')==1
s=s.replace('<script>window.SITE=1</script>','<script>window.SITE=1;window.STORE=1</script>')
s=re.sub(r'<link rel="(manifest|apple-touch-startup-image)"[^>]*>\n?','',s);open(p,'w',encoding='utf8').write(s)
P
cp "$R/tools/store/capacitor.config.json" "$A/"; cd "$A"
[ -d android ] || npx cap add android; [ -d ios ] || npx cap add ios --packagemanager SPM
npx cap copy; python3 "$R/tools/store/patch.py" "$A" "$VN" "$VC"
if [ -f "$W/upload.jks" ]; then
 export ANDROID_HOME=$W/sdk; P=$(cat "$W/upload.txt"); cd android
 /opt/gradle/bin/gradle --no-daemon -q bundleRelease assembleRelease -PKS="$W/upload.jks" -PKP="$P"
 mkdir -p "$W/out"; cp app/build/outputs/bundle/release/app-release.aab "$W/out/Shturm-$VN-GooglePlay.aab"; cp app/build/outputs/apk/release/app-release.apk "$W/out/Shturm-$VN-Android.apk"; ls -l "$W/out"
fi
