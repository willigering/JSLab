; JSLab – Installer (NSIS 3, Modern UI 2, Deutsch)
; Bauen:  makensis -DVERSION=0.1.0 -DSRC=<Ordner mit JSLab.exe usw.> -DOUT=<Ziel.exe> installer/JSLab.nsi
; Installation pro Benutzer ohne Adminrechte nach %LOCALAPPDATA%\Programs\JSLab,
; damit das Auto-Update der App die exe im Installationsordner austauschen darf.

Unicode true
ManifestDPIAware true
SetCompressor /SOLID lzma
RequestExecutionLevel user

!ifndef VERSION
  !define VERSION "0.1.0"
!endif
!ifndef SRC
  !define SRC "..\publish"
!endif
!ifndef OUT
  !define OUT "JSLab-Setup.exe"
!endif

!define APPNAME   "JSLab"
!define FIRMA     "Gering Digital"
!define AUTOR     "Willi Gering"
!define EXE       "JSLab.exe"
!define UNINST_KEY "Software\Microsoft\Windows\CurrentVersion\Uninstall\JSLab"
!define APP_KEY    "Software\Gering Digital\JSLab"
!define WEB       "https://github.com/willigering/JSLab"

!include "MUI2.nsh"
!include "LogicLib.nsh"
!include "FileFunc.nsh"
!include "WordFunc.nsh"
!include "x64.nsh"

Name "${APPNAME} ${VERSION}"
Caption "${APPNAME} ${VERSION} – Setup"
OutFile "${OUT}"
InstallDir "$LOCALAPPDATA\Programs\JSLab"
InstallDirRegKey HKCU "${APP_KEY}" "InstallDir"
BrandingText "${APPNAME} ${VERSION} · ${FIRMA}"
ShowInstDetails nevershow
ShowUninstDetails nevershow

; ---------------------------------------------------------------- Versionsinfo der Setup.exe
VIProductVersion "${VERSION}.0"
VIFileVersion "${VERSION}.0"
VIAddVersionKey /LANG=1031 "ProductName" "${APPNAME}"
VIAddVersionKey /LANG=1031 "ProductVersion" "${VERSION}"
VIAddVersionKey /LANG=1031 "FileVersion" "${VERSION}"
VIAddVersionKey /LANG=1031 "FileDescription" "${APPNAME} ${VERSION} Setup – Der interaktive JavaScript-Trainer"
VIAddVersionKey /LANG=1031 "CompanyName" "${FIRMA}"
VIAddVersionKey /LANG=1031 "LegalCopyright" "Copyright (c) 2026 ${AUTOR}, ${FIRMA}"
VIAddVersionKey /LANG=1031 "Comments" "Installiert JSLab für den aktuellen Benutzer (ohne Adminrechte)."

; ---------------------------------------------------------------- Oberfläche
!define MUI_ICON   "${SRC}/app.ico"
!define MUI_UNICON "${SRC}/app.ico"
!define MUI_ABORTWARNING
!define MUI_ABORTWARNING_TEXT "Möchtest du die Installation von JSLab wirklich abbrechen?"
!define MUI_COMPONENTSPAGE_NODESC

!define MUI_WELCOMEPAGE_TITLE "Willkommen bei JSLab ${VERSION}"
!define MUI_WELCOMEPAGE_TEXT "JSLab ist der interaktive JavaScript-Trainer von ${FIRMA}.$\r$\n$\r$\nDie Installation läuft nur für dein Benutzerkonto und braucht keine Administratorrechte. Ist JSLab schon installiert, wird es einfach aktualisiert – dein Lernstand bleibt erhalten.$\r$\n$\r$\nKlicke auf „Weiter“, um fortzufahren."
!insertmacro MUI_PAGE_WELCOME
!define MUI_LICENSEPAGE_TEXT_TOP "JSLab steht unter der MIT-Lizenz:"
!define MUI_LICENSEPAGE_TEXT_BOTTOM "Die Lizenzen der mitgelieferten Komponenten (Node.js, TypeScript, AvalonEdit, JetBrains Mono u. a.) stehen in THIRD-PARTY-NOTICES.txt. Klicke auf „Annehmen“, um fortzufahren."
!insertmacro MUI_PAGE_LICENSE "${SRC}/LICENSE-crlf.txt"
!insertmacro MUI_PAGE_COMPONENTS
!insertmacro MUI_PAGE_DIRECTORY
!insertmacro MUI_PAGE_INSTFILES
!define MUI_FINISHPAGE_TITLE "JSLab ist bereit"
!define MUI_FINISHPAGE_TEXT "JSLab ${VERSION} wurde installiert.$\r$\n$\r$\nDein Lernstand wird unter %AppData%\JSLab gespeichert. Neue Versionen meldet JSLab beim Start selbst."
!define MUI_FINISHPAGE_RUN "$INSTDIR\${EXE}"
!define MUI_FINISHPAGE_RUN_TEXT "JSLab starten"
!define MUI_FINISHPAGE_SHOWREADME "$INSTDIR\LIESMICH.txt"
!define MUI_FINISHPAGE_SHOWREADME_TEXT "LIESMICH anzeigen"
!define MUI_FINISHPAGE_SHOWREADME_NOTCHECKED
!insertmacro MUI_PAGE_FINISH

!define MUI_UNCONFIRMPAGE_TEXT_TOP "JSLab wird von deinem Computer entfernt.$\r$\n$\r$\nDein Lernstand und deine Einstellungen (%AppData%\JSLab) bleiben erhalten – bei einer erneuten Installation geht es dort weiter, wo du aufgehört hast."
!insertmacro MUI_UNPAGE_CONFIRM
!insertmacro MUI_UNPAGE_INSTFILES

!insertmacro MUI_LANGUAGE "German"

; ---------------------------------------------------------------- Hilfsfunktionen

; Läuft JSLab noch? Eine laufende exe lässt sich nicht zum Schreiben öffnen.
!macro WarteBisGeschlossen UN
Function ${UN}WarteBisGeschlossen
  ${If} ${FileExists} "$INSTDIR\${EXE}"
    nochmal:
    ClearErrors
    FileOpen $0 "$INSTDIR\${EXE}" a
    ${If} ${Errors}
      MessageBox MB_RETRYCANCEL|MB_ICONEXCLAMATION "JSLab läuft noch.$\r$\n$\r$\nBitte schließe JSLab (dein Fortschritt wird dabei gespeichert) und klicke dann auf „Wiederholen“." /SD IDCANCEL IDRETRY nochmal
      Abort
    ${EndIf}
    FileClose $0
  ${EndIf}
FunctionEnd
!macroend
!insertmacro WarteBisGeschlossen ""
!insertmacro WarteBisGeschlossen "un."


Function .onInit
  ; Upgrade: den bisherigen Installationsordner verwenden (InstallDirRegKey); sonst Standard.
FunctionEnd

; ---------------------------------------------------------------- Abschnitte

Section "JSLab (erforderlich)" SecApp
  SectionIn RO
  SetOutPath "$INSTDIR"
  Call WarteBisGeschlossen
  ; Reste eines früheren Auto-Updates aufräumen
  Delete "$INSTDIR\${EXE}.old"
  Delete "$INSTDIR\LIESMICH.txt.old"
  Delete "$INSTDIR\LICENSE.old"
  Delete "$INSTDIR\THIRD-PARTY-NOTICES.txt.old"
  File "${SRC}/${EXE}"
  File "${SRC}/LIESMICH.txt"
  File "${SRC}/LICENSE"
  File "${SRC}/THIRD-PARTY-NOTICES.txt"
  ; Mitgeliefertes Node.js plus TypeScript – bei Updates komplett ersetzen
  RMDir /r "$INSTDIR\python"
  RMDir /r "$INSTDIR\node"
  File /r "${SRC}/node"
  WriteUninstaller "$INSTDIR\Uninstall.exe"

  ; Startmenü
  CreateShortcut "$SMPROGRAMS\JSLab.lnk" "$INSTDIR\${EXE}" "" "$INSTDIR\${EXE}" 0 SW_SHOWNORMAL "" "JSLab – Der interaktive JavaScript-Trainer"

  ; Eintrag unter „Apps & Features“ (pro Benutzer)
  WriteRegStr HKCU "${APP_KEY}" "InstallDir" "$INSTDIR"
  WriteRegStr HKCU "${UNINST_KEY}" "DisplayName" "${APPNAME}"
  WriteRegStr HKCU "${UNINST_KEY}" "DisplayVersion" "${VERSION}"
  WriteRegStr HKCU "${UNINST_KEY}" "Publisher" "${FIRMA}"
  WriteRegStr HKCU "${UNINST_KEY}" "DisplayIcon" "$INSTDIR\${EXE},0"
  WriteRegStr HKCU "${UNINST_KEY}" "InstallLocation" "$INSTDIR"
  WriteRegStr HKCU "${UNINST_KEY}" "UninstallString" '"$INSTDIR\Uninstall.exe"'
  WriteRegStr HKCU "${UNINST_KEY}" "QuietUninstallString" '"$INSTDIR\Uninstall.exe" /S'
  WriteRegStr HKCU "${UNINST_KEY}" "URLInfoAbout" "${WEB}"
  WriteRegStr HKCU "${UNINST_KEY}" "HelpLink" "${WEB}"
  WriteRegStr HKCU "${UNINST_KEY}" "URLUpdateInfo" "${WEB}/releases/latest"
  WriteRegDWORD HKCU "${UNINST_KEY}" "NoModify" 1
  WriteRegDWORD HKCU "${UNINST_KEY}" "NoRepair" 1
  ${GetSize} "$INSTDIR" "/S=0K" $0 $1 $2
  IntFmt $0 "0x%08X" $0
  WriteRegDWORD HKCU "${UNINST_KEY}" "EstimatedSize" "$0"
SectionEnd

Section "Desktop-Verknüpfung" SecDesktop
  CreateShortcut "$DESKTOP\JSLab.lnk" "$INSTDIR\${EXE}" "" "$INSTDIR\${EXE}" 0 SW_SHOWNORMAL "" "JSLab – Der interaktive JavaScript-Trainer"
SectionEnd

; ---------------------------------------------------------------- Deinstallation

Section "Uninstall"
  Call un.WarteBisGeschlossen
  Delete "$INSTDIR\${EXE}"
  Delete "$INSTDIR\${EXE}.old"
  Delete "$INSTDIR\LIESMICH.txt"
  Delete "$INSTDIR\LIESMICH.txt.old"
  Delete "$INSTDIR\LICENSE"
  Delete "$INSTDIR\LICENSE.old"
  Delete "$INSTDIR\THIRD-PARTY-NOTICES.txt"
  Delete "$INSTDIR\THIRD-PARTY-NOTICES.txt.old"
  Delete "$INSTDIR\Uninstall.exe"
  RMDir /r "$INSTDIR\python"
  RMDir /r "$INSTDIR\node"
  RMDir "$INSTDIR"
  Delete "$SMPROGRAMS\JSLab.lnk"
  Delete "$DESKTOP\JSLab.lnk"
  DeleteRegKey HKCU "${UNINST_KEY}"
  DeleteRegKey HKCU "${APP_KEY}"
  DeleteRegKey /ifempty HKCU "Software\Gering Digital"
  ; Lernstand (%AppData%\JSLab) bleibt absichtlich erhalten.
SectionEnd
