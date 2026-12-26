#!/bin/bash
# the program for Windows as one installer: bash tools/pc/build.sh work_dir out.exe [quick|test]   (quick: big and fast; test: the same for an emulator without 32 bits)
# work_dir/node_modules needs: npm i @electron/packager@20 resedit@3 ; work_dir/zip: electron-v*-win32-x64.zip from the releases of Electron (checked against SHASUMS256.txt)
set -e; T=$(cd "$(dirname "$0")" && pwd); W=$(cd "$1" && pwd); O=$2; node "$T/build.js" "$W/out" "$W/node_modules" "$W/zip" win32
V=$(node -p "require('$T/package.json').version"); D=$W/out/Shturm-win32-x64; (cd "$D" && for f in $(find . -maxdepth 1 -type f -printf '%f\n' | tr ' ' '?'); do echo " Delete \"\$INSTDIR\\$f\""; done) > "$W/out/files.nsh"
[ "$3" = test ] && X=-DX64; makensis -V2 ${3:+-DQUICK} $X -DSRC="$D" -DOUT="$O" -DW="$W/out" -DVER="$V" "$T/setup.nsi"; ls -la "$O" | awk '{print $5,$9}'
