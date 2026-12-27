#!/bin/bash
# removed while it runs (must refuse), then after it is closed: bash un32.sh
cd /tmp/claude-0/s/820588600785/scratchpad/pc; L=wine32/drive_c/users/root/AppData/Local; echo keep > $L/Shturm/progress; openbox 2>/dev/null & (SHT_HIDE=1 ./w32.sh 22 'C:\users\root\AppData\Local\Programs\Shturm\Shturm.exe' > i32b.log 2>&1 &) ; sleep 9
echo "--- while it runs:"; ./w32.sh 20 'C:\users\root\AppData\Local\Programs\Shturm\Uninstall.exe' /S; sleep 4; ls $L/Programs/Shturm | wc -l; sleep 11
echo "--- closed:"; ./w32.sh 20 'C:\users\root\AppData\Local\Programs\Shturm\Uninstall.exe' /S; sleep 6; ls $L/Programs/Shturm 2>&1 | head -4; ls wine32/drive_c/users/root/Desktop "wine32/drive_c/users/root/AppData/Roaming/Microsoft/Windows/Start Menu/Programs" | tr '\n' ' '; echo; ls $L/Shturm | tr '\n' ' '; ./w32.sh 20 reg query 'HKCU\Software\Microsoft\Windows\CurrentVersion\Uninstall\Shturm' 2>&1 | tail -1
