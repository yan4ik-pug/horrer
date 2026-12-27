#!/bin/bash
# the installer as a person sees it (wine with 32 bits): pictures shot/i32_*.png : bash inst32.sh file.exe
cd /tmp/claude-0/s/820588600785/scratchpad/pc; cp "$1" wine32/drive_c/Shturm-Setup.exe; openbox 2>/dev/null &
for n in Arial "Segoe UI" Tahoma "MS Shell Dlg" "MS Shell Dlg 2"; do ./w32.sh 20 reg add 'HKCU\Software\Wine\Fonts\Replacements' /v "$n" /d "Liberation Sans" /f >/dev/null 2>&1; done
s(){ import -window root shot/i32_$1.png; }
SHT_HIDE=$HIDE ./w32.sh 110 'C:\Shturm-Setup.exe' > i32.log 2>&1 &
for i in $(seq 1 40); do sleep .5; xdotool search --name 'Штурм' >/dev/null 2>&1 && break; done; sleep 1.5; s 1; xdotool search --name 'Штурм' getwindowname %@; xdotool key Return; sleep 4; s 2; U="wine32/drive_c/users/root/AppData/Local/Programs/Shturm"
for i in $(seq 1 60); do sleep 1; [ -f "$U/Uninstall.exe" ] && break; done; echo "after $i s"; sleep 3; s 3; ls "$U" | wc -l; ls wine32/drive_c/users/root/Desktop; xdotool key Return; sleep 14; s 4; ls wine32/drive_c/users/root/AppData/Local/Shturm 2>/dev/null; cat wine32/drive_c/users/root/AppData/Local/Shturm/log.txt 2>/dev/null | tail -8; tail -3 i32.log
