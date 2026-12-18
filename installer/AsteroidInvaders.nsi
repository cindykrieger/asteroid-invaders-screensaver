!include "MUI2.nsh"

Name "Asteroid Invaders"
OutFile "..\dist\AsteroidInvaders_Setup.exe"
InstallDir "$LOCALAPPDATA\AsteroidInvaders"
InstallDirRegKey HKCU "Software\AsteroidInvaders" "InstallDir"
RequestExecutionLevel user
Unicode True
CRCCheck force
SetCompressor /SOLID lzma

!define MUI_ICON "..\Asteroids A.ico"
!define MUI_UNICON "..\Asteroids A.ico"
!define MUI_ABORTWARNING
!define MUI_FINISHPAGE_NOAUTOCLOSE
!define MUI_FINISHPAGE_TEXT "Asteroid Invaders has been installed and verified.$\r$\n$\r$\nDesktop shortcuts 'Asteroids A' (Ctrl+Alt+A) and 'Asteroids B' (Ctrl+Alt+B) have been created."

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
  File "..\Asteroid_Invaders_Settings.py"
  File "..\Asteroids A.ico"
  File "..\Asteroids B.ico"
  File "..\LICENSE"
  File "..\build\SHA256SUMS_INSTALL.txt"
  File "verify_sha256.py"

  ; Private self-contained Python + Tkinter runtime (no system Python required)
  SetOutPath "$INSTDIR\python"
  File /r "..\build\python\*.*"

  ; Built-in SHA-256 verification of all installed game & icon files
  SetOutPath "$INSTDIR"
  DetailPrint "Running SHA-256 integrity verification..."
  nsExec::ExecToStack '"$INSTDIR\python\python.exe" -I "$INSTDIR\verify_sha256.py" "$INSTDIR"'
  Pop $0 ; exit code (0 = PASSED, 1 = FAILED)
  Pop $1 ; stdout

  IntCmp $0 0 sha_passed sha_failed sha_failed

sha_passed:
  DetailPrint "SHA-256 Integrity Check: PASSED"
  IfSilent sha_continue
  MessageBox MB_YESNO|MB_ICONINFORMATION \
    "SHA-256 Integrity Check: PASSED$\r$\n$\r$\nAll installed Asteroid Invaders files matched their expected SHA-256 hashes.$\r$\nFull report saved to:$\r$\n$INSTDIR\sha256_verify.log$\r$\n$\r$\nDo you wish to continue with the installation, or stop here to verify the SHA-256 hashes yourself?$\r$\n$\r$\n- Click YES to continue creating shortcuts and finish installing.$\r$\n- Click NO to stop here and open the SHA-256 report to verify it yourself." \
    IDYES sha_continue
  Exec 'notepad.exe "$INSTDIR\sha256_verify.log"'
  Abort "Installation paused so you can verify SHA-256 hashes yourself."

sha_failed:
  DetailPrint "SHA-256 Integrity Check: FAILED"
  IfSilent 0 +2
  Abort "SHA-256 integrity check FAILED."
  MessageBox MB_YESNO|MB_ICONSTOP|MB_DEFBUTTON2 \
    "SHA-256 Integrity Check: FAILED$\r$\n$\r$\nOne or more installed files did NOT match their expected SHA-256 hash!$\r$\nFull details saved to:$\r$\n$INSTDIR\sha256_verify.log$\r$\n$\r$\nDo you wish to continue with the installation anyway, or stop here to verify it yourself?$\r$\n$\r$\n- Click NO (recommended) to stop and open the SHA-256 report.$\r$\n- Click YES to continue anyway." \
    IDYES sha_continue
  Exec 'notepad.exe "$INSTDIR\sha256_verify.log"'
  Abort "Installation stopped after SHA-256 integrity check FAILED."

sha_continue:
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
  CreateShortcut "$SMPROGRAMS\Asteroid Invaders\Asteroids Settings.lnk" \
    "$INSTDIR\python\pythonw.exe" \
    '"$INSTDIR\Asteroid_Invaders_Settings.py"' \
    "$INSTDIR\Asteroids A.ico" 0 SW_SHOWNORMAL "" \
    "Choose language, calendar, and Earth vs. Outer Space background."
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
  Delete "$INSTDIR\Asteroid_Invaders_Settings.py"
  Delete "$INSTDIR\Asteroids A.ico"
  Delete "$INSTDIR\Asteroids B.ico"
  Delete "$INSTDIR\LICENSE"
  Delete "$INSTDIR\SHA256SUMS_INSTALL.txt"
  Delete "$INSTDIR\verify_sha256.py"
  Delete "$INSTDIR\sha256_verify.log"
  Delete "$INSTDIR\Uninstall.exe"
  RMDir "$INSTDIR"
  DeleteRegKey HKCU "Software\AsteroidInvaders"
  DeleteRegKey HKCU "Software\Microsoft\Windows\CurrentVersion\Uninstall\AsteroidInvaders"
SectionEnd
