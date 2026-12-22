# Asteroid Invaders Desktop Screensaver

A Windows desktop screen saver based on the Asteroids (1979) arcade game that is set to the sound of silence.

Alien saucers attack game copies of your desktop icons. The game plays in rounds with a running scoreboard, and any key press or mouse click ends it and locks Windows.

For further programs and details, see [github.com/cindykrieger](https://github.com/cindykrieger).

## Two versions

- **A version: Asteroid Invaders on Earth.** The game plays over your own desktop wallpaper.
  `pythonw Asteroid_Invaders_on_Earth_A.py`
- **B version: Asteroid Invaders in Space.** The game plays against black space.
  `pythonw Asteroid_Invaders_in_Space_B.py`

## Usage notes

- **Setting it up.** Put `Asteroid_Invaders_on_Earth_A.py`, `Asteroid_Invaders_in_Space_B.py`, `Asteroids A.ico` and `Asteroids B.ico` in one folder, then run `python Asteroid_Invaders_on_Earth_A.py --install-shortcuts` once. It puts "Asteroids A" and "Asteroids B" icons on your desktop (hotkeys Ctrl+Alt+A and Ctrl+Alt+B) and a copy of each in Downloads. If shortcuts with those names already exist, the old ones are moved to `%LOCALAPPDATA%\DesktopInvaders\shortcut-backups`, never deleted.
- **Starting it.** Double-click the A or B shortcut, or press its hotkey if you gave the shortcut one (for example Ctrl+Alt+A for A and Ctrl+Alt+B for B). As soon as the desktop appears, "...Locking Screen Now..." shows once, steadily, for up to 1.5 seconds while the game gets ready, so you can walk away right away knowing it is working.
- **Your open windows.** When the game starts, every open window is minimized (nothing is closed) so only the desktop shows, even if a full-screen document was open. The windows come back when the game ends.
- **Ending it.** Any key press, click, or real mouse movement shows GAME OVER, then the game closes and hands over to the normal Windows sign-in screen.
- **Windows' own screensaver or lock.** Your Windows screensaver settings are never changed. While the game runs it tells Windows the screen is in use, so the Windows idle screensaver (or a lock program set as the screensaver) does not start on top of it. When the game is not running, your normal idle timer works as before.
- **Rounds.** Each round plays for up to 14 minutes. A round ends early when either side wins, with a two-line banner such as "ROUND 7 OVER:" over "UFO WON" or "WIN WON". The leaderboard shows for one minute after every 14-minute round ("GAME TIME OVER") and right at the end of every fifth short round ("GAME OVER"). Rounds are numbered from 1 each time the game starts. Scores are only ever added, so it is never a zero-sum game. High scores are kept in `%APPDATA%\DesktopInvaders\scores.json`.
- **Saved icon cutouts.** The first time the game sees an icon it makes a clean cutout from the icon's own Windows picture and saves it in `%LOCALAPPDATA%\DesktopInvaders\sprite-cache`. Later runs reuse it; a changed icon gets a fresh cutout.
- **Try it in a window.** `pythonw Asteroid_Invaders_on_Earth_A.py --demo` runs it in a window without locking.
- **Linux / Ubuntu setup.** Put `Asteroid_Invaders_on_Earth_A.py`, `Asteroid_Invaders_in_Space_B.py`, `Asteroid_Invaders_Settings.py`, `Asteroids A.ico`, and `Asteroids B.ico` in one folder, ensure `python3-tk` is installed (`sudo apt install python3-tk`), and run `python3 Asteroid_Invaders_on_Earth_A.py --install-shortcuts` once. It converts the `.ico` files to PNG icons under `~/.local/share/icons/asteroid-invaders/` and creates `.desktop` launchers for **Asteroids A**, **Asteroids B**, and **Asteroid Invaders Settings** in `~/.local/share/applications/`, `~/Desktop/`, and `~/Downloads/`. On Ubuntu/GNOME, the screensaver loads real icon artwork from your desktop, GNOME Home/Trash, and Ubuntu Dock pinned apps.

## Videos

- [Asteroid Invaders on Earth (A version)](Asteroid_Invaders_on_Earth_A.mp4)
- [Asteroid Invaders in Space (B version)](Asteroid_Invaders_in_Space_B.mp4)

## Requirements

Windows with Python 3 (tkinter is included with the standard python.org installer). Run `python Asteroid_Invaders_on_Earth_A.py --help` for all options.

## Windows installer (.exe)

Download `AsteroidInvaders_Setup.exe` and `Asteroid_Invaders_Settings.exe` from the [GitHub Releases](https://github.com/cindykrieger/asteroid-invaders-screensaver/releases/latest) page. No Python installation or administrator rights are required:

1. **Run `AsteroidInvaders_Setup.exe` first.** It installs `Asteroid_Invaders_on_Earth_A.py`, `Asteroid_Invaders_in_Space_B.py`, both `.ico` files, and a private Python + Tkinter runtime into `%LOCALAPPDATA%\AsteroidInvaders`, and creates Desktop and Start Menu shortcuts for **Asteroids A** and **Asteroids B** plus an Uninstaller in Windows Installed Apps.
2. **Run `Asteroid_Invaders_Settings.exe` second** (and anytime afterward) to adjust the screensaver settings.
3. **Starting the screensaver:** Press **`Ctrl+Alt+A`** to start **Asteroids A** (on Earth, over your desktop wallpaper) or **`Ctrl+Alt+B`** to start **Asteroids B** (in Space, against black space), or double-click either desktop shortcut.
- Because the `.exe` files are unsigned, Windows SmartScreen may show *"Windows protected your PC"* on first run — click **More info** -> **Run anyway**.

## Modification log

**2026-12-17, 03:15 UTC** (Cinders' Grok, at Cindy Krieger's request)

1. While the game runs on Windows, it tells Windows the display is in use (`SetThreadExecutionState`), so the Windows idle screensaver no longer starts on top of the game. The hold is released when the game ends, and no Windows settings are changed.
2. On Windows the game always ends with the normal Windows sign-in. The separate built-in password box is no longer used on Windows.
3. At start, every open window is minimized (`Shell.Application.MinimizeAll`) before the desktop is read, so the game shows just the desktop even over a full-screen document. The windows are restored (`UndoMinimizeALL`) when the game ends. Nothing is closed.
4. The program's header text was updated to match, and this log was added at the top of the program.

**2026-12-17, 03:13 UTC**

5. As soon as the game's desktop appears, "...Locking Screen Now..." flashes three times in large letters in the middle of the main screen, holds for about a second, then fades into the background as the game starts (about 4 seconds in all).

**2026-12-17, 03:17 UTC**

6. The flashing moved earlier. "...Locking Screen Now..." now flashes during the waiting time right after the desktop appears and before the game shows up, in white letters with a black outline so they read on any wallpaper. It keeps flashing until the game is ready, then fades away. The in-game message from entry 5 is now only a backup, used if the flashing window can't start.

**2026-12-17, 03:20 UTC**

7. Every time stamp in the program is now UTC (UTC+0) and labeled UTC: the program's modification log, the dated notes in the code, the `--log` console lines, and the dates saved with the game records. The dates in this log are UTC too.

**2026-12-17, 03:26 UTC**

8. No more flashing or fading. "...Locking Screen Now..." shows steadily, once, during the wait after the desktop appears. As soon as the game is ready the words disappear at once and the game starts right away.

**2026-12-17, 03:30 UTC**

9. Faster start, aiming for about 5 seconds. Windows are now minimized by asking the taskbar directly instead of starting PowerShell, which alone took about 3 seconds on the test PC. The pause after minimizing is 0.6 seconds instead of 0.9, and the desktop icon list is read in the background at the same time instead of afterward.

**2026-12-17, 03:45 UTC**

10. Fix for entry 9. Reading the desktop icons in the background while the windows were being minimized made the icon read fail, so the game showed stand-in shapes instead of the real icons, and its retries stretched the wait to about 20 seconds. The icons are read after the windows are minimized again, as before entry 9. The faster taskbar minimize stays, and it no longer waits on Explorer.

**2026-12-17, 03:53 UTC**

11. The real cause of the stand-in icons and the long wait: on the test PC the icon reader, handed to PowerShell as one long encoded command, took 8 to 34 seconds, past the game's 10-second limit, and was then retried. It now runs from a small script file kept at `%LOCALAPPDATA%\DesktopInvaders\desktop_icons.ps1` (rewritten only when the program changes), which reads all the icons in about 4 seconds. Its limit is now 30 seconds, and it is tried again at most once, only if it answered with no icons.

**2026-12-17, 03:57 UTC**

12. "...Locking Screen Now..." now stays up for 1.5 seconds at most, then disappears (sooner if the game is ready first).

**2026-12-17, 04:05 UTC**

13. Shorter pause before the game. On the test PC, getting ready took about 7 seconds, 5.8 of them reading the desktop icons and 1 drawing the wallpaper. The icon reader now starts the moment the program launches and runs alongside the minimizing, the screen read and the wallpaper drawing. Its C# part is compiled once into a DLL kept in `%LOCALAPPDATA%\DesktopInvaders` and reused, so a full icon read now takes about 2.5 seconds. This applies to both shortcuts, A and B.

**2026-12-17, 04:10 UTC**

14. Version B (black background): when "...Locking Screen Now..." goes away, the screen turns black at once and stays black until the game appears, instead of showing the plain desktop. B also no longer draws the wallpaper, which it never shows. Version A is unchanged.

**2026-12-17, 04:13 UTC**

15. Fix for entry 14. B draws the wallpaper again, out of sight. The icons are cut out of the screen picture by comparing it with the wallpaper; without it, some icons in B came with boxes of background around them. It is drawn while the icons are being read, so it adds little or no time. B's black screen after the words stays.

**2026-12-17, 04:20 UTC**

16. Version B starts the game right after the words, with no black screen in between (replaces the black screen of entry 14). The ship and saucers start on black at once, and the real icons drop in a moment later, as soon as they are read and cut out in the background. Version A is unchanged.

**2026-12-17, 04:27 UTC**

17. No flash of the earlier screen at the end. When the game closes, it now locks Windows first, while the game still covers the screen, waits until the Windows sign-in screen is up, and only then closes its window and brings the minimized windows back behind the sign-in screen.

**2026-12-17, 04:31 UTC**

18. The number of UFOs in a round now varies from round to round: at least 5, and at most about 35% of the icons (with 43 icons, 5 to 15). It is 5 plus a geometric count, drawn again if it would pass the top. It used to be 24 every round. In B it is picked again once the icons drop in.

**2026-12-17, 04:32 UTC**

19. UFOs now come in from random places on all four edges of the screen, not just the left and right. The edge is a fair pick (each one equally likely, chosen by an exponential race), and the spot along the edge is an exponential offset. Saucers from the top or bottom wait until they are on screen before they start turning.

**2026-12-17, 04:38 UTC**

20. The UFO range per round is wider: at most 50% of the icons, and at least the greater of 10% of the icons or 5. The draw is the floor plus a geometric count, drawn again if it would pass the top.

**2026-12-17, 04:44 UTC**

21. Panic mode (the icons start moving and fighting back) now begins after two or three dead icons in a set, not always two. Each set decides with one geometric try: two half the time, three the other half.

**2026-12-17, 04:45 UTC**

22. The fewest UFOs in a round is now 6 (it was 5).

**2026-12-17, 04:57 UTC**

23. The fewest UFOs in a round is now 10 (it was 6). The floor is the greater of 10% of the icons or 10, and the top is 50% of the icons, never below the floor (with 43 icons, 10 to 22).

**2026-12-17, 04:59 UTC**

24. Short rounds (won early by either side) show the leaderboard after every fifth one, for the same time as the time-over board. The short-round banner no longer shows a GAME TOTAL line. Every round is added to the totals exactly once. A full 14-minute round's board starts the count of five over.

**2026-12-17, 05:02 UTC**

25. Cleaner icon cutouts. Overlay pixels copied from the screen must form a solid shape of at least 12 connected pixels, and around the icon picture a pixel must differ much more from the wallpaper (90 instead of 40) before it is kept.

**2026-12-17, 05:06 UTC**

26. No more doubled icons. If what would be copied from the screen covers more than 15% of the icon picture, Explorer is drawing a different picture there (such as a folder preview), so the icon's own picture is used alone.

**2026-12-17, 05:09 UTC**

27. UFOs no longer appear before the icons. No wave comes in while the icons are still being read (version B) or while there are none on screen; the first UFOs arrive 1.5 seconds after the icons land.

**2026-12-17, 05:29 UTC**

28. Faster icon read. The icon reader is now plain Python (on the slower test PC, PowerShell alone took about 5.8 seconds to start). All icons, positions and images matched the PowerShell reader exactly, in 0.8 seconds instead of 6 to 17. If the Python reader fails, PowerShell reads the icons instead, within the same 30 seconds.

**2026-12-17, 05:37 UTC**

29. The round number shows on every banner, for example "ROUND 7 OVER". Rounds are counted from 1 each time the game starts.

**2026-12-17, 05:38 UTC**

30. Version B gets the marble floor too. The Anthropic builder lays the floor first and then builds the walls on it in both versions.

**2026-12-17, 05:42 UTC**

31. The round endings read "UFO WON" and "WIN WON" (they said "UFO SIDE WON" and "WIN SIDE WON"), on the round banner and on the leaderboard.

**2026-12-17, 05:43 UTC**

32. The round ending is on two lines: "ROUND 7 OVER:" on the first line and "UFO WON" or "WIN WON" under it (on the leaderboard after a timed round, "ROUND 7:" over "GAME TIME OVER").

**2026-12-17, 05:48 UTC**

33. Testing is over: the two testing log lines (saucer entry points and the panic count) are removed.

**2026-12-17, 05:52 UTC**

34. New one-time setup, `--install-shortcuts`, makes the "Asteroids A" and "Asteroids B" desktop icons with hotkeys and a copy of each in Downloads, using Windows' own shortcut maker.

**2026-12-17, 05:54 UTC**

35. The setup keeps old shortcuts in `%LOCALAPPDATA%\DesktopInvaders\shortcut-backups`, so the desktop shows only "Asteroids A" and "Asteroids B".

**2026-12-17, 06:03 UTC**

36. Clean icon cutouts in both versions. Icons in the first column or top row were cut from the screenshot because their spot ran past the screen edge, and picked up wallpaper specks. Every icon with a Windows picture now uses that clean picture, whatever the wallpaper or screen. Finished cutouts are saved and reused on later runs.

**2026-12-17, 06:14 UTC**

37. At the end of every fifth short round the game goes straight to the leaderboard, with no "ROUND 5 OVER" banner first, and the board is headed "ROUND 5:" over "GAME OVER". After a 14-minute round the board is headed "ROUND 7:" over "GAME TIME OVER" (it had been showing the winner instead).

**2026-12-17, 06:28 UTC**

38. The game and icons are named A and B to match the videos: `Asteroid_Invaders_on_Earth_A.py` and `Asteroid_Invaders_in_Space_B.py`, with `Asteroids A.ico` and `Asteroids B.ico`. The two game files have the same contents; the B file starts on black space because of its name. The shortcut setup uses these files and icons when they are in the same folder.

**2026-12-17, 18:44 UTC**

39. Version B (black background) now shows a muted medium gray (`#808080`) date and 24-hour clock with seconds and local time zone after the icons start to panic, layered behind the gameplay.

**2026-12-17, 18:50 UTC**

40. Adjusted Version B clock readability: flipped the vertical left-edge date 180 degrees so letter bottoms faced inward and increased the font size by 25%.

**2026-12-17, 18:54 UTC**

41. Increased the clock font size another 25%, added spaces to the date (`2026 Dec 17`, keeping single-digit days zero-padded like `03`), and switched the font to `Consolas` on Windows (`DejaVu Sans Mono` on Linux) so every zero renders with a diagonal slash through it.

**2026-12-17, 18:57 UTC**

42. Moved the Version B clock to a single horizontal line centered along the bottom of the screen behind the gameplay (icons, UFOs, and the defender ship fly over it).

**2026-12-17, 18:59 UTC**

43. Leaderboard now fills all 10 positions with artificial competitors (`MIN_RIVALS` raised from 4 to 10, and any existing scores file with fewer than 10 rivals is topped up immediately on the next leaderboard update).

**2026-12-17, 19:01 UTC**

44. Zero-gravity walls in Version B (Space): dissolving or collapsing brick chunks, debris, and bullet chip sparks now have zero gravity instead of falling downward. Version A (Earth) keeps normal downward gravity.

**2026-12-17, 19:03 UTC**

45. Version B (Space) zero-gravity wall dissolution and debris now radiate outward in polar coordinates from the center of the walled structure, with each particle's radial travel distance drawn from a Weibull distribution (`scale * Exp(1)^(1/k)`, `k = 1.5`).

**2026-12-17, 19:06 UTC**

46. Swapped the bottom clock order to date first, then 24-hour time and time zone (e.g. `2026 Dec 17    13:06:00 CST`).

**2026-12-17, 19:07 UTC**

47. Month abbreviations in the bottom clock now follow the computer's Windows/OS `LC_TIME` locale (`strftime("%b")`), falling back to English three-letter names if unavailable.

**2026-12-17, 19:24 UTC**

48. Version A (Earth) now also shows the horizontal bottom date and 24-hour time clock after icon panic behind the gameplay, choosing whichever of black (`#000000`), white (`#ffffff`), or gray (`#808080`) has the highest 10th-percentile WCAG contrast ratio against the underlying background strip behind the clock. Version B keeps muted medium gray (`#808080`).

**2026-12-17, 19:44 UTC**

49. Version A (Earth) light-background colours updated so black is no longer used against bright or busy wallpapers: vessels and line art now use magenta (`#ff00ff`) instead of near-black (`#101010`), and lettering (HUD, banners, icon labels, and the bottom clock on light strips) now uses vivid orange (`#ff9900`) instead of black (`#000000`). Dark Earth backgrounds and Version B (Space) keep white vessels and lettering.

**2026-12-17, 19:46 UTC**

50. On light Version A (Earth) backgrounds, the HUD counter label words (`DEAD`, `ALIENS`, `ICONS`) now render in bright yellow (`#ffd800`) so they stand apart from the orange main lettering and red/green numbers. Dark backgrounds and Version B (Space) keep white label words.

**2026-12-17, 19:47 UTC**

51. Added a self-contained Windows installer (`installer/AsteroidInvaders.nsi`) and GitHub Actions workflow (`.github/workflows/build-windows-installer.yml`) that bundles both screensaver scripts, both `.ico` files, and a private Python 3.12 + Tkinter runtime into `AsteroidInvaders_Setup.exe`, populates Desktop and Start Menu shortcuts automatically, runs a silent install smoke test, and publishes the `.exe` and its SHA-256 to GitHub Releases.

**2026-12-17, 19:51 UTC**

52. On light Version A (Earth) backgrounds, all screensaver lettering (HUD, banners, scores, and the bottom clock on light strips) now uses bright yellow (`#ffd800`), while desktop icon labels before panic remain unchanged (original non-coloured contrast instead of yellow/orange). Vessels remain magenta (`#ff00ff`).

**2026-12-17, 19:53 UTC**

53. Localized the HUD words (`DEAD`, `ALIENS`, `UFO`, `WIN`, `ICONS`) to follow the computer's Windows/OS language locale with native accents and scripts preserved (such as French `ICÔNES`, Spanish `ÍCONOS`/`OVNI`, Swedish `DÖDA`, and Japanese `撃破`). On Windows, the bottom clock's month abbreviation also queries `GetLocaleInfoEx` (UTF-16) first so language accents always render cleanly.

**2026-12-17, 19:55 UTC**

54. Leaderboard scores now display with the computer's locale-appropriate thousands separator (comma `12,340` in US/UK, period `12.340` where period groups thousands and comma is the decimal point, or space where the OS locale uses spaces), queried from Windows `GetLocaleInfoEx` (`LOCALE_STHOUSAND`) or `LC_NUMERIC` `localeconv()`. Added `,` to the Asteroids vector font (`VFONT`).

**2026-12-17, 19:58 UTC**

55. Added built-in SHA-256 integrity verification inside `AsteroidInvaders_Setup.exe` (`installer/AsteroidInvaders.nsi` + `installer/verify_sha256.py`, with `CRCCheck force`): after unpacking the program and icon files, the installer checks every installed file against its build-time SHA-256 digest, saves the full report to `sha256_verify.log`, notifies the user whether the check **PASSED** or **FAILED**, and asks whether they wish to continue installing shortcuts or stop and open `sha256_verify.log` to verify the hashes themselves.

**2026-12-17, 21:20 UTC**

56. On light Version A (Earth) backgrounds, switched the UFO and all moving vessel line art from magenta (`#ff00ff`) to black (`#000000`), keeping the bright yellow (`#ffd800`) lettering and clock.

**2026-12-17, 21:29 UTC**

57. On Windows, `_system_lang_code()` now checks the active Windows Regional Format (`GetUserDefaultLocaleName`) before `GetUserDefaultUILanguage()`, keeping HUD words, month abbreviations, and leaderboard thousands separators in sync with the user's Regional Format even without changing the Windows display language or keyboard layout.

**2026-12-17, 21:40 UTC**

58. Full on-screen localization and right-to-left (RTL) display support: translated `...Locking Screen Now...` (both startup flash and in-game overlay) plus all round-over and leaderboard headings (`ROUND OVER`, `WON`, `ROUND TOTAL`, `GAME TOTAL`, `TIE`, `GAME TIME OVER`, `GAME OVER`, `HIGH SCORES`, `NEW GAME IN`); added Mongolian (`mn`), Inuktitut (`iu`), and Kalaallisut/Greenlandic (`kl`) alongside Modern Standard Arabic (`ar`), Hebrew (`he`), Russian (`ru`), Japanese (`ja`), Simplified Chinese (`zh`), Korean (`ko`), French (`fr`), German (`de`), and all other supported locales; added RTL HUD/leaderboard mirroring and Unicode BiDi framing for Arabic, Hebrew, Persian, and Urdu; and formatted round/game score totals with the locale thousands separator. *Note: some of the language translations are still being tested.*

**2026-12-17, 22:03 UTC**

59. Regional locale wording overrides: added `_system_locale_tag()` and `UI_TEXT_REGIONAL` so `en-GB` / `en-UK` uses `MATCH` (`MATCH {n} OVER:`, `MATCH {n}:`, `MATCH TOTAL`) and `fr-CA` uses `CONTEST` (`CONTEST {n} TERMINÉ :`, `CONTEST {n} :`, `TOTAL CONTEST`) while inheriting all other strings from `en` / `fr`. *(Language translations are still being tested.)*

**2026-12-17, 22:12 UTC**

60. Full Microsoft Windows display-language coverage (100+ languages), bout/match wording audit, and vertical date/time for top-to-bottom languages: expanded `HUD_WORDS` and `UI_TEXT` to cover all Microsoft Windows 11 display languages (including Persian/Farsi `fa`, Urdu `ur`, Dari `prs`, Khmer `km`, Thai `th`, Lao `lo`, Burmese `my`, Traditional Chinese `zh-TW`/`zh-HK`, and 90+ more); audited every language's word for "round" to connote a battle, bout, match, or contest rather than a circle or lap (e.g., German `GEFECHT`, Russian `БОЙ`, Hebrew `קרב`, Persian `نبرد`, Arabic `المعركة`, Vietnamese `TRẬN`, Mongolian `ТУЛААН`); expanded `RTL_LANGS` for all RTL Windows languages; and enabled the vertical post-panic left-edge date (`angle=90`) and right-edge 24-hour time (`angle=270`) in the same font size for top-to-bottom languages (`ja`, `zh`, `ko`, `mn`, `vi`, `km`). Clock date uses Windows `GetDateFormatEx` (`yyyy MMM dd`) so it honors whatever calendar (Gregorian, Hebrew, Hijri, Persian, Buddhist, etc.) the user has configured in Windows, and non-English locales display the time zone universally as `UTC±h`. *Note: some of the language translations are still being tested.*

**2026-12-17, 22:19 UTC**

61. Updated `fr-CA` regional wording from `CONTEST` to French `CONCOURS` (`CONCOURS {n} TERMINÉ :`, `CONCOURS {n} :`, `TOTAL CONCOURS`). *(Some language translations are still being tested.)*

**2026-12-17, 22:33 UTC**

62. Updated German (`de`) icon/glyph HUD word from `SYMBOLE` to `GLYPHEN`. *(Some language translations are still being tested.)*

**2026-12-17, 22:52 UTC**

63. Updated Dutch (`nl`) battle/round wording from `WEDSTRIJD` to shorter `STRIJD` (`STRIJD {n} VOORBIJ:`, `STRIJD {n}:`, `STRIJDTOTAAL`). *(Some language translations are still being tested.)*

**2026-12-17, 23:03 UTC**

64. Uniform top-row HUD font and native UTC clock abbreviations: whenever the active language's HUD contains non-ASCII characters (Russian, Hebrew, Farsi, Arabic, French, Spanish, CJK, etc.), `vtext()` now renders every label—including `WIN`—in the same `Consolas` / `DejaVu Sans Mono` bold font and size (with slashed zeros); added `UTC_LABELS` so languages with an established native UTC abbreviation use it on the side clock (`ВСВ` for Russian, `ВКЧ` for Ukrainian, `TUC` for French/Spanish/Portuguese/Italian/Romanian/Catalan, `ΣΠΧ` for Greek, `ت ع م` for Arabic, `זע"מ` for Hebrew). *(Some language translations are still being tested.)*

**2026-12-17, 23:09 UTC**

65. Version A per-label top-row HUD contrast: added `hud_contrast_colour(img, rect)` so each top-row HUD label (`ufo`, center countdown `clock`, `def`) on Version A samples the clean wallpaper directly behind it and automatically switches to black (`#000000`) over bright areas (such as bright sky behind the 14-minute timer), while staying white on dark areas and leaving Version B unchanged. *(Some language translations are still being tested.)*

**2026-12-17, 23:11 UTC**

66. Fixed Version A top-row HUD contrast check (`--background` defaults to `"desktop"`, not `None`) so bright wallpaper spots behind the center timer or scores flip to black (`#000000`) on Version A. *(Some language translations are still being tested.)*

**2026-12-17, 23:35 UTC**

67. Set Version A HUD and banner font colour (`TEXT_COLOR`) to black (`#000000`) across all scores, timer, corner stat labels, and banners (keeping red/green stat numbers, Version A's 3-colour contrast bottom date/time clock, and Version B's white text unchanged). *(Some language translations are still being tested.)*

**2026-12-17, 23:37 UTC**

68. Set Version A's bottom/side date and time clock to black (`#000000`, matching `TEXT_COLOR`) so all written text in Version A shares one colour, while Version B keeps its muted gray clock (`#808080`). *(Some language translations are still being tested.)*

**2026-12-17, 23:39 UTC**

69. Changed Version A's unified text colour (`TEXT_COLOR` — top HUD, corner stat labels, banners, and bottom/side date and time clock) to bright yellow (`#ffff00`) for testing, keeping red/green stat numbers and Version B unchanged. *(Some language translations are still being tested.)*

**2026-12-17, 23:41 UTC**

70. Version A readability ribbons and boxes: restored crisp white text (`#ffffff`) everywhere in Version A and placed a solid black ribbon behind the top HUD bar, a solid black ribbon behind the bottom (or vertical side) date/time clock, and padded solid black boxes behind all other displayed text (round-over banners, leaderboard, countdown, and input game-over banner) so text stays readable over any desktop wallpaper or Bing photo. Version B is unchanged. *(Some language translations are still being tested.)*

**2026-12-17, 23:48 UTC**

71. Hebrew and RTL layout fixes: translated `WIN` to Hebrew (`חלונות`); flipped RTL HUD scores and corner stat pairs so numbers sit to the left of their RTL labels; removed `he`/`iw` from `UTC_LABELS` so Hebrew uses standard `UTC-6` without bidi scrambling; and rendered RTL bottom date/time as separate canvas items with the date on the right and time on the left. *(Some language translations are still being tested.)*

**2026-12-17, 23:52 UTC**

72. Translated `WIN` into native script for all remaining RTL languages in `HUD_WORDS` — Farsi (`ویندوز`), Dari (`ویندوز`), Arabic (`ويندوز`), Urdu (`ونڈوز`), Kurdish (`ویندۆز`), Sindhi (`ونڊوز`), and Uyghur (`ۋىندوۋس`) — and removed `ar` from `UTC_LABELS` so Arabic also uses clean `UTC-6` without bidi scrambling. *(Some language translations are still being tested.)*

**2026-12-17, 23:57 UTC**

73. Fixed RTL summary, banner, and countdown visual ordering in Tk: added `_rtl_tk_visual()` so mixed RTL/number/punctuation lines (`קרב 1:`, `משחק חדש בעוד 59`) render true right-to-left on Windows Tk; used localized defender names (`חלונות`, `ویندوز`, etc.) on the summary and win banners while keeping the ASCII high-score lookup key; and ordered RTL Round Total and Game Total lines right-to-left. *(Some language translations are still being tested.)*

**2026-12-18, 00:00 UTC**

74. Layered the Version A top black HUD ribbon (`hud_ribbon`) right above the desktop background (`bg`) and underneath the desktop icons (`icon`) so the top row of desktop icons stays visible above the ribbon before panic and during play instead of being obscured, without resizing the display. *(Some language translations are still being tested.)*

**2026-12-18, 00:05 UTC**

75. Fixed multi-word RTL phrase ordering in `_rtl_tk_visual()` for Windows Tk: because Tk shapes each RTL word right-to-left internally but lays out space-separated words left-to-right, `_rtl_tk_visual()` now reverses individual RTL words as well as digits and punctuation so multi-word Hebrew/Arabic/Farsi banners, totals, and countdowns (`זמן המשחק תם`, `סיכום קרב`, `סיכום משחק`, `משחק חדש בעוד 55`, `קרב 1:`) read cleanly right-to-left. *(Some language translations are still being tested.)*

**2026-12-18, 00:10 UTC**

76. Two Hebrew/RTL fixes: anchored leading punctuation (such as `:`) in `_rtl_tk_visual()` with a Left-to-Right Mark (`\u200e`) so short-round banners (`קרב 1 הסתיים:`) keep the colon at the far left end rather than Windows Tk's bidi pulling it between the words; and added pure-Python Hebrew Lunar Calendar date formatting (`_hebrew_lunar_date()`) in `_windows_locale_date()` whenever Windows Regional Settings has `iCalendarType = 8` (Hebrew Lunar Calendar), displaying dates like `ז׳ טבת תשפ״ז` right-to-left on the bottom clock. *(Some language translations are still being tested.)*

**2026-12-18, 00:20 UTC**

77. Added `Asteroid_Invaders_Settings.py` (compiled to standalone `Asteroid_Invaders_Settings.exe` via GitHub Actions and bundled into `AsteroidInvaders_Setup.exe` with a Start Menu shortcut) and wired `%APPDATA%\AsteroidInvaders\settings.json` into both Version A and Version B: users can pick any of 100+ languages from a scrollable dropdown menu or leave it on Windows locale settings (Automatic), pick Automatic / Gregorian / Hebrew Lunar calendar, and choose between shortcut default, Land on Earth (Version A — desktop background), or Outer Space (Version B — solid black background, saves wear and tear on LEDs). *(Some language translations are still being tested.)*

**2026-12-18, 00:25 UTC**

78. Updated `Asteroid_Invaders_Settings.py` and both screensaver versions so the non-Gregorian calendar option is labeled **Regional / Language-specific Calendar** (supporting Hebrew Lunar, Persian/Solar Hijri, Hijri, and other Windows regional calendars), Gregorian forces Gregorian dates even on non-Gregorian Windows locales, and **Outer Space — Version B (solid black background, saves wear and tear on LEDs)** is the clearly labeled default background. *(Some language translations are still being tested.)*

**2026-12-18, 00:30 UTC**

79. Aligned the stacked red (dead) and green (alive) HUD counts vertically on both the left and right sides in every language (LTR and RTL) by using a shared word-column width and number-column width per side (and splitting multi-word labels from counts with `rpartition(" ")`), so counts line up regardless of word lengths. *(Some language translations are still being tested.)*

**2026-12-18, 00:34 UTC**

80. Wrapped both `"locking"` banner paths (`ASTEROID_LOCK_TEXT` and the main canvas `locknote`) in `_rtl_tk_visual(...)` so RTL languages (Farsi, Hebrew, Arabic, Urdu, etc.) render the locking-screen message in true right-to-left word order. *(Some language translations are still being tested.)*

**2026-12-18, 00:38 UTC**

81. Removed extra spaces next to ellipses (`...`) in `_rtl_tk_visual()` so RTL locking banners attach ellipses directly to words, and added `_gregorian_locale_date()` so the Gregorian calendar override uses each locale's real day/month/year order (`17/12/2026` for Iran `fa-IR`, `17.12.2026` for German/Russian, `2026/12/17` for CJK, and Windows `sShortDate` when Language is Automatic). *(Some language translations are still being tested.)*

**2026-12-18, 00:40 UTC**

82. Updated `_gregorian_locale_date()` to format Gregorian dates in unambiguous `YYYY Month DD` order using each language's own native script (full month name written out in every language — e.g., `2026 December 17`, `2026 دسامبر 17` in Farsi, `2026 ديسمبر 17` in Arabic) via Windows `GetCalendarInfoEx(..., CAL_GREGORIAN, ...)` with a native-script fallback table. *(Some language translations are still being tested.)*

**2026-12-18, 00:44 UTC**

83. Updated `_gregorian_locale_date()` to format full-month Gregorian dates in each language's natural reading order (`December 17, 2026` in US English, `17 December 2026` in UK English, `17 دسامبر 2026` in Farsi, `17 ديسمبر 2026` in Arabic, `17. Dezember 2026` in German, `2026 12월 17` / `2026 12月 17` in CJK). *(Some language translations are still being tested.)*

**2026-12-18, 00:50 UTC**

84. Updated the HUD defender label (`win`) across all 108 languages to carry the intended meaning of **"Winner"** (abbreviated wherever possible — e.g., `WIN` in English, `SIEG` in German, `GAGN` in French, `ПОБ` in Russian, `מנצח` in Hebrew, `برنده` in Farsi, `فائز` in MSA, `승자` in Korean, `勝者` in Japanese, `胜者` in Chinese) instead of "Windows", so victory banners echo "Winner won". *(Some language translations are still being tested.)*

### 2026-12-18 00:52 UTC (Entry 85)
- **85.** Arabic (MSA) time zone label: added `"ar": "ت ع م"` (the standard Arabic abbreviation for Coordinated Universal Time, *التوقيت العالمي المنسق*) to `UTC_LABELS` so Arabic displays the native Arabic time-zone abbreviation instead of Latin `UTC`. *(Some language translations are still being tested.)*

### 2026-12-18 00:54 UTC (Entry 86)
- **86.** Arabic (MSA) time zone abbreviation: changed `UTC_LABELS["ar"]` from spaced `"ت ع م"` to compact dotted `"ت.ع.م"` so monospace Consolas renders it cleanly without wide gaps and Uniscribe orders the letters right-to-left. *(Some language translations are still being tested.)*

### 2026-12-18 00:56 UTC (Entry 87)
- **87.** Global locking-banner fix: removed the leading ellipsis (`...`) before the first word of the `"Locking Screen Now..."` banner across all 108 languages (keeping only the trailing ellipsis). *(Some language translations are still being tested.)*

### 2026-12-18 00:57 UTC (Entry 88)
- **88.** Arabic (MSA) time zone abbreviation: squashed `UTC_LABELS["ar"]` to `"تعم"` (no spaces or periods) per Cindy's preference for natural compact Arabic notation. *(Some language translations are still being tested.)*

### 2026-12-18 01:04 UTC (Entry 89)
- **89.** Uniform bottom clock & CJK date/UFO fixes: kept date and time uniformly along the bottom edge across all languages (cleared `VERTICAL_CLOCK_LANGS`), formatted Korean (`2026년 12월 17일`) and Japanese/Chinese (`2026年 12月 17日`) dates with native year/month/day words (and Windows `GetDateFormatEx` `yyyy MMMM dd`), and translated `UFO` in Korean (`비행접시`) and Japanese (`円盤`). *(Some language translations are still being tested.)*

### 2026-12-18 01:06 UTC (Entry 90)
- **90.** Korean HUD defender label: updated `_WINNER_LABELS["ko"]` from `승자` to `선두` (*seondu*, "leader") so the winner banner reads `선두 승리` ("Leader won"), and stripped the leading `...` from `zh_hk`/`zh_mo` regional locking banners. *(Some language translations are still being tested.)*

### 2026-12-18 01:12 UTC (Entry 91)
- **91.** Korean defender win banner: displays **`하나 이끌어`** (*hana ikkeureo*, "Lead one") on a defender win (echoing English "WIN WON"), while UFO wins keep `비행접시 승리`. *(Some language translations are still being tested.)*

### 2026-12-18 01:18 UTC (Entry 92)
- **92.** HUD side-column spacing fix: measured actual rendered font pixel widths via `tkfont.Font.measure` (instead of character-count estimates that underestimated double-width CJK glyphs like `宇宙人` and `アイコン`) and applied a uniform two-space gap between labels and red/green counts on both the left and right sides. *(Some language translations are still being tested.)*

### 2026-12-18 01:21 UTC (Entry 93)
- **93.** Updated the Japanese HUD icons label from Katakana `アイコン` to Kanji `字形` (*jikei*, "glyph(s)") per Cindy's preference, keeping the entire Japanese HUD in consistent Kanji. *(Some language translations are still being tested.)*

### 2026-12-18 01:25 UTC (Entry 94)
- **94.** Fixed an undefined `_hud_lang()` call (replaced all three occurrences with `_system_lang_code()`) that had caused a silent `NameError` in `start_side_win()` — restoring the round-summary banner whenever the icons/defenders win in every language (and activating Korean `하나 이끌어` plus native CJK `年/月/日` regional dates in `_windows_locale_date()`). *(Some language translations are still being tested.)*

### 2026-12-18 01:28 UTC (Entry 95)
- **95.** Added **Singapore Chinese (`zh-SG`)** and **Malaysian Chinese (`zh-MY`)** to `Asteroid_Invaders_Settings.py` (alongside Mainland Simplified `zh`, Taiwan `zh-TW`, Hong Kong `zh-HK`, Macao `zh-MO`, and Malay `ms`). *(Some language translations are still being tested.)*

### 2026-12-18 01:32 UTC (Entry 96)
- **96.** Tamil & non-Latin HUD + clock typography fix: measured exact rendered pixel width and height of HUD side labels via actual canvas bounding boxes (`canvas.bbox`) unconditionally across all 108 languages, increased vertical row spacing to `max(csize * 1.35, row_height + 6)` and horizontal word-to-number gap to 3 spaces (min 18 px) on both LHS and RHS, and matched the bottom clock font weight to bold for non-Latin system-font locales so the bottom date uses the exact same rounded script as the top HUD. *(Some language translations are still being tested.)*

### 2026-12-18 01:36 UTC (Entry 97)
- **97.** Translated Tamil (`ta`) HUD `UFO` label into native Tamil **`பறக்கும் தட்டு`** (*paṟakkum taṭṭu*, "flying saucer"). *(Some language translations are still being tested.)*

### 2026-12-22 15:52 UTC (Entry 123)
- Updated `Asteroids A.ico` (Hypertorus rainbow UFO gradient with soft glow) and `Asteroids B.ico` (crisp white UFO) to transparent backgrounds with no black square panel on both Windows and Linux.

### 2026-12-22 15:46 UTC (Entry 122)
- Live Hypertorus zero-flicker GTK host and in-place Tk PhotoImage reuse (Linux Version A):
  - Updated `hypertorus_bg.py` to disable GTK double-buffering on the embedded OpenGL `DrawingArea`, suppress GTK's default draw clear (`draw` returns True), use opaque compositing by default, and pace `hypertorus` at `-delay 16667` with native Intel GL acceleration so GTK never clears or pauses the moving desktop.
  - Updated `_capture_linux_live_bg_frame()` / `_update_linux_live_bg()` to reuse a single `tk.PhotoImage` in place via `configure(data=ppm)` at ~20 fps instead of allocating a new full-screen PhotoImage every frame.

### 2026-12-22 15:36 UTC (Entry 121)
- Live Hypertorus continuous background swirl and wormhole exit (Linux Version A):
  - Updated `hypertorus_bg.py` in the Linux installer to run `hypertorus` with `vblank_mode=0`, `__GL_SYNC_TO_VBLANK=0`, `LIBGL_DRI3_DISABLE=1`, and `-delay 25000` so the 4D Clifford Torus never pauses when covered by other windows or running in the background.
  - Icons trapped in the Clifford Torus swirl now travel through the center eye and exit out the opposite side of the torus, where they are restored to full sprite size, turn green, and fly clear of the ribbons instead of being destroyed.

### 2026-12-22 15:30 UTC (Entry 120)
- Live Hypertorus pilot dots and ribbon-aware torus avoidance (Linux Version A only):
  - Draw blinking green, yellow, and red pilot dots above icons when the live Hypertorus moving background is active.
  - Cache each captured Hypertorus frame's RGB buffer in `_capture_linux_live_bg_frame()` and sample it via `_point_on_torus_ribbon()`.
  - Icons that are not touching the swirling ribbons actively steer away from the torus (green/yellow dots); once an icon touches a ribbon, its dot turns red and the Clifford Torus vortex spirals it inward into the center eye.

### 2026-12-22 15:24 UTC (Entry 119)
- Fix `_is_hypertorus_bg()` attribute check (`_linux_live_bg_win` instead of `_live_bg_xid`) so omitting the Anthropic (`A\`) builder and running the Clifford Torus center icon vortex activate whenever the live Hypertorus background is active.

### 2026-12-22 15:18 UTC (Entry 118)
- Live Hypertorus (4D Clifford Torus) moving background enhancements (Linux Version A only; static wallpapers, Space B, and Windows unchanged):
  - Omit the Anthropic (`A\`) wall-builder ship when the live Hypertorus moving background is active.
  - Added a Clifford Torus center vortex during panic: moving icons experience a spiral pull toward the center of the torus, step down in size via native Tkinter `PhotoImage.subsample` as they approach the center eye, and are sucked into the center with a brief burst.

### 2026-12-22 15:12 UTC (Entry 117)
- Ubuntu Software bag icon burst at panic (when desktop icons < 20):
  - Added `linux_collect_software_bag_entries()` to scan installed GUI applications from standard Linux `.desktop` directories whenever the available Linux desktop/dock icon count is below 20.
  - Pre-loads enough extra app sprites in `_prepare_linux_scene()` to bring the total to ~36 icons (3.5-4x the UFO count) and releases them in a staggered stream from the orange Ubuntu Software bag over 10-25 s after panic starts (so all are out by the time the defender arrives).

### 2026-12-22 15:05 UTC (Entry 116)
- Fix Linux Version A live Hypertorus backdrop without `ImageTk` or shading:
  - Replaced `PIL.ImageTk` in `_capture_linux_live_bg_frame()` with native Tkinter PPM `PhotoImage` (`format="ppm"`), removing the `ImageTk` dependency that failed on stock Ubuntu 18.04 Python 3.6 and caused Version A to fall back to dark translucent alpha shading.
  - Cleaned up `_init_linux_live_bg()` `xwininfo` call and suppressed fallback alpha shading whenever the live Hypertorus backdrop is active.

### 2026-12-22 15:00 UTC (Entry 115)
- Single-file Linux graphical installer (`AsteroidInvaders_Linux_Setup.run`) and Hypertorus credits:
  - Added `installer/AsteroidInvaders_Linux_Setup.py`, `installer/build_linux_installer.sh`, and `.github/workflows/build-linux-installer.yml` to build the self-extracting Linux graphical setup executable (`AsteroidInvaders_Linux_Setup.run`, the Linux equivalent of `AsteroidInvaders_Setup.exe`).
  - Always installs Asteroid Invaders A & B, Settings, SHA-256 verification, and Hypertorus (4D Clifford Torus) live moving background support and toggle launcher, with installer options to enable Hypertorus immediately, choose its visual mode, and optionally start it on login.
  - Added third-party design credits for Hypertorus (Carsten Steger, Thomas Banchoff, and XScreenSaver / Jamie Zawinski).

### 2026-12-22 14:53 UTC (Entry 114)
- Linux Version A live moving background support (Hypertorus):
  - Added `_init_linux_live_bg()`, `_capture_linux_live_bg_frame()`, and `_update_linux_live_bg()` (Linux `--background desktop` only; Windows and Space B unchanged). When a live desktop background window (`Hypertorus Background`) is running on X11, Version A streams live frames (~15 fps) onto its canvas backdrop so the curves stay moving behind the icons, vessels, and UFOs instead of freezing on a single desktop snapshot.

### 2026-12-22 14:46 UTC (Entry 113)
- Linux bottom date/time ribbon panic gating:
  - Restored `update_side_clock()` so the bottom date/time ribbon stays hidden until after the icons panic on Linux, matching Windows, while keeping the bottom clearance in `_icon_layout()`.

### 2026-12-22 14:43 UTC (Entry 112)
- Linux/Ubuntu native lock screen, startup locking banner, and bottom clock:
  - Added `linux_lock_and_wait()` using Ubuntu/GNOME native session lock (`org.gnome.ScreenSaver.Lock`, falling back to `loginctl lock-session`, `xdg-screensaver lock`, or `gnome-screensaver-command -l`), and made native OS lock mode the default on Linux as well as Windows so unlocking uses the user's own account password without prompting for a new one.
  - Enabled the startup `...Locking Screen Now...` flash banner on Linux (non-demo) with clean Linux font/backdrop styling in `LOCK_FLASH_CODE`.
  - Made the bottom date/time ribbon visible immediately on Linux and reserved bottom clearance in `_icon_layout()` so icons stay above it.

### 2026-12-22 14:31 UTC (Entry 111)
- Localized spelling of Linux defender name `TUX` across all 108 languages:
  - Added `_TUX_LABELS` and `tux_label()` with native-script spellings of "Tux" for all 48 non-Latin locales (e.g. `ТУКС`, `ΤΑΞ`, `تكس`, `تاکس`, `טוקס`, `टक्स`, `டக்ஸ்`, `タックス`, `턱스`, `塔克斯`) while keeping `TUX` for Latin-script locales.
  - Wired `tux_label()` into the Linux HUD (`update_hud`) and round-over winner banners (`start_ufowin`, `start_defwin`) according to the computer's active locale.

### 2026-12-22 14:23 UTC (Entry 110)
- Linux/Ubuntu icon rider overlay removal and top HUD spacing fix:
  - Turned off the white wireframe penguin/gnome rider drawings in `_add_pilot()` on Linux while keeping `ic.pilot = True` so icons still panic, move, and rescue normally without a white overlay across the icons.
  - Increased Linux `_icon_layout()` top offset to 76 px so the top row of icons starts cleanly below the top HUD (`DEAD ALIENS`).

### 2026-12-22 14:15 UTC (Entry 109)
- Linux/Ubuntu real icon artwork, Space (B) backdrop, and launcher setup:
  - Added `linux_collect_icon_entries()` and `linux_load_icon_rgba()` to collect real desktop items, GNOME Home/Trash icons (when enabled), and Ubuntu Dock / GNOME Shell pinned apps (`favorite-apps`), loading actual icon artwork via GTK3 (`Gtk.IconTheme` / `GdkPixbuf`) with a Pillow fallback instead of generic placeholder shapes.
  - Added `_prepare_linux_scene()` so Linux renders real transparent icon sprites on both Earth (A) and Space (B), and fixed `_build_windows()` so `--background black` on Linux renders solid opaque black space without taking a dimmed desktop snapshot.
  - Extended `--install-shortcuts` to support Linux/Ubuntu: converts `Asteroids A.ico` / `Asteroids B.ico` to PNG icons under `~/.local/share/icons/asteroid-invaders/` and installs `.desktop` launchers for Asteroids A, Asteroids B, and Settings in `~/.local/share/applications/`, `~/Desktop/`, and `~/Downloads/`.

### 2026-12-19 17:18 UTC (Entry 108)
- Desktop icon alpha-halo fix (`shell_icon_rgba` + `SPRITE_CACHE_VERSION`):
  - Auto-detected straight vs. premultiplied BGRA in `shell_icon_rgba()` before unpremultiplying semi-transparent pixels (`0 < a < 255`), preventing anti-aliased outer edges (such as the OpenOffice icon on a solid black background) from blowing up into a bright white/cyan halo.
  - Bumped `SPRITE_CACHE_VERSION` from `"1"` to `"2"` so cached icon sprites regenerate cleanly.

### 2026-12-18 14:56 UTC (Entry 107)
- Right-to-left clock and UTC offset ordering:
  - Updated `_format_gmt_offset()` so any RTL-script `UTC_LABELS` entry (including Arabic `"تعم"`) places the hours and sign to the left of the abbreviation in RTL reading order (e.g. `6-تعم`, reading right-to-left as `تعم`, `-`, `6`).
  - Updated `side_clock_texts()` so all RTL locales (`RTL_LANGS`, including Arabic, Farsi, and Hebrew) place the time zone to the left of the 24-hour time (e.g. `6-تعم 08:56:00` in Arabic, `UTC-6 08:56:00` in Farsi and Hebrew), matching right-to-left reading order.
  - (Some language translations are still being tested.)

### 2026-12-18 02:07 UTC (Entry 106)
- British English (`en-GB` / `en-UK`) updates: added `"tie": "DRAW: NEITHER SIDE ADDS TO ITS TOTAL"` to `UI_TEXT_REGIONAL["en_gb"]` and `["en_uk"]`, and added `"en_gb": "GMT"` and `"en_uk": "GMT"` to `UTC_LABELS` with full-tag lookup in `side_clock_texts` so the bottom clock shows `GMT±h`. (Some language translations are still being tested.)

### 2026-12-18 02:00 UTC (Entry 105)
- Updated Scottish Gaelic (`gd`) HUD and banner labels: spelled out `COIGRICHEAN` ("aliens", removing the period), translated `UFO` to `SÀSAR-ITEALAICH` ("flying saucer", which also unifies Scottish Gaelic into one bold font), updated icons to `COMHARRAN` ("Marks", removing the period), updated `_WINNER_LABELS["gd"]` from `BUAIDH` ("victory") to `BUANNAICHE` ("Winner"), and added `"gd": "BHUANNAICH NA COMHARRAN"` ("Marks won") to the defender-win banner override. (Some language translations are still being tested.)

### 2026-12-18 01:58 UTC (Entry 104)
- Switched leaderboard row dates (`r["date"]`) from UTC (`time.gmtime`) to local time (`time.localtime`) so high-score dates match the bottom clock's local date instead of rolling over a day early in the evening. (Some language translations are still being tested.)

### 2026-12-18 01:54 UTC (Entry 103)
- Restored Irish (`ga`) defender label `_WINNER_LABELS["ga"]` to `BUAITEOIR` ("Winner") for the top HUD and round/game totals while keeping `COMHARTHAÍ` ("Marks") for the icons counter and `BHUAIGH NA COMHARTHAÍ` ("Marks won") for the defender-win banner. (Some language translations are still being tested.)

### 2026-12-18 01:53 UTC (Entry 102)
- Updated Irish (`ga`) defender label `_WINNER_LABELS["ga"]` to `COMHARTHAÍ` ("Marks") in place of `WIN` across the top HUD and round/game totals, and added `"ga": "BHUAIGH NA COMHARTHAÍ"` ("Marks won") to the defender-win banner override at Cindy's request. (Some language translations are still being tested.)

### 2026-12-18 01:52 UTC (Entry 101)
- Added `GMT` as the bottom-clock time-zone label in `UTC_LABELS` for Irish (`ga`), Scottish Gaelic (`gd`), and Welsh (`cy`) at Cindy's request. (Some language translations are still being tested.)

### 2026-12-18 01:51 UTC (Entry 100)
- Updated Irish (`ga`) HUD icons label from `DEILBHÍNÍ` to `COMHARTHAÍ` ("marks / signs / symbols") at Cindy's request. (Some language translations are still being tested.)

### 2026-12-18 01:49 UTC (Entry 99)
- Updated Irish (`ga`) HUD labels: spelled out `EACHTRANNAIGH` ("aliens", removing the period), `ÚFÓ` (Irish spelling of UFO), `DEILBHÍNÍ` (spelled-out native Irish for icons/glyphs, removing the period), and updated `_WINNER_LABELS["ga"]` from `BUA` ("victory") to `BUAITEOIR` ("Winner"). With accented Irish labels in the HUD, Irish now renders in one uniform bold font across the HUD, banners, leaderboard, and bottom clock. (Some language translations are still being tested.)

### 2026-12-18 01:39 UTC (Entry 98)
- **98.** Updated Tamil (`ta`) defender label `_WINNER_LABELS["ta"]` from `வெற்றி` ("victory") to the noun **`வெற்றியாளர்`** (*veṟṟiyāḷar*, "Winner") for both the top HUD ribbon and round/game summaries. *(Some language translations are still being tested.)*

## Files and SHA-256

The A and B files are the same program, so they have the same hash. A file whose name ends in `_B` starts on black space by itself. Check a download with `certutil -hashfile <file> SHA256` (Windows) or `sha256sum <file>`. `SHA256SUMS.txt` lists every file, including this README. The repository stores every file byte for byte (`.gitattributes` turns off line-ending changes), so the hashes match on any computer.

| File | SHA-256 |
|---|---|
| `Asteroid_Invaders_on_Earth_A.py` | `f134fd0b640eef7521c797177b19e4a02eb1c9dc29abfc45f6f2579252e46e91` |
| `Asteroid_Invaders_in_Space_B.py` | `f134fd0b640eef7521c797177b19e4a02eb1c9dc29abfc45f6f2579252e46e91` |
| `Asteroid_Invaders_Settings.py` | `0b0c9b64947dd2b8b840cca3e1ddb7ea529f46327d3227cd2be7b39dcaece1e0` |
| `Asteroids A.ico` | `649a39b3a932df2ebf63f7db5aa390c3c36e24836c9c5ba9e440cdd2baaec7a1` |
| `Asteroids B.ico` | `fa01c9627e6a754956e1b1e6ee664e278a13eb80da32a460d137c7fec929fe76` |
| `Asteroid_Invaders_on_Earth_A.mp4` | `a82c282e5d0a7c0cf97db27bd3bf5485c0cebdd69c172f632b8d12869c10a74f` |
| `Asteroid_Invaders_in_Space_B.mp4` | `f98ff80bf3557dd0548b993dab30742522df5f37a92c93fb72fd2bf7ab6d8e47` |
| `installer/AsteroidInvaders.nsi` | `dfac01567620c1882e8dd77b3966be1538d3bb70e677850877201289f1b23471` |
| `installer/verify_sha256.py` | `f684da428e175a71299028cffb5fb2564b117098909471747b0d40c24ae88d6a` |
| `.github/workflows/build-windows-installer.yml` | `7d68bd2ce1bf819095045c1bb38eb5360e963c3bbca1bd731685b17dd98cebdb` |
| `LICENSE` | `9cc97638cf0185884ac800144b6246c7772f94ff2cc70686afa9574aaea4fa2b` |
| `.gitattributes` | `705fd4d6451a31d36b3df7de96f83f30ac976c9b4a6d1e51671d8e2f33e2d0da` |

## License

Copyright © 2026 Cindy Krieger. Programmed by Cinders' Grok.

Licensed under the Creative Commons Attribution-NoDerivatives 4.0 International License (CC BY-ND 4.0). See [LICENSE](LICENSE) or https://creativecommons.org/licenses/by-nd/4.0/.

## Linux Graphical Installer (`AsteroidInvaders_Linux_Setup.run`)

The single-file self-extracting Linux installer (`AsteroidInvaders_Linux_Setup.run`) is the Linux equivalent of the Windows `.exe` installer.

```bash
chmod +x AsteroidInvaders_Linux_Setup.run
./AsteroidInvaders_Linux_Setup.run
```

What it installs:
- **Asteroid Invaders on Earth (Version A)** and **Asteroid Invaders in Outer Space (Version B)** plus **Settings** and desktop/application shortcuts.
- Built-in **SHA-256 integrity verification** (`verify_sha256.py`).
- **Hypertorus (4D Clifford Torus)** live moving background support and a **Hypertorus Background** toggle launcher (always installed, with installer checkboxes to enable it right away, pick a visual mode, and optionally start it on login). When running behind Version A on Linux X11, Version A streams live frames from Hypertorus so the curves keep moving behind the icons, ships, and UFOs.

Build from source:

```bash
bash installer/build_linux_installer.sh
```

## Third-Party Design Credits

- **Hypertorus (4D Clifford Torus)**: Designed and written by **Carsten Steger** (2003), inspired by **Thomas Banchoff**'s book *Beyond the Third Dimension: Geometry, Computer Graphics, and Higher Dimensions* (Scientific American Library, 1990). Distributed as part of **XScreenSaver** by **Jamie Zawinski** and contributors (<https://www.jwz.org/xscreensaver/>).

