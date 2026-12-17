!include "MUI2.nsh"

Name "Asteroid Invaders"
OutFile "..\dist\AsteroidInvaders_Setup.exe"
InstallDir "$LOCALAPPDATA\AsteroidInvaders"
InstallDirRegKey HKCU "Software\AsteroidInvaders" "InstallDir"
RequestExecutionLevel user
Unicode True
SetCompressor /SOLID lzma

!define MUI_ICON "..\Asteroids A.ico"
!define MUI_UNICON "..\Asteroids A.ico"
!define MUI_ABORTWARNING
!define MUI_FINISHPAGE_NOAUTOCLOSE
!define MUI_FINISHPAGE_TEXT "Asteroid Invaders has been installed.$\r$\n$\r$\nDesktop shortcuts 'Asteroids A' (Ctrl+Alt+A) and 'Asteroids B' (Ctrl+Alt+B) have been created."

!insertmacro MUI_PAGE_WELCOME
!insertmacro MUI_PAGE_LICENSE "..\LICENSE"
!insertmacro MUI_PAGE_DIRECTORY
!insertmacro MUI_PAGE_INSTFILES
!insertmacro MUI_PAGE_FINISH

!insertmacro MUI_UNPAGE_CONFIRM
!insertmacro MUI_UNPAGE_INSTFILES

!insertmacro MUI_LANGUAGE "English"

Section "Asteroid Invaders" SecMain
  SetOutPath "$INSTDIR"

  File "..\Asteroid_Invaders_on_Earth_A.py"
  File "..\Asteroid_Invaders_in_Space_B.py"
  File "..\Asteroids A.ico"
  File "..\Asteroids B.ico"
  File "..\LICENSE"

  ; Private self-contained Python + Tkinter runtime (no system Python required)
  SetOutPath "$INSTDIR\python"
  File /r "..\build\python\*.*"

  ; Desktop shortcuts (populated automatically)
  SetOutPath "$INSTDIR"
  CreateShortcut "$DESKTOP\Asteroids A.lnk" \
    "$INSTDIR\python\pythonw.exe" \
    '"$INSTDIR\Asteroid_Invaders_on_Earth_A.py"' \
    "$INSTDIR\Asteroids A.ico" 0 SW_SHOWNORMAL ALT|CONTROL|A \
    "Asteroid Invaders A: plays over your own desktop."

  CreateShortcut "$DESKTOP\Asteroids B.lnk" \
    "$INSTDIR\python\pythonw.exe" \
    '"$INSTDIR\Asteroid_Invaders_in_Space_B.py" --background black' \
    "$INSTDIR\Asteroids B.ico" 0 SW_SHOWNORMAL ALT|CONTROL|B \
    "Asteroid Invaders B: plays on black space."

  ; Start Menu shortcuts
  CreateDirectory "$SMPROGRAMS\Asteroid Invaders"
  CreateShortcut "$SMPROGRAMS\Asteroid Invaders\Asteroids A.lnk" \
    "$INSTDIR\python\pythonw.exe" \
    '"$INSTDIR\Asteroid_Invaders_on_Earth_A.py"' \
    "$INSTDIR\Asteroids A.ico" 0 SW_SHOWNORMAL "" \
    "Asteroid Invaders A: plays over your own desktop."
  CreateShortcut "$SMPROGRAMS\Asteroid Invaders\Asteroids B.lnk" \
    "$INSTDIR\python\pythonw.exe" \
    '"$INSTDIR\Asteroid_Invaders_in_Space_B.py" --background black' \
    "$INSTDIR\Asteroids B.ico" 0 SW_SHOWNORMAL "" \
    "Asteroid Invaders B: plays on black space."
  CreateShortcut "$SMPROGRAMS\Asteroid Invaders\Uninstall Asteroid Invaders.lnk" \
    "$INSTDIR\Uninstall.exe" "" "$INSTDIR\Asteroids A.ico" 0

  ; Uninstaller & Apps & Features entry
  WriteUninstaller "$INSTDIR\Uninstall.exe"
  WriteRegStr HKCU "Software\AsteroidInvaders" "InstallDir" "$INSTDIR"
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\AsteroidInvaders" "DisplayName" "Asteroid Invaders"
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\AsteroidInvaders" "DisplayIcon" "$INSTDIR\Asteroids A.ico"
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\AsteroidInvaders" "Publisher" "Cindy Krieger"
  WriteRegStr HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\AsteroidInvaders" "UninstallString" '"$INSTDIR\Uninstall.exe"'
  WriteRegDWORD HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\AsteroidInvaders" "NoModify" 1
  WriteRegDWORD HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\AsteroidInvaders" "NoRepair" 1
SectionEnd

Section "Uninstall"
  Delete "$DESKTOP\Asteroids A.lnk"
  Delete "$DESKTOP\Asteroids B.lnk"
  RMDir /r "$SMPROGRAMS\Asteroid Invaders"
  RMDir /r "$INSTDIR\python"
  Delete "$INSTDIR\Asteroid_Invaders_on_Earth_A.py"
  Delete "$INSTDIR\Asteroid_Invaders_in_Space_B.py"
  Delete "$INSTDIR\Asteroids A.ico"
  Delete "$INSTDIR\Asteroids B.ico"
  Delete "$INSTDIR\LICENSE"
  Delete "$INSTDIR\Uninstall.exe"
  RMDir "$INSTDIR"
  DeleteRegKey HKCU "Software\AsteroidInvaders"
  DeleteRegKey HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\AsteroidInvaders"
SectionEnd
