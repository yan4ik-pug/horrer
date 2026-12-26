; the installer of the program: makensis -DSRC=folder -DOUT=file -DW=folder_with_icons -DVER=1.0.0 setup.nsi
Unicode true
!ifdef X64
Target amd64-unicode ; only for the test in an emulator without 32 bits
!endif
!include MUI2.nsh
!include LogicLib.nsh
!include WinVer.nsh
!include x64.nsh
!include FileFunc.nsh
!define NAME "Штурм: Пустеля"
!define LINK "Штурм Пустеля"
!define REG "Software\Microsoft\Windows\CurrentVersion\Uninstall\Shturm"
Name "${NAME}"
Caption "${NAME}"
OutFile "${OUT}"
InstallDir "$LOCALAPPDATA\Programs\Shturm"
RequestExecutionLevel user
!ifdef QUICK
SetCompressor zlib
!else
SetCompressor /SOLID lzma
SetCompressorDictSize 128
!endif
ShowInstDetails nevershow
ShowUninstDetails nevershow
AutoCloseWindow true
BrandingText " "
!define MUI_ICON "${W}/icon.ico"
!define MUI_UNICON "${W}/icon.ico"
!define MUI_HEADERIMAGE
!define MUI_HEADERIMAGE_RIGHT
!define MUI_HEADERIMAGE_BITMAP "${W}/head.bmp"
!define MUI_HEADERIMAGE_UNBITMAP "${W}/head.bmp"
!define MUI_BGCOLOR "0D1117"
!define MUI_TEXTCOLOR "F4EAD8"
!define MUI_INSTFILESPAGE_COLORS "FF8A2A 0D1117"
!define MUI_PAGE_HEADER_TEXT "Встановлюю гру"
!define MUI_PAGE_HEADER_SUBTEXT "Кілька секунд, і гра запуститься сама."
!insertmacro MUI_PAGE_INSTFILES
!define MUI_PAGE_HEADER_TEXT "Видалення гри"
!define MUI_PAGE_HEADER_SUBTEXT " "
!insertmacro MUI_UNPAGE_INSTFILES
!insertmacro MUI_LANGUAGE "Ukrainian"
VIProductVersion "${VER}.0"
VIAddVersionKey /LANG=1058 "ProductName" "${NAME}"
VIAddVersionKey /LANG=1058 "FileDescription" "${NAME}: встановлення"
VIAddVersionKey /LANG=1058 "CompanyName" "Штурм"
VIAddVersionKey /LANG=1058 "LegalCopyright" ""
VIAddVersionKey /LANG=1058 "FileVersion" "${VER}"
VIAddVersionKey /LANG=1058 "ProductVersion" "${VER}"

; waits until the running game is closed: its file can be written only then
!macro CLOSED un
Function ${un}closed
 ${DoWhile} ${FileExists} "$INSTDIR\Shturm.exe"
  ClearErrors
  FileOpen $0 "$INSTDIR\Shturm.exe" a
  ${IfNot} ${Errors}
   FileClose $0
   ${ExitDo}
  ${EndIf}
  MessageBox MB_RETRYCANCEL|MB_ICONEXCLAMATION "Гра зараз відкрита. Закрий її і натисни «Повторити»." /SD IDCANCEL IDRETRY +2
  Abort
 ${Loop}
FunctionEnd
!macroend
!insertmacro CLOSED ""
!insertmacro CLOSED "un."

Function .onInit
 System::Call 'kernel32::CreateMutex(p 0, i 0, t "ShturmSetup") p .r1 ?e'
 Pop $0
 ${If} $0 = 183
  Abort
 ${EndIf}
 ${IfNot} ${RunningX64}
 ${OrIfNot} ${AtLeastWin10}
  MessageBox MB_OK|MB_ICONSTOP "Для гри потрібна 64-бітна Windows 10 або новіша." /SD IDOK
  Abort
 ${EndIf}
FunctionEnd

Section
 Call closed
 SetOutPath "$INSTDIR"
 RMDir /r "$INSTDIR\resources"
 RMDir /r "$INSTDIR\locales"
 File /r "${SRC}/*.*"
 WriteUninstaller "$INSTDIR\Uninstall.exe"
 CreateShortcut "$DESKTOP\${LINK}.lnk" "$INSTDIR\Shturm.exe"
 CreateShortcut "$SMPROGRAMS\${LINK}.lnk" "$INSTDIR\Shturm.exe"
 WriteRegStr HKCU "${REG}" "DisplayName" "${NAME}"
 WriteRegStr HKCU "${REG}" "DisplayIcon" "$INSTDIR\Shturm.exe"
 WriteRegStr HKCU "${REG}" "DisplayVersion" "${VER}"
 WriteRegStr HKCU "${REG}" "Publisher" "Штурм"
 WriteRegStr HKCU "${REG}" "InstallLocation" "$INSTDIR"
 WriteRegStr HKCU "${REG}" "UninstallString" '"$INSTDIR\Uninstall.exe"'
 WriteRegStr HKCU "${REG}" "QuietUninstallString" '"$INSTDIR\Uninstall.exe" /S'
 WriteRegDWORD HKCU "${REG}" "NoModify" 1
 WriteRegDWORD HKCU "${REG}" "NoRepair" 1
 ${GetSize} "$INSTDIR" "/S=0K" $0 $1 $2
 WriteRegDWORD HKCU "${REG}" "EstimatedSize" $0
SectionEnd

Function .onInstSuccess
 IfSilent +2
 Exec '"$INSTDIR\Shturm.exe"'
FunctionEnd

Function un.onInit
 MessageBox MB_YESNO|MB_ICONQUESTION "Видалити гру «${NAME}» з комп’ютера?" /SD IDYES IDYES +2
 Abort
FunctionEnd

Section "Uninstall"
 Call un.closed
 Delete "$DESKTOP\${LINK}.lnk"
 Delete "$SMPROGRAMS\${LINK}.lnk"
 RMDir /r "$INSTDIR\resources"
 RMDir /r "$INSTDIR\locales"
 !include "${W}/files.nsh"
 Delete "$INSTDIR\Uninstall.exe"
 RMDir "$INSTDIR"
 DeleteRegKey HKCU "${REG}"
 MessageBox MB_YESNO|MB_ICONQUESTION|MB_DEFBUTTON2 "Видалити також твої скіни, гроші й нік?$\r$\nЯкщо колись повернешся до гри, краще залишити." /SD IDNO IDNO keep
 RMDir /r "$LOCALAPPDATA\Shturm"
 keep:
 RMDir /r "$LOCALAPPDATA\Shturm\files"
 Delete "$LOCALAPPDATA\Shturm\game.json"
 Delete "$LOCALAPPDATA\Shturm\full.json"
SectionEnd
