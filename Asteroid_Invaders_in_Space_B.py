#!/usr/bin/env python3
"""
Copyright © 2026 Cindy Krieger.
Licensed under Creative Commons Attribution-NoDerivatives 4.0 International (CC BY-ND 4.0): https://creativecommons.org/licenses/by-nd/4.0/
All programming by Cinders' Grok
Includes Windows, Linux, Solaris, Apple, Amiga, and Android versions.

desktop_invaders_screensaver.py - "DESKTOP INVADERS", an Asteroids (1979)
style screensaver / screen lock for Windows 10/11 and Ubuntu Linux.
Pure Python standard library (tkinter + ctypes).  No pip installs.

Built on transparent_screen_lock.py (same password file, same unlock box,
same keyboard hook and all-monitor overlay).

Modification log
----------------
2026-12-17 03:15 UTC (Cinders' Grok, at Cindy's request)
  1. Windows: while the game runs it tells Windows the display is in use
     (SetThreadExecutionState), so the Windows idle screensaver - set on this
     PC to Transparent Screen Lock.SCR after 60 minutes - no longer starts on
     top of the game.  Cleared again when the game ends.
  2. Windows: the game always ends with the normal Windows sign-in; the
     --custom-password (Transparent Screen Lock style) box is no longer used
     on Windows.
  3. Windows: at start every open window is minimized (Shell MinimizeAll)
     before the desktop is read, so the game shows just the desktop even if a
     full-screen document was open; the windows are restored (UndoMinimizeALL)
     when the game ends.  Nothing is closed.
  4. Header text updated to match.

2026-12-17 03:12 UTC (Cinders' Grok, at Cindy's request)
  5. As soon as the game's desktop appears, "...Locking Screen Now..." shows
     in large letters in the middle of the main screen, so you can walk away
     right away knowing it is working.
2026-12-17 03:13 UTC
  6. The "...Locking Screen Now..." message flashes three times, holds for
     about a second, then fades away into the background as the game starts
     (about 4 seconds in all).
2026-12-17 03:17 UTC
  7. The flashing moved earlier: "...Locking Screen Now..." now flashes in
     the waiting time right after the desktop appears and before the game
     shows up (white letters with a black outline, so they read on any
     wallpaper).  It keeps flashing until the game is ready, then fades away.
     The in-game message from entry 6 is now only a backup, used if the
     flashing window cannot start.
2026-12-17 03:20 UTC
  8. Every time stamp in the program is now UTC (UTC+0) and labeled UTC:
     this log, the dated notes in the code, the --log console lines, and the
     dates saved with the game records.
2026-12-17 03:26 UTC
  9. No more flashing or fading: "...Locking Screen Now..." shows steadily,
     once, during the wait after the desktop appears.  As soon as the game is
     ready the words disappear at once and the game starts right away.
2026-12-17 03:30 UTC
 10. Faster start (aiming for about 5 seconds): windows are now minimized by
     asking the taskbar directly instead of starting PowerShell (that alone
     took about 3 seconds on this PC), the pause after minimizing is 0.6 s
     instead of 0.9 s, and the desktop icon list is read in the background at
     the same time instead of afterward.
2026-12-17 03:45 UTC
 11. Fix for entry 10: reading the desktop icons in the background at the
     same moment the windows were being minimized made the icon read fail,
     so the game showed stand-in shapes instead of your real icons, and its
     retries stretched the wait to about 20 seconds.  The icons are read
     after the windows are minimized again, as before entry 10.  The faster
     taskbar minimize stays, and it no longer waits on Explorer.
2026-12-17 03:53 UTC
 12. The real cause of the stand-in icons and the long wait: on this PC the
     icon reader, sent to PowerShell as one long encoded command, took 8 to
     34 seconds, past the game's 10-second limit, and was then retried.  It
     now runs from a small script file kept in
     %LOCALAPPDATA%\\DesktopInvaders\\desktop_icons.ps1 (rewritten only when
     the program changes), which timed at about 4-5 seconds.  Its limit is
     30 seconds, and it is tried again at most once, only if it answered
     with no icons.
2026-12-17 03:57 UTC
 13. "...Locking Screen Now..." now stays up for 1.5 seconds at most, then
     disappears (sooner if the game is ready first).
2026-12-17 04:05 UTC
 14. Shorter pause before the game.  Timed on DESKTOP-3AAD5BN, getting ready
     took about 7 seconds, 5.8 of them reading the desktop icons and 1 drawing
     the wallpaper.  Now the icon reader starts first, the moment the program
     launches, and runs alongside the minimizing, the screen read and the
     wallpaper drawing.  Its C# part is compiled once into a DLL kept in
     %LOCALAPPDATA%\\DesktopInvaders and reused on later starts.
2026-12-17 04:10 UTC
 15. Version B (black background): when "...Locking Screen Now..." goes
     away, the screen turns black at once and stays black until the game
     appears, instead of showing the plain desktop.  B also no longer draws
     the wallpaper, which it never shows.  Version A is unchanged.
2026-12-17 04:13 UTC
 16. Fix for entry 15.  B draws the wallpaper again, out of sight.  The
     icons are cut out of the screen picture by comparing it with the
     wallpaper; without it, some icons in B came with boxes of background
     around them.  It is drawn while the icons are being read, so it adds
     little or no time.  B's black screen after the words stays.
2026-12-17 04:20 UTC
 17. Version B starts the game right after the words, with no black screen
     in between (replaces the black screen of entry 15).  The ship and the
     saucers start on black at once, and the real icons drop in a moment
     later, as soon as they are read and cut out in the background.  Version
     A is unchanged.
2026-12-17 04:27 UTC
 18. No flash of the earlier screen at the end.  When the game closes, it
     now locks Windows first, while the game still covers the screen, waits
     until the Windows sign-in screen is up, and only then closes its window
     and brings the minimized windows back behind the sign-in screen.
2026-12-17 04:31 UTC
 19. The number of UFOs in a round now varies from round to round: at least
     5, and at most about 35% of the icons (with 43 icons, 5 to 15).  It is
     5 plus a geometric count, drawn again if it would pass the top.  It used
     to be 24 every round.  In B it is picked again once the icons drop in.
2026-12-17 04:32 UTC
 20. UFOs now come in from random places on all four edges of the screen,
     not just the left and right.  The edge is a fair pick (each one is
     equally likely, chosen by an exponential race), and the spot along the
     edge is an exponential offset.  Saucers from the top or bottom wait
     until they are on screen before they start turning.  With --log, every
     saucer's entry edge and position is written to the log.
2026-12-17 04:38 UTC
 21. The UFO range per round is now wider: at most 50% of the icons, and at
     least the greater of 10% of the icons or 5 (with 43 icons, 5 to 22).
     The draw is the same shape as before: the floor plus a geometric count,
     drawn again if it would pass the top.
2026-12-17 04:44 UTC
 22. Panic mode (the icons start moving and fighting back) now begins after
     two or three dead icons in a set, not always two.  Each set decides
     with one geometric try: two half the time, three the other half.
2026-12-17 04:45 UTC
 23. The fewest UFOs in a round is now 6 (it was 5).  The floor is the
     greater of 10% of the icons or 6, and the top is still 50% of the
     icons (with 43 icons, 6 to 22).
2026-12-17 04:57 UTC
 24. The fewest UFOs in a round is now 10 (it was 6).  The floor is the
     greater of 10% of the icons or 10, and the top is still 50% of the
     icons, never below the floor (with 43 icons, 10 to 22).
2026-12-17 04:59 UTC
 25. Short rounds (won early by either side) now show the leaderboard after
     every fifth one, for the same time as the time-over board.  The short-
     round banner no longer shows a GAME TOTAL line; game totals show only
     with the leaderboard.  Every round, short or full, is still added to
     the weekly totals exactly once.  A full 14-minute round's board starts
     the count of five over.
2026-12-17 05:02 UTC
 26. Cleaner icon cut-outs (seen on Research in B).  Overlay pixels copied
     from the screen must now form a solid shape of at least 12 connected
     pixels, so lone specks of wallpaper are dropped, and around the icon
     picture a pixel must differ much more from the wallpaper (90 instead
     of 40) before it is kept.
2026-12-17 05:06 UTC
 27. No more doubled icons (OpenOffice on the NucBox).  Badges copied from
     the screen are small; if what would be copied covers more than 15% of
     the icon picture, Explorer is drawing a different picture there (such
     as a folder preview), so nothing is copied and the icon's own picture
     is used alone.
2026-12-17 05:09 UTC
 28. UFOs no longer appear before the icons.  No wave comes in while the
     icons are still being read (version B) or while there are none on
     screen; the first UFOs arrive 1.5 seconds after the icons land, the
     same wait as at the start of a round.
2026-12-17 05:29 UTC
 29. Faster icon read, mostly for the NucBox, where PowerShell alone took
     about 5.8 seconds just to start.  The icon reader is now plain Python
     (Python starts in about 0.1 seconds there) and reads the same things
     the same way.  Tested on the NucBox: all 41 icons, positions and
     images matched the PowerShell reader exactly, in 0.8 seconds instead
     of 6 to 17.  No new program is built, so nothing new for Trend Micro.
     If the Python reader ever fails, PowerShell reads the icons instead,
     within the same 30 seconds.
2026-12-17 05:37 UTC
 30. The round number shows every time: "ROUND 7 OVER: UFO SIDE WON",
     "ROUND 7 OVER: WIN SIDE WON", "ROUND 7: GAME TIME OVER" on the
     leaderboard, and "ROUND 7 OVER" when a key ends the game.  Rounds are
     counted from 1 each time the game starts.
2026-12-17 05:38 UTC
 31. Version B gets the marble floor too.  The Anthropic builder now lays
     the floor first and then builds the walls on it in both versions; it
     used to lay the floor in A only.
2026-12-17 05:42 UTC
 32. The round endings now read "ROUND 7 OVER: UFO WON" and
     "ROUND 7 OVER: WIN WON" (they said "UFO SIDE WON" and "WIN SIDE WON"),
     on the round banner and on the leaderboard.
2026-12-17 05:43 UTC
 33. The round ending is on two lines: "ROUND 7 OVER:" on the first line
     and "UFO WON" or "WIN WON" under it (on the leaderboard after a
     timed round, "ROUND 7:" over "GAME TIME OVER").  The round total
     moves down to make room.
2026-12-17 05:48 UTC
 34. Testing is over: the two testing log lines are gone ("saucer
     enters from ..." and "panic after N dead icons this set").
2026-12-17 05:52 UTC
 35. New one-time setup: "python desktop_invaders_screensaver.py
     --install-shortcuts" puts "Asteroids A" and "Asteroids B" icons on
     the desktop (hotkeys Ctrl+Alt+A and Ctrl+Alt+B) and a copy of each in
     Downloads.  B is the black-space version.  Icons come from
     asteroids_sc.ico and asteroids_saucer.ico beside the script when they
     are there.  An existing shortcut with the same name is kept as
     ".bak-<UTC time>", never deleted.
2026-12-17 05:54 UTC
 36. The setup keeps old shortcuts in the shortcut-backups folder inside
     %LOCALAPPDATA%/DesktopInvaders instead of beside the new ones, so the desktop shows
     only "Asteroids A" and "Asteroids B".
2026-12-17 06:03 UTC
 37. Clean icon cutouts in both versions.  Icons in the first column or top
     row (This PC, Recycle Bin, Osaio, BlueStacks and others) were cut from
     the screenshot because their cell ran past the screen edge, and picked
     up wallpaper specks.  Every icon with a Windows picture now uses that
     clean picture, whatever the wallpaper or screen.  Finished cutouts are
     saved in the sprite-cache folder inside %LOCALAPPDATA%/DesktopInvaders
     and reused on later runs (a changed icon gets a fresh cutout).
2026-12-17 06:14 UTC
 38. At the end of every fifth short round the game goes straight to the
     leaderboard, with no "ROUND 5 OVER" banner first, and the board is
     headed "ROUND 5:" over "GAME OVER".  After a 14-minute round the board
     is headed "ROUND 7:" over "GAME TIME OVER" as planned in entry 33
     (it had been showing the winner instead).
2026-12-17 06:28 UTC
 39. A and B names for GitHub.  The game can be saved under two names,
     Asteroid_Invaders_on_Earth_A.py and Asteroid_Invaders_in_Space_B.py,
     with the same contents.  A file whose name ends in "_B" starts on
     black space by itself, with no --background needed.  The setup
     (--install-shortcuts) points "Asteroids A" and "Asteroids B" at those
     files when they are in the same folder, and uses the icons
     "Asteroids A.ico" and "Asteroids B.ico", or asteroids_sc.ico and
     asteroids_saucer.ico when those are what is there.  A file with any other name works exactly as before.
2026-12-17 18:44 UTC
 40. Version B (black background) now shows a muted medium gray (#808080)
     vertical date down the left edge ("2026Dec17" format) and a vertical
     24-hour clock with hours, minutes, seconds and time zone down the right
     edge (e.g. "12:44:00 CST"), in a font size comparable to the Windows
     lock-screen date and time without filling the screen top to bottom.
     Both appear once the icons start to panic and sit behind the gameplay.
     Version A is unchanged for now while B is tried first.
2026-12-17 18:50 UTC
 41. Version B side clock readability update: flipped the left-edge vertical
     date 180 degrees (angle 270 -> 90) so the bottom of the letters faces the
     inside of the screen on both sides (the right-edge time stays at angle
     270, where its bottom already faces inward), and increased the font size
     by 25% (from 5.2% to 6.5% of screen height, minimum 40 px).
2026-12-17 18:54 UTC
 42. Version B side clock polish: increased the font size another 25% (from
     6.5% to 8.125% of screen height, minimum 50 px), added spaces in the date
     format ("2026 Dec 17", keeping single-digit days zero-padded like "03"),
     and switched the side clock font to Consolas on Windows (DejaVu Sans Mono
     on Linux) so every zero renders with a diagonal slash through it.
2026-12-17 18:57 UTC
 43. Version B clock layout trial: moved the muted medium gray (#808080)
     Consolas clock from the left and right edges to a single horizontal line
     centered along the bottom of the screen, showing time first and then date
     (e.g. "12:56:00 CST    2026 Dec 17"), at the same size (8.125% of screen
     height, capped to fit narrower screens) and still starting after icon
     panic behind the gameplay.
2026-12-17 18:59 UTC
 44. Leaderboard now fills all 10 positions with artificial competitors
     (MIN_RIVALS raised from 4 to 10, and any existing scores file with fewer
     than 10 rivals is topped up right away on the next leaderboard update so
     no rows are left empty).
2026-12-17 19:01 UTC
 45. Zero-gravity walls in Version B (Space): when brick walls dissolve,
     collapse, or take hits on the black space background, brick chunks,
     debris, and chip sparks now have zero gravity and drift weightlessly in
     random directions instead of falling downward.  Version A (Earth) keeps
     normal downward gravity.
2026-12-17 19:03 UTC
 46. Version B (Space) zero-gravity wall dissolution and debris now radiate
     outward in polar coordinates from the center of the walled structure, with
     each particle's radial travel distance drawn from a Weibull distribution
     (scale * Exp(1)^(1/k), k = 1.5) for brick chunks, fragments, leaking sand
     grains, and bullet chip sparks.  Version A (Earth) is unchanged.
2026-12-17 19:06 UTC
 47. Version B bottom clock order swapped to date first, then 24-hour time and
     time zone (e.g. "2026 Dec 17    13:06:00 CST").
2026-12-17 19:07 UTC
 48. Side/bottom clock month abbreviation now follows the system's Windows/OS
     time locale (via locale.setlocale(LC_TIME, "") and strftime("%b"),
     falling back to English three-letter month names if unavailable).
2026-12-17 19:24 UTC
 49. Version A (Earth) now also displays the horizontal bottom date and 24-hour
     time clock after icon panic (same Consolas font, locale month, and layout
     as Version B, layered behind the gameplay).  Its colour is chosen per
     launch from black (#000000), white (#ffffff), or gray (#808080) by
     sampling the underlying background pixels behind the clock strip and
     picking whichever colour has the highest 10th-percentile WCAG contrast
     ratio across that region (white on dark, black on light, gray on mixed
     high-contrast backgrounds).  Version B keeps muted medium gray (#808080).
2026-12-17 19:44 UTC
 50. Version A (Earth) light-background colours updated so black is no longer
     used against bright or busy wallpapers: vessels and line art now use
     magenta (#ff00ff) instead of near-black (#101010), and lettering (HUD,
     banners, icon labels, and the bottom clock on light strips) now uses
     vivid orange (#ff9900) instead of black (#000000).  Dark Earth
     backgrounds and Version B (Space) keep white vessels/lettering.
2026-12-17 19:46 UTC
 51. On light Version A (Earth) backgrounds, the HUD counter label words
     (DEAD, ALIENS, ICONS) now render in bright yellow (#ffd800) so they
     stand apart from the orange main lettering and red/green numbers.
     Dark backgrounds and Version B (Space) keep white label words.
2026-12-17 19:51 UTC
 52. Version A (Earth) light-background screensaver lettering (HUD, banners,
     scores, and the bottom clock on light strips) now uses bright yellow
     (#ffd800) instead of orange (#ff9900), while desktop icon labels before
     panic are left unchanged (restored to their original non-coloured
     contrast rather than tinted yellow/orange).  Vessels stay magenta
     (#ff00ff) on light Earth backgrounds; dark Earth backgrounds and
     Version B (Space) keep white.
2026-12-17 19:53 UTC
 53. Localized the HUD words (DEAD, ALIENS, UFO, WIN, ICONS) to follow the
     Windows/OS UI language locale with native accents and scripts preserved
     (e.g. French ICÔNES, Spanish ÍCONOS/OVNI, Swedish DÖDA, Japanese 撃破).
     On Windows, the bottom clock's month abbreviation also queries
     GetLocaleInfoEx (UTF-16) first so native language accents are always
     preserved, and vtext falls back to the system font when a localized word
     contains accented or non-Latin characters outside the ASCII vector font.
2026-12-17 19:55 UTC
 54. Leaderboard scores now format with the computer's locale thousands
     separator (e.g. comma "12,340" in US/UK, period "12.340" in locales
     where period groups thousands and comma is the decimal point, or space
     where the OS locale uses spaces), queried via Windows GetLocaleInfoEx
     (LOCALE_STHOUSAND) or LC_NUMERIC localeconv().  Added comma (",") to
     the Asteroids vector font VFONT so comma-separated scores stay crisp
     in vector strokes.
2026-12-17 21:20 UTC
 56. On light Version A (Earth) backgrounds, the UFO, ship, asteroids,
     shots, and other moving vessel line art now render in pure black
     (#000000) instead of magenta (#ff00ff), while lettering (HUD, banners,
     scores, and the clock on light strips) stays bright yellow (#ffd800).
     Dark Earth backgrounds and Version B (Space) remain white (#ffffff).
2026-12-17 21:29 UTC
 57. On Windows, _system_lang_code() now checks the active Windows Regional
     Format (GetUserDefaultLocaleName) before GetUserDefaultUILanguage(),
     so HUD words, month abbreviations, and leaderboard thousands
     separators all stay in sync with the user's Windows Regional Format
     even when Windows itself is running an English UI or US keyboard.
2026-12-17 21:40 UTC
 58. Full on-screen localization and right-to-left (RTL) display support:
     - Translated "...Locking Screen Now..." (both the startup flash window
       and the in-game overlay) as well as all round-over and leaderboard
       headings (ROUND OVER, WON, ROUND TOTAL, GAME TOTAL, TIE, GAME TIME
       OVER, GAME OVER, HIGH SCORES, NEW GAME IN) across all supported
       languages, and formatted round/game score totals with the locale
       thousands separator.
     - Added Mongolian (mn), Inuktitut (iu), and Kalaallisut/Greenlandic
       (kl) alongside Modern Standard Arabic (ar), Hebrew (he), Russian
       (ru), Japanese (ja), Simplified Chinese (zh), Korean (ko), French
       (fr), German (de), and all other supported locales.
     - Added right-to-left (RTL) layout mirroring and Unicode BiDi framing
       for Arabic (ar), Hebrew (he), Persian (fa), and Urdu (ur) in the top
       HUD, stat counters, and leaderboard rows.
     - Note: some of the language translations are still being tested.
2026-12-17 22:03 UTC
 59. Regional locale wording overrides: added `_system_locale_tag()` and
     `UI_TEXT_REGIONAL` so `en-GB` / `en-UK` uses `MATCH` (`MATCH {n} OVER:`,
     `MATCH {n}:`, `MATCH TOTAL`) and `fr-CA` uses `CONTEST`
     (`CONTEST {n} TERMINÉ :`, `CONTEST {n} :`, `TOTAL CONTEST`) while
     inheriting all other strings from `en` / `fr`. (Language translations
     are still being tested.)
2026-12-17 22:12 UTC
 60. Full Microsoft Windows display-language coverage, bout/match wording
     audit, and vertical date/time for top-to-bottom languages:
     - Expanded `HUD_WORDS` and `UI_TEXT` to cover all 105+ Microsoft
       Windows 11 display languages (including Persian/Farsi `fa`, Urdu
       `ur`, Dari `prs`, Central Kurdish `ku`, Sindhi `sd`, Uyghur `ug`,
       Khmer `km`, Thai `th`, Lao `lo`, Burmese `my`, Georgian `ka`,
       Armenian `hy`, Amharic `am`, Tigrinya `ti`, Bengali `bn`, Tamil
       `ta`, Telugu `te`, Kannada `kn`, Malayalam `ml`, Gujarati `gu`,
       Punjabi `pa`, Marathi `mr`, Nepali `ne`, Sinhala `si`, Odia `or`,
       Assamese `as`, Kazakh `kk`, Uzbek `uz`, Kyrgyz `ky`, Turkmen `tk`,
       Azerbaijani `az`, Tatar `tt`, Bulgarian `bg`, Serbian `sr`,
       Croatian `hr`, Bosnian `bs`, Slovenian `sl`, Slovak `sk`,
       Macedonian `mk`, Belarusian `be`, Estonian `et`, Latvian `lv`,
       Lithuanian `lt`, Icelandic `is`, Irish `ga`, Welsh `cy`, Scottish
       Gaelic `gd`, Basque `eu`, Catalan `ca`, Galician `gl`, Maltese
       `mt`, Luxembourgish `lb`, Albanian `sq`, Afrikaans `af`, Swahili
       `sw`, Hausa `ha`, Igbo `ig`, Yoruba `yo`, Zulu `zu`, Xhosa `xh`,
       Setswana `tn`, Sesotho sa Leboa `nso`, Kinyarwanda `rw`, Wolof
       `wo`, Filipino `fil`, Malay `ms`, Maori `mi`, Cherokee `chr`,
       Quechua `quz`, K'iche' `quc`, and Traditional Chinese `zh-TW`/`zh-HK`).
     - Audited the word for "round" across every language so each uses a
       word connoting a battle, bout, match, or contest rather than a
       geometric circle or lap (e.g. German `GEFECHT`, Russian `БОЙ`,
       Hebrew `קרב`, Persian `نبرد`, Arabic `المعركة`, Spanish `COMBATE`,
       Finnish `OTTELU`, Czech `ZÁPAS`, Hungarian `CSATA`, Greek `ΜΑΧΗ`,
       Vietnamese `TRẬN`, Japanese `対戦`, Chinese `战`, Korean `대전`,
       Mongolian `ТУЛААН`).
     - Expanded `RTL_LANGS` to cover all RTL Windows display languages
       (`ar`, `he`, `fa`, `ur`, `ku`, `sd`, `ug`, `prs`, `ps`, `dv`, `syr`).
     - Added `VERTICAL_CLOCK_LANGS` (`ja`, `zh`, `ko`, `mn`, `vi`, `km`) so
       top-to-bottom languages display the post-panic date vertically on the
       left edge (`angle=90`) and 24-hour time + zone vertically on the
       right edge (`angle=270`) in the same font size as the bottom clock.
     - Clock date now uses Windows `GetDateFormatEx` (`yyyy MMM dd`) on
       Windows so it automatically follows the user's configured Windows
       calendar (Gregorian, Hebrew, Hijri, Persian, Buddhist, etc.); non-
       English locales display the time zone universally as `UTC±h`.
     - Note: some of the language translations are still being tested.
2026-12-17 22:19 UTC
 61. Updated `fr-CA` regional wording from `CONTEST` to French `CONCOURS`
     (`CONCOURS {n} TERMINÉ :`, `CONCOURS {n} :`, `TOTAL CONCOURS`).
     (Some language translations are still being tested.)
2026-12-17 22:33 UTC
 62. Updated German (`de`) icon/glyph HUD word from `SYMBOLE` to `GLYPHEN`.
     (Some language translations are still being tested.)
2026-12-17 22:52 UTC
 63. Updated Dutch (`nl`) battle/round wording from `WEDSTRIJD` to shorter
     `STRIJD` (`STRIJD {n} VOORBIJ:`, `STRIJD {n}:`, `STRIJDTOTAAL`).
     (Some language translations are still being tested.)
2026-12-17 23:03 UTC
 64. Uniform top-row HUD font and native UTC clock abbreviations:
     - Added `_locale_uses_system_font()` and updated `vtext()` so whenever the
       active language has any non-ASCII HUD word (such as Russian, Hebrew,
       Farsi, Arabic, French, Spanish, CJK), every HUD label including `WIN`
       renders in the exact same `Consolas` / `DejaVu Sans Mono` bold font and
       size (with slashed zeros), matching `VFONT`'s slashed zero in ASCII
       languages.
     - Added `UTC_LABELS` so languages with an established native abbreviation
       for UTC use it on the side clock (e.g. `ВСВ` for Russian, `ВКЧ` for
       Ukrainian, `TUC` for French/Spanish/Portuguese/Italian/Romanian/Catalan,
       `ΣΠΧ` for Greek, `ت ع م` for Arabic, `זע"מ` for Hebrew), while other
       non-English locales keep `UTC±h`.
     (Some language translations are still being tested.)
2026-12-17 23:09 UTC
 65. Version A per-label top-row HUD contrast:
     - Added `hud_contrast_colour(img, rect)` to sample the clean wallpaper
       directly behind each top-row HUD label (`ufo`, countdown `clock`, `def`)
       on Version A and automatically flip that label to black (`#000000`) when
       the wallpaper behind it is bright (e.g. bright sky behind the center
       14-minute timer), while keeping white on dark areas and leaving Version B
       unchanged.
     (Some language translations are still being tested.)
2026-12-17 23:11 UTC
 66. Fixed Version A top-row HUD contrast check (`--background` defaults to
     `"desktop"`, not `None`) so bright wallpaper spots behind the center timer
     or scores actually flip to black (`#000000`) on Version A.
     (Some language translations are still being tested.)
2026-12-17 23:35 UTC
 67. Set Version A HUD and banner font colour (`TEXT_COLOR`) to black
     (`#000000`) across all scores, timer, corner stat labels, and banners
     (keeping red/green stat numbers, Version A's 3-colour contrast bottom
     date/time clock, and Version B's white text unchanged).
     (Some language translations are still being tested.)
2026-12-17 23:37 UTC
 68. Set Version A's bottom/side date and time clock to black (`#000000`,
     matching `TEXT_COLOR`) so all written text in Version A shares one
     colour, while Version B keeps its muted gray clock (`#808080`).
     (Some language translations are still being tested.)
2026-12-17 23:39 UTC
 69. Changed Version A's unified text colour (`TEXT_COLOR` — top HUD,
     corner stat labels, banners, and bottom/side date and time clock)
     to bright yellow (`#ffff00`) for testing, keeping red/green stat
     numbers and Version B unchanged.
     (Some language translations are still being tested.)
2026-12-17 23:41 UTC
 70. Version A readability ribbons and boxes: restored crisp white text
     (`#ffffff`) everywhere in Version A and placed a solid black ribbon
     behind the top HUD bar, a solid black ribbon behind the bottom (or
     vertical side) date/time clock, and padded solid black boxes behind
     all other displayed text (round-over banners, leaderboard, countdown,
     and input game-over banner) so text stays readable over any desktop
     wallpaper or Bing photo. Version B is unchanged.
     (Some language translations are still being tested.)
2026-12-17 23:48 UTC
 71. Hebrew and RTL layout fixes:
     - Translated `WIN` to Hebrew (`חלונות`) in `HUD_WORDS["he"]`.
     - Flipped RTL HUD scores and corner stat pairs so numbers sit to the
       left of their RTL labels (`000900 עב״ם`, `000000 חלונות`, `09 מתים`).
     - Removed `he`/`iw` from `UTC_LABELS` so Hebrew uses standard `UTC-6`
       (matching Windows Hebrew) without bidi scrambling.
     - On RTL locales, rendered the bottom date and time as separate canvas
       items with the date on the right and time on the left so punctuation
       never leaks across them.
     (Some language translations are still being tested.)
2026-12-17 23:52 UTC
 72. Translated `WIN` into native script for all remaining RTL languages in
     `HUD_WORDS`: Farsi (`ویندوز`), Dari (`ویندوز`), Arabic (`ويندوز`),
     Urdu (`ونڈوز`), Kurdish (`ویندۆز`), Sindhi (`ونڊوز`), and Uyghur
     (`ۋىندوۋس`), and removed `ar` from `UTC_LABELS` so Arabic also uses
     clean `UTC-6` without bidi scrambling.
     (Some language translations are still being tested.)
2026-12-17 23:57 UTC
 73. Fixed RTL summary, banner, and countdown visual ordering in Tk:
     - Added `_rtl_tk_visual(text)` to convert logical RTL strings with mixed
       digits or punctuation (`קרב 1:`, `קרב 1 הסתיים:`, `משחק חדש בעוד 59`)
       into true right-to-left visual order for Windows Tk's LTR paragraph base.
     - Used localized defender name (`hw['win']`, e.g. `חלונות` / `ویندوز`) on
       the summary and win banners while keeping the ASCII high-score lookup key.
     - Ordered RTL Round Total and Game Total lines right-to-left (label on
       the right, side names and scores to the left).
     (Some language translations are still being tested.)
2026-12-18 00:00 UTC
 74. Layered the Version A top black HUD ribbon (`hud_ribbon`) right above the
     desktop background (`bg`) and underneath the desktop icons (`icon`) so the
     top row of icons stays visible above the ribbon before panic and during
     play instead of being obscured, without resizing the display.
     (Some language translations are still being tested.)
2026-12-18 00:05 UTC
 75. Fixed multi-word RTL phrase ordering in `_rtl_tk_visual()` for Windows Tk:
     Windows Tk shapes each RTL word right-to-left internally but lays out
     space-separated words left-to-right, so `_rtl_tk_visual()` now reverses
     individual RTL words as well as digits/punctuation (`זמן המשחק תם`,
     `סיכום קרב`, `סיכום משחק`, `משחק חדש בעוד 55`, `קרב 1:`).
     (Some language translations are still being tested.)
2026-12-18 00:10 UTC
 76. Two Hebrew/RTL fixes:
     - Anchored leading punctuation (such as `:`) in `_rtl_tk_visual()` with a
       Left-to-Right Mark (`\u200e`) when it sits next to an RTL word, so the
       short-round banner (`קרב 1 הסתיים:`) keeps its colon at the far left end
       instead of Windows Tk's bidi pulling it between the words.
     - Added pure-Python Hebrew Lunar Calendar date formatting (`_hebrew_lunar_date`)
       in `_windows_locale_date()` whenever Windows Regional Format has
       `iCalendarType = 8` (Hebrew Lunar Calendar), displaying dates such as
       `ז׳ טבת תשפ״ז` right-to-left on the bottom clock.
     (Some language translations are still being tested.)
2026-12-18 00:20 UTC
 77. Added user settings integration (`%APPDATA%\\AsteroidInvaders\\settings.json`)
     for the new `Asteroid_Invaders_Settings.py` / `.exe` utility:
     - Honors saved `language` override (or `"auto"` for Windows locale),
     - Honors saved `calendar` override (`"auto"`, `"gregorian"`, or `"hebrew"`),
     - Honors saved `background` override (`"shortcut"`, `"desktop"` for Earth /
       Version A, or `"black"` for Outer Space / Version B to save LED wear).
     (Some language translations are still being tested.)
2026-12-18 00:25 UTC
 78. Updated user settings calendar handling for `"regional"` (Regional /
     Language-specific Calendar, using Hebrew Lunar for Hebrew or Windows'
     native regional calendar for Farsi/Arabic/Thai/etc.) and `"gregorian"`
     (always Gregorian), and aligned `Asteroid_Invaders_Settings.py` so Outer
     Space (Version B) is the clearly labeled default background to save LED
     wear and tear. (Some language translations are still being tested.)
2026-12-18 00:30 UTC
 79. Aligned the stacked red (dead) and green (alive) HUD counts on both the
     left and right sides in every language (LTR and RTL) by computing a shared
     word-column width and number-column width per side (and splitting labels
     from counts with `rpartition(" ")` for multi-word translations) so the
     counts line up vertically regardless of word lengths. (Some language
     translations are still being tested.)
2026-12-18 00:34 UTC
 80. Wrapped both `"locking"` banner render paths (`ASTEROID_LOCK_TEXT` for the
     lock-flash window and the main canvas `locknote` text) in
     `_rtl_tk_visual(...)` so RTL languages (Farsi, Hebrew, Arabic, Urdu, etc.)
     display the locking-screen message in true right-to-left word order.
     (Some language translations are still being tested.)
2026-12-18 00:38 UTC
 81. Removed extra spaces next to ellipses (`...`) in `_rtl_tk_visual()` so RTL
     locking banners attach ellipses directly to words, and added
     `_gregorian_locale_date()` so the Gregorian calendar override uses each
     locale's real date order (e.g., `17/12/2026` for Iran `fa-IR` / `dd/MM/yyyy`,
     `17.12.2026` for German/Russian, `2026/12/17` for CJK, and Windows
     `sShortDate` when Language is Automatic). (Some language translations are
     still being tested.)
2026-12-18 00:40 UTC
 82. Updated `_gregorian_locale_date()` to format Gregorian dates in Cindy's
     unambiguous `YYYY Month DD` order using each language's own native script
     (full month name written out in every language — e.g.,
     `2026 December 17` in English, `2026 دسامبر 17` in Farsi, `2026 ديسمبر 17` in
     Arabic) via Windows `GetCalendarInfoEx(..., CAL_GREGORIAN, ...)` with a
     built-in native-script fallback table. (Some language translations are
     still being tested.)
2026-12-18 00:44 UTC
 83. Updated `_gregorian_locale_date()` to format full-month Gregorian dates in
     each language's natural order (`December 17, 2026` in US English,
     `17 December 2026` in UK English, `17 دسامبر 2026` in Farsi, `17 ديسمبر 2026`
     in Arabic, `17. Dezember 2026` in German, `2026 12월 17` / `2026 12月 17` in
     CJK). (Some language translations are still being tested.)
2026-12-18 00:50 UTC
 84. Updated the HUD defender label (`win`) across all 108 languages to carry
     Cindy's intended meaning of **"Winner"** (shortened to a crisp abbreviation
     wherever possible, e.g., `WIN` in English, `SIEG` in German, `GAGN` in
     French, `ПОБ` in Russian, `מנצח` in Hebrew, `برنده` in Farsi, `فائز` in
     MSA, `승자` in Korean, `勝者` in Japanese, `胜者` in Chinese) instead of
     "Windows", so winning banners echo "Winner won". (Some language
     translations are still being tested.)
2026-12-18 00:52 UTC
 85. Arabic (MSA) time zone label: added `"ar": "ت ع م"` (the standard
     Arabic abbreviation for Coordinated Universal Time,
     التوقيت العالمي المنسق) to `UTC_LABELS` so Arabic displays the native
     Arabic time-zone abbreviation instead of Latin `UTC`. (Some language
     translations are still being tested.)
2026-12-18 00:54 UTC
 86. Arabic (MSA) time zone abbreviation: changed `UTC_LABELS["ar"]` from
     spaced `"ت ع م"` to compact dotted `"ت.ع.م"` so monospace Consolas
     renders it cleanly without wide gaps and Uniscribe orders the letters
     right-to-left. (Some language translations are still being tested.)
2026-12-18 00:56 UTC
 87. Global locking-banner fix: removed the leading ellipsis (`...`) before
     the first word of the `"Locking Screen Now..."` banner across all 108
     languages (e.g., `Locking Screen Now...`, `Verrouillage de l'écran...`,
     `جارٍ قفل الشاشة الآن...`), keeping only the trailing ellipsis. (Some
     language translations are still being tested.)
2026-12-18 00:57 UTC
 88. Arabic (MSA) time zone abbreviation: squashed `UTC_LABELS["ar"]` to
     `"تعم"` (no spaces or periods) per Cindy's preference for natural
     compact Arabic notation. (Some language translations are still being
     tested.)
2026-12-18 01:04 UTC
 89. Uniform bottom clock & CJK date/UFO fixes:
     - Kept the date and time uniformly along the bottom edge for every
       language (cleared `VERTICAL_CLOCK_LANGS`).
     - Formatted Korean (`2026년 12월 17일`) and Japanese/Chinese
       (`2026年 12月 17日`) dates with their native year/month/day words
       instead of bare numbers, and switched Windows `GetDateFormatEx`
       default from `yyyy MMM dd` to `yyyy MMMM dd`.
     - Translated `UFO` in Korean (`비행접시`) and Japanese (`円盤`).
     (Some language translations are still being tested.)
2026-12-18 01:06 UTC
 90. Korean HUD defender label: updated `_WINNER_LABELS["ko"]` from
     `승자` to `선두` (*seondu*, "leader") per Cindy's request so the
     winner banner reads `선두 승리` ("Leader won"); also stripped the
     leading `...` from `zh_hk`/`zh_mo` regional locking banners. (Some
     language translations are still being tested.)
2026-12-18 01:12 UTC
 91. Korean defender win banner: added `_DEF_WON_OVERRIDES["ko"] = "하나 이끌어"`
     (*hana ikkeureo*, "Lead one") per Cindy's request so a defender win
     delivers the subtle encouragement "lead one" (just like "WIN WON" in
     English), while UFO wins keep `비행접시 승리`. (Some language
     translations are still being tested.)
2026-12-18 01:18 UTC
 92. HUD side-column spacing fix: measured actual rendered font pixel widths
     via `tkfont.Font.measure` (instead of character-count estimates that
     underestimated double-width CJK glyphs like `宇宙人` and `アイコン`) and
     applied a uniform two-space gap between labels and red/green counts on
     both the left and right sides. (Some language translations are still
     being tested.)
2026-12-18 01:21 UTC
 93. Updated the Japanese HUD icons label from Katakana `アイコン` to Kanji
     `字形` (*jikei*, "glyph(s)") per Cindy's preference, keeping the entire
     Japanese HUD in consistent Kanji. (Some language translations are still
     being tested.)
2026-12-18 01:25 UTC
 94. Fixed an undefined `_hud_lang()` call (replaced all three occurrences
     with `_system_lang_code()`) that had caused a silent `NameError` in
     `start_side_win()` — restoring the round-summary banner whenever the
     icons/defenders win in every language (and activating Korean
     `하나 이끌어` plus native CJK `年/月/日` regional dates in
     `_windows_locale_date()`). (Some language translations are still being
     tested.)
2026-12-18 01:32 UTC
 96. Tamil & non-Latin HUD + clock typography fix:
     - Measured exact rendered pixel width and height of HUD side labels via
       actual canvas bounding boxes (`canvas.bbox`) unconditionally across all
       108 languages (both vector font and Windows fallback fonts such as
       Nirmala UI for Tamil and other Indic/CJK scripts) so rows never crowd
       horizontally or overlap vertically.
     - Increased vertical row spacing to `max(csize * 1.35, row_height + 6)`
       and horizontal word-to-number gap to 3 spaces (min 18 px) on both LHS
       and RHS.
     - Matched the bottom clock font weight to bold for non-Latin system-font
       locales so the bottom date uses the exact same rounded script as the
       top HUD. (Some language translations are still being tested.)
2026-12-18 01:36 UTC
 97. Translated Tamil (`ta`) HUD `UFO` label into native Tamil
     `பறக்கும் தட்டு` (*paṟakkum taṭṭu*, "flying saucer"). (Some language
     translations are still being tested.)
2026-12-18 01:39 UTC
 98. Updated Tamil (`ta`) defender label `_WINNER_LABELS["ta"]` from `வெற்றி`
     ("victory") to the noun `வெற்றியாளர்` (*veṟṟiyāḷar*, "Winner") for both
     the top HUD ribbon and round/game summaries. (Some language translations
     are still being tested.)
2026-12-18 01:49 UTC
 99. Updated Irish (`ga`) HUD labels: spelled out `EACHTRANNAIGH` ("aliens",
     removing the period), `ÚFÓ` (Irish spelling of UFO), `DEILBHÍNÍ` (spelled-
     out native Irish for icons/glyphs, removing the period), and updated
     `_WINNER_LABELS["ga"]` from `BUA` ("victory") to `BUAITEOIR` ("Winner").
     With accented Irish labels in the HUD, Irish now renders in one uniform
     bold font across the HUD, banners, leaderboard, and bottom clock. (Some
     language translations are still being tested.)
2026-12-18 01:51 UTC
100. Updated Irish (`ga`) HUD icons label from `DEILBHÍNÍ` to `COMHARTHAÍ`
     ("marks / signs / symbols") at Cindy's request. (Some language
     translations are still being tested.)
2026-12-18 01:52 UTC
101. Added `GMT` as the bottom-clock time-zone label in `UTC_LABELS` for
     Irish (`ga`), Scottish Gaelic (`gd`), and Welsh (`cy`) at Cindy's
     request. (Some language translations are still being tested.)
2026-12-18 01:53 UTC
102. Updated Irish (`ga`) defender label `_WINNER_LABELS["ga"]` to
     `COMHARTHAÍ` ("Marks") in place of `WIN` across the top HUD and round/game
     totals, and added `"ga": "BHUAIGH NA COMHARTHAÍ"` ("Marks won") to the
     defender-win banner override at Cindy's request. (Some language
     translations are still being tested.)
2026-12-18 01:54 UTC
103. Restored Irish (`ga`) defender label `_WINNER_LABELS["ga"]` to
     `BUAITEOIR` ("Winner") for the top HUD and round/game totals while
     keeping `COMHARTHAÍ` ("Marks") for the icons counter and
     `BHUAIGH NA COMHARTHAÍ` ("Marks won") for the defender-win banner.
     (Some language translations are still being tested.)
2026-12-18 01:58 UTC
104. Switched leaderboard row dates (`r["date"]`) from UTC (`time.gmtime`) to
     local time (`time.localtime`) so high-score dates match the bottom clock's
     local date instead of rolling over a day early in the evening. (Some
     language translations are still being tested.)
2026-12-18 02:00 UTC
105. Updated Scottish Gaelic (`gd`) HUD and banner labels: spelled out
     `COIGRICHEAN` ("aliens", removing the period), translated `UFO` to
     `SÀSAR-ITEALAICH` ("flying saucer", which also unifies Scottish Gaelic
     into one bold font), updated icons to `COMHARRAN` ("Marks", removing the
     period), updated `_WINNER_LABELS["gd"]` from `BUAIDH` ("victory") to
     `BUANNAICHE` ("Winner"), and added `"gd": "BHUANNAICH NA COMHARRAN"`
     ("Marks won") to the defender-win banner override. (Some language
     translations are still being tested.)
2026-12-18 02:07 UTC
106. British English (`en-GB` / `en-UK`) updates: added `"tie": "DRAW: NEITHER
     SIDE ADDS TO ITS TOTAL"` to `UI_TEXT_REGIONAL["en_gb"]` and `["en_uk"]`,
     and added `"en_gb": "GMT"` and `"en_uk": "GMT"` to `UTC_LABELS` with
     full-tag lookup in `side_clock_texts` so the bottom clock shows `GMT±h`.
     (Some language translations are still being tested.)
2026-12-18 14:56 UTC
107. Right-to-left clock and UTC offset ordering:
     - Updated `_format_gmt_offset()` so any RTL-script `UTC_LABELS` entry
       (including Arabic `"تعم"`) places the hours and sign to the left of
       the abbreviation in RTL reading order (`{h}{sign}{label}`, e.g.
       `6-تعم`, reading right-to-left as `تعم`, `-`, `6`).
     - Updated `side_clock_texts()` so all RTL locales (`RTL_LANGS`, including
       Arabic, Farsi, and Hebrew) place the time zone to the left of the
       24-hour time (e.g. `6-تعم 08:56:00` in Arabic, `UTC-6 08:56:00` in
       Farsi and Hebrew), matching right-to-left reading order.
     (Some language translations are still being tested.)
2026-12-19 17:18 UTC
108. Desktop icon alpha-halo fix (`shell_icon_rgba` + `SPRITE_CACHE_VERSION`):
     - Auto-detected straight vs. premultiplied BGRA in `shell_icon_rgba()`
       before unpremultiplying semi-transparent pixels (`0 < a < 255`).
       `IShellItemImageFactory::GetImage` returns straight BGRA for many
       shell icons (where `R, G, B > A` on anti-aliased edges); dividing
       straight RGB by `A / 255` blew soft outer edges (such as the
       OpenOffice icon on a solid black background) up into a bright
       white/cyan halo.
     - Bumped `SPRITE_CACHE_VERSION` from `"1"` to `"2"` so cached icon
       sprites regenerate cleanly with the fixed alpha decoding.
2026-12-22 14:15 UTC
109. Linux/Ubuntu real icon artwork, Space (B) backdrop, and launcher setup:
     - Added `linux_collect_icon_entries()` and `linux_load_icon_rgba()` to
       collect real desktop items, GNOME Home/Trash icons (when enabled),
       and Ubuntu Dock / GNOME Shell pinned apps (`favorite-apps`), loading
       actual icon artwork via GTK3 (`Gtk.IconTheme` / `GdkPixbuf`) with
       a Pillow fallback instead of generic placeholder vector shapes.
     - Added `_prepare_linux_scene()` so Linux renders real transparent
       icon sprites via `compose_icon_sprite()` on both Earth (A) and
       Space (B), and fixed `_build_windows()` so `--background black` on
       Linux renders solid opaque black space without taking a dimmed
       desktop snapshot.
     - Extended `--install-shortcuts` to support Linux/Ubuntu: converts
       `Asteroids A.ico` / `Asteroids B.ico` to PNG icons under
       `~/.local/share/icons/asteroid-invaders/` and installs `.desktop`
       launchers for Asteroids A, Asteroids B, and Settings in
       `~/.local/share/applications/`, `~/Desktop/`, and `~/Downloads/`.
2026-12-22 14:23 UTC
110. Linux/Ubuntu icon rider overlay removal and top HUD spacing fix:
     - Turned off the white wireframe penguin/gnome rider drawings in
       `_add_pilot()` on Linux while keeping `ic.pilot = True` so icons
       still panic, move, and rescue normally without a white overlay
       drawn across the icons.
     - Increased Linux `_icon_layout()` top offset to 76 px so the top
       row of icons starts cleanly below the top HUD (`DEAD ALIENS`).
2026-12-22 14:31 UTC
111. Localized spelling of Linux defender name `TUX` across all 108 languages:
     - Added `_TUX_LABELS` and `tux_label()` with native-script spellings of
       "Tux" for all 48 non-Latin locales (e.g. Russian/Ukrainian/Cyrillic
       `ТУКС`, Greek `ΤΑΞ`, Arabic `تكس`, Persian `تاکس`, Hebrew `טוקס`,
       Hindi `टक्स`, Tamil `டக்ஸ்`, Japanese `タックス`, Korean `턱스`,
       Chinese `塔克斯`) while keeping `TUX` for Latin-script locales.
     - Wired `tux_label()` into the Linux HUD (`update_hud`) and round-over
       winner banners (`start_ufowin`, `start_defwin`) according to the
       computer's active locale.
2026-12-22 14:43 UTC
112. Linux/Ubuntu native lock screen, startup locking banner, and bottom clock:
     - Added `linux_lock_and_wait()` using Ubuntu/GNOME native session lock
       (`org.gnome.ScreenSaver.Lock`, falling back to `loginctl lock-session`,
       `xdg-screensaver lock`, or `gnome-screensaver-command -l`), and made
       native OS lock mode the default on Linux as well as Windows so unlocking
       uses the user's own account password without prompting for a new one.
     - Enabled the startup `...Locking Screen Now...` flash banner on Linux
       (non-demo) with clean Linux font/backdrop styling in `LOCK_FLASH_CODE`.
     - Made the bottom date/time ribbon visible immediately on Linux and
       reserved bottom clearance in `_icon_layout()` so icons stay above it.
2026-12-22 14:46 UTC
113. Linux bottom date/time ribbon panic gating:
     - Restored `update_side_clock()` so the bottom date/time ribbon stays
       hidden until after the icons panic on Linux, matching Windows, while
       keeping the bottom clearance in `_icon_layout()`.
2026-12-22 14:53 UTC
114. Linux Version A live moving background support (Hypertorus):
     - Added `_init_linux_live_bg()`, `_capture_linux_live_bg_frame()`, and
       `_update_linux_live_bg()` (Linux `--background desktop` only; Windows
       and Space B unchanged). When a live desktop background window
       (`Hypertorus Background`) is running on X11, Version A streams live
       frames (~15 fps) onto its canvas backdrop so the curves stay moving
       behind the icons, vessels, and UFOs instead of freezing on a single
       desktop snapshot.
2026-12-22 15:05 UTC
116. Fix Linux Version A live Hypertorus backdrop without ImageTk or shading:
     - Replaced `PIL.ImageTk` in `_capture_linux_live_bg_frame()` with native
       Tkinter PPM `PhotoImage` (`format="ppm"`), removing the `ImageTk`
       dependency that failed on stock Ubuntu 18.04 Python 3.6 and caused
       Version A to fall back to the dark translucent alpha shading.
     - Cleaned up `_init_linux_live_bg()` `xwininfo` call and suppressed
       fallback alpha shading whenever the live Hypertorus backdrop is active.
2026-12-22 15:12 UTC
117. Ubuntu Software bag icon burst at panic (when desktop icons < 20):
     - Added `linux_collect_software_bag_entries()` to scan installed GUI
       applications from standard Linux `.desktop` directories whenever the
       available Linux desktop/dock icon count is below 20.
     - Pre-loads enough extra app sprites in `_prepare_linux_scene()` to
       bring the total to ~36 icons (3.5-4x the UFO count) and releases them
       in a staggered stream from the orange Ubuntu Software bag over 10-25 s
       after panic starts (so all are out by the time the defender arrives).
118. Live Hypertorus (4D Clifford Torus) moving background enhancements
     (Linux Version A only; static wallpapers, Space B, and Windows unchanged):
     - Omit the Anthropic (A\\) wall-builder ship when the live Hypertorus
       moving background is active.
     - Added a Clifford Torus center vortex during panic: moving icons
       experience a spiral pull toward the center of the torus, step down in
       size via native Tkinter `PhotoImage.subsample` as they approach the
       center eye, and are sucked into the center with a brief burst.
119. Fix `_is_hypertorus_bg()` attribute check (`_linux_live_bg_win` instead
     of `_live_bg_xid`) so omitting the Anthropic (A\\) builder and running
     the Clifford Torus center icon vortex activate whenever the live
     Hypertorus background is active.
120. Live Hypertorus pilot dots and ribbon-aware torus avoidance (Linux Version A only):
     - Draw blinking green, yellow, and red pilot dots above icons when the
       live Hypertorus moving background is active.
     - Cache each captured Hypertorus frame's RGB buffer in
       `_capture_linux_live_bg_frame()` and sample it via
       `_point_on_torus_ribbon()`.
     - Icons that are not touching the swirling ribbons actively steer away
       from the torus (green/yellow dots); once an icon touches a ribbon,
       its dot turns red and the Clifford Torus vortex spirals it inward
       into the center eye.
121. Live Hypertorus continuous background swirl and wormhole exit (Linux Version A):
     - Updated `hypertorus_bg.py` in the Linux installer to run `hypertorus`
       with `vblank_mode=0`, `__GL_SYNC_TO_VBLANK=0`, `LIBGL_DRI3_DISABLE=1`,
       and `-delay 25000` so the 4D Clifford Torus never pauses when covered
       by other windows or running in the background.
     - Icons trapped in the Clifford Torus swirl now travel through the
       center eye and exit out the opposite side of the torus, where they
       are restored to full sprite size, turn green, and fly clear of the
       ribbons instead of being destroyed.
122. Live Hypertorus zero-flicker GTK host and in-place Tk PhotoImage reuse (Linux Version A):
     - Updated `hypertorus_bg.py` to disable GTK double-buffering on the
       embedded OpenGL `DrawingArea`, suppress GTK's default draw clear
       (`draw` returns True), use opaque compositing by default, and pace
       `hypertorus` at `-delay 16667` with native Intel GL acceleration so
       GTK never clears or pauses the moving desktop.
     - Updated `_capture_linux_live_bg_frame()` / `_update_linux_live_bg()`
       to reuse a single `tk.PhotoImage` in place via `configure(data=ppm)`
       at ~20 fps instead of allocating a new full-screen PhotoImage every
       frame.

What you see
------------
* Your desktop.  On Windows every open window is minimized when the game
  starts (nothing is closed) so only the desktop shows, and the windows are
  restored when the game ends.  The "icons" the aliens shoot are game copies;
  the real icons are never touched or moved.
    - Windows: a colour-keyed transparent overlay, so the live desktop
      (wallpaper, windows, camera feeds) shows through underneath.
    - Linux/X11: a snapshot of the desktop taken just before the game
      starts is used as the backdrop (X11 has no per-pixel transparency
      in Tk), falling back to a dimmed see-through overlay.
* White vector-line graphics in the classic Asteroids style: outline flying
  saucers (big and small) drift, wrap around the screen edges and shoot the
  desktop icons.  After the first couple of icons die, the rest start
  moving around trying to stay alive.
* Windows theme: each surviving icon is piloted by a small, bumbling AI dot
  (red = flying into danger, yellow = possible danger, green = to safety).
  Eventually Microsoft fires back: a triangle ship launches from the Start
  corner, rotates, thrusts and shoots the saucers.  Then more aliens arrive.
* Linux theme: tiny penguins sit on the icons and drive them to safety
  while small gnomes ride along and return fire.
* Both themes: an Anthropic icon now and then builds a little brick "wall of
  safety".  Bricks are brown earth, red clay, gray clay, yellow sand or white
  sand.  Some walls genuinely block shots; some are traps that collapse on
  the icons sheltering inside.  Sand bricks crumble at the first hit.
* Each round plays for 14 minutes, then "GAME TIME OVER" and the arcade
  leaderboard show for one full minute, then a new game starts (a 15 minute
  cycle).  High scores are kept in ~/.desktop_invaders_scores.json.

Input
-----
No input ever affects the game.  Any key, click, or mouse movement beyond a
small threshold shows "GAME OVER" briefly and then the usual password box.
A correct password exits.  A wrong password or a timeout returns to the game.

Quick start
-----------
  Set a password:   python desktop_invaders_screensaver.py --set-password
  Run (locks):      python desktop_invaders_screensaver.py
  Try it windowed:  python desktop_invaders_screensaver.py --demo
  Options:          python desktop_invaders_screensaver.py --help

Honest limits: this is a user-mode lock, like transparent_screen_lock.py.
Ctrl+Alt+Del on Windows cannot be blocked by any normal program; Wayland
limits global grabs.  Use the operating system lock for strong protection.
"""

import argparse
import base64
import datetime
import getpass
import hashlib
import hmac
import json
import locale
import math
import os
import random
import stat
import sys
import tempfile
import time

APP_NAME = "Desktop Invaders"
UFO_WIN_BONUS = 100000        # UFO wiped out every icon and every defender ship
SHORT_ROUNDS_PER_BOARD = 5    # Cindy 04:59 UTC Dec 17: board after every fifth early-won round
UFO_WIN_SECONDS = 4.0         # how long "UFO WINS" stays up before the leaderboard
ROUND_UFO_COUNT = 24          # fallback only; Cindy 04:31 UTC Dec 17: each round now picks its own
ROUND_UFO_MIN = 10            # fewest saucers in a round's force (absolute floor; Cindy 04:57 UTC Dec 17: was 6)
ROUND_UFO_MIN_SHARE = 0.10    # Cindy 04:38 UTC Dec 17: floor is the greater of 10% of icons or the minimum
ROUND_UFO_SHARE = 0.50        # Cindy 04:38 UTC Dec 17: most saucers: 50% of the icon count (was 35%)
CONFIG_ENV = "TSL_CONFIG"          # same password file as transparent_screen_lock.py
PASSWORD_ENV = "TSL_PASSWORD"      # optional password for testing only
SCORES_ENV = "DINV_SCORES"         # optional override of the scores path
PBKDF2_ITERATIONS = 600_000
SALT_BYTES = 16
KEEPALIVE_MS = 500
MAX_ATTEMPTS_BEFORE_DELAY = 5
IS_WINDOWS = sys.platform.startswith("win")
IS_LINUX = sys.platform.startswith("linux")

KEY = "#010101"      # Windows colour key: this colour becomes see-through
WHITE = "#ffffff"
DRAW_COLOR = "#ffffff"     # set per launch to contrast with the background (vessels)
TEXT_COLOR = "#ffffff"     # set per launch to contrast with the background (lettering)
SIDE_CLOCK_COLOR_B = "#808080"  # Cindy 18:44 UTC Dec 17: muted medium gray for B
SIDE_CLOCK_MONTHS = ("Jan", "Feb", "Mar", "Apr", "May", "Jun",
                     "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")
_LC_TIME_INIT = False


# Complete Microsoft Windows 11 display-language coverage (105+ languages).
# Each entry uses a native word for a battle/bout/match/contest rather than a
# geometric circle/lap.  (Note: some language translations are still being tested.)
_LANG_PACKS = {
    "en": ("DEAD", "ALIENS", "UFO", "WIN", "ICONS",
           "...Locking Screen Now...", "ROUND {n} OVER:", "ROUND {n}:", "{side} WON",
           "ROUND TOTAL", "GAME TOTAL", "TIE: NEITHER SIDE ADDS TO ITS TOTAL",
           "GAME TIME OVER", "GAME OVER", "HIGH SCORES", "NEW GAME IN {s}"),
    "af": ("DOOD", "RUIMTEW.", "VVV", "WIN", "IKONE",
           "...Sluit skerm nou...", "WEDSTRYD {n} VERBY:", "WEDSTRYD {n}:", "{side} WEN",
           "WEDSTRYDTOTAAL", "SPELTOTAAL", "GELYKOP: GEEN PUNTE BYGEVOEG",
           "SPELTYD VERBY", "SPEL VERBY", "HOOGSTE TELLINGS", "NUWE SPEL OOR {s}"),
    "sq": ("VRARË", "JASHTËT.", "UFO", "WIN", "IKONA",
           "...Duke kyçur ekranin...", "BETEJA {n} MBAROI:", "BETEJA {n}:", "{side} FITOI",
           "TOTALI I BETEJËS", "TOTALI I LOJËS", "BARAZIM: ASNJË PIKË E SHTUAR",
           "KOHA E LOJËS MBAROI", "LOJA MBAROI", "PIKËT MË TË LARTA", "LOJË E RE NË {s}"),
    "am": ("ሞተ", "ባዕዳን", "ዩኤፍኦ", "WIN", "አዶዎች",
           "...ማያ ገጽ በመቆለፍ ላይ...", "ግጥሚያ {n} አለቀ:", "ግጥሚያ {n}:", "{side} አሸነፈ",
           "የግጥሚያ ድምር", "የጨዋታ ድምር", "አቻ: ነጥብ አልተጨመረም",
           "የጨዋታ ጊዜ አለቀ", "ጨዋታ አለቀ", "ከፍተኛ ነጥቦች", "አዲስ ጨዋታ በ {s}"),
    "ar": ("قتلى", "فضائيون", "طبق", "ويندوز", "أيقونات",
           "...جارٍ قفل الشاشة الآن...", "انتهت المعركة {n}:", "المعركة {n}:", "فاز {side}",
           "مجموع المعركة", "مجموع اللعبة", "تعادل: لا تُضاف نقاط لأي طرف",
           "انتهى وقت اللعبة", "انتهت اللعبة", "أعلى النتائج", "لعبة جديدة خلال {s}"),
    "hy": ("ՍՊԱՆՎ.", "ԱՅԼՄՈԼ.", "ԱԹՕ", "WIN", "ՊԱՏԿԵՐ.",
           "...Էկրանը կողպվում է...", "ՄԱՐՏ {n} ԱՎԱՐՏՎԵՑ:", "ՄԱՐՏ {n}:", "{side} ՀԱՂԹԵՑ",
           "ՄԱՐՏԻ ԱՐԴՅՈՒՆՔ", "ԽԱՂԻ ԱՐԴՅՈՒՆՔ", "ՈՉ-ՈՔԻ. ՄԻԱՎՈՐ ՉԱՎԵԼԱՑՎԵՑ",
           "ԽԱՂԻ ԺԱՄԱՆԱԿՆ ԱՎԱՐՏՎԵՑ", "ԽԱՂՆ ԱՎԱՐՏՎԵՑ", "ԼԱՎԱԳՈՒՅՆ ԱՐԴՅՈՒՆՔՆԵՐ", "ՆՈՐ ԽԱՂ {s}-ՈՒՄ"),
    "as": ("মৃত", "বহিৰাগত", "ইউএফঅ", "WIN", "আইকন",
           "...স্ক্ৰীণ লক কৰা হৈছে...", "যুঁজ {n} সমাপ্ত:", "যুঁজ {n}:", "{side} জিকিলে",
           "যুঁজৰ মুঠ", "খেলৰ মুঠ", "ড্ৰ: কোনো পইণ্ট যোগ নহ'ল",
           "খেলৰ সময় শেষ", "খেল সমাপ্ত", "সৰ্বোচ্চ স্ক'ৰ", "{s} ত নতুন খেল"),
    "az": ("ÖLÜ", "YADPLAN.", "UNO", "WIN", "NİŞANLAR",
           "...Ekran kilidlənir...", "DÖYÜŞ {n} BİTDİ:", "DÖYÜŞ {n}:", "{side} QALİB GƏLDİ",
           "DÖYÜŞ CƏMİ", "OYUN CƏMİ", "HEÇ-HEÇƏ: XAL ƏLAVƏ OLUNMADI",
           "OYUN VAXTI BİTDİ", "OYUN BİTDİ", "ƏN YÜKSƏK XALLAR", "{s} SAN. YENİ OYUN"),
    "bn": ("মৃত", "এলিয়েন", "ইউএফও", "WIN", "আইকন",
           "...স্ক্রিন লক করা হচ্ছে...", "লড়াই {n} শেষ:", "লড়াই {n}:", "{side} জিতেছে",
           "লড়াইয়ের মোট", "খেলার মোট", "ড্র: কোনো পয়েন্ট যোগ হয়নি",
           "খেলার সময় শেষ", "খেলা শেষ", "সর্বোচ্চ স্কোর", "{s} সে. নতুন খেলা"),
    "eu": ("HILDA", "ESTRAL.", "OHE", "WIN", "IKONOAK",
           "...Pantaila blokeatzen...", "{n}. BORROKA AMAITUTA:", "{n}. BORROKA:", "{side} IRABAZLE",
           "BORROKA GUZTIRA", "JOKOA GUZTIRA", "BERDINKETA: PUNTURIK EZ",
           "DENBORA AMAITUTA", "JOKOA AMAITUTA", "PUNTUAZIO ONENAK", "JOKO BERRIA {s}"),
    "be": ("ЗНІШЧ.", "ІНШАПЛ.", "НЛА", "WIN", "ЗНАЧКІ",
           "...Блакіроўка экрана...", "БОЙ {n} СКОНЧАНЫ:", "БОЙ {n}:", "ПЕРАМОГ {side}",
           "ВЫНІК БОЮ", "АГУЛЬНЫ ЛІК", "НІЧЫЯ: БАЛЫ НЕ ДАДАДЗЕНЫ",
           "ЧАС ГУЛЬНІ ВЫЙШАЎ", "ГУЛЬНЯ СКОНЧАНА", "РЭКОРДЫ", "НОВАЯ ГУЛЬНЯ ПРАЗ {s}"),
    "bs": ("MRTVI", "VANZEM.", "NLO", "WIN", "IKONE",
           "...Zaključavanje ekrana...", "BITKA {n} ZAVRŠENA:", "BITKA {n}:", "{side} POBIJEDIO",
           "UKUPNO BITKE", "UKUPNO IGRE", "NERIJEŠENO: NEMA BODOVA",
           "VRIJEME IGRE ISTEKLO", "KRAJ IGRE", "NAJBOLJI REZULTATI", "NOVA IGRA ZA {s}"),
    "bg": ("УБИТИ", "ИЗВЪНЗ.", "НЛО", "WIN", "ИКОНИ",
           "...Заключване на екрана...", "БИТКА {n} ПРИКЛЮЧИ:", "БИТКА {n}:", "{side} ПОБЕДИ",
           "ОБЩО ЗА БИТКАТА", "ОБЩО ЗА ИГРАТА", "РАВЕНСТВО: БЕЗ ТОЧКИ",
           "ВРЕМЕТО ИЗТЕЧЕ", "КРАЙ НА ИГРАТА", "РЕКОРДИ", "НОВА ИГРА СЛЕД {s}"),
    "ca": ("MORTS", "ALIENS", "OVNI", "WIN", "ICONES",
           "...Bloquejant la pantalla...", "COMBAT {n} ACABAT:", "COMBAT {n}:", "{side} GUANYA",
           "TOTAL DEL COMBAT", "TOTAL DE LA PARTIDA", "EMPAT: NINGÚ SUMA PUNTS",
           "TEMPS EXHAURIT", "FI DE LA PARTIDA", "MILLORS PUNTUACIONS", "NOVA PARTIDA EN {s}"),
    "ku": ("کوژراو", "بێگانە", "یوفۆ", "ویندۆز", "ئایکۆن",
           "...شاشە قفڵ دەکرێت...", "شەڕی {n} تەواو بوو:", "شەڕی {n}:", "{side} بردییەوە",
           "کۆی شەڕ", "کۆی یاری", "یەکسان: خاڵ زیاد نەکرا",
           "کاتی یاری تەواو بوو", "یاری تەواو بوو", "بەرزترین خاڵەکان", "یاری نوێ لە {s}"),
    "chr": ("ᎤᏲᎱᏒ", "ᏧᎾᏓᎴ", "UFO", "WIN", "ᏗᏟᎶᏍᏔᏅ",
           "...ᎦᏚᎲᏍᎦ ᎪᏪᎵ...", "ᏓᎿᏩ {n} ᎤᏲᎱᏒ:", "ᏓᎿᏩ {n}:", "{side} ᎤᏓᎵ",
           "ᏓᎿᏩ ᏂᎦᏛ", "ᎠᏁᏦᏗ ᏂᎦᏛ", "ᎤᏠᏱ: Ꮭ ᎪᎱᏍᏗ",
           "ᎠᏁᏦᏗ ᎤᏲᎱᏒ", "ᎠᏁᏦᏗ ᎤᏲᎱᏒ", "ᏄᎬᏫᏳᏒ ᏗᏎᏍᏗ", "ᎢᏤ ᎠᏁᏦᏗ {s}"),
    "zh": ("击毁", "外星人", "飞碟", "WIN", "图标",
           "...正在锁定屏幕...", "第 {n} 战结束:", "第 {n} 战:", "{side} 获胜",
           "本战总分", "游戏总分", "平局：双方均不加分",
           "游戏时间结束", "游戏结束", "最高分榜", "{s} 秒后开始新游戏"),
    "hr": ("MRTVI", "VANZEM.", "NLO", "WIN", "IKONE",
           "...Zaključavanje zaslona...", "BITKA {n} ZAVRŠENA:", "BITKA {n}:", "{side} POBJEĐUJE",
           "UKUPNO BITKE", "UKUPNO IGRE", "NERIJEŠENO: NEMA BODOVA",
           "VRIJEME IGRE ISTEKLO", "KRAJ IGRE", "NAJBOLJI REZULTATI", "NOVA IGRA ZA {s}"),
    "cs": ("MRTVÍ", "MIMOZEM.", "UFO", "WIN", "IKONY",
           "...Zamykání obrazovky...", "ZÁPAS {n} SKONČIL:", "ZÁPAS {n}:", "{side} VYHRÁL",
           "SOUČET ZÁPASU", "CELKOVÉ SKÓRE", "REMÍZA: ŽÁDNÉ BODY NEPŘIČTENY",
           "ČAS HRY VYPRŠEL", "KONEC HRY", "NEJLEPŠÍ SKÓRE", "NOVÁ HRA ZA {s}"),
    "da": ("DØDE", "RUMVÆSN.", "UFO", "WIN", "IKONER",
           "...Låser skærmen nu...", "KAMP {n} SLUT:", "KAMP {n}:", "{side} VANDT",
           "KAMPTOTAL", "SPILTOTAL", "UAFGJORT: INGEN POINT TILFØJET",
           "SPILLETID UDLØBET", "SPILLET SLUT", "TOPSCORER", "NYT SPIL OM {s}"),
    "prs": ("کشته", "بیگانگان", "بشقاب", "ویندوز", "آیکن‌ها",
           "...در حال قفل کردن صفحه...", "نبرد {n} پایان یافت:", "نبرد {n}:", "{side} پیروز شد",
           "مجموع نبرد", "مجموع بازی", "مساوی: امتیازی افزوده نشد",
           "وقت بازی تمام شد", "پایان بازی", "بالاترین امتیازها", "بازی جدید در {s}"),
    "nl": ("DOOD", "ALIENS", "UFO", "WIN", "ICONEN",
           "...Scherm wordt vergrendeld...", "STRIJD {n} VOORBIJ:", "STRIJD {n}:", "{side} WINT",
           "STRIJDTOTAAL", "SPELTOTAAL", "GELIJKSPEL: GEEN PUNTEN TOEGEVOEGD",
           "SPEELTIJD VOORBIJ", "SPEL VOORBIJ", "TOP SCORES", "NIEUW SPEL OVER {s}"),
    "et": ("SURNUD", "TULNUKAD", "UFO", "WIN", "IKOONID",
           "...Ekraani lukustamine...", "LAHING {n} LÄBI:", "LAHING {n}:", "{side} VÕITIS",
           "LAHINGU SUMMA", "MÄNGU SUMMA", "VIIK: PUNKTE EI LISATA",
           "MÄNGUAEG LÄBI", "MÄNG LÄBI", "EDETABEL", "UUS MÄNG {s} S"),
    "fil": ("PATAY", "ALIENS", "UFO", "WIN", "IKONO",
           "...Nila-lock ang screen...", "LABAN {n} TAPOS NA:", "LABAN {n}:", "NANALO ANG {side}",
           "KABUUAN NG LABAN", "KABUUAN NG LARO", "TABLA: WALANG DAGDAG PUNTOS",
           "TAPOS NA ANG ORAS", "TAPOS NA ANG LARO", "PINAKAMATAAS NA ISKOR", "BAGONG LARO SA {s}"),
    "fi": ("KUOLLUT", "MUUKAL.", "UFO", "WIN", "KUVAK.",
           "...Lukitaan näyttö nyt...", "OTTELU {n} PÄÄTTYI:", "OTTELU {n}:", "{side} VOITTI",
           "OTTELUN PISTEET", "KOKONAISPISTEET", "TASAPELI: EI PISTEITÄ",
           "PELIAIKA PÄÄTTYI", "PELI PÄÄTTYI", "PARHAAT PISTEET", "UUSI PELI {s} S"),
    "fr": ("MORTS", "ALIENS", "OVNI", "WIN", "ICÔNES",
           "...Verrouillage de l'écran...", "MANCHE {n} TERMINÉE :", "MANCHE {n} :", "{side} GAGNE",
           "TOTAL MANCHE", "TOTAL PARTIE", "ÉGALITÉ : AUCUN POINT AJOUTÉ",
           "TEMPS ÉCOULÉ", "FIN DE PARTIE", "MEILLEURS SCORES", "NOUVELLE PARTIE DANS {s}"),
    "gl": ("MORTOS", "ALIENS", "OVNI", "WIN", "ICONAS",
           "...Bloqueando a pantalla...", "COMBATE {n} REMATADO:", "COMBATE {n}:", "{side} GAÑOU",
           "TOTAL DO COMBATE", "TOTAL DO XOGO", "EMPATE: SEN PUNTOS ENGADIDOS",
           "TEMPO ESGOTADO", "FIN DO XOGO", "MELLORES PUNTUACIÓNS", "NOVO XOGO EN {s}"),
    "ka": ("მკვდარი", "უცხოპლ.", "ამო", "WIN", "ხატულ.",
           "...ეკრანის დაბლოკვა...", "ბრძოლა {n} დასრულდა:", "ბრძოლა {n}:", "{side} გაიმარჯვა",
           "ბრძოლის ჯამი", "თამაშის ჯამი", "ფრე: ქულები არ დაემატა",
           "თამაშის დრო ამოიწურა", "თამაში დასრულდა", "უმაღლესი ქულები", "ახალი თამაში {s}-ში"),
    "de": ("TOT", "ALIENS", "UFO", "WIN", "GLYPHEN",
           "...Bildschirm wird gesperrt...", "GEFECHT {n} VORBEI:", "GEFECHT {n}:", "{side} GEWINNT",
           "GEFECHTSSUMME", "GESAMTPUNKTE", "UNENTSCHIEDEN: KEINE PUNKTE",
           "SPIELZEIT ABGELAUFEN", "SPIEL VORBEI", "BESTENLISTE", "NEUES SPIEL IN {s}"),
    "el": ("ΝΕΚΡΟΙ", "ΕΞΩΓΗΙΝ.", "ΑΤΙΑ", "WIN", "ΕΙΚΟΝ.",
           "...Κλείδωμα οθόνης τώρα...", "ΤΕΛΟΣ ΜΑΧΗΣ {n}:", "ΜΑΧΗ {n}:", "ΝΙΚΗΤΗΣ {side}",
           "ΣΥΝΟΛΟ ΜΑΧΗΣ", "ΣΥΝΟΛΟ ΠΑΙΧΝΙΔΙΟΥ", "ΙΣΟΠΑΛΙΑ: ΧΩΡΙΣ ΠΟΝΤΟΥΣ",
           "ΛΗΞΗ ΧΡΟΝΟΥ", "ΤΕΛΟΣ ΠΑΙΧΝΙΔΙΟΥ", "ΚΟΡΥΦΑΙΑ ΣΚΟΡ", "ΝΕΟ ΠΑΙΧΝΙΔΙ ΣΕ {s}"),
    "gu": ("મૃત", "એલિયન", "યુએફઓ", "WIN", "આઇકન",
           "...સ્ક્રીન લોક થઈ રહી છે...", "મુકાબલો {n} સમાપ્ત:", "મુકાબલો {n}:", "{side} જીત્યું",
           "મુકાબલાનો કુલ", "રમતનો કુલ", "ટાઈ: કોઈ પોઇન્ટ ઉમેરાયા નથી",
           "રમતનો સમય પૂરો", "રમત સમાપ્ત", "ઉચ્ચ સ્કોર", "{s} માં નવી રમત"),
    "ha": ("MATATTU", "BAƘI", "UFO", "WIN", "ALAMOMI",
           "...Ana kulle allo yanzu...", "YAKI {n} YA ƘARE:", "YAKI {n}:", "{side} YA CI",
           "JIMILLAR YAKI", "JIMILLAR WASA", "CANJARAS: BABU MAKI",
           "LOKACIN WASA YA ƘARE", "WASA YA ƘARE", "MAFI GIRMAN MAKI", "SABON WASA A {s}"),
    "he": ("מתים", "חייזרים", "עב״ם", "חלונות", "סמלים",
           "...נועל את המסך כעת...", "קרב {n} הסתיים:", "קרב {n}:", "{side} ניצח",
           "סיכום קרב", "סיכום משחק", "תיקו: לא נוספו נקודות",
           "זמן המשחק תם", "המשחק הסתיים", "שיאים", "משחק חדש בעוד {s}"),
    "hi": ("मृत", "एलियन", "यूएफओ", "WIN", "आइकन",
           "...स्क्रीन लॉक हो रही है...", "मुकाबला {n} समाप्त:", "मुकाबला {n}:", "{side} जीता",
           "मुकाबला कुल", "गेम कुल", "टाई: कोई अंक नहीं जोड़ा गया",
           "खेल का समय समाप्त", "खेल समाप्त", "उच्च स्कोर", "नया खेल {s} में"),
    "hu": ("HALOTT", "IDEGENEK", "UFO", "WIN", "IKONOK",
           "...Képernyő zárolása...", "{n}. CSATA VÉGE:", "{n}. CSATA:", "{side} NYERT",
           "CSATA ÖSSZESEN", "JÁTÉK ÖSSZESEN", "DÖNTETLEN: NINCS PONT",
           "LEJÁRT A JÁTÉKIDŐ", "JÁTÉK VÉGE", "RANGLISTA", "ÚJ JÁTÉK {s} MP"),
    "is": ("DAUÐIR", "GEIMVER.", "FLJÚG.", "WIN", "TÁKN",
           "...Læsir skjánum núna...", "BARÁTTA {n} LOKIÐ:", "BARÁTTA {n}:", "{side} SIGRAÐI",
           "SAMTALS BARÁTTU", "SAMTALS LEIKS", "JAFNTEFLI: ENGIN STIG",
           "LEIKTÍMI ÚTRUNNINN", "LEIK LOKIÐ", "HÆSTU STIG", "NÝR LEIKUR EFTIR {s}"),
    "ig": ("NWỤRỤ", "NDỊỌBỊA", "UFO", "WIN", "AKARA",
           "...Na-akpọchi ihuenyo...", "AGHA {n} AGWỤLA:", "AGHA {n}:", "{side} MERIRI",
           "NGỤKỌTA AGHA", "NGỤKỌTA EGWUREGWU", "NHATA: ENWEGHỊ AKARA",
           "OGE EGWUREGWU AGWỤLA", "EGWUREGWU AGWỤLA", "AKARA KACHA ELU", "EGWUREGWU ỌHỤRỤ NA {s}"),
    "id": ("MATI", "ALIEN", "UFO", "WIN", "IKON",
           "...Mengunci layar sekarang...", "LAGA {n} SELESAI:", "LAGA {n}:", "{side} MENANG",
           "TOTAL LAGA", "TOTAL PERMAINAN", "SERI: TIDAK ADA POIN DITAMBAHKAN",
           "WAKTU HABIS", "PERMAINAN SELESAI", "SKOR TERTINGGI", "GAME BARU DALAM {s}"),
    "iu": ("ᑐᖁᑕᐅᔪᑦ", "ᓯᓚᕐᔪᐊᕐᒥᐅᑕᐃᑦ", "UFO", "WIN", "ᓇᓗᓇᐃᒃᑯᑕᐃᑦ",
           "...ᖃᕆᑕᐅᔭᖅ ᒪᑐᔭᐅᓕᖅᑐᖅ...", "ᐅᓇᑕᕐᓂᖅ {n} ᐃᓱᓕᑦᑐᖅ:", "ᐅᓇᑕᕐᓂᖅ {n}:", "{side} ᓵᓚᒃᓴᖅᑐᖅ",
           "ᑲᑎᖦᖢᒋᑦ", "ᐱᙳᐊᕐᓂᐅᑉ ᑲᑎᖦᖢᒋᑦ", "ᐊᔾᔨᒌᒃᑑᒃ",
           "ᐱᕕᒃᓴᖅ ᐃᓱᓕᑦᑐᖅ", "ᐱᙳᐊᕐᓂᖅ ᐃᓱᓕᑦᑐᖅ", "ᖁᑦᑎᖕᓂᖅᐹᑦ", "ᓄᑖᖅ ᐱᙳᐊᕐᓂᖅ {s}"),
    "ga": ("MARBH", "EACHTRANNAIGH", "ÚFÓ", "WIN", "COMHARTHAÍ",
           "...Ag glasáil an scáileáin...", "CLUICHE {n} THART:", "CLUICHE {n}:", "BHUAIGH {side}",
           "IOMLÁN AN CHOMÓRTAIS", "IOMLÁN AN CHLUICHE", "COMHSCÓR: GAN PHUINT",
           "AM ISTIGH", "DEIREADH AN CHLUICHE", "SCÓIR IS AIRDE", "CLUICHE NUA I {s}"),
    "xh": ("BFILE", "ABAPHANDLE", "UFO", "WIN", "IMIFANEKISO",
           "...Ivala isikrini ngoku...", "UMLO {n} UGQITYIWE:", "UMLO {n}:", "{side} UPHUMELELE",
           "INANI LOMLO", "INANI LOMDLALO", "ULINGANO: AKUKHO MANQAKU",
           "IXESHA LOMDLALO LIPHELILE", "UMDLALO UPHELILE", "AMANQAKU APHEZULU", "UMDLALO OMTSHA KWI {s}"),
    "zu": ("BAFILE", "ABAKWELINYE", "UFO", "WIN", "IZITHONJANA",
           "...Ivala isikrini manje...", "IMPI {n} IPHELILE:", "IMPI {n}:", "{side} UWINILE",
           "ISAMBA SEMPI", "ISAMBA SOMDLALO", "UKULINGANA: AKUKHO MAPHUZU",
           "ISIKHATHI SIPHELILE", "UMDLALO UPHELILE", "AMAPHUZU APHEZULU", "UMDLALO OMUSHA KU {s}"),
    "it": ("MORTI", "ALIENI", "UFO", "WIN", "ICONE",
           "...Blocco schermo in corso...", "INCONTRO {n} TERMINATO:", "INCONTRO {n}:", "{side} VINCE",
           "TOTALE INCONTRO", "TOTALE PARTITA", "PAREGGIO: NESSUN PUNTO AGGIUNTO",
           "TEMPO SCADUTO", "FINE PARTITA", "CLASSIFICA", "NUOVA PARTITA TRA {s}"),
    "ja": ("撃破", "宇宙人", "円盤", "WIN", "字形",
           "...画面をロック中...", "第{n}戦 終了:", "第{n}戦:", "{side} の勝利",
           "対戦合計", "ゲーム合計", "引き分け: 得点加算なし",
           "タイムアップ", "ゲームオーバー", "ハイスコア", "次のゲームまで {s}"),
    "kl": ("TOQUTAT", "AVATAARS.", "UFO", "WIN", "ILISARNAUTIT",
           "...Skærmi matuneqarpoq...", "UNAMMINEQ {n} NAAMMASSIVOQ:", "UNAMMINEQ {n}:", "{side} AJUGAASOQ",
           "UNAMMINEQ KATILLUGIT", "PINNGUARNEQ KATILLUGIT", "NALIGIIGUT",
           "PIFFISSAQ NAAMMASSIVOQ", "PINNGUARNEQ NAAMMASSIVOQ", "QUTSINNERPAAT", "PINNGUARNEQ NUTAAQ {s}"),
    "kn": ("ಸತ್ತ", "ಅನ್ಯಗ್ರಹ", "UFO", "WIN", "ಐಕಾನ್",
           "...ಸ್ಕ್ರೀನ್ ಲಾಕ್ ಆಗುತ್ತಿದೆ...", "ಪಂದ್ಯ {n} ಮುಗಿದಿದೆ:", "ಪಂದ್ಯ {n}:", "{side} ಗೆದ್ದಿದೆ",
           "ಪಂದ್ಯದ ಒಟ್ಟು", "ಆಟದ ಒಟ್ಟು", "ಸಮ: ಅಂಕಗಳಿಲ್ಲ",
           "ಆಟದ ಸಮಯ ಮುಗಿಯಿತು", "ಆಟ ಮುಗಿಯಿತು", "ಹೆಚ್ಚಿನ ಅಂಕಗಳು", "{s} ರಲ್ಲಿ ಹೊಸ ಆಟ"),
    "kk": ("ЖОЙЫЛДЫ", "ӨЗГЕПЛ.", "БҰН", "WIN", "БЕЛГІШЕ",
           "...Экран құлыпталуда...", "{n}-ШАЙҚАС АЯҚТАЛДЫ:", "{n}-ШАЙҚАС:", "{side} ЖЕҢДІ",
           "ШАЙҚАС ЖИЫНЫ", "ОЙЫН ЖИЫНЫ", "ТЕҢ: ҰПАЙ ҚОСЫЛМАДЫ",
           "ОЙЫН УАҚЫТЫ БІТТІ", "ОЙЫН АЯҚТАЛДЫ", "ҮЗДІК НӘТИЖЕЛЕР", "ЖАҢА ОЙЫН {s} СЕК"),
    "km": ("ស្លាប់", "មនុស្សក្រៅភព", "UFO", "WIN", "រូបតំណាង",
           "...កំពុងចាក់សោអេក្រង់...", "ការប្រកួតទី {n} បញ្ចប់:", "ការប្រកួតទី {n}:", "{side} ឈ្នះ",
           "ពិន្ទុប្រកួតសរុប", "ពិន្ទុហ្គេមសរុប", "ស្មើ៖ គ្មានពិន្ទុបន្ថែម",
           "អស់ម៉ោងលេង", "ចប់ហ្គេម", "ពិន្ទុខ្ពស់បំផុត", "ហ្គេមថ្មីក្នុង {s}"),
    "quc": ("KAMINAQ", "AJCHIKAJ", "UFO", "WIN", "WACHIB'AL",
           "...Kutz'apij ri uwach...", "CH'OJ {n} XK'ISIK:", "CH'OJ {n}:", "{side} XCH'AKOWIK",
           "RONOJEL CH'OJ", "RONOJEL ETZ'ANEM", "XJUNAMATAJIK",
           "XK'IS RI Q'IJ", "XK'IS RI ETZ'ANEM", "NIMLAJ AJILAB'AL", "K'AK' ETZ'ANEM PA {s}"),
    "rw": ("BAPFUYE", "ABANYAM.", "UFO", "WIN", "UDUSHA.",
           "...Gufunga ecran ubu...", "UMUKINO {n} URANGIYE:", "UMUKINO {n}:", "{side} YATSINZE",
           "IGITERANYO CY'UMUKINO", "IGITERANYO CYOSE", "BINGANYIJE: NTA MANOTA",
           "IGIHE KIRARANGIYE", "UMUKINO URARANGIYE", "AMANOTA YO HEJURU", "UMUKINO MUSHYA MU {s}"),
    "kok": ("मेले", "परग्रही", "UFO", "WIN", "आयकन",
           "...स्क्रीन लॉक जाता...", "लढाय {n} सोंपली:", "लढाय {n}:", "{side} जिकलो",
           "लढायेची बेरीज", "खेळाची बेरीज", "बरोबरी: गुण ना",
           "खेळाचो वेळ सोंपलो", "खेळ सोंपलो", "उच्च गुण", "{s} त नवो खेळ"),
    "ko": ("격파", "외계인", "비행접시", "WIN", "아이콘",
           "...화면 잠그는 중...", "{n}차전 종료:", "{n}차전:", "{side} 승리",
           "대전 합계", "게임 합계", "무승부: 점수 추가 없음",
           "게임 시간 종료", "게임 오버", "최고 점수", "{s}초 후 새 게임"),
    "ky": ("ЖОК", "БАШКА ПЛ.", "БЧО", "WIN", "БЕЛГИ",
           "...Экран кулпуланууда...", "{n}-КАРМАШ АЯКТАДЫ:", "{n}-КАРМАШ:", "{side} ЖЕҢДИ",
           "КАРМАШ ЖЫЙЫНТЫГЫ", "ОЮН ЖЫЙЫНТЫГЫ", "ТЕҢ: УПАЙ КОШУЛБАДЫ",
           "ОЮН УБАКТЫСЫ БҮТТҮ", "ОЮН БҮТТҮ", "МЫКТЫ УПАЙЛАР", "ЖАҢЫ ОЮН {s} СЕК"),
    "lo": ("ຕາຍ", "ມະນຸດຕ່າງດາວ", "UFO", "WIN", "ໄອຄອນ",
           "...ກຳລັງລັອກໜ້າຈໍ...", "ການແຂ່ງຂັນ {n} ຈົບ:", "ການແຂ່ງຂັນ {n}:", "{side} ຊະນະ",
           "ຄະແນນການແຂ່ງຂັນ", "ຄະແນນລວມເກມ", "ສະເໝີ: ບໍ່ມີຄະແນນເພີ່ມ",
           "ໝົດເວລາຫຼິ້ນ", "ຈົບເກມ", "ຄະແນນສູງສຸດ", "ເກມໃໝ່ໃນ {s}"),
    "lv": ("MIRUŠI", "CITPLAN.", "NLO", "WIN", "IKONAS",
           "...Bloķē ekrānu...", "CĪŅA {n} BEIGUSIES:", "CĪŅA {n}:", "{side} UZVARĒJA",
           "CĪŅAS KOPSUMMA", "SPĒLES KOPSUMMA", "NEIZŠĶIRTS: PUNKTU NAV",
           "SPĒLES LAIKS BEIDZIES", "SPĒLE BEIGUSIES", "REKORDI", "JAUNA SPĒLE PĒC {s}"),
    "lt": ("ŽUVĘ", "ATEIVIAI", "NSO", "WIN", "PIKTOGR.",
           "...Užrakinamas ekranas...", "KOVA {n} BAIGĖSI:", "KOVA {n}:", "{side} LAIMĖJO",
           "KOVOS SUMA", "ŽAIDIMO SUMA", "LYGIOSIOS: TAŠKŲ NĖRA",
           "ŽAIDIMO LAIKAS BAIGĖSI", "ŽAIDIMAS BAIGTAS", "REKORDAI", "NAUJAS ŽAIDIMAS PO {s}"),
    "lb": ("DOUT", "ALIENS", "UFO", "WIN", "IKONEN",
           "...Bildschierm gëtt gespaart...", "MATCH {n} ERIWWER:", "MATCH {n}:", "{side} GEWËNNT",
           "MATCH TOTAL", "SPILL TOTAL", "ONENTSCHIDDEN: KENG PUNKTEN",
           "SPILLZÄIT ERIWWER", "SPILL ERIWWER", "BESCHT SCOREN", "NEIT SPILL AN {s}"),
    "mk": ("УБИЕНИ", "ВОНЗЕМ.", "НЛО", "WIN", "ИКОНИ",
           "...Заклучување на екранот...", "БИТКА {n} ЗАВРШИ:", "БИТКА {n}:", "{side} ПОБЕДИ",
           "ВКУПНО БИТКА", "ВКУПНО ИГРА", "НЕРЕШЕНО: НЕМА ПОЕНИ",
           "ВРЕМЕТО ИСТЕЧЕ", "КРАЈ НА ИГРАТА", "НАЈДОБРИ РЕЗУЛТАТИ", "НОВА ИГРА ЗА {s}"),
    "ms": ("MATI", "MAKHLUK", "UFO", "WIN", "IKON",
           "...Mengunci skrin sekarang...", "PERLAWANAN {n} TAMAT:", "PERLAWANAN {n}:", "{side} MENANG",
           "JUMLAH PERLAWANAN", "JUMLAH PERMAINAN", "SERI: TIADA MATA DITAMBAH",
           "MASA TAMAT", "PERMAINAN TAMAT", "SKOR TERTINGGI", "PERMAINAN BARU DALAM {s}"),
    "ml": ("മരിച്ച", "അന്യഗ്രഹ", "UFO", "WIN", "ഐക്കൺ",
           "...സ്ക്രീൻ ലോക്ക് ചെയ്യുന്നു...", "മത്സരം {n} അവസാനിച്ചു:", "മത്സരം {n}:", "{side} വിജയിച്ചു",
           "മത്സര ആകെത്തുക", "ഗെയിം ആകെത്തുക", "സമനില: പോയിന്റുകളില്ല",
           "സമയം അവസാനിച്ചു", "ഗെയിം അവസാനിച്ചു", "ഉയർന്ന സ്കോറുകൾ", "{s} ൽ പുതിയ ഗെയിം"),
    "mt": ("MEJTA", "ALJENI", "UFO", "WIN", "IKONI",
           "...Qiegħed jissakkar l-iskrin...", "LOGĦBA {n} SPICCAT:", "LOGĦBA {n}:", "{side} REBAĦ",
           "TOTAL TAL-LOGĦBA", "TOTAL TAL-PARTITA", "DRAW: EBDA PUNTI",
           "ĦIN SKADA", "TMIEM IL-LOGĦBA", "L-OGĦLA PUNTEĠĠI", "LOGĦBA ĠDIDA FI {s}"),
    "mi": ("MATE", "MANENE", "UFO", "WIN", "ATA",
           "...E raka ana te mata...", "PAKANGA {n} KUA MUTU:", "PAKANGA {n}:", "I TOA A {side}",
           "TAPEKETANGA PAKANGA", "TAPEKETANGA KĒMU", "ŌRITE: KĀORE HE PIRO",
           "KUA PAU TE WĀ", "KUA MUTU TE KĒMU", "PIRO TEITEI", "KĒMU HOU I {s}"),
    "mr": ("मृत", "एलियन", "यूएफओ", "WIN", "आयकॉन",
           "...स्क्रीन लॉक होत आहे...", "लढत {n} संपली:", "लढत {n}:", "{side} जिंकले",
           "लढत एकूण", "खेळ एकूण", "बरोबरी: गुण नाहीत",
           "खेळाची वेळ संपली", "खेळ समाप्त", "सर्वोच्च गुण", "{s} मध्ये नवीन खेळ"),
    "mn": ("УСТГАСАН", "ХАРЬ ГАРИГ", "НМБ", "WIN", "ДҮРС",
           "...Дэлгэц түгжиж байна...", "{n}-Р ТУЛААН ДУУСЛАА:", "{n}-Р ТУЛААН:", "{side} ХОЖЛОО",
           "ТУЛААНЫ НИЙТ", "ТОГЛООМЫН НИЙТ", "ТЭНЦЛЭЭ: ОНОО НЭМЭГДЭХГҮЙ",
           "ТОГЛООМЫН ЦАГ ДУУСЛАА", "ТОГЛООМ ДУУСЛАА", "ШИЛДЭГ ОНООНУУД", "ШИНЭ ТОГЛООМ {s} СЕК"),
    "my": ("သေ", "ဂြိုဟ်သား", "UFO", "WIN", "အိုင်ကွန်",
           "...မျက်နှာပြင် လော့ခ်ချနေသည်...", "တိုက်ပွဲ {n} ပြီးဆုံး:", "တိုက်ပွဲ {n}:", "{side} အနိုင်ရ",
           "တိုက်ပွဲ စုစုပေါင်း", "ဂိမ်း စုစုပေါင်း", "သရေ: အမှတ်မထည့်ပါ",
           "ကစားချိန်ကုန်ပြီ", "ဂိမ်းပြီးဆုံး", "အမြင့်ဆုံးအမှတ်များ", "{s} တွင် ဂိမ်းအသစ်"),
    "ne": ("मृत", "एलियन", "युएफओ", "WIN", "आइकन",
           "...स्क्रिन लक हुँदैछ...", "भिडन्त {n} समाप्त:", "भिडन्त {n}:", "{side} जित्यो",
           "भिडन्त जम्मा", "खेल जम्मा", "बराबरी: अङ्क थपिएन",
           "खेलको समय सकियो", "खेल समाप्त", "उच्च अङ्कहरू", "{s} मा नयाँ खेल"),
    "no": ("DØDE", "ROMVESEN", "UFO", "WIN", "IKONER",
           "...Låser skjermen nå...", "KAMP {n} OVER:", "KAMP {n}:", "{side} VANT",
           "KAMPTOTAL", "SPILLTOTAL", "UAVGJORT: INGEN POENG LAGT TIL",
           "SPILLETID OVER", "SPILLET OVER", "TOPP-POENG", "NYTT SPILL OM {s}"),
    "or": ("ମୃତ", "ଏଲିଏନ", "UFO", "WIN", "ଆଇକନ",
           "...ସ୍କ୍ରିନ୍ ଲକ୍ ହେଉଛି...", "ଲଢ଼େଇ {n} ଶେଷ:", "ଲଢ଼େଇ {n}:", "{side} ଜିତିଲା",
           "ଲଢ଼େଇ ମୋଟ", "ଖେଳ ମୋଟ", "ଡ୍ର: କୌଣସି ପଏଣ୍ଟ ନାହିଁ",
           "ଖେଳ ସମୟ ଶେଷ", "ଖେଳ ଶେଷ", "ସର୍ବୋଚ୍ଚ ସ୍କୋର", "{s} ରେ ନୂଆ ଖେଳ"),
    "fa": ("کشته", "بیگانگان", "بشقاب", "ویندوز", "نمادها",
           "...در حال قفل کردن صفحه...", "نبرد {n} پایان یافت:", "نبرد {n}:", "{side} پیروز شد",
           "مجموع نبرد", "مجموع بازی", "مساوی: امتیازی اضافه نشد",
           "زمان بازی به پایان رسید", "پایان بازی", "برترین امتیازها", "بازی جدید در {s}"),
    "pl": ("MARTWI", "OBCY", "UFO", "WIN", "IKONY",
           "...Blokowanie ekranu...", "STARCIE {n} ZAKOŃCZONE:", "STARCIE {n}:", "{side} WYGRYWA",
           "SUMA STARCIA", "SUMA GRY", "REMIS: BRAK PUNKTÓW",
           "CZAS GRY MINĄŁ", "KONIEC GRY", "NAJLEPSZE WYNIKI", "NOWA GRA ZA {s}"),
    "pt": ("MORTOS", "ALIENS", "OVNI", "WIN", "ÍCONES",
           "...Bloqueando a tela agora...", "COMBATE {n} ENCERRADO:", "COMBATE {n}:", "{side} VENCEU",
           "TOTAL DO COMBATE", "TOTAL DO JOGO", "EMPATE: NENHUM LADO SOMA PONTOS",
           "TEMPO ESGOTADO", "FIM DE JOGO", "RECORDES", "NOVO JOGO EM {s}"),
    "pa": ("ਮ੍ਰਿਤ", "ਏਲੀਅਨ", "UFO", "WIN", "ਆਈਕਨ",
           "...ਸਕ੍ਰੀਨ ਲਾਕ ਹੋ ਰਹੀ ਹੈ...", "ਮੁਕਾਬਲਾ {n} ਸਮਾਪਤ:", "ਮੁਕਾਬਲਾ {n}:", "{side} ਜਿੱਤਿਆ",
           "ਮੁਕਾਬਲਾ ਕੁੱਲ", "ਖੇਡ ਕੁੱਲ", "ਬਰਾਬਰ: ਕੋਈ ਅੰਕ ਨਹੀਂ",
           "ਖੇਡ ਦਾ ਸਮਾਂ ਖਤਮ", "ਖੇਡ ਸਮਾਪਤ", "ਉੱਚ ਸਕੋਰ", "{s} ਵਿੱਚ ਨਵੀਂ ਖੇਡ"),
    "quz": ("WAÑUSQA", "HAWA P.", "UFO", "WIN", "RIKCHAY",
           "...Qhawanata wichq'achkan...", "MAQANAKUY {n} TUKUKUN:", "MAQANAKUY {n}:", "{side} ATIPAN",
           "MAQANAKUY LLAPAN", "PUKLLAY LLAPAN", "KUSKALLA: MANA PUNTUYUQ",
           "PUKLLAY PACHA TUKUKUN", "PUKLLAY TUKUKUN", "ASWAN ALLIN PUNTUKUNA", "MUSUQ PUKLLAY {s}"),
    "ro": ("MORȚI", "EXTRATER.", "OZN", "WIN", "PICTOGR.",
           "...Se blochează ecranul...", "LUPTA {n} S-A TERMINAT:", "LUPTA {n}:", "{side} A CÂȘTIGAT",
           "TOTAL LUPTĂ", "TOTAL JOC", "EGALITATE: FĂRĂ PUNCTE",
           "TIMPUL A EXPIRAT", "SFÂRȘIT DE JOC", "SCORURI MARI", "JOC NOU ÎN {s}"),
    "ru": ("УБИТО", "ПРИШЕЛЬЦЫ", "НЛО", "WIN", "ЗНАЧКИ",
           "...Блокировка экрана...", "БОЙ {n} ОКОНЧЕН:", "БОЙ {n}:", "ПОБЕДИЛ {side}",
           "ИТОГ БОЯ", "ОБЩИЙ СЧЁТ", "НИЧЬЯ: ОЧКИ НЕ НАЧИСЛЕНЫ",
           "ВРЕМЯ ИГРЫ ИСТЕКЛО", "КОНЕЦ ИГРЫ", "РЕКОРДЫ", "НОВАЯ ИГРА ЧЕРЕЗ {s}"),
    "gd": ("MARBH", "COIGRICHEAN", "SÀSAR-ITEALAICH", "WIN", "COMHARRAN",
           "...A' glasadh na sgrìn...", "BLÀR {n} SEACHAD:", "BLÀR {n}:", "BHUANNAICH {side}",
           "IOMLAN A' BHLÀIR", "IOMLAN A' GHEAMA", "CO-IONANN: GUN PHUINGEAN",
           "ÙINE SEACHAD", "DEIREADH A' GHEAMA", "ÀRD-SGÒRAN", "GEAMA ÙR ANN AN {s}"),
    "sr": ("УБИЈЕНИ", "ВАНЗЕМ.", "НЛО", "WIN", "ИКОНЕ",
           "...Закључавање екрана...", "БИТКА {n} ЗАВРШЕНА:", "БИТКА {n}:", "{side} ПОБЕДИО",
           "УКУПНО БИТКЕ", "УКУПНО ИГРЕ", "НЕРЕШЕНО: БЕЗ ПОЕНА",
           "ВРЕМЕ ИГРЕ ИСТЕКЛО", "КРАЈ ИГРЕ", "НАЈБОЉИ РЕЗУЛТАТИ", "НОВА ИГРА ЗА {s}"),
    "nso": ("HWILE", "BAŠELE", "UFO", "WIN", "DITSHW.",
           "...E notlela sekirini...", "NTWA {n} E FEDILE:", "NTWA {n}:", "{side} O FENTŠE",
           "PALOMOKA YA NTWA", "PALOMOKA YA PAPADI", "TEKANELO: GA GO DINTLHA",
           "NAKO E FEDILE", "PAPADI E FEDILE", "DINTLHA TŠA GODIMO", "PAPADI E MPSHA KA {s}"),
    "tn": ("SULE", "BAENG", "UFO", "WIN", "DITSHW.",
           "...E notlela sekerini...", "NTWA {n} E FEDILE:", "NTWA {n}:", "{side} O FENTSE",
           "PALOGOTLHE YA NTWA", "PALOGOTLHE YA MOTSHAMEKO", "TEKANELO: GA GO DINTLHA",
           "NAKO E FEDILE", "MOTSHAMEKO O FEDILE", "DINTLHA TSE DI KWA GODIMO", "MOTSHAMEKO O MOSHA MO {s}"),
    "sd": ("ماريل", "ڌاريا", "UFO", "ونڊوز", "آئڪن",
           "...اسڪرين لاڪ ٿي رهي آهي...", "مقابلو {n} ختم:", "مقابلو {n}:", "{side} کٽيو",
           "مقابلي جو ڪل", "راند جو ڪل", "برابر: ڪو پوائنٽ ناهي",
           "راند جو وقت ختم", "راند ختم", "اعليٰ اسڪور", "{s} ۾ نئين راند"),
    "si": ("මළ", "පිටසක්වළ", "UFO", "WIN", "අයිකන",
           "...තිරය අගුළු දමමින්...", "සටන {n} අවසන්:", "සටන {n}:", "{side} දිනුවා",
           "සටනේ එකතුව", "ක්‍රීඩා එකතුව", "සමයි: ලකුණු නැත",
           "කාලය අවසන්", "ක්‍රීඩාව අවසන්", "ඉහළම ලකුණු", "{s} න් නව ක්‍රීඩාව"),
    "sk": ("MŔTVI", "MIMOZEM.", "UFO", "WIN", "IKONY",
           "...Zamykanie obrazovky...", "ZÁPAS {n} SKONČIL:", "ZÁPAS {n}:", "{side} VYHRAL",
           "SÚČET ZÁPASU", "CELKOVÉ SKÓRE", "REMÍZA: ŽIADNE BODY",
           "ČAS HRY VYPRŠAL", "KONIEC HRY", "NAJLEPŠIE SKÓRE", "NOVÁ HRA ZA {s}"),
    "sl": ("MRTVI", "VESOLJCI", "NLP", "WIN", "IKONE",
           "...Zaklepanje zaslona...", "BITKA {n} KONČANA:", "BITKA {n}:", "{side} ZMAGAL",
           "VSOTA BITKE", "VSOTA IGRE", "NEODLOČENO: BREZ TOČK",
           "ČAS IGRE POTEKEL", "KONEC IGRE", "NAJBOLJŠI REZULTATI", "NOVA IGRA ČEZ {s}"),
    "es": ("MUERTOS", "ALIENS", "OVNI", "WIN", "ÍCONOS",
           "...Bloqueando pantalla ahora...", "COMBATE {n} TERMINADO:", "COMBATE {n}:", "{side} GANÓ",
           "TOTAL DEL COMBATE", "TOTAL DEL JUEGO", "EMPATE: NADIE SUMA PUNTOS",
           "TIEMPO AGOTADO", "FIN DEL JUEGO", "MEJORES PUNTUACIONES", "NUEVA PARTIDA EN {s}"),
    "sw": ("WAFU", "WAGENI", "UFO", "WIN", "AIKONI",
           "...Inafunga skrini sasa...", "PAMBANO {n} LIMEISHA:", "PAMBANO {n}:", "{side} AMESHINDA",
           "JUMLA YA PAMBANO", "JUMLA YA MCHEZO", "SARE: HAKUNA ALAMA",
           "MUDA UMEISHA", "MCHEZO UMEISHA", "ALAMA ZA JUU", "MCHEZO MPYA BAADA YA {s}"),
    "sv": ("DÖDA", "UTOMJORD.", "UFO", "WIN", "IKONER",
           "...Låser skärmen nu...", "MATCH {n} SLUT:", "MATCH {n}:", "{side} VANN",
           "MATCHTOTAL", "SPELTOTAL", "OAVGJORT: INGA POÄNG TILLAGDA",
           "SPELTIDEN SLUT", "SPELET SLUT", "TOPPRESULTAT", "NYTT SPEL OM {s}"),
    "ta": ("இறந்த", "வேற்றுகிரக", "பறக்கும் தட்டு", "WIN", "ஐகான்",
           "...திரை பூட்டப்படுகிறது...", "போட்டி {n} முடிந்தது:", "போட்டி {n}:", "{side} வென்றது",
           "போட்டி மொத்தம்", "விளையாட்டு மொத்தம்", "சமம்: புள்ளிகள் இல்லை",
           "நேரம் முடிந்தது", "விளையாட்டு முடிந்தது", "உயர் மதிப்பெண்கள்", "{s} இல் புதிய ஆட்டம்"),
    "tt": ("ҮЛГӘН", "ЧИТ ПЛ.", "НЛО", "WIN", "Билгеләр",
           "...Экран бикләнә...", "{n}-НЧЕ СУГЫШ ТӘМАМ:", "{n}-НЧЕ СУГЫШ:", "{side} ҖИҢДЕ",
           "СУГЫШ ЙОМГАГЫ", "УЕН ЙОМГАГЫ", "ТИГЕЗ: ОЧКО ӨСТӘЛМӘДЕ",
           "УЕН ВАКЫТЫ БЕТТЕ", "УЕН ТӘМАМ", "ИҢ ЮГАРЫ НӘТИҖӘЛӘР", "ЯҢА УЕН {s} СЕК"),
    "te": ("మృత", "గ్రహాంతర", "UFO", "WIN", "ఐకాన్",
           "...స్క్రీన్ లాక్ అవుతోంది...", "పోరు {n} ముగిసింది:", "పోరు {n}:", "{side} గెలిచింది",
           "పోరు మొత్తం", "ఆట మొత్తం", "సమం: పాయింట్లు లేవు",
           "ఆట సమయం ముగిసింది", "ఆట ముగిసింది", "అత్యధిక స్కోర్లు", "{s} లో కొత్త ఆట"),
    "th": ("ตาย", "เอเลี่ยน", "ยูเอฟโอ", "WIN", "ไอคอน",
           "...กำลังล็อกหน้าจอ...", "ศึกที่ {n} จบลง:", "ศึกที่ {n}:", "{side} ชนะ",
           "คะแนนรวมศึก", "คะแนนรวมเกม", "เสมอ: ไม่มีคะแนนเพิ่ม",
           "หมดเวลาเล่น", "จบเกม", "คะแนนสูงสุด", "เกมใหม่ใน {s}"),
    "ti": ("ሞይቶም", "ባዕዳውያን", "UFO", "WIN", "ምልክታት",
           "...ስክሪን ይዕጾ ኣሎ...", "ውግእ {n} ተወዲኡ:", "ውግእ {n}:", "{side} ተዓዊቱ",
           "ድምር ውግእ", "ድምር ጸወታ", "ማዕረ: ነጥቢ የለን",
           "ግዜ ጸወታ ተወዲኡ", "ጸወታ ተወዲኡ", "ዝለዓለ ነጥብታት", "ሓድሽ ጸወታ ኣብ {s}"),
    "tr": ("ÖLÜ", "UZAYLILAR", "UFO", "WIN", "SİMGELER",
           "...Ekran şimdi kilitleniyor...", "MAÇ {n} BİTTİ:", "MAÇ {n}:", "{side} KAZANDI",
           "MAÇ TOPLAMI", "OYUN TOPLAMI", "BERABERE: PUAN EKLENMEDİ",
           "OYUN SÜRESİ BİTTİ", "OYUN BİTTİ", "EN YÜKSEK SKORLAR", "YENİ OYUN {s}"),
    "tk": ("ÖLEN", "KESEK.", "NLO", "WIN", "NYŞAN",
           "...Ekran gulplanýar...", "SÖWEŞ {n} GUTARDY:", "SÖWEŞ {n}:", "{side} ÝEŇDI",
           "SÖWEŞ JEMI", "OÝUN JEMI", "DEŇLIK: UTUK GOŞULMADY",
           "OÝUN WAGTY GUTARDY", "OÝUN GUTARDY", "IŇ ÝOKARY UTUKLAR", "{s} SEK TÄZE OÝUN"),
    "uk": ("ЗНИЩ.", "ПРИБУЛЬЦІ", "НЛО", "WIN", "ЗНАЧКИ",
           "...Блокування екрана...", "БІЙ {n} ЗАВЕРШЕНО:", "БІЙ {n}:", "ПЕРЕМІГ {side}",
           "ПІДСУМОК БОЮ", "ЗАГАЛЬНИЙ РАХУНОК", "НІЧИЯ: БАЛИ НЕ НАРАХОВАНО",
           "ЧАС ГРИ ВИЧЕРПАНО", "КІНЕЦЬ ГРИ", "РЕКОРДИ", "НОВА ГРА ЧЕРЕЗ {s}"),
    "ur": ("ہلاک", "خلائی مخلوق", "یو ایف او", "ونڈوز", "آئیکنز",
           "...اسکرین لاک ہو رہی ہے...", "مقابلہ {n} ختم:", "مقابلہ {n}:", "{side} جیت گیا",
           "مقابلے کا کل", "گیم کا کل", "برابر: کوئی پوائنٹ نہیں",
           "گیم کا وقت ختم", "گیم ختم", "بلند ترین اسکور", "نیا گیم {s} میں"),
    "ug": ("ئۆلگەن", "يات پلانېت", "UFO", "ۋىندوۋس", "سىنبەلگە",
           "...ئېكران قۇلۇپلىنىۋاتىدۇ...", "{n}-جەڭ ئاخىرلاشتى:", "{n}-جەڭ:", "{side} غەلىبە قىلدى",
           "جەڭ جەمئىي", "ئويۇن جەمئىي", "تەڭ: نومۇر قوشۇلمىدى",
           "ئويۇن ۋاقتى توشتى", "ئويۇن ئاخىرلاشتى", "ئەڭ يۇقىرى نومۇرلار", "{s} دە يېڭى ئويۇن"),
    "uz": ("O'LGAN", "O'ZGA S.", "NUO", "WIN", "BELGILAR",
           "...Ekran qulflanmoqda...", "{n}-JANG TUGADI:", "{n}-JANG:", "{side} G'OLIB",
           "JANG JAMI", "O'YIN JAMI", "DURRANG: BALL QO'SHILMADI",
           "O'YIN VAQTI TUGADI", "O'YIN TUGADI", "ENG YUQORI BALLAR", "{s} DA YANGI O'YIN"),
    "vi": ("CHẾT", "NGOÀI HT", "UFO", "WIN", "BIỂU T.",
           "...Đang khóa màn hình...", "HẾT TRẬN {n}:", "TRẬN {n}:", "{side} THẮNG",
           "TỔNG TRẬN", "TỔNG CUỘC", "HÒA: KHÔNG CỘNG ĐIỂM",
           "HẾT GIỜ CHƠI", "KẾT THÚC", "ĐIỂM CAO", "TRẬN MỚI SAU {s}"),
    "cy": ("MARW", "ESTRON.", "UFO", "WIN", "EICONAU",
           "...Yn cloi'r sgrin nawr...", "BRWYDR {n} DROSODD:", "BRWYDR {n}:", "ENNILLODD {side}",
           "CYFANSWM Y FRWYDR", "CYFANSWM Y GÊM", "GYFARTAL: DIM PWYNTIAU",
           "AMSER AR BEN", "DIWEDD Y GÊM", "SGORIAU UCHAF", "GÊM NEWYDD MEWN {s}"),
    "wo": ("DEE", "GAN YI", "UFO", "WIN", "MÀNDA.",
           "...Tëj ekraŋ bi leegi...", "XEX {n} JEEX NA:", "XEX {n}:", "{side} GÀÑE NA",
           "MBOOLEEM XEX BI", "MBOOLEEM PO BI", "YAMOO: AMUL POYIN",
           "WAXTU BI JEEX NA", "PO BI JEEX NA", "POYIN YI GËN A KAWE", "PO BU BEES CI {s}"),
    "yo": ("KÚ", "ÀLEJÒ", "UFO", "WIN", "ÀWÒRÁN",
           "...Ń tì ìbòjú nísinsìnyí...", "OGUN {n} TI PARÍ:", "OGUN {n}:", "{side} BORÍ",
           "ÀPAPỌ̀ OGUN", "ÀPAPỌ̀ ERÉ", "ÌBÁMU: KÒ SÍ ÀMÌ",
           "ÀKÓKÒ ERÉ TI PARÍ", "ERÉ TI PARÍ", "ÀWỌN ÀMÌ GÍGA", "ERÉ TUNTUN NÍNÚ {s}"),
}

HUD_WORDS = {
    k: {"dead": v[0], "aliens": v[1], "ufo": v[2], "win": v[3], "icons": v[4]}
    for k, v in _LANG_PACKS.items()
}
HUD_WORDS["nb"] = HUD_WORDS["no"]
HUD_WORDS["nn"] = HUD_WORDS["no"]
HUD_WORDS["tl"] = HUD_WORDS["fil"]
HUD_WORDS["he"] = HUD_WORDS["he"]
HUD_WORDS["iw"] = HUD_WORDS["he"]
HUD_WORDS["in"] = HUD_WORDS["id"]
HUD_WORDS["qu"] = HUD_WORDS["quz"]
HUD_WORDS["pa"] = HUD_WORDS["pa"]
HUD_WORDS["ps"] = HUD_WORDS["prs"]

# Cindy 00:42 UTC Dec 18: "WIN" is intentionally short for "Winner" (not Windows),
# so "WIN WON" carries the subtle encouragement "go out and win one for yourself".
# Carry that same "Winner" meaning (abbreviated wherever possible) across all languages.
_WINNER_LABELS = {
    "af": "WEN", "am": "አሸናፊ", "ar": "فائز", "as": "জয়ী", "az": "QALİB",
    "be": "ПЕРАМ", "bg": "ПОБ", "bn": "জয়ী", "bs": "POB", "ca": "GUANY",
    "chr": "ᎤᏓᎵ", "cs": "VÍTĚZ", "cy": "ENN", "da": "VIND", "de": "SIEG",
    "el": "ΝΙΚ", "en": "WIN", "es": "GAN", "et": "VÕIT", "eu": "IRAB",
    "fa": "برنده", "fi": "VOIT", "fil": "PANALO", "fr": "GAGN", "ga": "BUAITEOIR",
    "gd": "BUANNAICHE", "gl": "GAÑ", "gu": "વિજેતા", "ha": "NASARA", "he": "מנצח",
    "hi": "विजेता", "hr": "POB", "hu": "GYŐZ", "hy": "ՀԱՂԹ", "id": "MENANG",
    "ig": "MMERI", "in": "MENANG", "is": "SIGUR", "it": "VINC", "iu": "ᓵᓚᒃ",
    "iw": "מנצח", "ja": "勝者", "ka": "გამარჯ", "kk": "ЖЕҢ", "kl": "AJUG",
    "km": "អ្នកឈ្នះ", "kn": "ವಿಜೇತ", "ko": "선두", "kok": "जैक", "ku": "براوە",
    "ky": "ЖЕҢ", "lb": "GEW", "lo": "ຜູ້ຊະນະ", "lt": "LAIM", "lv": "UZV",
    "mi": "TOA", "mk": "ПОБ", "ml": "വിജയി", "mn": "ЯЛАГЧ", "mr": "विजेता",
    "ms": "MENANG", "mt": "REBB", "my": "အနိုင်", "nb": "VINN", "ne": "विजेता",
    "nl": "WIN", "nn": "VINN", "no": "VINN", "nso": "MOFEN", "or": "ବିଜେତା",
    "pa": "ਜੇਤੂ", "pl": "ZWYC", "prs": "برنده", "ps": "ګټونکی", "pt": "VENC",
    "qu": "ATIPAQ", "quc": "CH'AK", "quz": "ATIPAQ", "ro": "CÂȘT", "ru": "ПОБ",
    "rw": "UTSINZE", "sd": "فاتح", "si": "ජය", "sk": "VÍŤAZ", "sl": "ZMAG",
    "sq": "FIT", "sr": "ПОБ", "sv": "VINN", "sw": "MSH", "ta": "வெற்றியாளர்",
    "te": "విజేత", "th": "ผู้ชนะ", "ti": "ተዓዋቲ", "tk": "ÝEŇ", "tl": "PANALO",
    "tn": "MOFEN", "tr": "KAZAN", "tt": "ҖИҢҮ", "ug": "غالىب", "uk": "ПЕРЕМ",
    "ur": "فاتح", "uz": "G'OLIB", "vi": "THẮNG", "wo": "GÀÑE", "xh": "UPHUM",
    "yo": "AṢẸ́GUN", "zh": "胜者", "zu": "UWIN",
}
for _lk, _wlbl in _WINNER_LABELS.items():
    if _lk in HUD_WORDS:
        HUD_WORDS[_lk] = dict(HUD_WORDS[_lk], win=_wlbl)

UI_TEXT = {
    k: {
        "locking": v[5].lstrip(".…"), "round_over": v[6], "round_hdr": v[7], "won": v[8],
        "round_total": v[9], "game_total": v[10], "tie": v[11],
        "game_time_over": v[12], "game_over": v[13], "high_scores": v[14],
        "new_game_in": v[15],
    }
    for k, v in _LANG_PACKS.items()
}
UI_TEXT["nb"] = UI_TEXT["no"]
UI_TEXT["nn"] = UI_TEXT["no"]
UI_TEXT["tl"] = UI_TEXT["fil"]
UI_TEXT["iw"] = UI_TEXT["he"]
UI_TEXT["in"] = UI_TEXT["id"]
UI_TEXT["qu"] = UI_TEXT["quz"]
UI_TEXT["ps"] = UI_TEXT["prs"]

RTL_LANGS = {"ar", "he", "iw", "fa", "ur", "ku", "sd", "ug", "prs", "ps", "dv", "syr"}

# Top-to-bottom languages that use the vertical left/right post-panic date & time layout.
VERTICAL_CLOCK_LANGS = set()  # uniform bottom clock across all languages

UI_TEXT_REGIONAL = {
    "en_gb": {
        "round_over": "MATCH {n} OVER:",
        "round_hdr": "MATCH {n}:",
        "round_total": "MATCH TOTAL",
        "tie": "DRAW: NEITHER SIDE ADDS TO ITS TOTAL",
    },
    "en_uk": {
        "round_over": "MATCH {n} OVER:",
        "round_hdr": "MATCH {n}:",
        "round_total": "MATCH TOTAL",
        "tie": "DRAW: NEITHER SIDE ADDS TO ITS TOTAL",
    },
    "fr_ca": {
        "round_over": "CONCOURS {n} TERMINÉ :",
        "round_hdr": "CONCOURS {n} :",
        "round_total": "TOTAL CONCOURS",
    },
    "zh_tw": {
        "locking": "正在鎖定螢幕...",
        "round_over": "第 {n} 戰結束:",
        "round_hdr": "第 {n} 戰:",
        "won": "{side} 獲勝",
        "round_total": "本戰總分",
        "game_total": "遊戲總分",
        "tie": "平手：雙方均不加分",
        "game_time_over": "遊戲時間結束",
        "game_over": "遊戲結束",
        "high_scores": "最高分榜",
        "new_game_in": "{s} 秒後開始新遊戲",
    },
    "zh_hk": {
        "locking": "正在鎖定螢幕...",
        "round_over": "第 {n} 戰結束:",
        "round_hdr": "第 {n} 戰:",
        "won": "{side} 獲勝",
        "round_total": "本戰總分",
        "game_total": "遊戲總分",
        "tie": "平手：雙方均不加分",
        "game_time_over": "遊戲時間結束",
        "game_over": "遊戲結束",
        "high_scores": "最高分榜",
        "new_game_in": "{s} 秒後開始新遊戲",
    },
    "zh_mo": {
        "locking": "正在鎖定螢幕...",
        "round_over": "第 {n} 戰結束:",
        "round_hdr": "第 {n} 戰:",
        "won": "{side} 獲勝",
        "round_total": "本戰總分",
        "game_total": "遊戲總分",
        "tie": "平手：雙方均不加分",
        "game_time_over": "遊戲時間結束",
        "game_over": "遊戲結束",
        "high_scores": "最高分榜",
        "new_game_in": "{s} 秒後開始新遊戲",
    },
}


def is_vertical_clock_lang(lang=None):
    code = (lang or _system_lang_code()).split(".")[0].replace("-", "_").split("_")[0].lower()
    return code in VERTICAL_CLOCK_LANGS


def is_rtl_lang(lang=None):
    code = (lang or _system_lang_code()).split(".")[0].replace("-", "_").split("_")[0].lower()
    return code in RTL_LANGS


def _rtl_tk_visual(text):
    """Convert a logical RTL string containing mixed digits/punctuation into
    visual order for Windows Tk canvas text (whose paragraph base is LTR).
    Pure-RTL multi-word runs stay intact so GDI renders them right-to-left,
    while trailing colons, numbers, and LTR runs move to the left end."""
    s = text.replace("\u202b", "").replace("\u202c", "").strip()
    if not s or not is_rtl_lang():
        return text
    # Split into runs: pure RTL words (with internal spaces/gershayim) vs non-RTL tokens (digits, ':', Latin)
    import re as _re
    tokens = _re.findall(r'[\u0590-\u08ff\ufb1d-\ufdff\ufe70-\ufefc״׳"\'\-]+|\d[\d,.]*|[:!?]+|[^\s\u0590-\u08ff\ufb1d-\ufdff\ufe70-\ufefc:!?]+', s)
    # Windows Tk shapes each RTL word right-to-left internally, but lays out
    # space-separated words left-to-right (LTR paragraph base), so reverse
    # every token (words, numbers, and punctuation) for true visual RTL order.
    chunks = list(tokens)
    if len(chunks) <= 1:
        return s
    chunks.reverse()
    out = []
    for i, ch in enumerate(chunks):
        if i > 0 and ch not in (":", "!", "?", "...") and chunks[i - 1] not in (":", "!", "?", "..."):
            out.append(" ")
        out.append(ch)
    res = "".join(out)
    if res and res[0] in (":", "!", "?"):
        # Anchor leading punctuation with LRM so Windows Tk keeps ':' at the
        # far left of an adjacent RTL word instead of pulling it between words.
        res = "\u200e" + res
    return res


def ui_text(key, lang=None, **kwargs):
    raw = (lang or _system_locale_tag()).split(".")[0].replace("-", "_").lower()
    parts = [p for p in raw.split("_") if p]
    code = parts[0] if parts else "en"
    reg = f"{parts[0]}_{parts[1]}" if len(parts) >= 2 else ""
    reg_table = UI_TEXT_REGIONAL.get(reg)
    if reg_table and key in reg_table:
        tpl = reg_table[key]
    else:
        table = UI_TEXT.get(code, UI_TEXT["en"])
        tpl = table.get(key, UI_TEXT["en"].get(key, key))
    out = tpl.format(**kwargs) if kwargs else tpl
    return f"\u202b{out}\u202c" if is_rtl_lang(code) else out
_HUD_LANG_CACHE = None
_LOCALE_TAG_CACHE = None
_USER_SETTINGS_CACHE = None


def _user_settings_path():
    if IS_WINDOWS:
        base = os.environ.get("APPDATA") or os.environ.get("LOCALAPPDATA") or os.path.expanduser("~")
        return os.path.join(base, "AsteroidInvaders", "settings.json")
    return os.path.join(os.path.expanduser("~"), ".config", "asteroid-invaders", "settings.json")


def _load_user_settings(force=False):
    global _USER_SETTINGS_CACHE
    if _USER_SETTINGS_CACHE is not None and not force:
        return _USER_SETTINGS_CACHE
    out = {"language": "auto", "calendar": "auto", "background": "shortcut"}
    try:
        with open(_user_settings_path(), "r", encoding="utf-8") as fh:
            data = json.load(fh)
        if isinstance(data, dict):
            lang = str(data.get("language", "auto")).strip().replace("-", "_").lower()
            cal = str(data.get("calendar", "auto")).strip().lower()
            bg = str(data.get("background", "shortcut")).strip().lower()
            if lang:
                out["language"] = lang
            if cal in ("auto", "gregorian", "regional", "hebrew"):
                out["calendar"] = cal
            if bg in ("shortcut", "desktop", "black"):
                out["background"] = bg
    except Exception:
        pass
    _USER_SETTINGS_CACHE = out
    return out


def _system_locale_tag():
    """Detect the full normalized locale tag (e.g. 'en_gb', 'fr_ca', 'fr_fr')
    from Windows Regional Format (GetUserDefaultLocaleName) or OS locale."""
    global _LOCALE_TAG_CACHE
    if _LOCALE_TAG_CACHE is not None:
        return _LOCALE_TAG_CACHE
    pref_lang = _load_user_settings().get("language", "auto")
    if pref_lang and pref_lang != "auto":
        _LOCALE_TAG_CACHE = pref_lang
        return _LOCALE_TAG_CACHE
    tag = ""
    if IS_WINDOWS:
        try:
            import ctypes
            k32 = ctypes.windll.kernel32
            buf = ctypes.create_unicode_buffer(85)
            if k32.GetUserDefaultLocaleName(buf, len(buf)) > 0 and buf.value:
                tag = buf.value
            else:
                lcid = int(k32.GetUserDefaultUILanguage())
                if k32.LCIDToLocaleName(lcid, buf, len(buf), 0) > 0:
                    tag = buf.value
        except Exception:
            tag = ""
    if not tag:
        try:
            tag = (locale.getlocale()[0] or "")
        except Exception:
            tag = ""
    if not tag:
        for env_key in ("LC_ALL", "LC_MESSAGES", "LANG"):
            val = os.environ.get(env_key, "")
            if val:
                tag = val
                break
    norm = tag.split(".")[0].replace("-", "_").lower()
    _LOCALE_TAG_CACHE = norm or "en"
    return _LOCALE_TAG_CACHE


def _system_lang_code():
    """Cindy 19:53 UTC Dec 17: detect the primary 2-letter language code from
    Windows Regional Format / UI language or OS locale."""
    global _HUD_LANG_CACHE
    if _HUD_LANG_CACHE is not None:
        return _HUD_LANG_CACHE
    code = _system_locale_tag().split("_")[0].lower()
    _HUD_LANG_CACHE = code if code in HUD_WORDS else "en"
    return _HUD_LANG_CACHE


def hud_words(lang=None):
    """Return localized HUD words (dead, aliens, ufo, win, icons) with native
    accents/scripts preserved for the active Windows/OS language locale."""
    code = (lang or _system_lang_code()).split(".")[0].replace("-", "_").split("_")[0].lower()
    return HUD_WORDS.get(code, HUD_WORDS["en"])


# Localized spelling of the Linux penguin mascot "Tux" for non-Latin scripts;
# Latin-script locales use "TUX".
_TUX_LABELS = {
    "am": "ታክስ", "ar": "تكس", "as": "টাক্স", "be": "ТУКС", "bg": "ТУКС",
    "bn": "টাক্স", "chr": "ᏔᎩᏏ", "el": "ΤΑΞ", "fa": "تاکس", "gu": "ટક્સ",
    "he": "טוקס", "hi": "टक्स", "hy": "ՏՈՒՔՍ", "iu": "ᑕᒃᔅ", "iw": "טוקס",
    "ja": "タックス", "ka": "ტუქსი", "kk": "ТУКС", "km": "តាក់", "kn": "ಟಕ್ಸ್",
    "ko": "턱스", "kok": "टक्स", "ku": "تەکس", "ky": "ТУКС", "lo": "ທັກຊ໌",
    "mk": "ТУКС", "ml": "ടക്സ്", "mn": "ТУКС", "mr": "टक्स", "my": "တပ်စ်",
    "ne": "टक्स", "or": "ଟକ୍ସ", "pa": "ਟਕਸ", "prs": "تاکس", "ps": "ټکس",
    "ru": "ТУКС", "sd": "ٽڪس", "si": "ටක්ස්", "sr": "ТУКС", "ta": "டக்ஸ்",
    "te": "టక్స్", "th": "ทักซ์", "ti": "ታክስ", "tt": "ТУКС", "ug": "تۇكس",
    "uk": "ТУКС", "ur": "ٹکس", "zh": "塔克斯",
}


def tux_label(lang=None):
    """Return the localized spelling of Tux for the active OS/display language."""
    code = (lang or _system_lang_code()).split(".")[0].replace("-", "_").split("_")[0].lower()
    return _TUX_LABELS.get(code, "TUX")


def _locale_month_abbrev(dt):
    """Cindy 19:53 UTC Dec 17: month abbreviation matching the OS/Windows
    locale with native accents preserved (uses UTF-16 GetLocaleInfoEx on
    Windows before falling back to strftime('%b') and English names)."""
    if IS_WINDOWS:
        try:
            import ctypes
            # LOCALE_SABBREVMONTHNAME1..12 = 0x00000044 .. 0x0000004F
            lctype = 0x00000044 + (dt.month - 1)
            buf = ctypes.create_unicode_buffer(64)
            n = ctypes.windll.kernel32.GetLocaleInfoEx(None, lctype, buf, len(buf))
            if n > 0 and buf.value.strip():
                return buf.value.strip()
        except Exception:
            pass
    global _LC_TIME_INIT
    if not _LC_TIME_INIT:
        _LC_TIME_INIT = True
        try:
            locale.setlocale(locale.LC_TIME, "")
        except locale.Error:
            pass
    try:
        mon = dt.strftime("%b").strip()
        if mon:
            return mon
    except Exception:
        pass
    return SIDE_CLOCK_MONTHS[dt.month - 1]


_THOUSANDS_SEP_CACHE = None


def _locale_thousands_sep():
    """Cindy 19:55 UTC Dec 17: return the computer's locale thousands separator
    (',' in US/UK, '.' where period groups thousands, or ' ' where space does)."""
    global _THOUSANDS_SEP_CACHE
    if _THOUSANDS_SEP_CACHE is not None:
        return _THOUSANDS_SEP_CACHE
    sep = ""
    if IS_WINDOWS:
        try:
            import ctypes
            # LOCALE_STHOUSAND = 0x0000000F
            buf = ctypes.create_unicode_buffer(16)
            n = ctypes.windll.kernel32.GetLocaleInfoEx(None, 0x0000000F, buf, len(buf))
            if n > 0 and buf.value:
                sep = buf.value
        except Exception:
            sep = ""
    if not sep:
        try:
            locale.setlocale(locale.LC_NUMERIC, "")
        except locale.Error:
            pass
        try:
            sep = locale.localeconv().get("thousands_sep") or ""
        except Exception:
            sep = ""
    if sep in (" ", " ", " "):
        sep = " "
    if not sep:
        sep = ","
    _THOUSANDS_SEP_CACHE = sep
    return _THOUSANDS_SEP_CACHE


def format_score(n, sep=None):
    """Format an integer score with the locale-appropriate thousands separator."""
    s = _locale_thousands_sep() if sep is None else sep
    return f"{int(n):,}".replace(",", s)


def _hebrew_is_leap(hy):
    return ((7 * hy + 1) % 19) < 7


def _hebrew_elapsed_days(hy):
    months = (235 * ((hy - 1) // 19)
              + 12 * ((hy - 1) % 19)
              + (7 * ((hy - 1) % 19) + 1) // 19)
    parts = 204 + 793 * (months % 1080)
    hours = 5 + 12 * months + 793 * (months // 1080) + parts // 1080
    day = 1 + 29 * months + hours // 24
    parts = (hours % 24) * 1080 + (parts % 1080)
    alt = day
    if (parts >= 19440
            or (day % 7 == 2 and parts >= 9924 and not _hebrew_is_leap(hy))
            or (day % 7 == 1 and parts >= 16789 and _hebrew_is_leap(hy - 1))):
        alt = day + 1
    if alt % 7 in (0, 3, 5):
        alt += 1
    return alt


def _hebrew_year_days(hy):
    return _hebrew_elapsed_days(hy + 1) - _hebrew_elapsed_days(hy)


def _hebrew_month_days(hy, hm):
    # Months numbered Tishrei=1 .. Elul=12 (or 13 in leap year: Adar I=6, Adar II=7)
    leap = _hebrew_is_leap(hy)
    yd = _hebrew_year_days(hy)
    if hm == 1:
        return 30
    if hm == 2:
        return 30 if yd in (355, 385) else 29
    if hm == 3:
        return 29 if yd in (353, 383) else 30
    if hm == 4:
        return 29
    if hm == 5:
        return 30
    if leap:
        if hm == 6:
            return 30
        if hm == 7:
            return 29
        hm -= 1
    else:
        if hm == 6:
            return 29
    return (30, 29, 30, 29, 30, 29)[hm - 7]


def _hebrew_numeral(n):
    """Format 1..999 as standard Hebrew numerals with geresh (׳) / gershayim (״)."""
    n = n % 1000
    hundreds = ["", "ק", "ר", "ש", "ת", "תק", "תר", "תש", "תת", "תתק"]
    tens = ["", "י", "כ", "ל", "מ", "נ", "ס", "ע", "פ", "צ"]
    ones = ["", "א", "ב", "ג", "ד", "ה", "ו", "ז", "ח", "ט"]
    s = hundreds[n // 100]
    rem = n % 100
    if rem == 15:
        s += "טו"
    elif rem == 16:
        s += "טז"
    else:
        s += tens[rem // 10] + ones[rem % 10]
    if len(s) == 1:
        return s + "׳"
    if len(s) >= 2:
        return s[:-1] + "״" + s[-1]
    return str(n)


def _hebrew_lunar_date(dt):
    """Convert a Gregorian date/datetime to a Hebrew Lunar Calendar string
    in visual RTL order for Windows Tk (year left, month middle, day right,
    so reading right-to-left gives e.g. 'ז׳ טבת תשפ״ז')."""
    rd = dt.toordinal()
    epoch = -1373427
    hy = (rd - epoch) * 100 // 36525 + 1
    while epoch + _hebrew_elapsed_days(hy + 1) - 1 <= rd:
        hy += 1
    while epoch + _hebrew_elapsed_days(hy) - 1 > rd:
        hy -= 1
    day_of_year = rd - (epoch + _hebrew_elapsed_days(hy) - 1) + 1
    leap = _hebrew_is_leap(hy)
    nmonths = 13 if leap else 12
    hm = 1
    while hm <= nmonths:
        md = _hebrew_month_days(hy, hm)
        if day_of_year <= md:
            break
        day_of_year -= md
        hm += 1
    if leap:
        mnames = (
            "תשרי", "חשוון", "כסלו", "טבת", "שבט",
            "אדר א׳", "אדר ב׳", "ניסן", "אייר", "סיוון", "תמוז", "אב", "אלול",
        )
    else:
        mnames = (
            "תשרי", "חשוון", "כסלו", "טבת", "שבט",
            "אדר", "ניסן", "אייר", "סיוון", "תמוז", "אב", "אלול",
        )
    return f"{_hebrew_numeral(hy)} {mnames[hm - 1]} {_hebrew_numeral(day_of_year)}"


_GREGORIAN_MONTHS = {
    "en": ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"),
    "fa": ("ژانویه", "فوریه", "مارس", "آوریل", "مه", "ژوئن", "ژوئیه", "اوت", "سپتامبر", "اکتبر", "نوامبر", "دسامبر"),
    "ar": ("يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"),
    "he": ("ינואר", "פברואר", "מרץ", "אפריל", "מאי", "יוני", "יולי", "אוגוסט", "ספטמבר", "אוקטובר", "נובמבר", "דצמבר"),
    "de": ("Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"),
    "nl": ("januari", "februari", "maart", "april", "mei", "juni", "juli", "augustus", "september", "oktober", "november", "december"),
    "ru": ("январь", "февраль", "март", "апрель", "май", "июнь", "июль", "август", "сентябрь", "октябрь", "ноябрь", "декабрь"),
    "fr": ("janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"),
    "es": ("enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"),
    "ko": ("1월", "2월", "3월", "4월", "5월", "6월", "7월", "8월", "9월", "10월", "11월", "12월"),
    "ja": ("1月", "2月", "3月", "4月", "5月", "6月", "7月", "8月", "9月", "10月", "11月", "12月"),
    "zh": ("1月", "2月", "3月", "4月", "5月", "6月", "7月", "8月", "9月", "10月", "11月", "12月"),
}


def _gregorian_locale_date(dt):
    """Format a Gregorian date as YYYY Month DD in the active language's script
    (3-letter abbreviation when available, otherwise full month name)."""
    tag = _system_locale_tag().split(".")[0].replace("_", "-")
    base = tag.split("-")[0].lower() if tag else "en"
    month_name = ""
    if IS_WINDOWS:
        try:
            k32 = ctypes.windll.kernel32
            # CAL_GREGORIAN = 1, CAL_SABBREVMONTHNAME1 = 0x22, CAL_SMONTHNAME1 = 0x15
            buf = ctypes.create_unicode_buffer(64)
            loc = tag if tag else None
            if k32.GetCalendarInfoEx(loc, 1, None, 0x15 + (dt.month - 1), buf, len(buf), None) > 0:
                cand = buf.value.strip()
                if cand and not cand.isdigit():
                    month_name = cand
        except Exception:
            pass
    if not month_name:
        months = _GREGORIAN_MONTHS.get(base, _GREGORIAN_MONTHS["en"])
        month_name = months[dt.month - 1]
    norm = tag.replace("-", "_").lower()
    if norm in ("en_us", "en") or (base == "en" and norm not in ("en_gb", "en_uk", "en_au", "en_nz", "en_ie", "en_za", "en_in")):
        return f"{month_name} {dt.day}, {dt.year:04d}"
    if base == "ko":
        return f"{dt.year:04d}년 {dt.month}월 {dt.day}일"
    if base in ("zh", "ja"):
        return f"{dt.year:04d}年 {dt.month}月 {dt.day}日"
    if base in ("hu", "lt", "mn"):
        return f"{dt.year:04d} {month_name} {dt.day}"
    if base in ("de", "no", "nb", "nn", "da", "fi", "cs", "sk", "hr", "sl", "et", "lv", "is"):
        return f"{dt.day}. {month_name} {dt.year:04d}"
    return f"{dt.day} {month_name} {dt.year:04d}"


def _windows_locale_date(dt):
    """Format dt using Windows GetDateFormatEx so the user's configured Windows
    calendar (Gregorian, Hebrew, Hijri, Persian, Buddhist, etc.) and language
    month names are honored automatically."""
    pref_cal = _load_user_settings().get("calendar", "auto")
    if pref_cal == "gregorian":
        return _gregorian_locale_date(dt)
    if pref_cal in ("regional", "hebrew"):
        if pref_cal == "hebrew" or _system_lang_code() == "he":
            return _hebrew_lunar_date(dt)
    if not IS_WINDOWS:
        return None
    if pref_cal in ("auto", "regional"):
        try:
            import winreg
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Control Panel\International") as k:
                cal_type = str(winreg.QueryValueEx(k, "iCalendarType")[0]).strip()
            if cal_type == "8":
                return _hebrew_lunar_date(dt)
            if cal_type == "1":
                _hl = _system_lang_code()
                if _hl == "ko":
                    return f"{dt.year:04d}년 {dt.month}월 {dt.day}일"
                if _hl in ("ja", "zh"):
                    return f"{dt.year:04d}年 {dt.month}月 {dt.day}日"
        except Exception:
            pass
    try:
        import ctypes
        class _SYSTEMTIME(ctypes.Structure):
            _fields_ = [
                ("wYear", ctypes.c_ushort), ("wMonth", ctypes.c_ushort),
                ("wDayOfWeek", ctypes.c_ushort), ("wDay", ctypes.c_ushort),
                ("wHour", ctypes.c_ushort), ("wMinute", ctypes.c_ushort),
                ("wSecond", ctypes.c_ushort), ("wMilliseconds", ctypes.c_ushort),
            ]
        st = _SYSTEMTIME(
            dt.year, dt.month, (dt.weekday() + 1) % 7, dt.day,
            dt.hour, dt.minute, dt.second, 0
        )
        buf = ctypes.create_unicode_buffer(128)
        n = ctypes.windll.kernel32.GetDateFormatEx(
            None, 0, ctypes.byref(st), "yyyy MMMM dd", buf, len(buf), None
        )
        if n > 0 and buf.value.strip():
            return buf.value.strip()
    except Exception:
        pass
    return None


UTC_LABELS = {
    "ru": "ВСВ",    # Всемирное координированное время
    "uk": "ВКЧ",    # Всесвітній координований час
    "be": "СКЧ",    # Сусветны каардынаваны час
    "bg": "КУВ",    # Координирано универсално време
    "sr": "КУВ",    # Координисано универзално време
    "mk": "КУВ",    # Координирано универзално време
    "fr": "TUC",    # Temps universel coordonné
    "es": "TUC",    # Tiempo universal coordinado
    "pt": "TUC",    # Tempo Universal Coordenado
    "it": "TUC",    # Tempo coordinato universale
    "ro": "TUC",    # Timpul universal coordonat
    "ca": "TUC",    # Temps universal coordinat
    "gl": "TUC",    # Tempo universal coordinado
    "el": "ΣΠΧ",    # Συντονισμένος Παγκόσμιος Χρόνος
    "ar": "تعم",  # التوقيت العالمي المنسق
    "ga": "GMT",  # Ireland / UK
    "gd": "GMT",  # Scotland / UK
    "cy": "GMT",    # Wales / UK
    "en_gb": "GMT", # UK
    "en_uk": "GMT", # UK
}


def _format_gmt_offset(dt, lang="en"):
    off = dt.utcoffset()
    if off is None:
        return UTC_LABELS.get(lang, "UTC")
    mins = int(round(off.total_seconds() / 60))
    if mins == 0:
        return UTC_LABELS.get(lang, "UTC")
    sign = "+" if mins >= 0 else "-"
    h, m = divmod(abs(mins), 60)
    label = UTC_LABELS.get(lang, "UTC")
    num_str = f"{h}" + (f":{m:02d}" if m else "")
    if any("\u0590" <= ch <= "\u08ff" for ch in label):
        return f"{num_str}{sign}{label}"
    return f"{label}{sign}{num_str}"


def side_clock_texts(now=None, lang=None):
    """Cindy 19:08 / 22:12 UTC Dec 17: locale/calendar-aware date (via Windows
    GetDateFormatEx when on Windows so the user's chosen Windows calendar is
    respected) and 24-hour clock with seconds and time zone (English short name
    like 'CST' for English locales, universal 'UTC±h' for other locales)."""
    dt = (datetime.datetime.now().astimezone() if now is None
          else datetime.datetime.fromtimestamp(now).astimezone())
    win_date = _windows_locale_date(dt) if lang is None else None
    date_str = win_date or f"{dt.year:04d} {_locale_month_abbrev(dt)} {dt.day:02d}"
    full_tag = (lang or _system_locale_tag()).split(".")[0].replace("-", "_").lower()
    code = full_tag.split("_")[0]
    if full_tag in UTC_LABELS:
        tz = _format_gmt_offset(dt, full_tag)
    elif code != "en":
        tz = _format_gmt_offset(dt, code)
    else:
        tz = (dt.tzname() or "").strip()
        if " " in tz:
            tz = "".join(w[0].upper() for w in tz.split() if w)
        if not tz or len(tz) > 6:
            tz = _format_gmt_offset(dt)
    hm = f"{dt.hour:02d}:{dt.minute:02d}:{dt.second:02d}"
    time_str = f"{tz} {hm}" if is_rtl_lang(code) else f"{hm} {tz}"
    return date_str, time_str
DIM = "#6a6a6a"
HUD_RED = "#ff3030"       # icons killed (HUD)
HUD_GREEN = "#30ff30"     # icons still alive (HUD)
TAU = math.tau

# --------------------------------------------------------------------------
# Randomness rule (Cindy, Dec 16 2026): no normal (Gaussian) or binomial
# distributions anywhere.  Only memoryless distributions are used:
#   * exponential (random.expovariate) for continuous waiting times between
#     events: saucer waves, shots, wall builds, pilot decisions, fire-back;
#   * geometric for discrete counts and per-try outcomes: wave sizes,
#     whether a wall is a trap, brick materials, pilot moods, extra hits.
# Gamma would only be allowed with shape 1 (which is just exponential).
# Cindy 18:18 UTC Dec 16: no uniform draws at all. Positions use exponential offsets
# (reflected into range), directions use an exponential angle with a geometric
# sign, and spreads use a geometric sign times an exponential size.
# --------------------------------------------------------------------------
RNG = random.Random()


def wait_time(mean):
    """Exponential waiting time with the given mean (seconds)."""
    return RNG.expovariate(1.0 / mean)


def weibull(scale, shape=1.5):
    """Weibull random variable with scale lambda and shape k:
    lambda * Exp(1)^(1/k).  Cindy 19:04 UTC Dec 17: radial travel distance for
    zero-G Space wall dissolution/debris in polar coordinates."""
    return scale * (wait_time(1.0) ** (1.0 / shape))


def space_radial_velocity(origin_x, origin_y, px, py, life, scale, shape=1.5, jitter=0.0):
    """Polar-coordinate velocity radiating outward from (origin_x, origin_y)
    through (px, py), with radial travel distance over `life` drawn from
    Weibull(scale, shape)."""
    dx, dy = px - origin_x, py - origin_y
    theta = math.atan2(dy, dx) if (dx * dx + dy * dy) > 1e-6 else angle()
    if jitter:
        theta += angle(-jitter, jitter)
    vr = weibull(scale, shape) / max(0.05, life)
    return math.cos(theta) * vr, math.sin(theta) * vr


def geometric(p):
    """Geometric count: number of tries up to and including the first
    success (1, 2, 3, ...), success chance p per try (inverse transform)."""
    if p >= 1.0:
        return 1
    u = RNG.random()
    return max(1, int(math.ceil(math.log(1.0 - u) / math.log(1.0 - p))))


def chance(p):
    """A single try: True when the first geometric try succeeds (prob p)."""
    return geometric(p) == 1


def fair_choice(options):
    """Uniform random choice: each option draws an exponential time and the
    smallest wins, so every option is equally likely (no order bias)."""
    best, bt = None, None
    for o in options:
        t = RNG.expovariate(1.0)
        if bt is None or t < bt:
            best, bt = o, t
    return best


def pick(options, p):
    """Pick from an ordered list: geometric index, first options most likely."""
    return options[min(geometric(p), len(options)) - 1]


def angle(lo=0.0, hi=TAU):
    """Cindy 18:18 UTC Dec 16: no uniform angles. Full-circle call: exponential angle
    (mean 1 rad) with a geometric sign, wrapped. Spread call angle(-a, a):
    geometric sign times an exponential size (mean a/2), clamped to a."""
    sign = 1.0 if chance(0.5) else -1.0
    if lo == 0.0 and hi == TAU:
        return (sign * RNG.expovariate(1.0)) % TAU
    a = (hi - lo) / 2.0
    mid = (lo + hi) / 2.0
    return mid + sign * min(a, RNG.expovariate(2.0 / a))


def exp_between(lo, hi):
    """Cindy 18:18 UTC Dec 16: position in [lo, hi] as an exponential offset (mean a
    quarter of the range) from a geometrically chosen end, reflected back
    into the range whenever it overshoots."""
    span = hi - lo
    if span <= 0:
        return lo
    off = RNG.expovariate(4.0 / span)
    period = 2.0 * span
    off = off % period
    if off > span:
        off = period - off
    if chance(0.5):
        return lo + off
    return hi - off


def exp_signed(a):
    """Symmetric offset in [-a, a]: geometric sign times exponential size
    (mean a/2), clamped to a."""
    sign = 1.0 if chance(0.5) else -1.0
    return sign * min(a, RNG.expovariate(2.0 / a))


# --------------------------------------------------------------------------
# Password storage (same format and file as transparent_screen_lock.py)
# --------------------------------------------------------------------------
def config_path():
    override = os.environ.get(CONFIG_ENV)
    if override:
        return os.path.expanduser(override)
    return os.path.join(os.path.expanduser("~"), ".transparent_screen_lock.json")


def scores_path():
    """Windows: %APPDATA%/DesktopInvaders/scores.json;
    $XDG_DATA_HOME (or ~/.local/share)/DesktopInvaders/scores.json elsewhere."""
    override = os.environ.get(SCORES_ENV)
    if override:
        return os.path.expanduser(override)
    if IS_WINDOWS and os.environ.get("APPDATA"):
        base = os.environ["APPDATA"]
    else:
        base = os.environ.get("XDG_DATA_HOME") or os.path.join(os.path.expanduser("~"),
                                                                ".local", "share")
    return os.path.join(base, "DesktopInvaders", "scores.json")


def legacy_scores_path():
    return os.path.join(os.path.dirname(os.path.abspath(config_path())),
                        ".desktop_invaders_scores.json")


def hash_password(password, salt=None, iterations=PBKDF2_ITERATIONS):
    if salt is None:
        salt = os.urandom(SALT_BYTES)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, iterations)
    return {
        "algo": "pbkdf2_sha256",
        "iterations": int(iterations),
        "salt": base64.b64encode(salt).decode("ascii"),
        "hash": base64.b64encode(digest).decode("ascii"),
    }


def verify_password(password, record):
    try:
        if record.get("algo") != "pbkdf2_sha256":
            return False
        salt = base64.b64decode(record["salt"])
        expected = base64.b64decode(record["hash"])
        iterations = int(record["iterations"])
        if iterations < 1 or not salt or not expected:
            return False
    except (KeyError, TypeError, ValueError, AttributeError):
        return False
    actual = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, iterations)
    return hmac.compare_digest(actual, expected)


def _restrict_permissions(path):
    if IS_WINDOWS:
        user = os.environ.get("USERNAME")
        if user:
            try:
                import subprocess
                subprocess.run(
                    ["icacls", path, "/inheritance:r", "/grant:r", f"{user}:F"],
                    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                    creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
                    timeout=10, check=False,
                )
            except Exception:
                pass
    else:
        try:
            os.chmod(path, stat.S_IRUSR | stat.S_IWUSR)
        except OSError:
            pass


def write_json_atomic(path, data):
    folder = os.path.dirname(os.path.abspath(path)) or "."
    fd, tmp = tempfile.mkstemp(prefix=".dinv-", suffix=".tmp", dir=folder)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(data, fh, indent=2)
        _restrict_permissions(tmp)
        os.replace(tmp, path)
    except Exception:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    _restrict_permissions(path)
    return path


def save_password(password, path=None):
    return write_json_atomic(path or config_path(), hash_password(password))


def load_record(path=None):
    path = path or config_path()
    try:
        with open(path, "r", encoding="utf-8") as fh:
            record = json.load(fh)
        return record if isinstance(record, dict) else None
    except (OSError, ValueError):
        return None


# --------------------------------------------------------------------------
# High scores
# --------------------------------------------------------------------------
# Rolling 7-day window: every finished game is stored with its time; games
# older than 7 days are dropped.  Each account's games inside the window are
# summed, and the leaderboard shows the top 10 accounts by that weekly total.
# Fictional rivals have a number appended (UFO1, WIN7, ...); this machine's
# own accounts never do (UFO, WIN, TUX, CAR).
SCORE_WINDOW = 7 * 24 * 3600.0
BOARD_SIZE = 10
MIN_RIVALS = BOARD_SIZE


def _read_score_file(path):
    try:
        with open(path, "r", encoding="utf-8") as fh:
            data = json.load(fh)
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError, UnicodeError):
        return {}


def load_games(path=None, now=None):
    """All stored game results (list of dicts with name, score, t)."""
    path = path or scores_path()
    now = time.time() if now is None else now
    data = _read_score_file(path)
    games = data.get("games")
    if games is None and not os.path.exists(path) and \
            os.path.abspath(path) == os.path.abspath(scores_path()):
        # carry over the old top-10 file once (its dates had no year: use 'now')
        old = _read_score_file(legacy_scores_path()).get("top", [])
        games = [dict(e, t=now) for e in old if isinstance(e, dict)]
    out = []
    if not isinstance(games, list):
        games = []
    for e in games:
        if not isinstance(e, dict):
            continue
        try:
            score = int(e["score"])
            t = float(e.get("t", now))
            name = e["name"]
            if name is None or not math.isfinite(t):
                continue
            out.append({"name": str(name).upper(), "score": score,
                        "t": t, "rival": bool(e.get("rival", False))})
        except (KeyError, TypeError, ValueError, OverflowError):
            continue
    return out


def prune_games(games, now=None):
    now = time.time() if now is None else now
    return [g for g in games if 0 <= now - g["t"] <= SCORE_WINDOW or g["t"] > now]


def weekly_table(games, now=None):
    """Top 10 accounts by summed score within the 7-day window."""
    totals = {}
    live = prune_games([g for g in games if not g.get("rival")], now)
    live += [g for g in games if g.get("rival")]   # rivals leave only at their 24 h update
    for g in live:
        row = totals.setdefault(g["name"], {"name": g["name"], "score": 0, "t": 0.0,
                                            "games": 0, "rival": g["rival"]})
        row["score"] += g["score"]
        row["games"] += 1
        row["t"] = max(row["t"], g["t"])
    rows = sorted(totals.values(), key=lambda r: (-r["score"], r["name"]))
    for r in rows:
        r["date"] = time.strftime("%b%d", time.localtime(r["t"])).upper()   # local time
    return rows[:BOARD_SIZE]


def load_scores(path=None):
    return weekly_table(load_games(path))


def _rival_names(dname):
    return [f"{base}{n}" for base in ("UFO", dname) for n in range(1, 10)]


def _rival_score():
    # plausible 14-minute round scores: multiples of 50, roughly 500..6000
    return int(50 * min(geometric(0.12) + geometric(0.12) + 6, 240))


def refresh_rivals(games, dname, rival_updates, now=None):
    """Keep a few fictional rivals in the 7-day window, but change their
    tallies at most once per 24 hours: each rival gets at most one new score
    per 24 h since its last update (stored in rival_updates in the scores
    file).  A rival is first seeded with a few games dated within the week.
    Counts come from geometric draws, ages from exponential draws (rejection
    keeps ages inside the week); no other randomness.  Returns (games, updates)."""
    now = time.time() if now is None else now
    day = 24 * 3600.0
    updates = dict(rival_updates or {})
    live = [g for g in games if not g["rival"]]
    for g in games:
        if not g["rival"]:
            continue
        last = updates.get(g["name"])
        try:
            due = last is None or now - float(last) >= day
        except (TypeError, ValueError):
            due = True
        if due and not (0 <= now - g["t"] <= SCORE_WINDOW or g["t"] > now):
            continue                      # aged out, dropped at this update
        live.append(g)
    names = _rival_names(dname)
    present = set(g["name"] for g in live if g["rival"])

    def last_update(name):
        try:
            return float(updates.get(name))
        except (TypeError, ValueError):
            ts = [g["t"] for g in live if g["rival"] and g["name"] == name]
            return max(ts) if ts else None

    # existing rivals: at most one new game per 24 h
    for name in sorted(present):
        last = last_update(name)
        if last is None or now - last >= day:
            live.append({"name": name, "score": _rival_score(), "t": now, "rival": True})
            updates[name] = now

    # seed new rivals only if fewer than MIN_RIVALS remain, and at most once
    # per 24 h (so a rival that aged out is not replaced within the same day
    # unless none are left)
    try:
        seeded_at = float(updates.get("_seeded"))
        if not math.isfinite(seeded_at):
            seeded_at = None
    except (TypeError, ValueError):
        seeded_at = None
    rivals = set(g["name"] for g in live if g["rival"])
    guard = 0
    while len(rivals) < MIN_RIVALS and guard < 50:
        guard += 1
        free = [n for n in names if n not in rivals]
        if not free:
            break
        name = free[geometric(0.35) % len(free)] if len(free) > 1 else free[0]
        rivals.add(name)
        for _ in range(geometric(0.45)):          # a few games each
            age = wait_time(2.5 * day)
            while age > SCORE_WINDOW:
                age = wait_time(2.5 * day)
            live.append({"name": name, "score": _rival_score(), "t": now - age, "rival": True})
        updates[name] = now
        updates["_seeded"] = now
    # forget update records of rivals that have left the window
    updates = {k: v for k, v in updates.items() if k == "_seeded" or k in rivals}
    return live, updates


def _load_rival_updates(path):
    data = _read_score_file(path)
    ru = data.get("rival_updates", {})
    return ru if isinstance(ru, dict) else {}


def add_scores(entries, path=None, dname=None, now=None):
    """Record this machine's game results, prune games older than 7 days,
    refresh fictional rivals (at most once per 24 h each), save, and return
    (top-10 weekly table, ranks of this machine's accounts in it)."""
    path = path or scores_path()
    now = time.time() if now is None else now
    stored = load_games(path, now)
    # this machine's games leave the window as soon as they are 7 days old;
    # rival games are only dropped at a rival update (at most once per 24 h),
    # so rival tallies stay the same within any 24 hours
    games = [g for g in stored if g["rival"]] + prune_games(
        [g for g in stored if not g["rival"]], now)
    updates = _load_rival_updates(path)
    mine = []
    for name, score in entries:
        name = str(name).upper()
        if dname is None and name != "UFO":
            dname = name
        games.append({"name": name, "score": int(score), "t": now, "rival": False})
        mine.append(name)
    if dname is None:
        dname = "WIN"
    games, updates = refresh_rivals(games, dname, updates, now)
    games.sort(key=lambda g: g["t"])
    try:
        folder = os.path.dirname(os.path.abspath(path))
        os.makedirs(folder, exist_ok=True)
        write_json_atomic(path, {"games": games, "rival_updates": updates})
    except OSError:
        pass
    table = weekly_table(games, now)
    ranks = [i for i, r in enumerate(table) if r["name"] in mine]
    return table, ranks


# --------------------------------------------------------------------------
# Asteroids-style vector font (4 x 6 grid, slashed zero)
# --------------------------------------------------------------------------
_S = [[(4, 0), (0, 0), (0, 3), (4, 3), (4, 6), (0, 6)]]
VFONT = {
    "A": [[(0, 6), (0, 2), (2, 0), (4, 2), (4, 6)], [(0, 4), (4, 4)]],
    "B": [[(0, 6), (0, 0), (3, 0), (4, 1), (4, 2), (3, 3), (0, 3)],
          [(3, 3), (4, 4), (4, 5), (3, 6), (0, 6)]],
    "C": [[(4, 0), (0, 0), (0, 6), (4, 6)]],
    "D": [[(0, 0), (2, 0), (4, 2), (4, 4), (2, 6), (0, 6), (0, 0)]],
    "E": [[(4, 0), (0, 0), (0, 6), (4, 6)], [(0, 3), (3, 3)]],
    "F": [[(4, 0), (0, 0), (0, 6)], [(0, 3), (3, 3)]],
    "G": [[(4, 1), (4, 0), (0, 0), (0, 6), (4, 6), (4, 3), (2, 3)]],
    "H": [[(0, 0), (0, 6)], [(4, 0), (4, 6)], [(0, 3), (4, 3)]],
    "I": [[(0, 0), (4, 0)], [(2, 0), (2, 6)], [(0, 6), (4, 6)]],
    "J": [[(4, 0), (4, 6), (2, 6), (0, 4)]],
    "K": [[(0, 0), (0, 6)], [(4, 0), (0, 3), (4, 6)]],
    "L": [[(0, 0), (0, 6), (4, 6)]],
    "M": [[(0, 6), (0, 0), (2, 2), (4, 0), (4, 6)]],
    "N": [[(0, 6), (0, 0), (4, 6), (4, 0)]],
    "O": [[(0, 0), (4, 0), (4, 6), (0, 6), (0, 0)]],
    "P": [[(0, 6), (0, 0), (4, 0), (4, 3), (0, 3)]],
    "Q": [[(0, 0), (4, 0), (4, 4), (2, 6), (0, 6), (0, 0)], [(2, 4), (4, 6)]],
    "R": [[(0, 6), (0, 0), (4, 0), (4, 3), (0, 3), (4, 6)]],
    "S": _S,
    "T": [[(0, 0), (4, 0)], [(2, 0), (2, 6)]],
    "U": [[(0, 0), (0, 6), (4, 6), (4, 0)]],
    "V": [[(0, 0), (2, 6), (4, 0)]],
    "W": [[(0, 0), (0, 6), (2, 4), (4, 6), (4, 0)]],
    "X": [[(0, 0), (4, 6)], [(4, 0), (0, 6)]],
    "Y": [[(0, 0), (2, 2), (4, 0)], [(2, 2), (2, 6)]],
    "Z": [[(0, 0), (4, 0), (0, 6), (4, 6)]],
    "0": [[(0, 0), (4, 0), (4, 6), (0, 6), (0, 0)], [(4, 0), (0, 6)]],
    "1": [[(2, 0), (2, 6)]],
    "2": [[(0, 0), (4, 0), (4, 3), (0, 3), (0, 6), (4, 6)]],
    "3": [[(0, 0), (4, 0), (4, 6), (0, 6)], [(0, 3), (4, 3)]],
    "4": [[(0, 0), (0, 3), (4, 3)], [(4, 0), (4, 6)]],
    "5": _S,
    "6": [[(0, 0), (0, 6), (4, 6), (4, 3), (0, 3)]],
    "7": [[(0, 0), (4, 0), (4, 6)]],
    "8": [[(0, 0), (4, 0), (4, 6), (0, 6), (0, 0)], [(0, 3), (4, 3)]],
    "9": [[(4, 3), (0, 3), (0, 0), (4, 0), (4, 6)]],
    "-": [[(1, 3), (3, 3)]],
    ":": [[(2, 1), (2, 2)], [(2, 4), (2, 5)]],
    ".": [[(2, 5), (2, 6)]],
    ",": [[(2.2, 5.2), (1.6, 6.4)]],
    "!": [[(2, 0), (2, 4)], [(2, 5), (2, 6)]],
    "?": [[(0, 1), (0, 0), (4, 0), (4, 3), (2, 3), (2, 4)], [(2, 5), (2, 6)]],
    "/": [[(0, 6), (4, 0)]],
    "'": [[(2, 0), (2, 2)]],
    ">": [[(0, 0), (4, 3), (0, 6)]],
    " ": [],
}


def vtext_width(text, size):
    u = size / 6.0
    return max(0.0, len(text) * 6 * u - 2 * u)


def _locale_uses_system_font(lang=None):
    """True when the active language's HUD words use any character outside the
    ASCII VFONT table, so every HUD label (including WIN/TUX) shares the same
    Consolas / DejaVu Sans Mono bold font and size with slashed zeros."""
    words = HUD_WORDS.get(lang or _system_lang_code(), HUD_WORDS["en"])
    vals = words.values() if isinstance(words, dict) else words
    return any(ch not in VFONT for w in vals for ch in str(w).upper())


def vtext(canvas, text, x, y, size, anchor="c", fill=None, width=2, tags=("hud",)):
    if fill is None:
        fill = TEXT_COLOR
    """Draw text with line segments; returns the list of canvas items.
    anchor: 'c' centred on x, 'w' starts at x, 'e' ends at x; y is the top.
    Uses a uniform monospace system font (with slashed zero) whenever the text
    or the active locale's HUD contains characters outside VFONT."""
    text = text.upper()
    if any(ch not in VFONT for ch in text) or _locale_uses_system_font():
        tk_anchor = {"c": "n", "w": "nw", "e": "ne"}.get(anchor, "n")
        fam = "Consolas" if IS_WINDOWS else "DejaVu Sans Mono"
        fsize = max(8, int(round(size * 0.92)))
        return [canvas.create_text(x, y, text=text, fill=fill, anchor=tk_anchor,
                                   font=(fam, fsize, "bold"), tags=tags)]
    u = size / 6.0
    w = vtext_width(text, size)
    x0 = x - w / 2 if anchor == "c" else (x - w if anchor == "e" else x)
    items = []
    for i, ch in enumerate(text):
        cx = x0 + i * 6 * u
        for stroke in VFONT.get(ch, []):
            pts = []
            for px, py in stroke:
                pts.extend((cx + px * u, y + py * u))
            if len(pts) == 4 and pts[0] == pts[2] and pts[1] == pts[3]:
                pts[3] += 0.8
            items.append(canvas.create_line(*pts, fill=fill, width=width,
                                            capstyle="round", joinstyle="round", tags=tags))
    return items


# --------------------------------------------------------------------------
# Command line
# --------------------------------------------------------------------------
def opacity_value(text):
    try:
        value = float(text)
    except ValueError:
        raise argparse.ArgumentTypeError("opacity must be a number")
    if not (0.0 <= value <= 1.0):
        raise argparse.ArgumentTypeError("opacity must be between 0.0 and 1.0")
    return value


def positive_float(text):
    try:
        value = float(text)
    except ValueError:
        raise argparse.ArgumentTypeError("must be a number")
    if value <= 0:
        raise argparse.ArgumentTypeError("must be greater than 0")
    return value


def size_value(text):
    try:
        w, h = text.lower().split("x")
        w, h = int(w), int(h)
        if w < 320 or h < 240:
            raise ValueError
        return w, h
    except ValueError:
        raise argparse.ArgumentTypeError("size must look like 1280x720 (at least 320x240)")


def build_parser():
    parser = argparse.ArgumentParser(
        prog="desktop_invaders_screensaver.py",
        description=("Asteroids-style screensaver that locks the screen: alien saucers "
                     "attack game copies of your desktop icons over your real, "
                     "unchanged desktop. Any input shows GAME OVER and the password box."),
        epilog=f"Password file: {config_path()}   Scores: {scores_path()}",
    )
    parser.add_argument("--set-password", action="store_true",
                        help="set or change the unlock password, then exit "
                             "(shared with transparent_screen_lock.py)")
    parser.add_argument("--round-minutes", type=positive_float, default=14.0,
                        help="minutes of play per round (default 14)")
    parser.add_argument("--gameover-seconds", type=positive_float, default=60.0,
                        help="seconds 'GAME TIME OVER' and the leaderboard show "
                             "between rounds (default 60; 14 + 1 = a 15 minute cycle)")
    parser.add_argument("--demo", action="store_true",
                        help="windowed test mode: no lock, no grab, no keyboard hook")
    parser.add_argument("--demo-size", type=size_value, default=(1280, 720),
                        help="demo window size, default 1280x720")
    parser.add_argument("--platform", choices=("windows", "linux", "other", "amiga"), default=None,
                        help="force the theme (default: windows or linux for those systems, "
                             "'other' with carousel-horse pilots for macOS, Solaris, BSD...)")
    parser.add_argument("--opacity", type=opacity_value, default=0.08,
                        help="Windows: opacity of the input-catching tint under the "
                             "game, default 0.08")
    parser.add_argument("--fallback-alpha", type=opacity_value, default=0.6,
                        help="Linux: window opacity when no desktop snapshot could "
                             "be taken, default 0.6")
    parser.add_argument("--box-opacity", type=opacity_value, default=0.92,
                        help="opacity of the password box, default 0.92")
    parser.add_argument("--prompt-timeout", type=positive_float, default=30.0,
                        help="seconds without typing before the password box hides "
                             "and the game resumes, default 30")
    parser.add_argument("--move-threshold", type=int, default=12,
                        help="pixels the mouse must move to count as input, default 12")
    parser.add_argument("--fps", type=int, default=30, help="frames per second, default 30")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--windows-lock", action="store_true",
                      help="Windows mode (default on Windows): on input show GAME OVER, "
                           "then close the game and lock Windows, so you unlock with your "
                           "normal Windows account password")
    mode.add_argument("--custom-password", action="store_true",
                      help="use the built-in password box (~/.transparent_screen_lock.json) "
                           "instead of the Windows lock; default on Linux")
    parser.add_argument("--pin", metavar="PASSWORD", default=None,
                        help="use this password for this run only (testing)")
    parser.add_argument("--no-hook", action="store_true",
                        help="Windows: do not block the Windows keys / Alt+Tab")
    parser.add_argument("--no-grab", action="store_true",
                        help="do not take a global input grab")
    parser.add_argument("--no-snapshot", action="store_true",
                        help="Linux: skip the desktop snapshot backdrop")
    parser.add_argument("--seed", type=int, default=None, help="random seed (testing)")
    parser.add_argument("--log", action="store_true",
                        help="print state changes and stats to stderr (testing)")
    # Cindy 06:28 UTC Dec 17: a file named ..._B.py starts on black space by itself
    stem = os.path.splitext(os.path.basename(__file__))[0].lower()
    parser.add_argument("--background", choices=("desktop", "black"),
                        default="black" if stem.endswith("_b") else "desktop",
                        help="Windows: 'desktop' (default) plays over a screenshot of your "
                             "desktop with the icon spots covered by wallpaper; 'black' "
                             "plays on plain black space (real icon sprites either way)")
    parser.add_argument("--dump-icons", action="store_true",
                        help="Windows: print the real desktop icons with positions and "
                             "sizes (read-only), then exit")
    parser.add_argument("--self-test", action="store_true",
                        help="run built-in checks, then exit (no window)")
    # Cindy 05:52 UTC Dec 17: one-time setup that makes the A and B icons.
    parser.add_argument("--install-shortcuts", action="store_true",
                        help="Windows: put 'Asteroids A' and 'Asteroids B' shortcuts on "
                             "the desktop (with hotkeys Ctrl+Alt+A / Ctrl+Alt+B) and a "
                             "copy of each in Downloads, then exit")
    return parser


# --------------------------------------------------------------------------
# Windows helpers (ctypes) - read-only queries plus the keyboard hook.
# Nothing here moves, hides or changes any real window or icon.
# --------------------------------------------------------------------------
class WindowsAPI:
    SM_CXSCREEN, SM_CYSCREEN = 0, 1
    SM_CXICONSPACING, SM_CYICONSPACING = 38, 39
    SM_XVIRTUALSCREEN, SM_YVIRTUALSCREEN = 76, 77
    SM_CXVIRTUALSCREEN, SM_CYVIRTUALSCREEN = 78, 79

    def __init__(self):
        import ctypes
        from ctypes import wintypes
        self.ctypes = ctypes
        self.wintypes = wintypes
        self.user32 = ctypes.WinDLL("user32", use_last_error=True)
        self.kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
        self._make_dpi_aware()
        self._setup_hook_types()
        self.hook = None
        self._hook_proc = None

    def _make_dpi_aware(self):
        try:
            self.user32.SetProcessDpiAwarenessContext(self.ctypes.c_void_p(-4))
            return
        except Exception:
            pass
        try:
            self.ctypes.WinDLL("shcore").SetProcessDpiAwareness(2)
            return
        except Exception:
            pass
        try:
            self.user32.SetProcessDPIAware()
        except Exception:
            pass

    def metric(self, n):
        return self.user32.GetSystemMetrics(n)

    def virtual_screen(self):
        x, y = self.metric(self.SM_XVIRTUALSCREEN), self.metric(self.SM_YVIRTUALSCREEN)
        w, h = self.metric(self.SM_CXVIRTUALSCREEN), self.metric(self.SM_CYVIRTUALSCREEN)
        if w <= 0 or h <= 0:
            return None
        return x, y, w, h

    def primary_size(self):
        return self.metric(self.SM_CXSCREEN), self.metric(self.SM_CYSCREEN)

    def work_area(self):
        rect = self.wintypes.RECT()
        try:
            if self.user32.SystemParametersInfoW(0x0030, 0, self.ctypes.byref(rect), 0):
                return rect.left, rect.top, rect.right, rect.bottom
        except Exception:
            pass
        w, h = self.primary_size()
        return 0, 0, w, h - 40

    def icon_spacing(self):
        sx, sy = self.metric(self.SM_CXICONSPACING), self.metric(self.SM_CYICONSPACING)
        return (sx if sx > 20 else 75), (sy if sy > 20 else 75)

    def desktop_folders(self):
        """Real paths of the user's and the public desktop (follows OneDrive
        redirection).  Read only."""
        folders = []
        try:
            shell32 = self.ctypes.WinDLL("shell32")
            for csidl in (0x0010, 0x0019):  # DESKTOPDIRECTORY, COMMON_DESKTOPDIRECTORY
                buf = self.ctypes.create_unicode_buffer(520)
                if shell32.SHGetFolderPathW(None, csidl, None, 0, buf) == 0 and buf.value:
                    folders.append(buf.value)
        except Exception:
            pass
        return folders

    # ---- low-level keyboard hook (same as transparent_screen_lock.py) --
    def _setup_hook_types(self):
        ctypes = self.ctypes
        wintypes = self.wintypes
        ULONG_PTR = ctypes.c_size_t

        class KBDLLHOOKSTRUCT(ctypes.Structure):
            _fields_ = [
                ("vkCode", wintypes.DWORD),
                ("scanCode", wintypes.DWORD),
                ("flags", wintypes.DWORD),
                ("time", wintypes.DWORD),
                ("dwExtraInfo", ULONG_PTR),
            ]

        self.KBDLLHOOKSTRUCT = KBDLLHOOKSTRUCT
        self.HOOKPROC = ctypes.WINFUNCTYPE(
            ctypes.c_ssize_t, ctypes.c_int, wintypes.WPARAM, wintypes.LPARAM)
        u = self.user32
        u.SetWindowsHookExW.argtypes = [ctypes.c_int, self.HOOKPROC,
                                        wintypes.HINSTANCE, wintypes.DWORD]
        u.SetWindowsHookExW.restype = wintypes.HHOOK
        u.UnhookWindowsHookEx.argtypes = [wintypes.HHOOK]
        u.UnhookWindowsHookEx.restype = wintypes.BOOL
        u.CallNextHookEx.argtypes = [wintypes.HHOOK, ctypes.c_int,
                                     wintypes.WPARAM, wintypes.LPARAM]
        u.CallNextHookEx.restype = ctypes.c_ssize_t
        u.GetAsyncKeyState.argtypes = [ctypes.c_int]
        u.GetAsyncKeyState.restype = ctypes.c_short
        self.kernel32.GetModuleHandleW.argtypes = [wintypes.LPCWSTR]
        self.kernel32.GetModuleHandleW.restype = wintypes.HMODULE

    def install_keyboard_hook(self):
        """Block Win keys, Alt+Tab, Alt+Esc, Ctrl+Esc. Returns True on success."""
        if self.hook:
            return True
        ctypes = self.ctypes
        WH_KEYBOARD_LL = 13
        WM_KEYDOWN, WM_KEYUP = 0x0100, 0x0101
        WM_SYSKEYDOWN, WM_SYSKEYUP = 0x0104, 0x0105
        VK_TAB, VK_ESCAPE = 0x09, 0x1B
        VK_LWIN, VK_RWIN = 0x5B, 0x5C
        VK_CONTROL = 0x11
        LLKHF_ALTDOWN = 0x20

        def callback(nCode, wParam, lParam):
            try:
                if nCode == 0:
                    kb = ctypes.cast(lParam, ctypes.POINTER(self.KBDLLHOOKSTRUCT)).contents
                    vk = kb.vkCode
                    if vk in (VK_LWIN, VK_RWIN) and wParam in (
                            WM_KEYDOWN, WM_KEYUP, WM_SYSKEYDOWN, WM_SYSKEYUP):
                        return 1
                if nCode == 0 and wParam in (WM_KEYDOWN, WM_SYSKEYDOWN):
                    kb = ctypes.cast(lParam, ctypes.POINTER(self.KBDLLHOOKSTRUCT)).contents
                    vk = kb.vkCode
                    if vk == VK_TAB and ((kb.flags & LLKHF_ALTDOWN) or wParam == WM_SYSKEYDOWN):
                        return 1
                    if vk == VK_ESCAPE:
                        if (kb.flags & LLKHF_ALTDOWN) or wParam == WM_SYSKEYDOWN:
                            return 1
                        if self.user32.GetAsyncKeyState(VK_CONTROL) & 0x8000:
                            return 1
            except Exception:
                pass
            return self.user32.CallNextHookEx(None, nCode, wParam, lParam)

        try:
            self._hook_proc = self.HOOKPROC(callback)
            handle = self.user32.SetWindowsHookExW(
                WH_KEYBOARD_LL, self._hook_proc, self.kernel32.GetModuleHandleW(None), 0)
            if not handle:
                self._hook_proc = None
                return False
            self.hook = handle
            return True
        except Exception:
            self._hook_proc = None
            self.hook = None
            return False

    def remove_keyboard_hook(self):
        if self.hook:
            try:
                self.user32.UnhookWindowsHookEx(self.hook)
            except Exception:
                pass
            self.hook = None
        self._hook_proc = None

    def hide_from_taskbar_style(self, hwnd):
        # Only touches OUR OWN overlay windows (keeps them out of Alt+Tab).
        try:
            GWL_EXSTYLE = -20
            WS_EX_TOOLWINDOW = 0x00000080
            get_long = getattr(self.user32, "GetWindowLongPtrW", self.user32.GetWindowLongW)
            set_long = getattr(self.user32, "SetWindowLongPtrW", self.user32.SetWindowLongW)
            style = get_long(hwnd, GWL_EXSTYLE)
            set_long(hwnd, GWL_EXSTYLE, style | WS_EX_TOOLWINDOW)
        except Exception:
            pass


# --------------------------------------------------------------------------
# Desktop icons (read only: folder listings, never touching the real icons)
# --------------------------------------------------------------------------
HIDDEN_NAMES = {"desktop.ini", "thumbs.db", ".ds_store"}
APP_EXT = {".exe", ".msi", ".bat", ".cmd", ".ps1", ".appimage", ".sh", ".py", ".jar"}
LINK_EXT = {".lnk", ".url", ".desktop", ".website"}


def linux_desktop_dir(home=None):
    home = home or os.path.expanduser("~")
    try:
        with open(os.path.join(home, ".config", "user-dirs.dirs"), encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if line.startswith("XDG_DESKTOP_DIR="):
                    value = line.split("=", 1)[1].strip().strip('"')
                    return value.replace("$HOME", home)
    except OSError:
        pass
    return os.path.join(home, "Desktop")


def _desktop_entry_fields(path):
    """Parse Name and Icon from the [Desktop Entry] section of a .desktop file."""
    name = None
    icon = None
    in_entry = False
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            for raw in fh:
                line = raw.strip()
                if not line or line.startswith("#"):
                    continue
                if line.startswith("[") and line.endswith("]"):
                    in_entry = (line == "[Desktop Entry]")
                    continue
                if not in_entry:
                    continue
                if line.startswith("Name=") and name is None:
                    name = line[5:].strip()
                elif line.startswith("Icon=") and icon is None:
                    icon = line[5:].strip()
                if name is not None and icon is not None:
                    break
    except OSError:
        pass
    return name, icon


def _desktop_entry_name(path):
    name, _ = _desktop_entry_fields(path)
    return name


def _gsettings_get(schema, key):
    """Run gsettings get read-only on Linux (Python 3.6+ compatible)."""
    import subprocess
    try:
        res = subprocess.run(
            ["gsettings", "get", schema, key],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            universal_newlines=True, timeout=3,
        )
        if res.returncode == 0:
            return res.stdout.strip()
    except Exception:
        pass
    return ""


def linux_collect_icon_entries():
    """Collect real Linux desktop items, GNOME Home/Trash, and Dock favorite apps.
    Returns [(label, kind, icon_spec, source_path)]."""
    import ast
    seen = set()
    entries = []

    def add_entry(label, kind, icon_spec, source_path=None):
        if not label:
            return
        key = label.casefold()
        if key in seen:
            return
        seen.add(key)
        entries.append((label, kind, icon_spec, source_path))

    # 1. User's Desktop directory
    desk = linux_desktop_dir()
    try:
        names = sorted(os.listdir(desk), key=lambda s: s.casefold())
    except OSError:
        names = []
    for name in names:
        low = name.lower()
        if low in HIDDEN_NAMES or name.startswith(".") or name.startswith("~$"):
            continue
        path = os.path.join(desk, name)
        base, ext = os.path.splitext(name)
        ext = ext.lower()
        if os.path.isdir(path):
            add_entry(name, "folder", "folder", path)
        elif ext == ".desktop":
            dname, dicon = _desktop_entry_fields(path)
            add_entry(dname or base, "link", dicon or "application-x-executable", path)
        elif ext in APP_EXT:
            add_entry(name, "app", "application-x-executable", path)
        else:
            add_entry(name, "doc", "text-x-generic", path)

    # 2. GNOME desktop built-in Home / Trash icons (when enabled)
    if _gsettings_get("org.gnome.nautilus.desktop", "home-icon-visible") == "true":
        add_entry("Home", "folder", "user-home", None)
    if _gsettings_get("org.gnome.nautilus.desktop", "trash-icon-visible") == "true":
        add_entry("Trash", "bin", "user-trash", None)

    # 3. GNOME Shell / Ubuntu Dock pinned favorite apps
    fav_raw = _gsettings_get("org.gnome.shell", "favorite-apps")
    favs = []
    if fav_raw:
        try:
            parsed = ast.literal_eval(fav_raw)
            if isinstance(parsed, (list, tuple)):
                favs = [str(x) for x in parsed if isinstance(x, str)]
        except Exception:
            favs = []
    app_dirs = [
        os.path.join(os.path.expanduser("~"), ".local", "share", "applications"),
        "/usr/share/applications",
        "/usr/local/share/applications",
        "/var/lib/snapd/desktop/applications",
        "/var/lib/flatpak/exports/share/applications",
    ]
    for desktop_id in favs:
        found = None
        for d in app_dirs:
            cand = os.path.join(d, desktop_id)
            if os.path.isfile(cand):
                found = cand
                break
        if found:
            dname, dicon = _desktop_entry_fields(found)
            base = os.path.splitext(desktop_id)[0]
            add_entry(dname or base, "app", dicon or base, found)

    return entries


def linux_collect_software_bag_entries(exclude_labels, limit=30):
    """Collect extra visible GUI app .desktop entries from Linux application
    directories ('the software bag') to burst out at panic when desktop icons < 20."""
    seen = {str(s).casefold() for s in exclude_labels}
    app_dirs = [
        "/usr/share/applications",
        os.path.join(os.path.expanduser("~"), ".local", "share", "applications"),
        "/usr/local/share/applications",
        "/var/lib/snapd/desktop/applications",
        "/var/lib/flatpak/exports/share/applications",
    ]
    out = []
    for d in app_dirs:
        if not os.path.isdir(d):
            continue
        try:
            names = sorted(os.listdir(d), key=lambda s: s.casefold())
        except OSError:
            continue
        for fn in names:
            if not fn.endswith(".desktop"):
                continue
            fp = os.path.join(d, fn)
            if not os.path.isfile(fp):
                continue
            try:
                with open(fp, "r", encoding="utf-8", errors="replace") as fh:
                    in_main = False
                    hidden = False
                    terminal = False
                    dtype = ""
                    dname = None
                    dicon = None
                    for raw in fh:
                        line = raw.strip()
                        if not line or line.startswith("#"):
                            continue
                        if line.startswith("["):
                            if in_main:
                                break
                            in_main = (line == "[Desktop Entry]")
                            continue
                        if not in_main or "=" not in line:
                            continue
                        k, v = line.split("=", 1)
                        k = k.strip()
                        v = v.strip()
                        if k in ("NoDisplay", "Hidden") and v.lower() == "true":
                            hidden = True
                            break
                        elif k == "Terminal" and v.lower() == "true":
                            terminal = True
                        elif k == "Type":
                            dtype = v
                        elif k == "Name" and dname is None:
                            dname = v
                        elif k == "Icon" and dicon is None:
                            dicon = v
                    if hidden or terminal or dtype != "Application" or not dname or not dicon:
                        continue
                    key = dname.casefold()
                    if key in seen:
                        continue
                    seen.add(key)
                    out.append((dname, "app", dicon, fp))
                    if len(out) >= limit:
                        return out
            except Exception:
                continue
    return out


_GTK_ICON_THEME = None
_GTK_ICON_INIT = False


def linux_load_icon_rgba(icon_spec, size=48):
    """Resolve a Linux icon name or file path to (w, h, [(r,g,b,a), ...]) at size."""
    global _GTK_ICON_THEME, _GTK_ICON_INIT
    if not icon_spec:
        return None
    # Tier 1: GTK3 Gtk.IconTheme + GdkPixbuf (handles PNG, SVG, XPM, active theme)
    if not _GTK_ICON_INIT:
        _GTK_ICON_INIT = True
        try:
            import gi
            gi.require_version("Gtk", "3.0")
            from gi.repository import Gtk
            _GTK_ICON_THEME = Gtk.IconTheme.get_default()
        except Exception:
            _GTK_ICON_THEME = None

    if _GTK_ICON_THEME is not None:
        try:
            from gi.repository import Gtk, GdkPixbuf
            pb = None
            if os.path.isabs(icon_spec) and os.path.isfile(icon_spec):
                pb = GdkPixbuf.Pixbuf.new_from_file_at_scale(icon_spec, size, size, True)
            else:
                name = icon_spec
                for ext in (".png", ".svg", ".xpm"):
                    if name.endswith(ext):
                        name = name[:-len(ext)]
                for cand in (name, name.lower()):
                    try:
                        pb = _GTK_ICON_THEME.load_icon(cand, size, Gtk.IconLookupFlags.FORCE_SIZE)
                        if pb is not None:
                            break
                    except Exception:
                        pb = None
            if pb is not None:
                iw = pb.get_width()
                ih = pb.get_height()
                rs = pb.get_rowstride()
                nc = pb.get_n_channels()
                raw = pb.get_pixels()
                px = []
                for y in range(ih):
                    row_off = y * rs
                    for x in range(iw):
                        o = row_off + x * nc
                        if nc >= 4:
                            px.append((raw[o], raw[o + 1], raw[o + 2], raw[o + 3]))
                        else:
                            px.append((raw[o], raw[o + 1], raw[o + 2], 255))
                return (iw, ih, px)
        except Exception:
            pass

    # Tier 2: Pillow fallback for direct raster files / /usr/share/pixmaps
    try:
        from PIL import Image
        candidates = []
        if os.path.isabs(icon_spec):
            candidates.append(icon_spec)
        else:
            for ext in ("", ".png", ".ico", ".xpm"):
                candidates.append(os.path.join("/usr/share/pixmaps", icon_spec + ext))
        for p in candidates:
            if os.path.isfile(p):
                im = Image.open(p).convert("RGBA")
                im.thumbnail((size, size), Image.LANCZOS)
                iw, ih = im.size
                return (iw, ih, list(im.getdata()))
    except Exception:
        pass
    return None


def list_desktop_items(folders, theme):
    """Return [(label, kind)] for the files on the given desktops, sorted by name."""
    seen = set()
    items = []
    for folder in folders:
        try:
            names = os.listdir(folder)
        except OSError:
            continue
        for name in names:
            low = name.lower()
            if low in HIDDEN_NAMES or name.startswith(".") or name.startswith("~$"):
                continue
            path = os.path.join(folder, name)
            base, ext = os.path.splitext(name)
            ext = ext.lower()
            if os.path.isdir(path):
                kind, label = "folder", name
            elif ext in LINK_EXT:
                kind = "link"
                label = (_desktop_entry_name(path) if ext == ".desktop" else None) or base
            elif ext in APP_EXT:
                kind, label = "app", (base if theme == "windows" else name)
            else:
                kind, label = "doc", (base if theme == "windows" else name)
            key = label.casefold()
            if key in seen:
                continue
            seen.add(key)
            items.append((label, kind))
    items.sort(key=lambda it: it[0].casefold())
    if theme == "windows":
        items.insert(0, ("Recycle Bin", "bin"))
    return items


FALLBACK_ICONS = {
    "windows": [("Recycle Bin", "bin"), ("This PC", "pc"), ("Documents", "folder"),
                ("Microsoft Edge", "link"), ("Notes.txt", "doc"), ("Photos", "folder"),
                ("Calculator", "app"), ("Spotify Web", "link")],
    "linux": [("Home", "folder"), ("Trash", "bin"), ("Terminal", "app"),
              ("notes.txt", "doc"), ("Pictures", "folder"), ("Firefox", "link")],
    "other": [("Macintosh HD", "pc"), ("Documents", "folder"), ("Downloads", "folder"),
              ("Notes.txt", "doc"), ("Pictures", "folder"), ("Safari", "app")],
}


def grid_positions(n, origin_x, origin_y, cell_w, cell_h, rows, cols_max=None):
    """Column-major grid like the Windows/Ubuntu desktop (top-left first).
    Returns centre points of the icon glyph for n items."""
    rows = max(1, rows)
    out = []
    for i in range(n):
        col, row = divmod(i, rows)
        if cols_max is not None and col >= cols_max:
            break
        out.append((origin_x + col * cell_w + cell_w / 2.0,
                    origin_y + row * cell_h + cell_h * 0.38))
    return out


# --------------------------------------------------------------------------
# Linux desktop snapshot (pure ctypes Xlib -> PPM bytes; nothing is saved)
# --------------------------------------------------------------------------
def x11_snapshot(x, y, w, h):
    import ctypes
    import ctypes.util
    c = ctypes
    lib = ctypes.util.find_library("X11") or "libX11.so.6"
    try:
        xl = c.CDLL(lib)
    except OSError:
        return None

    class XImage(c.Structure):
        _fields_ = [("width", c.c_int), ("height", c.c_int), ("xoffset", c.c_int),
                    ("format", c.c_int), ("data", c.c_void_p), ("byte_order", c.c_int),
                    ("bitmap_unit", c.c_int), ("bitmap_bit_order", c.c_int),
                    ("bitmap_pad", c.c_int), ("depth", c.c_int),
                    ("bytes_per_line", c.c_int), ("bits_per_pixel", c.c_int),
                    ("red_mask", c.c_ulong), ("green_mask", c.c_ulong),
                    ("blue_mask", c.c_ulong)]

    xl.XOpenDisplay.restype = c.c_void_p
    xl.XOpenDisplay.argtypes = [c.c_char_p]
    xl.XDefaultRootWindow.restype = c.c_ulong
    xl.XDefaultRootWindow.argtypes = [c.c_void_p]
    xl.XGetImage.restype = c.POINTER(XImage)
    xl.XGetImage.argtypes = [c.c_void_p, c.c_ulong, c.c_int, c.c_int, c.c_uint,
                             c.c_uint, c.c_ulong, c.c_int]
    # A failed XGetImage must return NULL, not abort the process (Xlib's
    # default error handler calls exit()).
    handler_t = c.CFUNCTYPE(c.c_int, c.c_void_p, c.c_void_p)
    xl.XSetErrorHandler.argtypes = [handler_t]
    xl.XSetErrorHandler.restype = handler_t
    ignore = handler_t(lambda dpy_, err_: 0)
    previous = xl.XSetErrorHandler(ignore)
    xl.XFree.argtypes = [c.c_void_p]
    xl.XCloseDisplay.argtypes = [c.c_void_p]
    dpy = xl.XOpenDisplay(None)
    if not dpy:
        xl.XSetErrorHandler(previous)
        return None
    try:
        root = xl.XDefaultRootWindow(dpy)
        img = xl.XGetImage(dpy, root, x, y, w, h, c.c_ulong(-1).value, 2)
        if not img:
            return None
        im = img.contents
        try:
            if im.bits_per_pixel != 32 or im.red_mask != 0xFF0000:
                return None
            bpl = im.bytes_per_line
            raw = c.string_at(im.data, bpl * h)
        finally:
            xl.XFree(im.data)
            xl.XFree(img)
    finally:
        xl.XCloseDisplay(dpy)
        xl.XSetErrorHandler(previous)
    if bpl != w * 4:
        raw = b"".join(raw[r * bpl: r * bpl + w * 4] for r in range(h))
    rgb = bytearray(w * h * 3)
    rgb[0::3] = raw[2::4]
    rgb[1::3] = raw[1::4]
    rgb[2::3] = raw[0::4]
    del raw
    if not any(rgb[::4093]):
        return None          # all black: Wayland/XWayland gives no real pixels
    return b"P6 %d %d 255\n" % (w, h) + bytes(rgb)


def external_snapshot():
    """Wayland fallback: gnome-screenshot to a temp PNG; returns its path."""
    import shutil
    import subprocess
    tool = shutil.which("gnome-screenshot")
    if not tool:
        return None
    fd, path = tempfile.mkstemp(prefix="dinv-", suffix=".png")
    os.close(fd)
    try:
        subprocess.run([tool, "-f", path], timeout=8, check=False,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if os.path.getsize(path) > 0:
            return path
    except Exception:
        pass
    try:
        os.unlink(path)
    except OSError:
        pass
    return None


# --------------------------------------------------------------------------
# Sprites (white outline line-art; points are relative to the centre)
# --------------------------------------------------------------------------
def _poly(canvas, pts, x, y, fill=None, width=2, tags=(), close=False):
    if fill is None:
        fill = DRAW_COLOR
    flat = []
    for px, py in pts:
        flat.extend((x + px, y + py))
    if close:
        flat.extend((x + pts[0][0], y + pts[0][1]))
    return canvas.create_line(*flat, fill=fill, width=width, joinstyle="round",
                              capstyle="round", tags=tags)


ICON_SHAPES = {
    "doc": [[(-10, -14), (5, -14), (10, -9), (10, 14), (-10, 14), (-10, -14)],
            [(5, -14), (5, -9), (10, -9)], [(-6, -3), (6, -3)], [(-6, 2), (6, 2)],
            [(-6, 7), (3, 7)]],
    "folder": [[(-14, -10), (-5, -10), (-2, -6), (14, -6), (14, 12), (-14, 12), (-14, -10)],
               [(-14, -2), (14, -2)]],
    "app": [[(-13, -11), (13, -11), (13, 11), (-13, 11), (-13, -11)], [(-13, -6), (13, -6)],
            [(8, -9), (10, -9)]],
    "link": [[(-10, -14), (5, -14), (10, -9), (10, 14), (-10, 14), (-10, -14)],
             [(-8, 12), (-8, 4), (0, 4)], [(-8, 12), (2, 2)]],
    "bin": [[(-11, -8), (-8, 14), (8, 14), (11, -8)], [(-13, -9), (13, -9)],
            [(-4, -9), (-3, -13), (3, -13), (4, -9)], [(-4, -4), (-3, 10)], [(4, -4), (3, 10)]],
    "pc": [[(-14, -11), (14, -11), (14, 7), (-14, 7), (-14, -11)], [(0, 7), (0, 11)],
           [(-7, 12), (7, 12)]],
}

# Airplane-shaped alien ship, nose to the right (mirrored when flying left)
PLANE_SHAPE = [
    [(16, 0), (6, -3), (-8, -3), (-12, -1), (-12, 1), (-8, 3), (6, 3), (16, 0)],
    [(4, -2), (-4, -13), (-9, -13), (-4, -2)],
    [(4, 2), (-4, 13), (-9, 13), (-4, 2)],
    [(-8, -2), (-13, -7), (-15, -7), (-12, -2)],
    [(-8, 2), (-13, 7), (-15, 7), (-12, 2)],
]

SAUCER_SHAPE = [
    [(-20, 0), (-8, -6), (8, -6), (20, 0), (8, 6), (-8, 6), (-20, 0)],
    [(-20, 0), (20, 0)],
    [(-8, -6), (-4, -12), (4, -12), (8, -6)],
]

ANTHROPIC_SHAPE = [
    # rounded tile
    [(-17, -13), (-13, -17), (13, -17), (17, -13), (17, 13), (13, 17), (-13, 17),
     (-17, 13), (-17, -13)],
    # the "A"
    [(-12, 10), (-5, -10), (-1, -10), (6, 10), (2, 10), (0, 4), (-6, 4), (-8, 10), (-12, 10)],
    [(-5, 0), (-3, -6), (-1, 0), (-5, 0)],
    # the slash
    [(2, -10), (6, -10), (13, 10), (9, 10), (2, -10)],
]

PENGUIN_SHAPE = [
    [(-4, -7), (4, -7), (6, -2), (6, 5), (3, 8), (-3, 8), (-6, 5), (-6, -2), (-4, -7)],
    [(-3, -1), (3, -1), (3, 6), (-3, 6), (-3, -1)],
    [(-1, -4), (1, -4), (0, -2), (-1, -4)],
    [(-4, 8), (-6, 10)], [(4, 8), (6, 10)],
]

CAROUSEL_HORSE_SHAPE = [
    # outline carousel horse facing right, with its pole
    [(0, -16), (0, 12)],
    [(-9, 2), (-6, -3), (1, -4), (5, -3), (6, -7), (8, -11), (11, -10),
     (10, -7), (9, -4), (8, 0), (7, 3), (-9, 2)],
    [(11, -10), (12, -9)],
    [(7, -12), (8, -11)],
    [(-9, 1), (-13, -2), (-12, 3)],
    [(-6, 3), (-8, 8), (-10, 10)],
    [(5, 3), (7, 7), (5, 10)],
    [(-2, -4), (3, -4), (2, -1), (-2, -1), (-2, -4)],
]

GNOME_SHAPE = [
    [(-5, -3), (0, -15), (5, -3), (-5, -3)],
    [(-4, -3), (4, -3), (4, 1), (-4, 1), (-4, -3)],
    [(-4, 1), (0, 9), (4, 1)],
    [(5, -1), (9, -5)],   # little blaster
]

WINDOWS_LOGO = [
    [(-14, -14), (-1, -14), (-1, -1), (-14, -1), (-14, -14)],
    [(1, -14), (14, -14), (14, -1), (1, -1), (1, -14)],
    [(-14, 1), (-1, 1), (-1, 14), (-14, 14), (-14, 1)],
    [(1, 1), (14, 1), (14, 14), (1, 14), (1, 1)],
]

MATERIALS = {
    # name: (outline colour, base hits, crumble speed, label)
    "earth": ("#8b5a2b", 4, 1.0, "BROWN EARTH"),
    "red_clay": ("#c1440e", 3, 1.0, "RED CLAY"),
    "gray_clay": ("#9c9c9c", 3, 1.0, "GRAY CLAY"),
    "yellow_sand": ("#e8c96a", 1, 1.8, "YELLOW SAND"),
    "white_sand": ("#f3ecd6", 1, 3.0, "WHITE SAND"),
}
# Cindy, Dec 16: every brick is one of the five colours; independently each
# brick is solid or dashed/open with probability 1/2 (one Bernoulli trial).
SAFE_ORDER = ["earth", "red_clay", "gray_clay", "yellow_sand", "white_sand"]
TRAP_ORDER = ["earth", "yellow_sand", "white_sand", "red_clay", "gray_clay"]
SAND = {"yellow_sand", "white_sand"}
PILOT_COLORS = {"red": "#ff3030", "yellow": "#ffd800", "green": "#30ff50"}




# --------------------------------------------------------------------------
# Windows: the REAL desktop icons (read-only) and a pre-start screenshot
# --------------------------------------------------------------------------
# Same COM route as SortDesktopIconsByName.ps1: Shell.Application ->
# FindWindowSW(SWC_DESKTOP) -> IServiceProvider -> IShellBrowser ->
# IFolderView.  Only positions, names and spacing are read; nothing is moved.
DESKTOP_ICONS_PS = r"""
$ErrorActionPreference = 'Stop'
$src = @"
using System;
using System.Collections.Generic;
using System.Text;
using System.Runtime.InteropServices;
public static class DesktopIconDump {
  [DllImport("shell32.dll", CharSet = CharSet.Unicode)] static extern int SHGetNameFromIDList(IntPtr pidl, uint sigdn, out IntPtr name);
  [DllImport("user32.dll")] public static extern IntPtr SetThreadDpiAwarenessContext(IntPtr c);
  [DllImport("shell32.dll")] static extern int SHCreateItemFromIDList(IntPtr pidl, ref Guid riid, [MarshalAs(UnmanagedType.IUnknown)] out object ppv);
  [DllImport("gdi32.dll")] static extern bool DeleteObject(IntPtr h);
  [DllImport("gdi32.dll")] static extern int GetObject(IntPtr h, int c, ref BITMAP b);
  [DllImport("gdi32.dll")] static extern int GetDIBits(IntPtr hdc, IntPtr hbm, uint s, uint c, byte[] bits, ref BITMAPINFO bi, uint usage);
  [DllImport("user32.dll")] static extern IntPtr GetDC(IntPtr h);
  [DllImport("user32.dll")] static extern int ReleaseDC(IntPtr h, IntPtr dc);
  [ComImport, Guid("bcc18b79-ba16-442f-80c4-8a59c30c463b"), InterfaceType(ComInterfaceType.InterfaceIsIUnknown)]
  interface IShellItemImageFactory { [PreserveSig] int GetImage(SIZE size, int flags, out IntPtr phbm); }
  [StructLayout(LayoutKind.Sequential)] struct BITMAP { public int type, w, h, stride; public ushort planes, bpp; public IntPtr bits; }
  [StructLayout(LayoutKind.Sequential)] struct BITMAPINFOHEADER { public int biSize, biWidth, biHeight; public short biPlanes, biBitCount; public int biCompression, biSizeImage, biXPelsPerMeter, biYPelsPerMeter, biClrUsed, biClrImportant; }
  [StructLayout(LayoutKind.Sequential)] struct BITMAPINFO { public BITMAPINFOHEADER h; public int c; }
  [StructLayout(LayoutKind.Sequential)] public struct SIZE { public int cx; public int cy; }
  public static int IconSize = 48;
  [DllImport("shell32.dll", CharSet = CharSet.Unicode)] static extern uint ExtractIconExW(string file, int index, IntPtr[] large, IntPtr[] small, uint n);
  [DllImport("user32.dll")] static extern bool DestroyIcon(IntPtr h);
  [DllImport("user32.dll")] static extern bool GetIconInfo(IntPtr h, out ICONINFO ii);
  [StructLayout(LayoutKind.Sequential)] struct ICONINFO { public bool fIcon; public int xHot, yHot; public IntPtr hbmMask; public IntPtr hbmColor; }

  // Cindy, Dec 16 11:06: advertised (MSI) shortcuts can make Windows Installer
  // start a repair/install when the shell resolves them for an image. Detect
  // them by reading the .lnk bytes only (HasDarwinID 0x1000, or an icon kept in
  // the Windows Installer cache) and never ask the shell for their image.
  static bool IsAdvertisedOrInstallerLink(string path, out string iconFile, out int iconIndex) {
    iconFile = ""; iconIndex = 0;
    try {
      if (string.IsNullOrEmpty(path) || !path.EndsWith(".lnk", StringComparison.OrdinalIgnoreCase) || !System.IO.File.Exists(path)) return false;
      byte[] d = System.IO.File.ReadAllBytes(path);
      if (d.Length < 0x4C) return false;
      uint flags = BitConverter.ToUInt32(d, 0x14);
      int pos = 0x4C;
      if ((flags & 0x01) != 0) pos += 2 + BitConverter.ToUInt16(d, pos);
      if ((flags & 0x02) != 0) pos += BitConverter.ToInt32(d, pos);
      bool uni = (flags & 0x80) != 0;
      foreach (uint bit in new uint[] { 0x04, 0x08, 0x10, 0x20 }) {
        if ((flags & bit) != 0) { int n = BitConverter.ToUInt16(d, pos); pos += 2 + (uni ? n * 2 : n); }
      }
      if ((flags & 0x40) != 0) {
        int n = BitConverter.ToUInt16(d, pos); pos += 2;
        iconFile = uni ? Encoding.Unicode.GetString(d, pos, n * 2) : Encoding.Default.GetString(d, pos, n);
        pos += uni ? n * 2 : n;
      }
      iconIndex = BitConverter.ToInt32(d, 0x38);
      bool darwin = (flags & 0x1000) != 0;
      bool installerIcon = iconFile.IndexOf(@"\Installer\", StringComparison.OrdinalIgnoreCase) >= 0;
      // extra data: check for a Darwin descriptor block signature 0xA0000006
      bool darwinBlock = false;
      for (int i = pos; i + 8 <= d.Length; i++) {
        if (BitConverter.ToUInt32(d, i + 4) == 0xA0000006) { darwinBlock = true; break; }
      }
      return darwin || darwinBlock || installerIcon;
    } catch (Exception) { return true; }   // unreadable .lnk: stay safe, don't ask the shell
  }

  static string IconFromFile(string file, int index) {
    IntPtr[] large = new IntPtr[1];
    try {
      if (string.IsNullOrEmpty(file)) return "";
      file = Environment.ExpandEnvironmentVariables(file);
      if (ExtractIconExW(file, index, large, null, 1) == 0 || large[0] == IntPtr.Zero) return "";
      ICONINFO ii;
      if (!GetIconInfo(large[0], out ii)) return "";
      IntPtr hbm = ii.hbmColor != IntPtr.Zero ? ii.hbmColor : ii.hbmMask;
      BITMAP bm = new BITMAP(); GetObject(hbm, Marshal.SizeOf(typeof(BITMAP)), ref bm);
      int h = bm.h; if (ii.hbmColor == IntPtr.Zero) h = h / 2;
      BITMAPINFO bi = new BITMAPINFO();
      bi.h.biSize = Marshal.SizeOf(typeof(BITMAPINFOHEADER));
      bi.h.biWidth = bm.w; bi.h.biHeight = -h; bi.h.biPlanes = 1; bi.h.biBitCount = 32;
      byte[] bits = new byte[bm.w * h * 4];
      IntPtr dc = GetDC(IntPtr.Zero);
      GetDIBits(dc, hbm, 0, (uint)h, bits, ref bi, 0);
      ReleaseDC(IntPtr.Zero, dc);
      if (ii.hbmColor != IntPtr.Zero) DeleteObject(ii.hbmColor);
      if (ii.hbmMask != IntPtr.Zero) DeleteObject(ii.hbmMask);
      bool anyAlpha = false;
      for (int i = 3; i < bits.Length; i += 4) { if (bits[i] != 0) { anyAlpha = true; break; } }
      if (!anyAlpha) for (int i = 3; i < bits.Length; i += 4) bits[i] = 255;
      return bm.w + "," + h + "," + Convert.ToBase64String(bits);
    } catch (Exception) { return ""; }
    finally { if (large[0] != IntPtr.Zero) DestroyIcon(large[0]); }
  }

  // Real icon image with alpha from the shell (IShellItemImageFactory), as "w,h,base64(BGRA)".
  static string IconImage(IntPtr pidl) { return IconImage(pidl, 0x0); }
  static string IconImage(IntPtr pidl, int flags) {
    try {
      string pth = ""; IntPtr pp;
      if (SHGetNameFromIDList(pidl, 0x80028000, out pp) == 0 && pp != IntPtr.Zero) { pth = Marshal.PtrToStringUni(pp); Marshal.FreeCoTaskMem(pp); }
      string icf; int ici;
      if (IsAdvertisedOrInstallerLink(pth, out icf, out ici)) {
        return IconFromFile(icf, ici);   // never resolved through the shell
      }
      Guid fiid = new Guid("bcc18b79-ba16-442f-80c4-8a59c30c463b");
      object o;
      if (SHCreateItemFromIDList(pidl, ref fiid, out o) != 0 || o == null) return "";
      var f = (IShellItemImageFactory)o;
      SIZE sz; sz.cx = IconSize; sz.cy = IconSize;
      IntPtr hbm;
      // flags 0: allow the thumbnail / folder-content preview Explorer shows;
      // flags 0x4 (SIIGBF_ICONONLY): the plain icon, for comparison
      if (f.GetImage(sz, flags, out hbm) != 0 || hbm == IntPtr.Zero) {
        if (flags == 0x4 || f.GetImage(sz, 0x4, out hbm) != 0 || hbm == IntPtr.Zero) return "";
      }
      BITMAP bm = new BITMAP(); GetObject(hbm, Marshal.SizeOf(typeof(BITMAP)), ref bm);
      BITMAPINFO bi = new BITMAPINFO();
      bi.h.biSize = Marshal.SizeOf(typeof(BITMAPINFOHEADER));
      bi.h.biWidth = bm.w; bi.h.biHeight = -bm.h; bi.h.biPlanes = 1; bi.h.biBitCount = 32;
      byte[] bits = new byte[bm.w * bm.h * 4];
      IntPtr dc = GetDC(IntPtr.Zero);
      GetDIBits(dc, hbm, 0, (uint)bm.h, bits, ref bi, 0);
      ReleaseDC(IntPtr.Zero, dc);
      DeleteObject(hbm);
      return bm.w + "," + bm.h + "," + Convert.ToBase64String(bits);
    } catch (Exception) { return ""; }
  }
  [DllImport("user32.dll")] static extern IntPtr FindWindowW(string c, string w);
  [DllImport("user32.dll")] static extern IntPtr FindWindowExW(IntPtr p, IntPtr a, string c, string w);
  [DllImport("user32.dll")] static extern bool GetWindowRect(IntPtr h, out RECT r);
  [ComImport, Guid("6D5140C1-7436-11CE-8034-00AA006009FA"), InterfaceType(ComInterfaceType.InterfaceIsIUnknown)]
  interface IServiceProvider { [return: MarshalAs(UnmanagedType.IUnknown)] object QueryService(ref Guid s, ref Guid r); }
  [ComImport, Guid("000214E2-0000-0000-C000-000000000046"), InterfaceType(ComInterfaceType.InterfaceIsIUnknown)]
  interface IShellBrowser {
    void GetWindow(out IntPtr h); void ContextSensitiveHelp(bool f); void InsertMenusSB(IntPtr a, IntPtr b);
    void SetMenuSB(IntPtr a, IntPtr b, IntPtr c); void RemoveMenusSB(IntPtr a);
    void SetStatusTextSB([MarshalAs(UnmanagedType.LPWStr)] string s); void EnableModelessSB(bool f);
    void TranslateAcceleratorSB(IntPtr m, short w); void BrowseObject(IntPtr p, uint f);
    void GetViewStateStream(uint m, out IntPtr s); void GetControlWindow(uint id, out IntPtr h);
    void SendControlMsg(uint id, uint msg, IntPtr w, IntPtr l, out IntPtr r);
    [return: MarshalAs(UnmanagedType.IUnknown)] object QueryActiveShellView();
  }
  [StructLayout(LayoutKind.Sequential)] public struct POINT { public int x; public int y; }
  [StructLayout(LayoutKind.Sequential)] public struct RECT { public int l, t, r, b; }
  [ComImport, Guid("cde725b0-ccc9-4519-917e-325d72fab4ce"), InterfaceType(ComInterfaceType.InterfaceIsIUnknown)]
  interface IFolderView {
    void GetCurrentViewMode(out uint m); void SetCurrentViewMode(uint m);
    void GetFolder(ref Guid riid, [MarshalAs(UnmanagedType.IUnknown)] out object ppv);
    void Item(int i, out IntPtr pidl); void ItemCount(uint flags, out int count);
    void Items(uint flags, ref Guid riid, [MarshalAs(UnmanagedType.IUnknown)] out object ppv);
    void GetSelectionMarkedItem(out int i); void GetFocusedItem(out int i);
    void GetItemPosition(IntPtr pidl, out POINT pt); void GetSpacing(out POINT pt);
    void GetDefaultSpacing(out POINT pt); void GetAutoArrange(); void SelectItem(int i, uint f);
    [PreserveSig] int SelectAndPositionItems(uint c, IntPtr a, IntPtr p, uint f);
  }
  public static List<string> Dump(object desktopDispatch) {
    var sp = (IServiceProvider)desktopDispatch;
    Guid sid = new Guid("4C96BE40-915C-11CF-99D3-00AA004AE837");
    Guid iid = new Guid("000214E2-0000-0000-C000-000000000046");
    var br = (IShellBrowser)sp.QueryService(ref sid, ref iid);
    var view = (IFolderView)br.QueryActiveShellView();
    var outp = new List<string>();
    IntPtr lv = IntPtr.Zero;
    IntPtr progman = FindWindowW("Progman", null);
    IntPtr def = FindWindowExW(progman, IntPtr.Zero, "SHELLDLL_DefView", null);
    if (def == IntPtr.Zero) {
      IntPtr ww = IntPtr.Zero;
      while ((ww = FindWindowExW(IntPtr.Zero, ww, "WorkerW", null)) != IntPtr.Zero) {
        def = FindWindowExW(ww, IntPtr.Zero, "SHELLDLL_DefView", null);
        if (def != IntPtr.Zero) break;
      }
    }
    if (def != IntPtr.Zero) lv = FindWindowExW(def, IntPtr.Zero, "SysListView32", null);
    RECT r = new RECT();
    if (lv != IntPtr.Zero) GetWindowRect(lv, out r);
    POINT s; view.GetSpacing(out s);
    outp.Add("meta\t" + r.l + "\t" + r.t + "\t" + r.r + "\t" + r.b + "\t" + s.x + "\t" + s.y);
    int n; view.ItemCount(0, out n);
    for (int i = 0; i < n; i++) {
      IntPtr pidl; view.Item(i, out pidl);
      POINT pt; view.GetItemPosition(pidl, out pt);
      string name = ""; IntPtr pn;
      if (SHGetNameFromIDList(pidl, 0, out pn) == 0 && pn != IntPtr.Zero) { name = Marshal.PtrToStringUni(pn); Marshal.FreeCoTaskMem(pn); }
      string path = "";
      if (SHGetNameFromIDList(pidl, 0x80028000, out pn) == 0 && pn != IntPtr.Zero) { path = Marshal.PtrToStringUni(pn); Marshal.FreeCoTaskMem(pn); }
      outp.Add("item\t" + pt.x + "\t" + pt.y + "\t" + name.Replace("\t", " ") + "\t" + path.Replace("\t", " ") + "\t" + IconImage(pidl) + "\t" + IconImage(pidl, 0x4));
    }
    return outp;
  }
}
"@
Add-Type -TypeDefinition $src
[DesktopIconDump]::SetThreadDpiAwarenessContext([IntPtr](-4)) | Out-Null
try {
  $isz = (Get-ItemProperty -LiteralPath 'HKCU:\Software\Microsoft\Windows\Shell\Bags\1\Desktop' -ErrorAction Stop).IconSize
  if ($isz -ge 16 -and $isz -le 256) { [DesktopIconDump]::IconSize = [int]$isz }
} catch {}
$shellWindows = New-Object -ComObject Shell.Application
$hwnd = 0
$desktop = $shellWindows.Windows().FindWindowSW(0, $null, 8, [ref]$hwnd, 1)
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
[DesktopIconDump]::Dump($desktop) | ForEach-Object { $_ }
"""



def shortcut_targets_game(path):
    """True if path is a .lnk whose target is this game script (desktop_invaders_screensaver.py),
    or an Asteroids launcher .exe (AsteroidsSC.exe / AsteroidsBC.exe) that starts it."""
    try:
        if path and path.lower().endswith(".exe") and os.path.isfile(path):
            data = open(path, "rb").read()
            if data[:2] != b"MZ":
                return False
            blob = (data.decode("utf-16-le", "ignore") + data[1:].decode("utf-16-le", "ignore")).lower()
            return "desktop_invaders_screensaver.py" in blob and ("pythonw" in blob or "pyw.exe" in blob)
        if not path or not path.lower().endswith(".lnk") or not os.path.isfile(path):
            return False
        import struct
        data = open(path, "rb").read()
        if len(data) < 0x4C or data[:4] != b"\x4c\x00\x00\x00":
            return False
        flags = struct.unpack_from("<I", data, 0x14)[0]
        pos = 0x4C
        if flags & 0x01:                      # HasLinkTargetIDList
            pos += 2 + struct.unpack_from("<H", data, pos)[0]
        target = ""
        if flags & 0x02:                      # HasLinkInfo
            info_size, hdr_size, info_flags = struct.unpack_from("<III", data, pos)
            if info_flags & 0x01:
                if hdr_size >= 0x24:
                    off = struct.unpack_from("<I", data, pos + 0x1C)[0]
                    raw = data[pos + off:]
                    target = raw[:raw.index(b"\x00")].decode("mbcs" if IS_WINDOWS else "latin-1", "replace")
                else:
                    off = struct.unpack_from("<I", data, pos + 0x10)[0]
                    raw = data[pos + off:]
                    target = raw[:raw.index(b"\x00")].decode("latin-1", "replace")
            pos += info_size
        unicode = bool(flags & 0x80)
        for bit in (0x04, 0x08, 0x10, 0x20):   # name, relative path, working dir, arguments
            if flags & bit:
                n = struct.unpack_from("<H", data, pos)[0]
                pos += 2 + (n * 2 if unicode else n)
        if flags & 0x40:                      # icon location
            n = struct.unpack_from("<H", data, pos)[0]
            pos += 2 + (n * 2 if unicode else n)
        args = ""
        # COMMAND_LINE_ARGUMENTS is the 4th string; re-scan simply for the script name
        blob = data.decode("utf-16-le", "ignore") + data.decode("latin-1", "ignore")
        hay = (target + " " + blob).lower()
        return "desktop_invaders_screensaver.py" in hay
    except Exception:
        return False


def parse_icon_dump(text):
    """Parse the helper output -> dict(origin, size, spacing, items)."""
    meta = None
    items = []
    for line in text.splitlines():
        parts = line.rstrip("\r").split("\t")
        if parts[0] == "meta" and len(parts) >= 7:
            l, t, r, b, sx, sy = (int(v) for v in parts[1:7])
            meta = {"origin": (l, t), "size": (r - l, b - t), "spacing": (sx, sy)}
        elif parts[0] == "item" and len(parts) >= 4:
            it = {"x": int(parts[1]), "y": int(parts[2]), "name": parts[3]}
            if len(parts) >= 5:
                it["path"] = parts[4]
            if len(parts) >= 6 and parts[5]:
                it["image"] = parts[5]
            if len(parts) >= 7 and parts[6]:
                it["image_icononly"] = parts[6]
            items.append(it)
    if meta is None:
        return None
    meta["items"] = items
    return meta


def _desktop_icons_args():
    """Command line for the read-only icon helper.  Cindy 03:50 UTC Dec 17: run
    from a script file instead of a long -EncodedCommand (timed on
    DESKTOP-3AAD5BN: encoded 8-34 s, script file about 4-5 s).  Cindy 04:05 UTC
    Dec 17: the helper's C# part is compiled once into a DLL kept next to the
    script and reused, instead of being compiled again on every start."""
    import base64 as b64
    exe = os.path.join(os.environ.get("SystemRoot", r"C:\Windows"), "System32",
                       "WindowsPowerShell", "v1.0", "powershell.exe")
    try:
        folder = os.path.join(os.environ.get("LOCALAPPDATA") or tempfile.gettempdir(),
                              "DesktopInvaders")
        os.makedirs(folder, exist_ok=True)
        tag = hashlib.sha256(DESKTOP_ICONS_PS.encode("utf-8")).hexdigest()[:10]
        dll = f"DesktopIconDump-{tag}.dll"
        cached = (
            "$dll = Join-Path $PSScriptRoot '" + dll + "'\n"
            "if (-not (Test-Path -LiteralPath $dll)) { try { Add-Type -TypeDefinition $src -OutputAssembly $dll -OutputType Library } catch {} }\n"
            "if (-not ('DesktopIconDump' -as [type])) { try { Add-Type -Path $dll } catch { Add-Type -TypeDefinition $src } }"
        )
        script = DESKTOP_ICONS_PS.replace("Add-Type -TypeDefinition $src", cached, 1)
        ps1 = os.path.join(folder, "desktop_icons.ps1")
        want = script.encode("utf-8-sig")
        try:
            have = open(ps1, "rb").read()
        except OSError:
            have = None
        if have != want:
            with open(ps1, "wb") as fh:
                fh.write(want)
        return [exe, "-NoProfile", "-STA", "-ExecutionPolicy", "Bypass", "-File", ps1]
    except Exception:
        enc = b64.b64encode(DESKTOP_ICONS_PS.encode("utf-16-le")).decode("ascii")
        return [exe, "-NoProfile", "-STA", "-ExecutionPolicy", "Bypass", "-EncodedCommand", enc]


ICON_READER_PY = r'''# Cindy Dec 17 UTC: read-only desktop icon reader in plain Python (ctypes),
# same output as the PowerShell helper, without starting PowerShell.
import base64, ctypes, struct, sys
from ctypes import wintypes as W

ole32 = ctypes.WinDLL("ole32"); shell32 = ctypes.WinDLL("shell32")
user32 = ctypes.WinDLL("user32"); gdi32 = ctypes.WinDLL("gdi32")
VP = ctypes.c_void_p; HR = ctypes.c_long


class GUID(ctypes.Structure):
    _fields_ = [("a", ctypes.c_uint32), ("b", ctypes.c_uint16), ("c", ctypes.c_uint16), ("d", ctypes.c_ubyte * 8)]

    def __init__(self, s):
        s = s.strip("{}").replace("-", "")
        super().__init__(int(s[0:8], 16), int(s[8:12], 16), int(s[12:16], 16),
                         (ctypes.c_ubyte * 8)(*bytes.fromhex(s[16:32])))


class VARIANT(ctypes.Structure):
    _fields_ = [("vt", ctypes.c_ushort), ("r1", ctypes.c_ushort), ("r2", ctypes.c_ushort),
                ("r3", ctypes.c_ushort), ("val", ctypes.c_longlong), ("pad", ctypes.c_longlong)]


class POINT(ctypes.Structure):
    _fields_ = [("x", ctypes.c_long), ("y", ctypes.c_long)]


class SIZE(ctypes.Structure):
    _fields_ = [("cx", ctypes.c_long), ("cy", ctypes.c_long)]


class BITMAP(ctypes.Structure):
    _fields_ = [("type", ctypes.c_long), ("w", ctypes.c_long), ("h", ctypes.c_long), ("stride", ctypes.c_long),
                ("planes", ctypes.c_ushort), ("bpp", ctypes.c_ushort), ("bits", VP)]


class BITMAPINFOHEADER(ctypes.Structure):
    _fields_ = [("biSize", ctypes.c_uint32), ("biWidth", ctypes.c_long), ("biHeight", ctypes.c_long),
                ("biPlanes", ctypes.c_ushort), ("biBitCount", ctypes.c_ushort), ("biCompression", ctypes.c_uint32),
                ("biSizeImage", ctypes.c_uint32), ("biXPelsPerMeter", ctypes.c_long), ("biYPelsPerMeter", ctypes.c_long),
                ("biClrUsed", ctypes.c_uint32), ("biClrImportant", ctypes.c_uint32)]


class BITMAPINFO(ctypes.Structure):
    _fields_ = [("h", BITMAPINFOHEADER), ("c", ctypes.c_uint32)]


class ICONINFO(ctypes.Structure):
    _fields_ = [("fIcon", W.BOOL), ("xHot", W.DWORD), ("yHot", W.DWORD), ("hbmMask", VP), ("hbmColor", VP)]


def method(ptr, idx, *argtypes):
    vtbl = ctypes.cast(ptr, ctypes.POINTER(ctypes.POINTER(VP))).contents
    fn = ctypes.WINFUNCTYPE(HR, VP, *argtypes)(vtbl[idx])
    return lambda *a: fn(ptr, *a)


def release(ptr):
    if ptr:
        try:
            method(ptr, 2)()
        except Exception:
            pass


def qi(ptr, iid):
    out = VP()
    if method(ptr, 0, ctypes.POINTER(GUID), ctypes.POINTER(VP))(ctypes.byref(GUID(iid)), ctypes.byref(out)) != 0:
        return None
    return out.value


ole32.CoInitializeEx.argtypes = [VP, W.DWORD]
ole32.CoCreateInstance.argtypes = [ctypes.POINTER(GUID), VP, W.DWORD, ctypes.POINTER(GUID), ctypes.POINTER(VP)]
ole32.CoTaskMemFree.argtypes = [VP]
shell32.SHGetNameFromIDList.argtypes = [VP, ctypes.c_uint32, ctypes.POINTER(VP)]
shell32.SHCreateItemFromIDList.argtypes = [VP, ctypes.POINTER(GUID), ctypes.POINTER(VP)]
shell32.ExtractIconExW.argtypes = [W.LPCWSTR, ctypes.c_int, ctypes.POINTER(VP), ctypes.POINTER(VP), ctypes.c_uint]
shell32.ExtractIconExW.restype = ctypes.c_uint
user32.FindWindowW.argtypes = [W.LPCWSTR, W.LPCWSTR]; user32.FindWindowW.restype = VP
user32.FindWindowExW.argtypes = [VP, VP, W.LPCWSTR, W.LPCWSTR]; user32.FindWindowExW.restype = VP
user32.GetWindowRect.argtypes = [VP, ctypes.POINTER(W.RECT)]
user32.GetDC.argtypes = [VP]; user32.GetDC.restype = VP
user32.ReleaseDC.argtypes = [VP, VP]
user32.DestroyIcon.argtypes = [VP]
user32.GetIconInfo.argtypes = [VP, ctypes.POINTER(ICONINFO)]
gdi32.DeleteObject.argtypes = [VP]
gdi32.GetObjectW.argtypes = [VP, ctypes.c_int, VP]
gdi32.GetDIBits.argtypes = [VP, VP, ctypes.c_uint, ctypes.c_uint, VP, ctypes.POINTER(BITMAPINFO), ctypes.c_uint]

ICON_SIZE = 48


def name_of(pidl, sigdn):
    p = VP()
    if shell32.SHGetNameFromIDList(pidl, sigdn, ctypes.byref(p)) == 0 and p.value:
        s = ctypes.wstring_at(p.value)
        ole32.CoTaskMemFree(p)
        return s
    return ""


def bitmap_bits(hbm, half=False):
    bm = BITMAP()
    gdi32.GetObjectW(hbm, ctypes.sizeof(BITMAP), ctypes.byref(bm))
    h = bm.h // 2 if half else bm.h
    bi = BITMAPINFO()
    bi.h.biSize = ctypes.sizeof(BITMAPINFOHEADER)
    bi.h.biWidth = bm.w; bi.h.biHeight = -h; bi.h.biPlanes = 1; bi.h.biBitCount = 32
    buf = ctypes.create_string_buffer(bm.w * h * 4)
    dc = user32.GetDC(None)
    gdi32.GetDIBits(dc, hbm, 0, h, buf, ctypes.byref(bi), 0)
    user32.ReleaseDC(None, dc)
    return bm.w, h, bytearray(buf.raw)


def advertised_link(path):
    """Same test as the PowerShell helper: an MSI/installer shortcut is never
    resolved through the shell.  Returns (True/False, icon file, icon index)."""
    try:
        if not path or not path.lower().endswith(".lnk"):
            return False, "", 0
        try:
            d = open(path, "rb").read()
        except OSError:
            import os
            return (os.path.exists(path)), "", 0
        if len(d) < 0x4C:
            return False, "", 0
        flags = struct.unpack_from("<I", d, 0x14)[0]
        pos = 0x4C
        if flags & 0x01:
            pos += 2 + struct.unpack_from("<H", d, pos)[0]
        if flags & 0x02:
            pos += struct.unpack_from("<i", d, pos)[0]
        uni = bool(flags & 0x80)
        for bit in (0x04, 0x08, 0x10, 0x20):
            if flags & bit:
                n = struct.unpack_from("<H", d, pos)[0]
                pos += 2 + (n * 2 if uni else n)
        icon_file = ""
        if flags & 0x40:
            n = struct.unpack_from("<H", d, pos)[0]; pos += 2
            raw = d[pos:pos + (n * 2 if uni else n)]
            icon_file = raw.decode("utf-16-le" if uni else "mbcs", "replace")
            pos += n * 2 if uni else n
        icon_index = struct.unpack_from("<i", d, 0x38)[0]
        darwin = bool(flags & 0x1000)
        installer = "\\installer\\" in icon_file.lower()
        block = d.find(struct.pack("<I", 0xA0000006), pos + 4) != -1
        return (darwin or block or installer), icon_file, icon_index
    except Exception:
        return True, "", 0


def icon_from_file(file, index):
    import os
    large = VP()
    try:
        if not file:
            return ""
        file = os.path.expandvars(file)
        if shell32.ExtractIconExW(file, index, ctypes.byref(large), None, 1) == 0 or not large.value:
            return ""
        ii = ICONINFO()
        if not user32.GetIconInfo(large, ctypes.byref(ii)):
            return ""
        hbm = ii.hbmColor or ii.hbmMask
        w, h, bits = bitmap_bits(hbm, half=not ii.hbmColor)
        if ii.hbmColor:
            gdi32.DeleteObject(ii.hbmColor)
        if ii.hbmMask:
            gdi32.DeleteObject(ii.hbmMask)
        if not any(bits[3::4]):
            bits[3::4] = b"\xff" * (len(bits) // 4)
        return f"{w},{h},{base64.b64encode(bytes(bits)).decode('ascii')}"
    except Exception:
        return ""
    finally:
        if large.value:
            user32.DestroyIcon(large)


IID_IMAGEFACTORY = "bcc18b79-ba16-442f-80c4-8a59c30c463b"


def icon_image(pidl, flags=0):
    try:
        pth = name_of(pidl, 0x80028000)
        adv, icf, ici = advertised_link(pth)
        if adv:
            return icon_from_file(icf, ici)
        f = VP()
        if shell32.SHCreateItemFromIDList(pidl, ctypes.byref(GUID(IID_IMAGEFACTORY)), ctypes.byref(f)) != 0 or not f.value:
            return ""
        try:
            get = method(f.value, 3, SIZE, ctypes.c_int, ctypes.POINTER(VP))
            hbm = VP()
            sz = SIZE(ICON_SIZE, ICON_SIZE)
            if get(sz, flags, ctypes.byref(hbm)) != 0 or not hbm.value:
                hbm = VP()
                if flags == 0x4 or get(sz, 0x4, ctypes.byref(hbm)) != 0 or not hbm.value:
                    return ""
            w, h, bits = bitmap_bits(hbm)
            gdi32.DeleteObject(hbm)
            return f"{w},{h},{base64.b64encode(bytes(bits)).decode('ascii')}"
        finally:
            release(f.value)
    except Exception:
        return ""


def main():
    global ICON_SIZE
    ole32.CoInitializeEx(None, 0x2)
    try:
        user32.SetThreadDpiAwarenessContext.argtypes = [VP]
        user32.SetThreadDpiAwarenessContext(VP(-4))
    except Exception:
        pass
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\Shell\Bags\1\Desktop") as k:
            v = int(winreg.QueryValueEx(k, "IconSize")[0])
            if 16 <= v <= 256:
                ICON_SIZE = v
    except Exception:
        pass
    sw = VP()
    if ole32.CoCreateInstance(ctypes.byref(GUID("9BA05972-F6A8-11CF-A442-00A0C90A8F39")), None, 0x17,
                              ctypes.byref(GUID("85CB6900-4D95-11CF-960C-0080C7F4EE85")), ctypes.byref(sw)) != 0:
        return 1
    loc = VARIANT(); loc.vt = 3; loc.val = 0          # VT_I4, CSIDL_DESKTOP
    root = VARIANT()                                   # VT_EMPTY
    hwnd = ctypes.c_long(0); disp = VP()
    method(sw.value, 15, ctypes.POINTER(VARIANT), ctypes.POINTER(VARIANT), ctypes.c_int, ctypes.POINTER(ctypes.c_long),
           ctypes.c_int, ctypes.POINTER(VP))(ctypes.byref(loc), ctypes.byref(root), 8, ctypes.byref(hwnd), 1, ctypes.byref(disp))
    if not disp.value:
        return 1
    sp = qi(disp.value, "6D5140C1-7436-11CE-8034-00AA006009FA")
    br = VP()
    method(sp, 3, ctypes.POINTER(GUID), ctypes.POINTER(GUID), ctypes.POINTER(VP))(
        ctypes.byref(GUID("4C96BE40-915C-11CF-99D3-00AA004AE837")),
        ctypes.byref(GUID("000214E2-0000-0000-C000-000000000046")), ctypes.byref(br))
    sv = VP()
    method(br.value, 15, ctypes.POINTER(VP))(ctypes.byref(sv))
    view = qi(sv.value, "cde725b0-ccc9-4519-917e-325d72fab4ce")
    if not view:
        return 1
    lv = None
    progman = user32.FindWindowW("Progman", None)
    dv = user32.FindWindowExW(progman, None, "SHELLDLL_DefView", None)
    if not dv:
        ww = None
        while True:
            ww = user32.FindWindowExW(None, ww, "WorkerW", None)
            if not ww:
                break
            dv = user32.FindWindowExW(ww, None, "SHELLDLL_DefView", None)
            if dv:
                break
    if dv:
        lv = user32.FindWindowExW(dv, None, "SysListView32", None)
    r = W.RECT()
    if lv:
        user32.GetWindowRect(lv, ctypes.byref(r))
    s = POINT()
    method(view, 12, ctypes.POINTER(POINT))(ctypes.byref(s))
    out = [f"meta\t{r.left}\t{r.top}\t{r.right}\t{r.bottom}\t{s.x}\t{s.y}"]
    n = ctypes.c_int(0)
    method(view, 7, ctypes.c_uint, ctypes.POINTER(ctypes.c_int))(0, ctypes.byref(n))
    item = method(view, 6, ctypes.c_int, ctypes.POINTER(VP))
    pos = method(view, 11, VP, ctypes.POINTER(POINT))
    for i in range(n.value):
        pidl = VP()
        if item(i, ctypes.byref(pidl)) != 0 or not pidl.value:
            continue
        pt = POINT()
        pos(pidl, ctypes.byref(pt))
        name = name_of(pidl, 0).replace("\t", " ")
        path = name_of(pidl, 0x80028000).replace("\t", " ")
        out.append(f"item\t{pt.x}\t{pt.y}\t{name}\t{path}\t{icon_image(pidl)}\t{icon_image(pidl, 0x4)}")
        ole32.CoTaskMemFree(pidl)
    sys.stdout.buffer.write(("\n".join(out) + "\n").encode("utf-8"))
    sys.stdout.flush()
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:
        sys.exit(1)
'''


def _icon_reader_cmd():
    """Cindy 05:29 UTC Dec 17: the icon reader in plain Python (no PowerShell,
    which took about 5.8 s just to start on the NucBox).  It reads the same
    things the same way and prints the same lines.  Kept as a script file in
    the DesktopInvaders folder under %LOCALAPPDATA% and run by the console-less
    python.exe that sits next to the game's Python."""
    folder = os.path.join(os.environ.get("LOCALAPPDATA") or tempfile.gettempdir(), "DesktopInvaders")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "desktop_icons_reader.py")
    want = ICON_READER_PY.encode("utf-8")
    try:
        have = open(path, "rb").read()
    except OSError:
        have = None
    if have != want:
        with open(path, "wb") as fh:
            fh.write(want)
    exe = sys.executable or "python"
    base = os.path.basename(exe).lower()
    if base in ("pythonw.exe", "pyw.exe"):
        cand = os.path.join(os.path.dirname(exe), "python.exe")
        if os.path.isfile(cand):
            exe = cand
    return [exe, "-I", path]


def _start_ps_reader():
    import subprocess
    proc = subprocess.Popen(_desktop_icons_args(), stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                            creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    proc.dinv_kind = "ps"
    proc.dinv_t0 = time.monotonic()
    return proc


def desktop_icons_start():
    """Cindy 04:05 UTC Dec 17: start the icon helper right away so it runs
    while the windows are minimized, the screen is read and the wallpaper is
    drawn; desktop_icons_finish() collects its answer.  Cindy 05:29 UTC Dec 17:
    the Python reader runs first; PowerShell only if it can't start."""
    if not IS_WINDOWS:
        return None
    import subprocess
    try:
        proc = subprocess.Popen(_icon_reader_cmd(), stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                                creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        proc.dinv_kind = "py"
        proc.dinv_t0 = time.monotonic()
        return proc
    except Exception:
        pass
    try:
        return _start_ps_reader()
    except Exception:
        return None


def desktop_icons_finish(proc, timeout=30.0):
    """Wait for a helper started by desktop_icons_start(); parsed dump or None.
    Cindy 05:29 UTC Dec 17: if the Python reader fails or finds no icons,
    PowerShell reads them instead, within the same 30 seconds."""
    if proc is None:
        return None
    result = None
    try:
        out, _ = proc.communicate(timeout=timeout)
        result = parse_icon_dump(out.decode("utf-8", "replace"))
    except Exception:
        try:
            proc.kill()
        except Exception:
            pass
    if (result is None or not result.get("items")) and getattr(proc, "dinv_kind", "") == "py":
        left = timeout - (time.monotonic() - getattr(proc, "dinv_t0", time.monotonic()))
        if left > 1.0:
            try:
                again = desktop_icons_finish(_start_ps_reader(), left)
                if again is not None:
                    return again
            except Exception:
                pass
    return result


def windows_desktop_icons(timeout=30.0):   # Cindy 03:50 UTC Dec 17: was 10 s
    """Run the read-only PowerShell helper; returns parsed dump or None."""
    if not IS_WINDOWS:
        return None
    return desktop_icons_finish(desktop_icons_start(), timeout)


def _windows_tray_command(cmd):
    """Cindy 03:27 UTC Dec 17 (faster start): ask the taskbar directly to
    minimize all (419) or undo it (416), instead of starting PowerShell,
    which took about 3 seconds on this PC."""
    try:
        import ctypes
        user32 = ctypes.windll.user32
        tray = user32.FindWindowW("Shell_TrayWnd", None)
        if not tray:
            return False
        # PostMessage (not SendMessage) so we never hold up Explorer, which the
        # icon reader needs right afterward (Cindy 03:43 UTC Dec 17)
        user32.PostMessageW(tray, 0x0111, cmd, 0)      # WM_COMMAND
        return True
    except Exception:
        return False


def windows_minimize_all():
    """Minimize every open window (nothing is closed, nothing is lost)."""
    ok = _windows_tray_command(419) or _windows_shell_call("MinimizeAll")
    time.sleep(0.6)          # let the minimize animations finish before the screenshot
    return ok


def windows_restore_all():
    """Bring back the windows that windows_minimize_all() minimized."""
    return _windows_tray_command(416) or _windows_shell_call("UndoMinimizeALL")


def windows_lock_and_wait(limit=3.0):
    """Cindy 04:27 UTC Dec 17: lock Windows and wait (at most 'limit' seconds)
    until the sign-in screen has taken over the display.  True if locked."""
    try:
        import ctypes
        user32 = ctypes.windll.user32
        if not user32.LockWorkStation():
            return False
        end = time.monotonic() + limit
        while time.monotonic() < end:
            h = user32.OpenInputDesktop(0, False, 0x0100)   # DESKTOP_SWITCHDESKTOP
            if not h:
                break                    # the secure sign-in desktop is showing
            user32.CloseDesktop(h)
            time.sleep(0.05)
        time.sleep(0.3)
        return True
    except Exception:
        return False


def linux_lock_and_wait():
    """Lock the Linux/Ubuntu desktop session using the user's own OS login
    password (GNOME D-Bus ScreenSaver, loginctl, xdg-screensaver, or
    gnome-screensaver-command).  Returns True if a lock command succeeded."""
    import subprocess
    env = os.environ.copy()
    if "DBUS_SESSION_BUS_ADDRESS" not in env:
        try:
            bus = "/run/user/{}/bus".format(os.getuid())
            if os.path.exists(bus):
                env["DBUS_SESSION_BUS_ADDRESS"] = "unix:path=" + bus
        except Exception:
            pass
    cmds = [
        ["dbus-send", "--type=method_call", "--dest=org.gnome.ScreenSaver",
         "/org/gnome/ScreenSaver", "org.gnome.ScreenSaver.Lock"],
        ["loginctl", "lock-session"],
        ["xdg-screensaver", "lock"],
        ["gnome-screensaver-command", "-l"],
    ]
    for cmd in cmds:
        try:
            res = subprocess.run(
                cmd, env=env,
                stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=3,
            )
            if res.returncode == 0:
                time.sleep(0.4)
                return True
        except Exception:
            continue
    return False


def windows_keep_awake(on):
    """While on, tell Windows the display is in use (like a video player), so
    its idle screensaver and display sleep do not start over the game."""
    try:
        import ctypes
        ES_CONTINUOUS, ES_SYSTEM_REQUIRED, ES_DISPLAY_REQUIRED = 0x80000000, 0x1, 0x2
        flags = ES_CONTINUOUS | (ES_SYSTEM_REQUIRED | ES_DISPLAY_REQUIRED if on else 0)
        return bool(ctypes.windll.kernel32.SetThreadExecutionState(ctypes.c_uint(flags)))
    except Exception:
        return False


# Cindy 03:15 UTC Dec 17 (changed 03:26 UTC): "...Locking Screen Now..." shows (no flashing) in the dead time after
# the desktop appears and before the game shows up.  It runs as its own tiny
# process so it stays up while the game is busy getting ready; when the game
# is ready we close its stdin, it disappears at once, and the game starts.
LOCK_FLASH_CODE = r"""
import sys, threading, time, tkinter as tk
done = threading.Event()
def watch():
    try:
        sys.stdin.read()
    except Exception:
        pass
    done.set()
threading.Thread(target=watch, daemon=True).start()
r = tk.Tk(); r.overrideredirect(True)
try: r.attributes("-topmost", True)
except Exception: pass
import os
is_win = sys.platform.startswith("win")
key = "#010203" if is_win else "#000000"
r.configure(bg=key)
if is_win:
    try: r.attributes("-transparentcolor", key)
    except Exception: pass
sw, sh = r.winfo_screenwidth(), r.winfo_screenheight()
size = max(24, sh // 18)
w, h = sw, size * 3
r.geometry("%dx%d+0+%d" % (w, h, (sh - h) // 2))
c = tk.Canvas(r, width=w, height=h, bg=key, highlightthickness=0); c.pack()
f = ("Segoe UI" if is_win else "DejaVu Sans", size, "bold"); t = os.environ.get("ASTEROID_LOCK_TEXT") or "Locking Screen Now..."
items = []
for dx, dy in ((-3,0),(3,0),(0,-3),(0,3),(-2,-2),(2,2),(-2,2),(2,-2)):
    items.append(c.create_text(w//2+dx, h//2+dy, text=t, font=f, fill="#000000"))
items.append(c.create_text(w//2, h//2, text=t, font=f, fill="#ffffff"))
t0 = time.monotonic()
# Cindy 04:10 UTC Dec 17: version B (black background) turns this window into
# a full black screen when the words go away, and keeps it up until the game
# window is ready, so the plain desktop is not left showing.
black = len(sys.argv) > 1 and sys.argv[1] == "black"
try:
    vb = [int(v) for v in sys.argv[2:6]]
except Exception:
    vb = []
if len(vb) != 4:
    vb = [0, 0, sw, sh]
covered = [False]
def check():
    if done.is_set():
        r.destroy(); return
    age = time.monotonic() - t0
    if age > 1.5:                                       # Cindy 03:56 UTC Dec 17: 1-2 s max
        if not black or age > 45.0:
            r.destroy(); return
        if not covered[0]:
            covered[0] = True
            c.delete("all")
            r.configure(bg="#000000", cursor="none")
            c.configure(bg="#000000", width=vb[2], height=vb[3])
            r.geometry("%dx%d%+d%+d" % (vb[2], vb[3], vb[0], vb[1]))
    r.after(40, check)
r.after(40, check)
r.mainloop()
"""


def start_lock_flash(black=False, bounds=None):
    """Start the '...Locking Screen Now...' window (Windows).  With black=True
    it becomes a full black screen over 'bounds' when the words go away."""
    try:
        import subprocess
        exe = sys.executable or "pythonw.exe"
        low = exe.lower()
        if low.endswith("python.exe"):
            alt = exe[:-10] + "pythonw.exe"
            if os.path.exists(alt):
                exe = alt
        flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
        extra = []
        if black:
            extra = ["black"] + [str(int(v)) for v in (bounds or ())]
        env = os.environ.copy()
        env["ASTEROID_LOCK_TEXT"] = _rtl_tk_visual(ui_text("locking"))
        return subprocess.Popen([exe, "-c", LOCK_FLASH_CODE] + extra, stdin=subprocess.PIPE,
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                                creationflags=flags, env=env)
    except Exception:
        return None


def stop_lock_flash(proc, wait=False):
    """Tell the words window to close at once; optionally wait until it is gone."""
    if proc is None:
        return
    try:
        proc.stdin.close()
    except Exception:
        pass
    if wait:
        try:
            proc.wait(0.5)
        except Exception:
            try:
                proc.kill()
            except Exception:
                pass


class ScreenImage:
    """An RGB image held as a bytearray (3 bytes per pixel)."""

    def __init__(self, w, h, data=None):
        self.w, self.h = w, h
        self.px = data if data is not None else bytearray(w * h * 3)

    def get(self, x, y):
        i = (y * self.w + x) * 3
        return self.px[i], self.px[i + 1], self.px[i + 2]

    def set(self, x, y, rgb):
        i = (y * self.w + x) * 3
        self.px[i:i + 3] = bytes(rgb)

    def copy(self):
        return ScreenImage(self.w, self.h, bytearray(self.px))

    def ppm(self):
        return b"P6\n%d %d\n255\n" % (self.w, self.h) + bytes(self.px)


def bgra_to_rgb(raw, w, h):
    rgb = bytearray(w * h * 3)
    rgb[0::3] = raw[2::4]
    rgb[1::3] = raw[1::4]
    rgb[2::3] = raw[0::4]
    return rgb


def windows_screenshot(x, y, w, h):
    """GDI BitBlt of the virtual screen. Read-only."""
    import ctypes
    from ctypes import wintypes
    u = ctypes.WinDLL("user32")
    g = ctypes.WinDLL("gdi32")
    u.GetDC.restype = ctypes.c_void_p
    u.GetDC.argtypes = [ctypes.c_void_p]
    g.CreateCompatibleDC.restype = ctypes.c_void_p
    g.CreateCompatibleDC.argtypes = [ctypes.c_void_p]
    g.CreateCompatibleBitmap.restype = ctypes.c_void_p
    g.CreateCompatibleBitmap.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_int]
    g.SelectObject.restype = ctypes.c_void_p
    g.SelectObject.argtypes = [ctypes.c_void_p, ctypes.c_void_p]
    g.BitBlt.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int,
                         ctypes.c_void_p, ctypes.c_int, ctypes.c_int, wintypes.DWORD]
    g.GetDIBits.argtypes = [ctypes.c_void_p, ctypes.c_void_p, wintypes.UINT, wintypes.UINT,
                            ctypes.c_void_p, ctypes.c_void_p, wintypes.UINT]
    g.DeleteObject.argtypes = [ctypes.c_void_p]
    g.DeleteDC.argtypes = [ctypes.c_void_p]
    u.ReleaseDC.argtypes = [ctypes.c_void_p, ctypes.c_void_p]

    class BIH(ctypes.Structure):
        _fields_ = [("biSize", wintypes.DWORD), ("biWidth", wintypes.LONG),
                    ("biHeight", wintypes.LONG), ("biPlanes", wintypes.WORD),
                    ("biBitCount", wintypes.WORD), ("biCompression", wintypes.DWORD),
                    ("biSizeImage", wintypes.DWORD), ("biXPelsPerMeter", wintypes.LONG),
                    ("biYPelsPerMeter", wintypes.LONG), ("biClrUsed", wintypes.DWORD),
                    ("biClrImportant", wintypes.DWORD)]
    hdc = u.GetDC(None)
    mem = g.CreateCompatibleDC(hdc)
    bmp = g.CreateCompatibleBitmap(hdc, w, h)
    old = g.SelectObject(mem, bmp)
    try:
        g.BitBlt(mem, 0, 0, w, h, hdc, x, y, 0x00CC0020 | 0x40000000)   # SRCCOPY | CAPTUREBLT
        bih = BIH()
        bih.biSize = ctypes.sizeof(BIH)
        bih.biWidth, bih.biHeight = w, -h
        bih.biPlanes, bih.biBitCount = 1, 32
        buf = ctypes.create_string_buffer(w * h * 4)
        g.SelectObject(mem, old)
        if not g.GetDIBits(mem, bmp, 0, h, buf, ctypes.byref(bih), 0):
            return None
        return ScreenImage(w, h, bgra_to_rgb(buf.raw, w, h))
    finally:
        g.DeleteObject(bmp)
        g.DeleteDC(mem)
        u.ReleaseDC(None, hdc)


def gdiplus_load_rgb(path, tw, th):
    """Load an image file with GDI+ scaled to tw x th; returns ScreenImage or None."""
    import ctypes
    from ctypes import wintypes
    try:
        gp = ctypes.WinDLL("gdiplus")
    except OSError:
        return None
    ULONG_PTR = ctypes.c_size_t

    class StartupInput(ctypes.Structure):
        _fields_ = [("GdiplusVersion", wintypes.UINT), ("DebugEventCallback", ctypes.c_void_p),
                    ("SuppressBackgroundThread", wintypes.BOOL),
                    ("SuppressExternalCodecs", wintypes.BOOL)]

    class BitmapData(ctypes.Structure):
        _fields_ = [("Width", wintypes.UINT), ("Height", wintypes.UINT), ("Stride", ctypes.c_int),
                    ("PixelFormat", ctypes.c_int), ("Scan0", ctypes.c_void_p),
                    ("Reserved", ULONG_PTR)]
    token = ULONG_PTR()
    si = StartupInput(1, None, False, False)
    if gp.GdiplusStartup(ctypes.byref(token), ctypes.byref(si), None) != 0:
        return None
    src = ctypes.c_void_p()
    dst = ctypes.c_void_p()
    gfx = ctypes.c_void_p()
    try:
        if gp.GdipCreateBitmapFromFile(ctypes.c_wchar_p(path), ctypes.byref(src)) != 0:
            return None
        gp.GdipCreateBitmapFromScan0.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_int,
                                                 ctypes.c_int, ctypes.c_void_p,
                                                 ctypes.POINTER(ctypes.c_void_p)]
        if gp.GdipCreateBitmapFromScan0(tw, th, 0, 0x26200A, None, ctypes.byref(dst)) != 0:
            return None
        if gp.GdipGetImageGraphicsContext(dst, ctypes.byref(gfx)) != 0:
            return None
        gp.GdipSetInterpolationMode(gfx, 7)       # high quality bicubic
        gp.GdipDrawImageRectI.argtypes = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_int,
                                          ctypes.c_int, ctypes.c_int, ctypes.c_int]
        gp.GdipDrawImageRectI(gfx, src, 0, 0, tw, th)
        gp.GdipDeleteGraphics(gfx)
        gfx = None
        bd = BitmapData()
        rect = (wintypes.INT * 4)(0, 0, tw, th)
        gp.GdipBitmapLockBits.argtypes = [ctypes.c_void_p, ctypes.c_void_p, wintypes.UINT,
                                          ctypes.c_int, ctypes.c_void_p]
        if gp.GdipBitmapLockBits(dst, rect, 1, 0x26200A, ctypes.byref(bd)) != 0:
            return None
        rows = []
        for r in range(th):
            rows.append(ctypes.string_at(bd.Scan0 + r * bd.Stride, tw * 4))
        gp.GdipBitmapUnlockBits(dst, ctypes.byref(bd))
        return ScreenImage(tw, th, bgra_to_rgb(b"".join(rows), tw, th))
    except Exception:
        return None
    finally:
        if gfx:
            gp.GdipDeleteGraphics(gfx)
        if dst:
            gp.GdipDisposeImage(dst)
        if src:
            gp.GdipDisposeImage(src)
        gp.GdiplusShutdown(token)


def wallpaper_settings():
    """(image path or None, style, tile, background rgb) from HKCU. Read-only."""
    import winreg
    path, style, tile, bg = None, "0", "0", (0, 0, 0)
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Control Panel\Desktop") as k:
            for name in ("Wallpaper",):
                try:
                    path = winreg.QueryValueEx(k, name)[0] or None
                except OSError:
                    pass
            for name, default in (("WallpaperStyle", "0"), ("TileWallpaper", "0")):
                try:
                    v = winreg.QueryValueEx(k, name)[0]
                except OSError:
                    v = default
                if name == "WallpaperStyle":
                    style = str(v)
                else:
                    tile = str(v)
    except OSError:
        pass
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Control Panel\Colors") as k:
            bg = tuple(int(v) for v in winreg.QueryValueEx(k, "Background")[0].split()[:3])
    except (OSError, ValueError):
        pass
    if not path or not os.path.isfile(path):
        trans = os.path.join(os.environ.get("APPDATA", ""), "Microsoft", "Windows", "Themes",
                             "TranscodedWallpaper")
        # An empty Wallpaper value means a solid colour background.
        path = trans if (path and os.path.isfile(trans)) else None
    return path, style, tile, bg


def wallpaper_canvas(bounds, monitors):
    """Render the wallpaper as it appears on the virtual screen, or None."""
    path, style, tile, bg = wallpaper_settings()
    vx, vy, vw, vh = bounds
    out = ScreenImage(vw, vh)
    if not path:
        out.px[:] = bytes(bg) * (vw * vh)
        return out
    result = out
    targets = monitors or [(vx, vy, vw, vh)]
    for (mx, my, mw, mh) in targets:
        if tile == "1":
            img = gdiplus_load_rgb(path, 1, 1)
            iw, ih = image_size(path)
            if not iw:
                return None
            img = gdiplus_load_rgb(path, iw, ih)
            if img is None:
                return None
            for y in range(mh):
                for x in range(mw):
                    sx, sy = x % iw, y % ih
                    if 0 <= mx - vx + x < vw and 0 <= my - vy + y < vh:
                        result.set(mx - vx + x, my - vy + y, img.get(sx, sy))
            continue
        iw, ih = image_size(path)
        if not iw:
            return None
        if style == "22":       # span across all monitors
            mx, my, mw, mh = vx, vy, vw, vh
        if style in ("2", "22"):          # stretch
            dw, dh = mw, mh
        elif style == "6":                # fit
            sc = min(mw / iw, mh / ih)
            dw, dh = max(1, int(iw * sc)), max(1, int(ih * sc))
        elif style == "10":               # fill
            sc = max(mw / iw, mh / ih)
            dw, dh = max(1, int(round(iw * sc))), max(1, int(round(ih * sc)))
        else:                             # centre
            dw, dh = iw, ih
        img = gdiplus_load_rgb(path, dw, dh)
        if img is None:
            return None
        ox, oy = mx + (mw - dw) // 2, my + (mh - dh) // 2
        # start with background colour (fit leaves borders)
        for y in range(my, my + mh):
            for x in range(mx, mx + mw):
                if 0 <= x - vx < vw and 0 <= y - vy < vh:
                    result.set(x - vx, y - vy, bg)
        for y in range(max(oy, my), min(oy + dh, my + mh)):
            ty = y - vy
            if not (0 <= ty < vh):
                continue
            x0 = max(ox, mx)
            x1 = min(ox + dw, mx + mw)
            if x1 <= x0:
                continue
            src0 = ((y - oy) * dw + (x0 - ox)) * 3
            dst0 = (ty * vw + (x0 - vx)) * 3
            result.px[dst0:dst0 + (x1 - x0) * 3] = img.px[src0:src0 + (x1 - x0) * 3]
        if style == "22":
            break
    return result


def image_size(path):
    """Image pixel size via GDI+."""
    import ctypes
    from ctypes import wintypes
    try:
        gp = ctypes.WinDLL("gdiplus")
    except OSError:
        return None, None

    class StartupInput(ctypes.Structure):
        _fields_ = [("GdiplusVersion", wintypes.UINT), ("DebugEventCallback", ctypes.c_void_p),
                    ("SuppressBackgroundThread", wintypes.BOOL),
                    ("SuppressExternalCodecs", wintypes.BOOL)]
    token = ctypes.c_size_t()
    si = StartupInput(1, None, False, False)
    if gp.GdiplusStartup(ctypes.byref(token), ctypes.byref(si), None) != 0:
        return None, None
    img = ctypes.c_void_p()
    try:
        if gp.GdipCreateBitmapFromFile(ctypes.c_wchar_p(path), ctypes.byref(img)) != 0:
            return None, None
        w, h = wintypes.UINT(), wintypes.UINT()
        gp.GdipGetImageWidth(img, ctypes.byref(w))
        gp.GdipGetImageHeight(img, ctypes.byref(h))
        return w.value, h.value
    finally:
        if img:
            gp.GdipDisposeImage(img)
        gp.GdiplusShutdown(token)


def shell_icon_rgba(spec):
    """Decode "w,h,base64(BGRA)" from the dump helper -> (w, h, rows of RGBA)."""
    import base64 as b64
    try:
        w, h, data = spec.split(",", 2)
        w, h = int(w), int(h)
        raw = b64.b64decode(data)
        if w <= 0 or h <= 0 or len(raw) < w * h * 4:
            return None
    except (ValueError, AttributeError):
        return None
    # Detect premultiplied vs. straight BGRA: in premultiplied BGRA, every
    # semi-transparent pixel satisfies R, G, B <= A (allowing +/-2 rounding).
    # IShellItemImageFactory commonly returns straight BGRA; unpremultiplying
    # straight pixels blows anti-aliased edges up to bright white/cyan.
    premultiplied = True
    any_alpha = False
    for k in range(w * h):
        b, g, r, a = raw[4 * k:4 * k + 4]
        if a:
            any_alpha = True
        if 0 < a < 255 and (r > a + 2 or g > a + 2 or b > a + 2):
            premultiplied = False
    px = []
    for k in range(w * h):
        b, g, r, a = raw[4 * k:4 * k + 4]
        if premultiplied and 0 < a < 255:
            r, g, b = min(255, r * 255 // a), min(255, g * 255 // a), min(255, b * 255 // a)
        px.append((r, g, b, a))
    if not any_alpha:
        # no alpha channel at all (old-style icon): treat the corner colour as background
        corners = [px[0], px[w - 1], px[(h - 1) * w], px[w * h - 1]]
        if all(c[:3] == corners[0][:3] for c in corners):
            cr, cg, cb = corners[0][:3]
            px = [(r, g, b, 0 if abs(r - cr) + abs(g - cg) + abs(b - cb) <= 24 else 255)
                  for r, g, b, a in px]
        else:
            px = [(r, g, b, 255) for r, g, b, a in px]
    else:
        # icons whose file has no transparency come back fully opaque; if the
        # four corners are the same (near-black) colour, that is its background
        if all(p[3] == 255 for p in px):
            corners = [px[0], px[w - 1], px[(h - 1) * w], px[w * h - 1]]
            if all(c[:3] == corners[0][:3] for c in corners) and sum(corners[0][:3]) < 60:
                px = [(r, g, b, 0 if r + g + b < 60 else 255) for r, g, b, a in px]
    return w, h, px


# Cindy 06:03 UTC Dec 17: saved icon cutouts.  Each finished sprite is kept as a
# PNG in %LOCALAPPDATA%\\DesktopInvaders\\sprite-cache, named by a SHA-256 of
# the icon picture and its cell, so a changed icon gets a new cutout by itself.
SPRITE_CACHE_VERSION = "2"


def _sprite_cache_dir():
    base = os.environ.get("LOCALAPPDATA") or os.path.join(os.path.expanduser("~"), ".cache")
    return os.path.join(base, "DesktopInvaders", "sprite-cache")


def sprite_cache_key(image_spec, cw, ch, ix, link):
    if not image_spec:
        return None
    h = hashlib.sha256()
    h.update(f"{SPRITE_CACHE_VERSION}|{cw}|{ch}|{ix}|{int(bool(link))}|".encode("ascii"))
    h.update(str(image_spec).encode("ascii", "replace"))
    return h.hexdigest()


def sprite_cache_get(key):
    if not key:
        return None
    try:
        with open(os.path.join(_sprite_cache_dir(), key + ".png"), "rb") as fh:
            data = fh.read()
        return data if data[:8] == b"\x89PNG\r\n\x1a\n" else None
    except OSError:
        return None


def sprite_cache_put(key, png):
    if not key or not png:
        return
    try:
        d = _sprite_cache_dir()
        os.makedirs(d, exist_ok=True)
        tmp = os.path.join(d, key + ".tmp")
        with open(tmp, "wb") as fh:
            fh.write(png)
        os.replace(tmp, os.path.join(d, key + ".png"))
    except OSError:
        pass


def compose_icon_sprite(icon, cell_w, cell_h, icon_x, icon_y, link=False):
    """Transparent PNG of cell_w x cell_h with the shell icon placed at
    (icon_x, icon_y); shortcut (.lnk) icons get the small shortcut arrow."""
    cw, ch = cell_w, cell_h
    canvas = bytearray(cw * ch * 4)
    if icon is not None:
        iw, ih, px = icon
        for y in range(ih):
            ty = icon_y + y
            if not (0 <= ty < ch):
                continue
            for x in range(iw):
                tx = icon_x + x
                if not (0 <= tx < cw):
                    continue
                r, g, b, a = px[y * iw + x]
                if a == 0:
                    continue
                o = (ty * cw + tx) * 4
                if a == 255 or canvas[o + 3] == 0:
                    canvas[o:o + 4] = bytes((r, g, b, a))
    if link and icon is not None:
        iw, ih, _ = icon
        size = max(10, iw // 3 + 2)
        ax, ay = icon_x, icon_y + ih - size
        arrow = [   # Windows-style shortcut overlay: white box, blue arrow
            "WWWWWWWWWWWW",
            "WWWWWWWWWWWW",
            "WWWWWWBBBBWW",
            "WWWWWWWBBBWW",
            "WWWWWWBBBBWW",
            "WWWWWBBWBBWW",
            "WWWWBBWWWBWW",
            "WWWBBWWWWWWW",
            "WWBBWWWWWWWW",
            "WWWWWWWWWWWW",
            "WWWWWWWWWWWW",
            "GGGGGGGGGGGG",
        ]
        colours = {"W": (255, 255, 255, 255), "B": (0, 70, 200, 255),
                   "G": (150, 150, 150, 255)}
        for yy in range(size):
            for xx in range(size):
                chx = arrow[yy * 12 // size][xx * 12 // size]
                tx, ty = ax + xx, ay + yy
                if 0 <= tx < cw and 0 <= ty < ch:
                    o = (ty * cw + tx) * 4
                    canvas[o:o + 4] = bytes(colours[chx])
    rows = [bytes(canvas[y * cw * 4:(y + 1) * cw * 4]) for y in range(ch)]
    return png_rgba(cw, ch, rows)


def windows_icon_size():
    """Desktop icon size in pixels (HKCU Bags IconSize, default 48)."""
    if not IS_WINDOWS:
        return 48
    import winreg
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER,
                            r"Software\Microsoft\Windows\Shell\Bags\1\Desktop") as k:
            v = int(winreg.QueryValueEx(k, "IconSize")[0])
            if 16 <= v <= 256:
                return v
    except (OSError, ValueError):
        pass
    return 48


def windows_monitors():
    """Monitor rectangles in screen coordinates."""
    import ctypes
    from ctypes import wintypes
    u = ctypes.WinDLL("user32")
    rects = []
    proc_t = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HMONITOR, wintypes.HDC,
                                ctypes.POINTER(wintypes.RECT), wintypes.LPARAM)

    def cb(hmon, hdc, lprc, data):
        r = lprc.contents
        rects.append((r.left, r.top, r.right - r.left, r.bottom - r.top))
        return True
    try:
        u.EnumDisplayMonitors(None, None, proc_t(cb), 0)
    except Exception:
        pass
    return rects


def _median(vals):
    vals = sorted(vals)
    return vals[len(vals) // 2] if vals else 0


def surround_colour(shot, rect, others):
    """Median colour of pixels in a ring just outside rect (skipping other icons)."""
    x0, y0, x1, y1 = rect
    rs, gs, bs = [], [], []
    ring = 6
    for y in range(max(0, y0 - ring), min(shot.h, y1 + ring), 2):
        for x in range(max(0, x0 - ring), min(shot.w, x1 + ring), 2):
            if x0 <= x < x1 and y0 <= y < y1:
                continue
            if any(a <= x < c and b <= y < d for a, b, c, d in others):
                continue
            r, g, b = shot.get(x, y)
            rs.append(r); gs.append(g); bs.append(b)
    if not rs:
        return None
    return _median(rs), _median(gs), _median(bs)


def erase_icons(shot, rects, wall):
    """Return a copy of shot with each icon rectangle replaced by wallpaper."""
    out = shot.copy()
    for idx, rect in enumerate(rects):
        x0, y0, x1, y1 = rect
        x0, y0 = max(0, x0), max(0, y0)
        x1, y1 = min(shot.w, x1), min(shot.h, y1)
        others = [r for j, r in enumerate(rects) if j != idx]
        fill = None
        use_wall = False
        if wall is not None:
            # Does the rendered wallpaper match the screen around this icon?
            ring = surround_colour(shot, (x0, y0, x1, y1), others)
            if ring is not None:
                wr, wg, wb = wall.get(min(shot.w - 1, max(0, (x0 + x1) // 2)),
                                      min(shot.h - 1, max(0, (y0 + y1) // 2)))
                if abs(wr - ring[0]) + abs(wg - ring[1]) + abs(wb - ring[2]) < 60:
                    use_wall = True
            if not use_wall:
                fill = ring
        else:
            fill = surround_colour(shot, (x0, y0, x1, y1), others)
        if not use_wall and fill is None:
            fill = (0, 0, 0)
        for y in range(y0, y1):
            if use_wall:
                s0 = (y * shot.w + x0) * 3
                out.px[s0:s0 + (x1 - x0) * 3] = wall.px[s0:s0 + (x1 - x0) * 3]
            else:
                fb = bytes(fill)
                s0 = (y * shot.w + x0) * 3
                out.px[s0:s0 + (x1 - x0) * 3] = fb * (x1 - x0)
    return out



OVERLAY_MIN_BLOB = 12          # Cindy 05:02 UTC Dec 17: smallest overlay shape copied (pixels)
OVERLAY_MAX_SHARE = 0.15       # Cindy 05:06 UTC Dec 17: overlay larger than 15% of the icon = not a badge


def add_screen_overlay(png, icon, shot, wall, it, rect, vx, vy, ox, oy, link):
    """Copy overlay badges (e.g. the OneDrive check mark) that Explorer draws on
    top of an icon from the startup screenshot onto the transparent sprite.
    Only pixels where the screenshot differs from the shell icon laid over the
    wallpaper, inside the icon area (never the label), are copied.  Shortcut
    (.lnk) icons keep the drawn shortcut arrow instead."""
    if link or png is None or icon is None or shot is None or wall is None:
        return png
    try:
        iw, ih, px = icon
        sx = int(it["x"] + ox - vx)
        sy = int(it["y"] + oy - vy)
        x0, y0 = rect[0], rect[1]
        cw = rect[2] - rect[0]
        ix = (cw - iw) // 2
        iy = 2
        best = None
        for dy in range(-2, 12):
            tot = 0
            for y in range(0, ih, 2):
                for x in range(0, iw, 2):
                    r, g, b, a = px[y * iw + x]
                    X, Y = sx + x, sy + dy + y
                    if not (0 <= X < shot.w and 0 <= Y < shot.h):
                        tot += 300
                        continue
                    wr, wg, wb = wall.get(X, Y)
                    er = (r * a + wr * (255 - a)) // 255
                    eg = (g * a + wg * (255 - a)) // 255
                    eb = (b * a + wb * (255 - a)) // 255
                    sr, sg, sb = shot.get(X, Y)
                    tot += abs(sr - er) + abs(sg - eg) + abs(sb - eb)
            if best is None or tot < best[0]:
                best = (tot, dy)
        dy = best[1]
        img = _png_read_rgba(png)
        if img is None:
            return png
        cw2, ch2, canvas = img
        changed = 0
        cand = {}
        keep = []
        # Cindy 18:31 UTC Dec 16: copy nothing below the icon picture; the rows under it
        # picked up a white bar from the label area (Research folder).
        for y in range(-4, ih):
            for x in range(-12, iw + 4):
                X, Y = sx + x, sy + dy + y
                if not (0 <= X < shot.w and 0 <= Y < shot.h):
                    continue
                if 0 <= x < iw and 0 <= y < ih:
                    r, g, b, a = px[y * iw + x]
                else:
                    r, g, b, a = 0, 0, 0, 0
                wr, wg, wb = wall.get(X, Y)
                er = (r * a + wr * (255 - a)) // 255
                eg = (g * a + wg * (255 - a)) // 255
                eb = (b * a + wb * (255 - a)) // 255
                sr, sg, sb = shot.get(X, Y)
                if abs(sr - er) + abs(sg - eg) + abs(sb - eb) <= 60:
                    continue
                inside = 0 <= x < iw and 0 <= y < ih
                # Cindy 05:02 UTC Dec 17: stricter test outside the icon picture, where only
                # background should be (busy Bing wallpaper left specks on Research in B)
                if abs(sr - wr) + abs(sg - wg) + abs(sb - wb) <= (40 if inside else 90):
                    continue          # background showing: not an overlay
                tx, ty = ix + x, iy + y
                if 0 <= tx < cw2 and 0 <= ty < ch2:
                    cand[(tx, ty)] = (sr, sg, sb)
        # Cindy 05:02 UTC Dec 17: keep only solid overlay shapes (connected groups of at
        # least OVERLAY_MIN_BLOB pixels); lone specks of wallpaper are dropped.
        seen = set()
        for start in list(cand):
            if start in seen:
                continue
            group, stack = [], [start]
            seen.add(start)
            while stack:
                q = stack.pop()
                group.append(q)
                qx, qy = q
                for ddx in (-1, 0, 1):
                    for ddy in (-1, 0, 1):
                        nb = (qx + ddx, qy + ddy)
                        if nb in cand and nb not in seen:
                            seen.add(nb)
                            stack.append(nb)
            if len(group) < OVERLAY_MIN_BLOB:
                continue
            keep.extend(group)
        # Cindy 05:06 UTC Dec 17: a badge is small.  When the screen differs from the
        # shell picture over a big area, Explorer is drawing a different picture
        # (e.g. a folder preview of its contents); copying it doubled the icon
        # (OpenOffice on the NucBox).  Then the shell picture is kept alone.
        if len(keep) > OVERLAY_MAX_SHARE * iw * ih:
            return png
        for (tx, ty) in keep:
            sr, sg, sb = cand[(tx, ty)]
            o = (ty * cw2 + tx) * 4
            canvas[o:o + 4] = bytes((sr, sg, sb, 255))
            changed += 1
        if not changed:
            return png
        rows = [bytes(canvas[y * cw2 * 4:(y + 1) * cw2 * 4]) for y in range(ch2)]
        return png_rgba(cw2, ch2, rows)
    except Exception:
        return png


def _png_read_rgba(png):
    """Decode our own 8-bit RGBA PNG -> (w, h, bytearray RGBA)."""
    import zlib, struct
    if png[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    pos = 8
    w = h = None
    idat = b""
    while pos < len(png):
        n = struct.unpack(">I", png[pos:pos + 4])[0]
        tag = png[pos + 4:pos + 8]
        data = png[pos + 8:pos + 8 + n]
        if tag == b"IHDR":
            w, h, depth, ctype = struct.unpack(">IIBB", data[:10])
            if depth != 8 or ctype != 6:
                return None
        elif tag == b"IDAT":
            idat += data
        pos += 12 + n
    raw = zlib.decompress(idat)
    stride = w * 4
    out = bytearray(w * h * 4)
    prev = bytearray(stride)
    p = 0
    for y in range(h):
        f = raw[p]
        line = bytearray(raw[p + 1:p + 1 + stride])
        p += 1 + stride
        for i in range(stride):
            a = line[i - 4] if i >= 4 else 0
            b = prev[i]
            c = prev[i - 4] if i >= 4 else 0
            if f == 1:
                line[i] = (line[i] + a) & 255
            elif f == 2:
                line[i] = (line[i] + b) & 255
            elif f == 3:
                line[i] = (line[i] + (a + b) // 2) & 255
            elif f == 4:
                pp = a + b - c
                pa, pb, pc = abs(pp - a), abs(pp - b), abs(pp - c)
                pr = a if (pa <= pb and pa <= pc) else (b if pb <= pc else c)
                line[i] = (line[i] + pr) & 255
        out[y * stride:(y + 1) * stride] = line
        prev = line
    return w, h, out


def sprite_ppm_alpha(shot, clean, rect, tol=40):
    """Crop of the icon from the screenshot; pixels equal to the cleaned
    background become transparent.  Returns PPM (P6) bytes with alpha via a
    Tk-friendly approach: returns (ppm bytes, mask rows) -> we encode PNG."""
    x0, y0, x1, y1 = rect
    w, h = x1 - x0, y1 - y0
    rows = []
    for y in range(y0, y1):
        row = bytearray()
        for x in range(x0, x1):
            r, g, b = shot.get(x, y)
            cr, cg, cb = clean.get(x, y)
            a = 0 if abs(r - cr) + abs(g - cg) + abs(b - cb) <= tol else 255
            row += bytes((r, g, b, a))
        rows.append(bytes(row))
    return png_rgba(w, h, rows)


def png_rgba(w, h, rows):
    import zlib
    import struct

    def chunk(tag, data):
        return (struct.pack(">I", len(data)) + tag + data +
                struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))
    raw = b"".join(b"\x00" + r for r in rows)
    return (b"\x89PNG\r\n\x1a\n" +
            chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0)) +
            chunk(b"IDAT", zlib.compress(raw, 6)) + chunk(b"IEND", b""))


def contrast_colour(img):
    """Cindy 19:44 UTC Dec 17: white on dark backgrounds, magenta on light ones."""
    rs, gs, bs = [], [], []
    step = max(1, (img.w * img.h) // 20000)
    px = img.px
    for i in range(0, img.w * img.h, step):
        rs.append(px[i * 3]); gs.append(px[i * 3 + 1]); bs.append(px[i * 3 + 2])
    r, g, b = _median(rs), _median(gs), _median(bs)
    lum = 0.299 * r + 0.587 * g + 0.114 * b
    return "#ffffff" if lum < 140 else "#000000"


def text_contrast_colour(vessel_col):
    """Cindy 19:51 UTC Dec 17: white lettering on dark backgrounds, bright yellow on light ones."""
    return "#ffffff" if vessel_col == "#ffffff" else "#ffd800"


def _srgb_rel_lum(r, g, b):
    def lin(c):
        v = c / 255.0
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def clock_contrast_colour(img, rect=None):
    """Cindy 19:25 UTC Dec 17: pick black (#000000), white (#ffffff), or gray
    (#808080) with the highest 10th-percentile WCAG contrast ratio across the
    underlying screen background pixels behind the bottom clock strip."""
    if img is None or img.w <= 0 or img.h <= 0:
        return TEXT_COLOR
    if rect is None:
        x0, y0, x1, y1 = 0, int(img.h * 0.85), img.w, img.h
    else:
        x0 = max(0, min(img.w - 1, int(rect[0])))
        y0 = max(0, min(img.h - 1, int(rect[1])))
        x1 = max(x0 + 1, min(img.w, int(rect[2])))
        y1 = max(y0 + 1, min(img.h, int(rect[3])))
    rw, rh = x1 - x0, y1 - y0
    stride = max(1, int(math.sqrt(max(1, (rw * rh) / 4000.0))))
    px = img.px
    w = img.w
    lums = []
    for y in range(y0, y1, stride):
        row = y * w
        for x in range(x0, x1, stride):
            idx = (row + x) * 3
            lums.append(_srgb_rel_lum(px[idx], px[idx + 1], px[idx + 2]))
    if not lums:
        return TEXT_COLOR
    candidates = (
        ("#000000", _srgb_rel_lum(0, 0, 0)),
        ("#ffffff", _srgb_rel_lum(255, 255, 255)),
        ("#808080", _srgb_rel_lum(128, 128, 128)),
    )
    best_col, best_score = "#ffffff", -1.0
    p10_idx = max(0, int(len(lums) * 0.10))
    for col, clum in candidates:
        ratios = sorted(
            ((clum + 0.05) / (bl + 0.05) if clum >= bl else (bl + 0.05) / (clum + 0.05))
            for bl in lums
        )
        score = ratios[p10_idx]
        if score > best_score:
            best_score = score
            best_col = col
    return "#ffd800" if best_col == "#000000" else best_col



def hud_contrast_colour(img, rect):
    """Cindy 23:09 UTC Dec 17: on Version A, pick black (#000000) or white
    (#ffffff) with the higher WCAG contrast against the clean wallpaper right
    behind a specific top-row HUD label (e.g. bright sky behind the center
    countdown timer)."""
    if img is None or img.w <= 0 or img.h <= 0:
        return TEXT_COLOR
    x0 = max(0, min(img.w - 1, int(rect[0])))
    y0 = max(0, min(img.h - 1, int(rect[1])))
    x1 = max(x0 + 1, min(img.w, int(rect[2])))
    y1 = max(y0 + 1, min(img.h, int(rect[3])))
    rw, rh = x1 - x0, y1 - y0
    stride = max(1, int(math.sqrt(max(1, (rw * rh) / 2000.0))))
    px = img.px
    w = img.w
    lums = []
    for y in range(y0, y1, stride):
        row = y * w
        for x in range(x0, x1, stride):
            idx = (row + x) * 3
            lums.append(_srgb_rel_lum(px[idx], px[idx + 1], px[idx + 2]))
    if not lums:
        return TEXT_COLOR
    lums.sort()
    med_lum = lums[len(lums) // 2]
    c_black = (med_lum + 0.05) / 0.05
    c_white = 1.05 / (med_lum + 0.05)
    return "#000000" if c_black >= c_white else "#ffffff"

class Pool:
    """Reusable canvas items (bullets / debris) - no per-frame create/delete."""

    def __init__(self, canvas, cap, factory):
        self.c = canvas
        self.cap = cap
        self.factory = factory
        self.free = []
        self.live = []
        self.created = 0

    def take(self):
        if len(self.live) >= self.cap:
            return None
        if self.free:
            item = self.free.pop()
        else:
            item = self.factory()
            self.created += 1
        self.c.itemconfigure(item, state="normal")
        return item

    def release(self, item):
        self.c.itemconfigure(item, state="hidden")
        self.free.append(item)

    def clear(self):
        for rec in self.live:
            self.release(rec[0])
        self.live = []


class Icon:
    def __init__(self, label, kind, x, y):
        self.label, self.kind = label, kind
        self.home = (x, y)
        self.x, self.y = x, y
        self.vx = self.vy = 0.0
        self.alive = True
        self.tag = None
        self.pilot = None          # dot item / penguin tag
        self.mode = "green"
        self.mode_t = 0.0
        self.heading = 0.0
        self.speed = 0.0
        self.target_wall = None
        self.slot = None
        self.sheltered = None
        self.shot_t = 0.0
        self.blink = False
        self.bob_y = 0.0
        self.shove_t = 0.0
        self.bump_until = 0.0
        self.rescue_t = 0.0


class Saucer:
    def __init__(self, small, x, y, vx, vy):
        self.small = small
        self.scale = 0.65 if small else 1.3
        self.r = 20 * self.scale
        self.x, self.y, self.vx, self.vy = x, y, vx, vy
        self.turn_t = 0.0
        self.shot_t = 0.0
        self.leave_t = 0.0
        self.leaving = False
        self.tag = None


class Brick:
    def __init__(self, x, y, w, h, material, hits):
        self.x, self.y, self.w, self.h = x, y, w, h
        self.material = material
        self.hits = hits
        self.alive = True
        self.items = []
        self.leak = 0.0            # sand: 0 = solid, grows to 1 = gone
        self.dashed = False        # dashed/open brick: leaks like sand, scores nothing
        self.leak_acc = 0.0


class Wall:
    def __init__(self, x, y, trap):
        self.x, self.y = x, y            # top-left of the shelter
        self.trap = trap
        self.bricks = []
        self.complete = False
        self.occupants = []
        self.end_t = 0.0
        self.collapse_t = None
        self.joke_t = 0.0
        self.joke = None
        self.tag = None
        self.bw, self.bh = 30, 14
        self.cols, self.rows = 7, 6
        self.zone = (x + self.bw, y + self.bh, x + self.bw * (self.cols - 1),
                     y + self.bh * self.rows)

    def slots(self):
        x0, y0, x1, y1 = self.zone
        cy = (y0 + y1) / 2.0 + 2
        cx = (x0 + x1) / 2.0
        return [(cx - 48, cy), (cx, cy), (cx + 48, cy)]

    def free_slot(self):
        taken = {ic.slot for ic in self.occupants}
        for i, s in enumerate(self.slots()):
            if i not in taken:
                return i
        return None

    def standing(self):
        return self.complete and any(b.alive for b in self.bricks)


# --------------------------------------------------------------------------
# The screensaver
# --------------------------------------------------------------------------
class DesktopInvaders:
    def __init__(self, tk, args, check_password, theme):
        self.tk = tk
        self.args = args
        self.check_password = check_password
        self.theme = theme
        self.demo = args.demo
        self.win_api = None
        self.unlocked = False
        self.lock_windows = False
        self.windows_mode = bool(getattr(args, "windows_mode", False))
        self.failed_attempts = 0
        self.locked_until = 0.0
        self._keepalive_id = None
        self._tick_id = None
        self._grab_active = False
        self.frame_ms = max(10, int(1000 / max(5, args.fps)))
        self.bg_photo = None
        self._linux_live_bg_win = None
        self._linux_live_bg_item = None
        self._linux_live_bg_next_t = 0.0
        if IS_WINDOWS:
            try:
                self.win_api = WindowsAPI()
            except Exception:
                self.win_api = None

        self.root = tk.Tk()
        self.root.withdraw()
        self.root.title(APP_NAME)
        if self.demo:
            dw, dh = args.demo_size
            self.bounds = (60, 40, dw, dh)
        else:
            self.bounds = self.screen_bounds()
        x, y, w, h = self.bounds
        self.W, self.H = w, h
        # Primary monitor rectangle in canvas coordinates (HUD and box go there).
        if self.win_api and not self.demo:
            pw, ph = self.win_api.primary_size()
            self.prim = (-x, -y, pw, ph)
        else:
            self.prim = (0, 0, w, h)
        self.colorkey = False          # Windows now uses an opaque pre-start screenshot
        self.real_icons = None         # Windows: real desktop icons with sprites
        self.linux_bag_sprites = []    # Linux: extra software-bag icons released at panic
        self._linux_bag_queue = []     # staggered release queue after panic
        self._linux_bag_next_t = 0.0
        self._linux_bag_end_t = 0.0
        self._linux_bag_last_pos = None
        self._linux_bag_emitted = 0
        self.asteroids_spots = []      # Asteroids shortcut spots that become saucers
        self.win_shot = None
        self.fg = WHITE                # contrast colour for lines, ships, bullets
        self._minimized_all = False
        self._lock_flash = None
        self._icon_prefetch = None     # Cindy 03:43 UTC Dec 17: background icon read removed
        self._icon_proc = None
        self._icons_pending = False    # Cindy 04:20 UTC Dec 17: B adds its icons after the start
        self._icons_ready = False
        self._icon_thread = None
        self._lock_flash_shown = False
        if IS_WINDOWS and not self.demo:
            # Cindy 04:05 UTC Dec 17: start reading the icons first, in its own
            # process, so it runs alongside the minimize, screenshot and wallpaper.
            self._icon_proc = desktop_icons_start()
            # Cindy 03:04 UTC Dec 17: show just the desktop while the game runs
            self._minimized_all = windows_minimize_all()
            windows_keep_awake(True)   # Cindy 03:04 UTC Dec 17: no Transparent Screen Lock over the game
            self._prepare_windows_scene()
            if self._icons_pending and self._lock_flash is not None:
                # Cindy 04:20 UTC Dec 17: B is ready at once, so let the words
                # finish their 1.5 s (icons are read meanwhile), then the game.
                try:
                    self._lock_flash.wait(2.5)
                except Exception:
                    stop_lock_flash(self._lock_flash, wait=True)
                self._lock_flash = None
                self._lock_flash_shown = True
        elif IS_LINUX:
            if not self.demo:
                self._lock_flash = start_lock_flash(
                    black=(self.args.background == "black"), bounds=self.bounds)
                self._lock_flash_shown = True
            self._prepare_linux_scene()
            if self._lock_flash is not None:
                try:
                    self._lock_flash.wait(1.6)
                except Exception:
                    pass
                stop_lock_flash(self._lock_flash, wait=False)
                self._lock_flash = None
        self._build_windows()
        self._build_box()
        self._bind_keys()
        self._global_input_setup()
        self.particles = Pool(self.canvas, 260, lambda: self.canvas.create_line(
            0, 0, 0, 0, fill=DRAW_COLOR, width=1.5, state="hidden", tags=("fx",)))
        self.bullets = Pool(self.canvas, 90, lambda: self.canvas.create_oval(
            0, 0, 0, 0, outline=DRAW_COLOR, fill=DRAW_COLOR, state="hidden", tags=("fx",)))
        self.hud_items = {}
        self.hud_text = {}
        self.hud_csize = {}
        self.side_clock_items = {}
        self.side_clock_state = None
        self.score_ufo = 0
        self.score_def = 0
        self.input_state = None
        self.pointer_base = None
        self.pending = ""
        self.gameover_items = []
        self.board_items = []
        self.banner_items = []
        self.banner_until = 0.0
        self.labels = []          # (item, until) small Tk text popups
        self.craters = []
        self.icons = []
        self.saucers = []
        self.walls = []
        self.ship = None
        self.builder = None
        if self._icons_pending:
            self.desktop_items = []    # icons arrive shortly; no stand-ins meanwhile
        else:
            self.desktop_items = None if self.real_icons else self._find_icons()
        self.stats = {"frames": 0, "kills": 0, "saucers_shot": 0, "rounds": 0}

    # ---- logging --------------------------------------------------------
    def log(self, msg):
        if self.args.log:
            print(f"[dinv {time.strftime('%H:%M:%S', time.gmtime())} UTC] {msg}", file=sys.stderr, flush=True)

    # ---- geometry & windows ------------------------------------------------
    def screen_bounds(self):
        if self.win_api:
            b = self.win_api.virtual_screen()
            if b:
                return b
        return 0, 0, self.root.winfo_screenwidth(), self.root.winfo_screenheight()

    @staticmethod
    def geometry_string(x, y, w, h):
        return f"{w}x{h}+{x}+{y}"

    def _set_alpha(self, window, value):
        try:
            window.attributes("-alpha", value)
        except self.tk.TclError:
            pass

    def _take_snapshot(self):
        """Linux: picture of the desktop as it is right now (memory only)."""
        if not IS_LINUX or self.args.no_snapshot:
            return None
        x, y, w, h = self.bounds
        try:
            ppm = x11_snapshot(x, y, w, h)
        except Exception:
            ppm = None
        if ppm:
            try:
                return self.tk.PhotoImage(master=self.root, data=ppm, format="ppm")
            except self.tk.TclError:
                fd, path = tempfile.mkstemp(prefix="dinv-", suffix=".ppm")
                try:
                    with os.fdopen(fd, "wb") as fh:
                        fh.write(ppm)
                    return self.tk.PhotoImage(master=self.root, file=path)
                except Exception:
                    return None
                finally:
                    try:
                        os.unlink(path)
                    except OSError:
                        pass
        if not self.demo:
            path = external_snapshot()
            if path:
                try:
                    img = self.tk.PhotoImage(master=self.root, file=path)
                    if img.width() == w and img.height() == h:
                        return img
                except Exception:
                    pass
                finally:
                    try:
                        os.unlink(path)
                    except OSError:
                        pass
        return None

    def _build_windows(self):
        tk = self.tk
        root = self.root
        x, y, w, h = self.bounds
        geo = self.geometry_string(x, y, w, h)
        if self.colorkey:
            # Back window: nearly invisible tint that catches clicks (like the
            # original lock).  Front window: colour-keyed, so only the white
            # game lines are drawn and the live desktop shows everywhere else.
            root.overrideredirect(True)
            root.geometry(geo)
            root.configure(bg="#000000", cursor="arrow")
            root.attributes("-topmost", True)
            root.protocol("WM_DELETE_WINDOW", lambda: None)
            root.deiconify()
            root.update()
            self._set_alpha(root, self.args.opacity)
            self.game = tk.Toplevel(root)
            self.game.overrideredirect(True)
            self.game.geometry(geo)
            self.game.configure(bg=KEY)
            self.game.attributes("-topmost", True)
            try:
                self.game.attributes("-transparentcolor", KEY)
            except tk.TclError:
                self._set_alpha(self.game, 0.7)
            self.game.protocol("WM_DELETE_WINDOW", lambda: None)
            self.canvas = tk.Canvas(self.game, width=w, height=h, bg=KEY,
                                    highlightthickness=0, bd=0, cursor="arrow")
            self.canvas.pack(fill="both", expand=True)
            self.game.update()
            if self.win_api:
                for win in (root, self.game):
                    try:
                        self.win_api.hide_from_taskbar_style(int(win.wm_frame(), 16))
                    except Exception:
                        pass
            return
        # Single window (Linux, or demo anywhere)
        self.game = root
        if IS_LINUX and self.args.background == "black":
            snap = None
        elif IS_LINUX and self._linux_live_bg_win is not None:
            snap = self._capture_linux_live_bg_frame(w, h)
        else:
            snap = self._take_snapshot()
        if self.win_shot is not None and not self.demo:
            try:
                snap = self.tk.PhotoImage(master=self.root, data=self.win_shot.ppm(), format="ppm")
            except self.tk.TclError:
                snap = None
        if self.demo:
            root.title(APP_NAME + " (demo - any input shows GAME OVER)")
            root.resizable(False, False)
        else:
            root.overrideredirect(True)
            try:
                root.attributes("-topmost", True)
            except tk.TclError:
                pass
        root.geometry(geo)
        root.configure(bg="#000000", cursor="arrow")
        root.protocol("WM_DELETE_WINDOW", (lambda: None) if not self.demo else self._demo_close)
        self.canvas = tk.Canvas(root, width=w, height=h, bg="#05050a",
                                highlightthickness=0, bd=0, cursor="arrow")
        self.canvas.pack(fill="both", expand=True)
        if snap is not None:
            self.bg_photo = snap
            self._linux_live_bg_item = self.canvas.create_image(0, 0, anchor="nw", image=snap, tags=("bg",))
            self.log("backdrop: desktop snapshot")
        else:
            self.log("backdrop: none (dimmed see-through)" if not self.demo else "backdrop: dark")
        root.deiconify()
        root.update()
        if snap is None and not self.demo:
            self.canvas.configure(bg="#000000")
            if not IS_WINDOWS and self.args.background != "black" and self._linux_live_bg_win is None:
                self._set_alpha(root, self.args.fallback_alpha)

    def _demo_close(self):
        self.trigger_input("")

    # ---- password box (from transparent_screen_lock.py) -----------------------
    def _build_box(self):
        tk = self.tk
        self.box = tk.Toplevel(self.root)
        self.box.withdraw()
        self.box.overrideredirect(True)
        self.box.configure(bg="#1e1e1e", highlightthickness=1, highlightbackground="#888888")
        try:
            self.box.attributes("-topmost", True)
        except tk.TclError:
            pass
        self._set_alpha(self.box, self.args.box_opacity)
        self.box.protocol("WM_DELETE_WINDOW", lambda: None)
        frame = tk.Frame(self.box, bg="#1e1e1e", padx=18, pady=14)
        frame.pack()
        tk.Label(frame, text="Screen locked", fg="#ffffff", bg="#1e1e1e",
                 font=("TkDefaultFont", 12, "bold")).pack(pady=(0, 8))
        self.entry = tk.Entry(frame, show="\u2022", width=24, font=("TkDefaultFont", 12),
                              bg="#2d2d2d", fg="#ffffff", insertbackground="#ffffff",
                              relief="flat")
        self.entry.pack(ipady=4)
        self.status = tk.Label(frame, text="Type your password and press Enter",
                               fg="#bbbbbb", bg="#1e1e1e")
        self.status.pack(pady=(8, 0))
        self.entry.bind("<Return>", self._on_submit)
        self.entry.bind("<KP_Enter>", self._on_submit)
        self.box_visible = False
        self.box_x = self.box_y = 0

    def show_box(self):
        self.box.update_idletasks()
        bw, bh = self.box.winfo_reqwidth(), self.box.winfo_reqheight()
        x, y = self.bounds[0], self.bounds[1]
        px, py, pw, ph = self.prim
        bx = int(x + px + (pw - bw) / 2)
        by = int(y + py + (ph - bh) / 2 + ph * 0.08)
        self.box_x, self.box_y = bx, by
        self.box.geometry(self.geometry_string(bx, by, bw, bh))
        self.box.deiconify()
        self.box.update()
        self._set_alpha(self.box, self.args.box_opacity)
        self.box_visible = True
        try:
            self.box.lift()
            self.box.attributes("-topmost", True)
            self.entry.focus_force()
        except self.tk.TclError:
            pass

    def hide_box(self):
        self.box_visible = False
        try:
            self.entry.delete(0, "end")
            self.box.withdraw()
            self.game.focus_force()
        except self.tk.TclError:
            pass

    # ---- input: anything at all => GAME OVER, then the password box ------------
    def _bind_keys(self):
        root = self.root
        for seq in ("<Alt-F4>", "<Escape>", "<Alt-Escape>", "<Control-Escape>",
                    "<Super_L>", "<Super_R>", "<Alt-Tab>"):
            root.bind_all(seq, self._swallow)
        root.bind_all("<Key>", self._on_key, add="+")
        root.bind_all("<Button>", self._on_click, add="+")
        root.bind_all("<Button-1>", self._on_click, add="+")
        root.bind_all("<Button-2>", self._on_click, add="+")
        root.bind_all("<Button-3>", self._on_click, add="+")
        root.bind_all("<Motion>", self._on_motion, add="+")

    def _swallow(self, event=None):
        self._on_key(event)
        return "break"

    def _on_key(self, event=None):
        if self.unlocked:
            return None
        # Cindy 18:02 UTC Dec 16: any key press quits the screensaver
        if time.monotonic() >= getattr(self, "_gin_ready_t", 0.0):
            self.input_quit("key")
        return None
        ch = getattr(event, "char", "") if event is not None else ""
        if self.input_state is None:
            self.trigger_input(ch)
        elif self.input_state == "gameover":
            if ch and ch.isprintable():
                self.pending += ch
        elif self.input_state == "prompt":
            self.prompt_deadline = time.monotonic() + self.args.prompt_timeout
        return None

    def _on_click(self, event=None):
        # Cindy 18:02 UTC Dec 16: any mouse click quits the screensaver and locks Windows (Cindy 18:32 UTC Dec 16)
        if self.unlocked or self.input_state == "locking":
            return
        if time.monotonic() >= getattr(self, "_gin_ready_t", 0.0):
            self.input_quit("click")
        return
        if self.windows_mode and IS_WINDOWS and not self.demo:
            self.click_exit_lock()
            return
        if self.input_state is None:
            self.trigger_input("")

    def click_exit_lock(self):
        self.input_state = "locking"
        self.save_on_exit()
        self.lock_windows = True
        self.start_watcher = True
        self.log("STATE click -> save scores, exit, lock Windows")
        try:
            self.root.quit()
        except self.tk.TclError:
            pass

    def save_on_exit(self):
        """Bank the current round's scores unless they were already banked."""
        if self.phase == "play":
            self.record_scores()
        elif self.phase == "ufowin":
            self.record_scores()

    # ---- Cindy 18:02 UTC Dec 16: quit on ANY mouse click (left/right/middle) or ANY key ----
    QUIT_VKS = (0x01, 0x02, 0x04) + tuple(range(0x08, 0xFF))

    def _global_input_setup(self):
        """Windows: poll GetAsyncKeyState so clicks/keys quit even when the
        screensaver window is not focused. Clears the 'pressed since last call' bit."""
        self._gin_user32 = None
        if IS_WINDOWS:
            try:
                import ctypes
                u = ctypes.windll.user32
                for vk in self.QUIT_VKS:
                    u.GetAsyncKeyState(vk)
                self._gin_user32 = u
            except Exception:
                self._gin_user32 = None
        self._gin_ready_t = time.monotonic() + 0.5   # ignore the launching click/key

    def _global_input_quit(self):
        u = getattr(self, "_gin_user32", None)
        if u is None or self.unlocked:
            return False
        hit = False
        for vk in self.QUIT_VKS:
            st = u.GetAsyncKeyState(vk)
            if (st & 0x0001) or (st & 0x8000):
                hit = True
        if hit and time.monotonic() >= self._gin_ready_t and self.input_state != "locking":
            self.input_quit("global click/key")
            return True
        return False

    def input_quit(self, why):
        """Close the screensaver cleanly with scores saved, then lock Windows.
        Cindy 18:32 UTC Dec 16: a click or key press must ALWAYS lock the screen."""
        if self.input_state == "locking":
            return
        self.input_state = "locking"
        self.save_on_exit()
        self.lock_windows = True
        self.start_watcher = False
        self.log(f"STATE {why} -> save scores, quit screensaver")
        try:
            self.root.quit()
        except self.tk.TclError:
            pass

    def _on_motion(self, event=None):
        # Cindy, Dec 16: moving the mouse must not end the game; only a click
        # (any button) or a keypress does.
        return

    def _pointer_check(self, px, py):
        if self.demo:
            x, y, w, h = self.root.winfo_rootx(), self.root.winfo_rooty(), self.W, self.H
            if not (x <= px < x + w and y <= py < y + h):
                self.pointer_base = None
                return
        if self.pointer_base is None:
            self.pointer_base = (px, py)
            return
        bx, by = self.pointer_base
        if abs(px - bx) + abs(py - by) > self.args.move_threshold:
            self.trigger_input("")

    def trigger_input(self, ch):
        if self.input_state is not None or self.unlocked:
            return
        self.input_state = "gameover"
        self.pending = ch if (ch and ch.isprintable()) else ""
        now = time.monotonic()
        self.gameover_until = now + 1.6
        px, py, pw, ph = self.prim
        self._clear_items(self.gameover_items)
        size = max(36, int(ph / 11))
        # Cindy 05:37 UTC Dec 17: the round number on every round's banner
        self.gameover_items = vtext(self.canvas, f"ROUND {self.round_no()} OVER", px + pw / 2,
                                    py + ph * 0.30, size, width=3, tags=("over",))
        self.gameover_items = self._box_behind(self.gameover_items, pad_x=24, pad_y=14, tag="over") + self.gameover_items
        self.log("STATE gameover (input)")

    def show_prompt(self):
        self.input_state = "prompt"
        self.show_box()
        now = time.monotonic()
        self.prompt_deadline = now + self.args.prompt_timeout
        self.entry.delete(0, "end")
        if now < self.locked_until:
            self.status.configure(text=f"Please wait {int(self.locked_until - now) + 1} s",
                                  fg="#ffcc66")
        else:
            self.status.configure(text="Type your password and press Enter", fg="#bbbbbb")
            if self.pending:
                self.entry.insert("end", self.pending)
        self.pending = ""
        self.log("STATE prompt")

    def back_to_game(self, why):
        self.hide_box()
        self._clear_items(self.gameover_items)
        self.input_state = None
        self.pointer_base = None
        self.last = time.monotonic()
        self.log(f"STATE game ({why})")

    def _on_submit(self, event=None):
        if self.unlocked or self.input_state != "prompt":
            return "break"
        now = time.monotonic()
        if now < self.locked_until:
            self.status.configure(text=f"Please wait {int(self.locked_until - now) + 1} s",
                                  fg="#ffcc66")
            self.entry.delete(0, "end")
            return "break"
        typed = self.entry.get()
        self.entry.delete(0, "end")
        if self.check_password(typed):
            self.log("STATE unlocked")
            self.unlock()
            return "break"
        self.failed_attempts += 1
        msg = "Wrong password"
        if self.failed_attempts >= MAX_ATTEMPTS_BEFORE_DELAY:
            delay = min(30, 5 * (self.failed_attempts - MAX_ATTEMPTS_BEFORE_DELAY + 1))
            self.locked_until = time.monotonic() + delay
            msg = f"Wrong password - wait {delay} s"
        self.status.configure(text=msg, fg="#ff6666")
        self.log("wrong password")
        self._shake()
        self.input_state = "wrong"
        self.root.after(1400, lambda: self.back_to_game("wrong password"))
        return "break"

    def _shake(self, step=0):
        offsets = (-12, 12, -9, 9, -5, 5, 0)
        if step >= len(offsets) or self.unlocked or not self.box_visible:
            return
        try:
            bw, bh = self.box.winfo_width(), self.box.winfo_height()
            self.box.geometry(self.geometry_string(self.box_x + offsets[step],
                                                   self.box_y, bw, bh))
        except self.tk.TclError:
            return
        self.root.after(35, self._shake, step + 1)

    # ---- grab / keepalive ----------------------------------------------------
    def _try_grab(self):
        if self.demo or self.args.no_grab or self._grab_active:
            return
        try:
            self.root.grab_set_global()
            self._grab_active = True
        except self.tk.TclError:
            self._grab_active = False

    def _keepalive(self):
        if self.unlocked:
            return
        try:
            self.root.attributes("-topmost", True)
            self.root.lift()
            if self.game is not self.root:
                self.game.attributes("-topmost", True)
                self.game.lift()
            if self.box_visible:
                self.box.attributes("-topmost", True)
                self.box.lift()
                if self.root.focus_get() is not self.entry:
                    self.entry.focus_force()
            else:
                self.game.focus_force()
            if not self.args.no_grab:
                try:
                    if self.root.grab_status() != "global":
                        self._grab_active = False
                except Exception:
                    pass
                self._try_grab()
        except self.tk.TclError:
            pass
        self._keepalive_id = self.root.after(KEEPALIVE_MS, self._keepalive)

    # ---- desktop icons (game copies only) --------------------------------------
    # ---- Windows real-desktop scene ---------------------------------------
    def _prepare_windows_scene(self):
        """Screenshot first (before any window of ours), read the real icons,
        cut each icon out as a sprite and cover its spot with wallpaper."""
        bounds = self.bounds
        vx, vy, vw, vh = bounds
        try:
            shot = windows_screenshot(vx, vy, vw, vh)
        except Exception as exc:
            self.log(f"screenshot failed: {exc!r}")
            shot = None
        # Cindy 03:15 UTC Dec 17: flash the locking words during the wait that follows
        is_black = self.args.background == "black"
        # Cindy 04:20 UTC Dec 17: B no longer puts up a black screen after the
        # words; the game itself starts on black and the icons drop in later.
        self._lock_flash = start_lock_flash()
        if is_black:
            global DRAW_COLOR, TEXT_COLOR
            self.win_shot = ScreenImage(vw, vh)
            DRAW_COLOR = "#ffffff"
            TEXT_COLOR = "#ffffff"
            self.fg = DRAW_COLOR
            self.label_top = windows_icon_size() + 6
            self._icons_pending = True
            import threading
            self._icon_thread = threading.Thread(
                target=self._finish_windows_scene_bg, args=(shot,), daemon=True)
            self._icon_thread.start()
            return
        self._finish_windows_scene(shot)

    def _finish_windows_scene_bg(self, shot):
        """Version B: read and cut out the icons while the game already runs."""
        try:
            self._finish_windows_scene(shot)
        except Exception as exc:
            self.log(f"background icon prep failed: {exc!r}")
        self._icons_ready = True

    def _finish_windows_scene(self, shot):
        """Wallpaper, icon list and icon sprites (after the screenshot)."""
        bounds = self.bounds
        vx, vy, vw, vh = bounds
        is_black = self.args.background == "black"
        # Cindy 04:05 UTC Dec 17: draw the wallpaper while the icon reader
        # (started at launch) is still working, then collect the icons.
        # Cindy 04:13 UTC Dec 17: version B draws it again too (undoes part of
        # entry 15): the icons are cut out by comparing the screen with the
        # wallpaper, and without it pieces of the background came along.
        wall = None
        try:
            wall = wallpaper_canvas(bounds, windows_monitors())
        except Exception as exc:
            self.log(f"wallpaper render failed: {exc!r}")
        proc, self._icon_proc = self._icon_proc, None
        dump = desktop_icons_finish(proc) if proc is not None else windows_desktop_icons()
        # The first read can fail or come back empty (helper hiccup); retry a
        # couple of times before falling back to drawn placeholder icons.
        tries = 1
        # Cindy 03:50 UTC Dec 17: one more try at most (was two), and only if the
        # helper answered with no icons; a timed-out read is not repeated.
        while dump is not None and not dump.get("items") and tries < 2:
            time.sleep(0.6)
            tries += 1
            again = windows_desktop_icons()
            if again is not None and (dump is None or again.get("items")):
                dump = again
            if dump is not None and dump.get("items"):
                self.log(f"icon list read on try {tries}")
                break
        if shot is None:
            return
        rects = []
        icons = []
        if dump and dump["items"]:
            ox, oy = dump["origin"]
            lw, lh = dump["size"]
            if lw <= 0 or lh <= 0:          # desktop list view window not found
                ox, oy = 0, 0
            sx, sy = dump["spacing"]
            if sx < 20 or sy < 20:
                sx, sy = self.win_api.icon_spacing() if self.win_api else (75, 87)
            isz = windows_icon_size()
            pad = max(0, (sx - isz) // 2)
            self.label_top = isz + 6
            pts = [(it["x"] + ox - vx, it["y"] + oy - vy, it["name"], it) for it in dump["items"]]
            cols = sorted(set(px for px, _, _, _ in pts))
            for px, py, name, src_it in pts:
                left_gap = min([px - c for c in cols if c < px] or [sx])
                right_gap = min([c - px for c in cols if c > px] or [sx])
                # The IFolderView position is the top-left of the icon image; the
                # cell (and its centred label) starts 'pad' pixels to the left.
                ext_l = pad          # exactly the cell: labels are centred in it
                ext_r = pad
                x0 = px - ext_l
                x1 = px + sx - pad + (ext_r - pad)
                y0 = py - 2
                y1 = py - 2 + sy + 4
                rect = (int(x0), int(y0), int(x1), int(y1))
                if rect[2] <= 0 or rect[3] <= 0 or rect[0] >= vw or rect[1] >= vh:
                    continue
                rects.append(rect)
                icons.append((name, rect, src_it))
        # Background = the real wallpaper rendered to the screen (Cindy approved
        # covering taskbars, side panels and open windows with wallpaper).  The
        # screenshot is only a fallback when the wallpaper cannot be rendered.
        if wall is None and IS_WINDOWS:
            try:
                _, _, _, bg_rgb = wallpaper_settings()
                wall = ScreenImage(vw, vh)
                wall.px[:] = bytes(tuple(int(v) & 255 for v in bg_rgb)) * (vw * vh)
                self.log("wallpaper image unreadable: using the background colour")
            except Exception:
                wall = None
        if wall is not None:
            clean = wall
        else:
            clean = erase_icons(shot, rects, wall) if rects else shot
        self.win_clean = clean
        global DRAW_COLOR, TEXT_COLOR
        if not is_black:                 # B keeps white lines on black throughout
            self.fg = contrast_colour(clean)
            DRAW_COLOR = self.fg
            TEXT_COLOR = "#ffffff"       # Cindy Dec 17: white text over black ribbons/boxes in Version A
        sprites = []
        isz_ = windows_icon_size()
        for name, rect, it in icons:
            x0, y0, x1, y1 = rect
            r = (max(0, x0), max(0, y0), min(vw, x1), min(vh, y1))
            png = png2 = None
            shell_img = None
            if it and it.get("image"):
                try:
                    shell_img = shell_icon_rgba(it.get("image"))
                except Exception:
                    shell_img = None
            # Cindy 06:03 UTC Dec 17: always use the clean shell picture when there is
            # one, even when the icon's cell runs past the screen edge (first column,
            # top row).  Those icons used to be cut from the screenshot instead and
            # brought wallpaper specks along (This PC, Recycle Bin, Osaio, BlueStacks).
            if shell_img is not None:
                # transparent shell icon, centred horizontally in its cell
                r = (x0, y0, x1, y1)
                cw, ch = x1 - x0, y1 - y0
                ix = (cw - shell_img[0]) // 2
                link = str(it.get("path", "")).lower().endswith(".lnk")
                try:
                    # overlay badges only for icons whose Explorer picture is a
                    # thumbnail / folder preview (differs from the plain icon)
                    preview = bool(it.get("image_icononly")) and it.get("image_icononly") != it.get("image")
                    # Cindy 06:03 UTC Dec 17: finished cutouts are saved and reused;
                    # preview icons depend on the screen, so they are always made fresh.
                    key = None if preview else sprite_cache_key(it.get("image"), cw, ch, ix, link)
                    png2 = sprite_cache_get(key)
                    if png2 is None:
                        png2 = compose_icon_sprite(shell_img, cw, ch, ix, 2, link)
                        if wall is not None and not link and preview:
                            png2 = add_screen_overlay(png2, shell_img, shot, wall, it,
                                                      (x0, y0, x1, y1), vx, vy, ox, oy, link)
                        sprite_cache_put(key, png2)
                    png = png2          # label is a separate text item
                except Exception:
                    png = png2 = None
            if png is None:
                try:
                    png = sprite_ppm_alpha(shot, clean, r)
                except Exception:
                    png = None
                try:
                    cut = r[1] + 2 + self.label_top
                    if cut < r[3]:
                        png2 = sprite_ppm_alpha(shot, clean, (r[0], r[1], r[2], cut))
                except Exception:
                    png2 = None
                sprites.append((name, r, png, png2, False,
                                shortcut_targets_game(str(it.get("path", "")))))
                continue
            sprites.append((name, r, png, png2, True,
                            shortcut_targets_game(str(it.get("path", "")))))
        if sprites:
            self.real_icons = sprites
        if not is_black:
            self.win_shot = clean
        self.log(f"windows scene: {len(sprites)} real icons, fg {self.fg}, "
                 f"background {self.args.background}")

    def _prepare_linux_scene(self):
        """Linux: load real desktop + Dock app icon artwork as transparent sprites."""
        global DRAW_COLOR, TEXT_COLOR
        if self.args.background == "black":
            DRAW_COLOR = "#ffffff"
            TEXT_COLOR = "#ffffff"
            self.fg = DRAW_COLOR
        elif self.args.background == "desktop":
            self._init_linux_live_bg()
            if self._linux_live_bg_win is not None:
                # Hypertorus renders bright curves over black; use white ships so they stay crisp.
                DRAW_COLOR = "#ffffff"
                self.fg = DRAW_COLOR
        entries = linux_collect_icon_entries()
        if not entries:
            return
        isz = windows_icon_size()  # 48 px on Linux
        cell_w, cell_h = 84, 88
        self.label_top = isz + 6
        positions = self._icon_layout(len(entries))
        sprites = []
        for (label, _kind, icon_spec, _src_path), (cx, cy) in zip(entries, positions):
            rgba = linux_load_icon_rgba(icon_spec, size=isz)
            if rgba is None:
                continue
            iw, ih, _ = rgba
            icon_x = max(0, (cell_w - iw) // 2)
            icon_y = 2
            png = compose_icon_sprite(rgba, cell_w, cell_h, icon_x, icon_y, link=False)
            x0 = int(cx - cell_w / 2.0)
            y0 = int(cy - cell_h * 0.38)
            rect = (x0, y0, x0 + cell_w, y0 + cell_h)
            sprites.append((label, rect, png, None, True, False))
        if sprites:
            self.real_icons = sprites
            self.linux_bag_sprites = []
            if len(sprites) < 20:
                target_total = 36
                need = max(0, target_total - len(sprites))
                seen_labels = [s[0] for s in sprites]
                bag_entries = linux_collect_software_bag_entries(seen_labels, limit=need + 12)
                for (blabel, _bkind, bicon, _bpath) in bag_entries:
                    if len(self.linux_bag_sprites) >= need:
                        break
                    brgba = linux_load_icon_rgba(bicon, size=isz)
                    if brgba is None:
                        continue
                    biw, bih, _ = brgba
                    bx0 = max(0, (cell_w - biw) // 2)
                    bpng = compose_icon_sprite(brgba, cell_w, cell_h, bx0, 2, link=False)
                    self.linux_bag_sprites.append((blabel, bpng, cell_w, cell_h))
            self.log("linux scene: {} real icons (+{} software-bag icons at panic), background {}".format(
                len(sprites), len(self.linux_bag_sprites), self.args.background))

    def _init_linux_live_bg(self):
        """Linux Version A: detect a running live X11 background window (e.g. Hypertorus Background)."""
        if not IS_LINUX or self.args.background != "desktop":
            return
        try:
            import subprocess
            out = subprocess.check_output(
                ["xwininfo", "-root", "-tree"],
                stderr=subprocess.PIPE, universal_newlines=True, timeout=2,
            )
        except Exception:
            return
        xid = None
        for line in out.splitlines():
            if "Hypertorus Background" in line:
                try:
                    xid = int(line.strip().split()[0], 16)
                    break
                except Exception:
                    pass
        if xid is None:
            return
        try:
            import gi
            gi.require_version("Gdk", "3.0")
            gi.require_version("GdkX11", "3.0")
            from gi.repository import Gdk, GdkX11
            disp = Gdk.Display.get_default()
            if disp is not None:
                self._linux_live_bg_win = GdkX11.X11Window.foreign_new_for_display(disp, xid)
                self.log("linux live background attached: Hypertorus Background ({})".format(hex(xid)))
        except Exception:
            self._linux_live_bg_win = None

    def _capture_linux_live_bg_frame(self, target_w=None, target_h=None):
        """Capture one live frame from the attached Linux background X11 window as a native Tk PPM PhotoImage."""
        win = self._linux_live_bg_win
        if win is None:
            return None
        try:
            from gi.repository import Gdk
            ww, hh = win.get_width(), win.get_height()
            if ww <= 0 or hh <= 0:
                return None
            pb = Gdk.pixbuf_get_from_window(win, 0, 0, ww, hh)
            if pb is None:
                return None
            pw, ph = pb.get_width(), pb.get_height()
            ch, rs = pb.get_n_channels(), pb.get_rowstride()
            raw = pb.get_pixels()
            if ch == 3 and rs == pw * 3 and (not target_w or (pw == target_w and ph == target_h)):
                rgb = raw
                out_w, out_h = pw, ph
            else:
                from PIL import Image
                mode = "RGBA" if (ch == 4 and pb.get_has_alpha()) else "RGB"
                im = Image.frombytes(mode, (pw, ph), raw, "raw", mode, rs)
                if mode == "RGBA":
                    im = im.convert("RGB")
                if target_w and target_h and (im.width != target_w or im.height != target_h):
                    im = im.resize((target_w, target_h), Image.BILINEAR)
                out_w, out_h = im.width, im.height
                rgb = im.tobytes()
            self._linux_live_bg_rgb = (rgb, out_w, out_h)
            ppm = ("P6\n{} {}\n255\n".format(out_w, out_h)).encode("ascii") + rgb
            existing = getattr(self, "_linux_live_bg_photo", None)
            if existing is not None:
                existing.configure(data=ppm)
                return existing
            ph = self.tk.PhotoImage(master=self.root, data=ppm, format="ppm")
            self._linux_live_bg_photo = ph
            return ph
        except Exception:
            return None

    def _update_linux_live_bg(self, now):
        """Refresh the Linux Version A canvas backdrop (~20 fps) in place from the live moving background."""
        if self._linux_live_bg_win is None or self._linux_live_bg_item is None:
            return
        if now < self._linux_live_bg_next_t:
            return
        self._linux_live_bg_next_t = now + 0.05
        try:
            cw = int(self.canvas.winfo_width()) or self.bounds[2]
            ch = int(self.canvas.winfo_height()) or self.bounds[3]
            reused = getattr(self, "_linux_live_bg_photo", None) is not None
            frame = self._capture_linux_live_bg_frame(cw, ch)
            if frame is not None and not reused:
                self.bg_photo = frame
                self.canvas.itemconfigure(self._linux_live_bg_item, image=frame)
        except Exception:
            pass

    def _find_icons(self):
        theme = self.theme
        if theme == "other":
            folders = [os.path.join(os.path.expanduser("~"), "Desktop")]
        elif IS_WINDOWS and self.win_api:
            folders = self.win_api.desktop_folders()
            prof = os.environ.get("USERPROFILE", os.path.expanduser("~"))
            for extra in (os.path.join(os.environ.get("OneDrive", ""), "Desktop"),
                          os.path.join(prof, "OneDrive", "Desktop"),
                          os.path.join(prof, "Desktop"),
                          os.path.join(os.environ.get("PUBLIC", ""), "Desktop")):
                if extra and os.path.isdir(extra) and extra not in folders:
                    folders.append(extra)
        else:
            folders = [linux_desktop_dir()]
        items = list_desktop_items(folders, theme)
        if len(items) <= (1 if theme == "windows" else 0):
            items = list(FALLBACK_ICONS[theme])
        return items

    def _icon_layout(self, n):
        px, py, pw, ph = self.prim
        if self.win_api and not self.demo:
            l, t, r, b = self.win_api.work_area()
            sx, sy = self.win_api.icon_spacing()
            ox, oy = l - self.bounds[0], t - self.bounds[1]
            rows = max(1, int((b - t) // sy))
            return grid_positions(n, ox + 2, oy + 2, sx, sy, rows, cols_max=12)
        sx, sy = (78, 82) if self.theme == "windows" else (96, 100)
        top = 6 if self.theme == "windows" else 76
        bot = 50 if self.theme == "windows" else 110
        rows = max(1, int((ph - top - bot) // sy))
        return grid_positions(n, px + 6, py + top, sx, sy, rows, cols_max=10)

    def _draw_icon(self, ic, idx):
        c = self.canvas
        tag = f"icon{idx}"
        ic.tag = tag
        for stroke in ICON_SHAPES.get(ic.kind, ICON_SHAPES["doc"]):
            _poly(c, stroke, ic.x, ic.y, width=2, tags=("icon", tag))
        label = ic.label if len(ic.label) <= 22 else ic.label[:20] + "\u2026"
        label_col = "#ffffff" if DRAW_COLOR == "#ffffff" else "#101010"
        ic.label_item = c.create_text(ic.x, ic.y + 19, text=label, fill=label_col, width=74,
                                      anchor="n", justify="center", font=self.label_font,
                                      tags=("icon", tag))

    def _add_pilot(self, ic):
        c = self.canvas
        if self.theme == "other":
            ic.pilot = "horse"
            ic.horse_items = []
            for stroke in CAROUSEL_HORSE_SHAPE:
                ic.horse_items.append(_poly(c, stroke, ic.x, ic.y - 27, width=1.5,
                                            tags=("icon", ic.tag)))
            ic.bob = angle()
        elif self.theme == "windows" or self._is_hypertorus_bg():
            top = getattr(ic, "cell_top", -21) + 4
            ic.pilot = c.create_oval(ic.x - 4, ic.y + top - 8, ic.x + 4, ic.y + top,
                                     fill=PILOT_COLORS["green"], outline=WHITE, width=1,
                                     tags=("icon", ic.tag))
        else:
            ic.pilot = True

    def build_icons(self):
        for ic in self.icons:
            if ic.tag:
                self.canvas.delete(ic.tag)
        self.icons = []
        self.asteroids_spots = []
        self._linux_bag_queue = []
        self._linux_bag_emitted = 0
        if self.real_icons:
            self.sprite_photos = []
            for i, entry in enumerate(self.real_icons):
                label, rect, png, png2 = entry[:4]
                shell_sprite = len(entry) > 4 and entry[4]
                # Cindy, Dec 16 10:46: Asteroids icons/launchers are normal icons and
                # targets again (no longer turned into saucers).
                x0, y0, x1, y1 = rect
                ic = Icon(label, "real", (x0 + x1) / 2.0, (y0 + y1) / 2.0)
                ic.half = ((x1 - x0) / 2.0, (y1 - y0) / 2.0)
                ic.cell_top = y0 - (y0 + y1) / 2.0
                ic.tag = f"icon{i}"
                def load(data):
                    if not data:
                        return None
                    try:
                        ph = self.tk.PhotoImage(master=self.root, data=data, format="png")
                        self.sprite_photos.append(ph)
                        return ph
                    except self.tk.TclError:
                        return None
                photo = load(png)
                if photo is not None:
                    ic.sprite = photo
                    ic.photo_full = photo
                    ic.photo_nolabel = load(png2)
                    ic.nolabel_dy = 0.0
                    if ic.photo_nolabel is not None:
                        ic.nolabel_dy = (ic.photo_nolabel.height() - photo.height()) / 2.0
                    ic.image_item = self.canvas.create_image(ic.x, ic.y, image=photo,
                                                             tags=("icon", ic.tag))
                    if shell_sprite:
                        # names are drawn as text under the picture and hidden once moving
                        lab = label if len(label) <= 40 else label[:38] + "\u2026"
                        label_col = "#ffffff" if DRAW_COLOR == "#ffffff" else "#101010"
                        ic.label_item = self.canvas.create_text(
                            ic.x, y0 + 2 + windows_icon_size() + 4, text=lab, fill=label_col,
                            width=max(40, x1 - x0 - 2), anchor="n", justify="center",
                            font=self.label_font, tags=("icon", ic.tag))
                else:
                    self._draw_icon(ic, i)
                self.icons.append(ic)
            self.panic = False
            self.kills_this_set = 0
            self.panic_after = self.pick_panic_after()   # Cindy 04:44 UTC Dec 17
            self.restore_at = None
            return
        pos = self._icon_layout(len(self.desktop_items))
        for i, ((label, kind), (x, y)) in enumerate(zip(self.desktop_items, pos)):
            ic = Icon(label, kind, x, y)
            self._draw_icon(ic, i)
            self.icons.append(ic)
        self.panic = False
        self.kills_this_set = 0
        self.panic_after = self.pick_panic_after()   # Cindy 04:44 UTC Dec 17
        self.restore_at = None

    def _drop_in_icons(self):
        """Cindy 04:20 UTC Dec 17: version B started on black; put the real
        icons in now that they are read (stand-ins only if that failed)."""
        self._icons_pending = False
        if not self.real_icons:
            self.desktop_items = self._find_icons()
        try:
            self.build_icons()
            # new icons go underneath everything already flying, but above the
            # Version A background ribbons so the top row of icons is never obscured
            self.canvas.tag_lower("icon")
            self.canvas.tag_lower("hud_ribbon")
            self.canvas.tag_lower("side_clock")
            self.canvas.tag_lower("side_clock_bg")
            self.canvas.tag_lower("bg")
            self.pick_ufo_force()          # now that the icon count is known
            # Cindy 05:09 UTC Dec 17: first UFOs 1.5 s after the icons land, as at a round start
            self.next_wave = time.monotonic() + 1.5
        except Exception as exc:
            self.log(f"icon drop-in failed: {exc!r}")
        self.log(f"icons dropped in: {len(self.icons)}")

    def _move_icon(self, ic, nx, ny):
        self.canvas.move(ic.tag, nx - ic.x, ny - ic.y)
        ic.x, ic.y = nx, ny

    # ---- helpers ----------------------------------------------------------
    @staticmethod
    def _clear_items_static(canvas, items):
        for it in items:
            canvas.delete(it)
        items.clear()

    def _clear_items(self, items):
        self._clear_items_static(self.canvas, items)



    def explode(self, x, y, n=12, color=None, speed=110.0, life=0.8, length=8.0, gravity=0.0,
                hazard=None):
        c = self.canvas
        if color is None:
            color = DRAW_COLOR
        for _ in range(n):
            item = self.particles.take()
            if item is None:
                return
            a = angle()
            sp = min(speed * 3, wait_time(speed))
            ln = length * (0.5 + 0.5 * min(1.0, wait_time(1.0)))
            c.itemconfigure(item, fill=color, width=1.5)
            self.particles.live.append([item, x, y, math.cos(a) * sp, math.sin(a) * sp,
                                       angle(), angle(-6, 6), ln,
                                       min(life * 2.5, wait_time(life)), gravity, hazard])

    def fire(self, x, y, ang, speed, team, life=None):
        item = self.bullets.take()
        if item is None:
            return
        if life is None:
            life = min(2.4, 0.55 * max(self.W, self.H) / speed)
        self.canvas.coords(item, x - 2, y - 2, x + 2, y + 2)
        self.bullets.live.append([item, x, y, math.cos(ang) * speed, math.sin(ang) * speed,
                                  life, team])

    def wrap(self, x, y, m=24):
        if x < -m:
            x += self.W + 2 * m
        elif x > self.W + m:
            x -= self.W + 2 * m
        if y < -m:
            y += self.H + 2 * m
        elif y > self.H + m:
            y -= self.H + 2 * m
        return x, y

    def bounce(self, x, y, vx, vy, mx, my):
        """Cindy 18:10 UTC Dec 16: bounce off the display edges instead of wrapping.
        Returns (x, y, vx, vy, hit_x, hit_y)."""
        hx = hy = False
        if x < mx:
            x, vx, hx = mx + (mx - x), abs(vx), True
        elif x > self.W - mx:
            x, vx, hx = self.W - mx - (x - (self.W - mx)), -abs(vx), True
        if y < my:
            y, vy, hy = my + (my - y), abs(vy), True
        elif y > self.H - my:
            y, vy, hy = self.H - my - (y - (self.H - my)), -abs(vy), True
        return x, y, vx, vy, hx, hy

    def alive_icons(self):
        return [ic for ic in self.icons if ic.alive]

    def builder_alive(self):
        """The Anthropic builder counts as an icon until it is destroyed."""
        return not getattr(self, "builder_dead", False)

    def icons_alive_count(self):
        # Cindy 17:35 UTC Dec 16: the builder is counted nowhere (win check, survivor bonus)
        return len(self.alive_icons())

    def icons_dead_count(self):
        return len(self.icons) - len(self.alive_icons())

    def bricks_on_screen(self):
        """Solid bricks still on screen (dashed bricks score nothing)."""
        return sum(1 for w in self.walls for b in w.bricks
                   if b.alive and not getattr(b, "dashed", False))

    @staticmethod
    def nearest(objs, x, y):
        best, bd = None, 1e18
        for o in objs:
            d = (o.x - x) ** 2 + (o.y - y) ** 2
            if d < bd:
                best, bd = o, d
        return best, math.sqrt(bd) if best else 1e9

    # ---- round management ------------------------------------------------
    def start_round(self):
        c = self.canvas
        for s in self.saucers:
            c.delete(s.tag)
        self.saucers = []
        for w in self.walls:
            c.delete(w.tag)
        self.walls = []
        if self.ship:
            c.delete("ship")
        self.ship = None
        if self.builder:
            c.delete("builder")
        self.builder = None
        for it, _ in self.labels:
            c.delete(it)
        self.labels = []
        for it in self.craters:
            c.delete(it)
        self.craters = []
        self.particles.clear()
        self.bullets.clear()
        self._clear_items(self.board_items)
        self._clear_items(self.banner_items)
        self.score_ufo = 0
        self.score_def = 0
        self.build_icons()
        self.saucers_spawned = 0
        self.pick_ufo_force()
        now = time.monotonic()
        self.phase = "play"
        self.round_start = now
        self.round_end = now + self.args.round_minutes * 60.0
        self.next_wave = now + 1.5
        self.defender_due = None
        # Cindy 19:06 UTC Dec 16: every round always gets at least one triangle: it is due
        # 20 s + exponential (mean 8 s) after the round starts, redrawn past 45 s
        # (panic can still bring it sooner).
        if self.theme == "windows":
            d = 20.0 + wait_time(8.0)
            while d > 45.0:
                d = 20.0 + wait_time(8.0)
            self.defender_due = now + d
        self.defender_arrived = False
        self.next_build = None
        self.saucers_spawned = 0
        self.saucers_killed = 0
        self.builder_used = False
        self.builder_dead = False
        self.builder_trips = 0
        self.houses_built = 0         # Cindy 18:30 UTC Dec 16: at most two Anthropic houses per round
        # Cindy 17:42 UTC Dec 16: the builder enters every round 30-60 s after the round starts:
        # 30 s + exponential delay (mean 10 s), resampled if it would pass 60 s.
        delay = 30.0 + wait_time(10.0)
        while delay > 60.0:
            delay = 30.0 + wait_time(10.0)
        self.next_build = now + delay
        self.builder_due = self.next_build
        self.round_recorded = False
        self.round_winner = None      # "ufo", "def", "tie" once the round has ended
        self.stats["rounds"] += 1
        self.log(f"STATE round {self.stats['rounds']} start ({len(self.icons)} icons, "
                 f"theme {self.theme})")

    def _ufo_force(self):
        return getattr(self, "round_ufo_count", ROUND_UFO_COUNT)

    def pick_ufo_force(self):
        """Cindy 04:31 UTC Dec 17: the round's UFO force varies from round to
        round.  Cindy 04:38 UTC Dec 17: at least the greater of 10% of the icons
        or 5, at most 50% of the icons.  Floor + a geometric count, redrawn
        while it would pass the top (her geometric-only rule)."""
        n = len(self.icons)
        lo = max(ROUND_UFO_MIN, int(round(ROUND_UFO_MIN_SHARE * n)))
        top = max(lo, int(round(ROUND_UFO_SHARE * n)))
        span = top - lo
        if span <= 0:
            k = lo
        else:
            p = 1.0 / (span / 2.0 + 1.0)        # typical round near the middle
            k = lo + geometric(p) - 1
            while k > top:
                k = lo + geometric(p) - 1
        self.round_ufo_count = max(k, getattr(self, "saucers_spawned", 0))
        self.log(f"round UFO force {self.round_ufo_count} (range {lo}-{top}, {n} icons)")

    def ufos_left(self):
        """Saucers still alive in the round's finite force: not yet spawned
        plus those on screen."""
        unspawned = max(0, self._ufo_force() - getattr(self, "saucers_spawned", 0))
        return unspawned + len(self.saucers)

    def ufo_wipeout(self):
        """True when no icon is left alive (Cindy, Dec 16: either side's alive
        count reaching zero ends the round)."""
        if not self.icons:
            return False
        # Cindy 17:34 UTC Dec 16: the builder can no longer die, so the UFO wipeout depends
        # only on the real icons; otherwise the round could never end this way.
        return not self.alive_icons()

    def start_ufo_win(self, now):
        """UFO wiped out every icon and every defender ship: big bonus, brief
        'UFO WINS' message, then a new round starts automatically."""
        self.score_ufo += UFO_WIN_BONUS
        self.phase = "ufowin"
        self.ufowin_end = now + UFO_WIN_SECONDS
        self.restore_at = None
        px, py, pw, ph = self.prim
        big = max(30, int(ph / 13))
        mid = max(14, int(ph / 42))
        self._clear_items(self.banner_items)
        self.banner_items = []
        self.round_winner = "ufo"
        if self.board_after_short_round():
            return
        hw = hud_words()
        dname = {"windows": hw["win"], "linux": tux_label()}.get(self.theme, "CAR")
        # Cindy 05:37, 05:42, 05:43 UTC Dec 17: "ROUND 7 OVER:" on its own line, the winner below
        line1 = _rtl_tk_visual(ui_text("round_over", n=self.round_no()))
        line2 = _rtl_tk_visual(ui_text("won", side=hw["ufo"]))
        rt_txt = (f"{format_score(self.score_ufo)} {_rtl_tk_visual(ui_text('round_total'))}"
                  if is_rtl_lang() else f"{ui_text('round_total')} {format_score(self.score_ufo)}")
        big = min(self.fit_size(line1, big, pw), self.fit_size(line2, big, pw))
        self.banner_items.extend(vtext(self.canvas, line1, px + pw / 2, py + ph * 0.38,
                                       big, width=3, tags=("banner",)))
        self.banner_items.extend(vtext(self.canvas, line2, px + pw / 2, py + ph * 0.38 + big * 1.4,
                                       big, width=3, tags=("banner",)))
        # Cindy 17:39 UTC Dec 16: show SCORE = round score + bonus (already in score_ufo)
        self.banner_items.extend(vtext(self.canvas, rt_txt,
                                       px + pw / 2, py + ph * 0.38 + big * 3.0, mid,
                                       tags=("banner",)))
        self.banner_items = self._box_behind(self.banner_items, pad_x=28, pad_y=18, tag="banner") + self.banner_items
        # Cindy 04:59 UTC Dec 17: no GAME TOTAL on short-round banners; game totals
        # show only with the leaderboard (every fifth short round, and at time over).
        self.banner_until = self.ufowin_end
        self.update_hud(force=True)
        self.log(f"STATE ufo wins: all icons and defenders destroyed, bonus {UFO_WIN_BONUS}")

    def board_after_short_round(self):
        """Cindy 06:14 UTC Dec 17: at the end of every fifth short round, go
        straight to the leaderboard ("ROUND 5:" over "GAME OVER") with no
        round-over banner first.  Returns True when the board was shown."""
        self.short_rounds = getattr(self, "short_rounds", 0) + 1
        if self.short_rounds % SHORT_ROUNDS_PER_BOARD:
            return False
        self.short_rounds = 0
        table, ranks = self.record_scores()
        self.show_board_screen(table, ranks, heading="GAME OVER")
        self.log("STATE leaderboard after five short rounds")
        return True

    def round_no(self):
        """Cindy 05:37 UTC Dec 17: this round's number since the game started."""
        return max(1, int(self.stats.get("rounds", 0) or 0))

    def win_side_wins(self):
        """True when no saucer of the round's force is left alive while at
        least one icon survives."""
        if not self.icons or self.icons_alive_count() == 0:
            return False
        return self.ufos_left() == 0

    def start_side_win(self, now, side):
        """side 'win': every saucer of the round gone, ship and icon left."""
        self.score_def += UFO_WIN_BONUS
        self.phase = "ufowin"
        self.ufowin_end = now + UFO_WIN_SECONDS
        self.restore_at = None
        px, py, pw, ph = self.prim
        big = max(30, int(ph / 13))
        mid = max(14, int(ph / 42))
        hw = hud_words()
        dname = {"windows": hw["win"], "linux": tux_label()}.get(self.theme, "CAR")
        self._clear_items(self.banner_items)
        self.banner_items = []
        self.round_winner = "def"
        if self.board_after_short_round():
            return
        # Cindy 05:37, 05:42, 05:43 UTC Dec 17: "ROUND 7 OVER:" on its own line, the winner below
        line1 = _rtl_tk_visual(ui_text("round_over", n=self.round_no()))
        _dw_ov = {"ko": "하나 이끌어", "ga": "BHUAIGH NA COMHARTHAÍ", "gd": "BHUANNAICH NA COMHARRAN"}.get(_system_lang_code()) if self.theme == "windows" else None
        line2 = _rtl_tk_visual(_dw_ov if _dw_ov else ui_text("won", side=dname))
        rt_txt = (f"{format_score(self.score_def)} {_rtl_tk_visual(ui_text('round_total'))}"
                  if is_rtl_lang() else f"{ui_text('round_total')} {format_score(self.score_def)}")
        big = min(self.fit_size(line1, big, pw), self.fit_size(line2, big, pw))
        self.banner_items.extend(vtext(self.canvas, line1, px + pw / 2, py + ph * 0.38,
                                       big, width=3, tags=("banner",)))
        self.banner_items.extend(vtext(self.canvas, line2, px + pw / 2, py + ph * 0.38 + big * 1.4,
                                       big, width=3, tags=("banner",)))
        # Cindy 17:39 UTC Dec 16: show SCORE = round score + bonus (already in score_def)
        self.banner_items.extend(vtext(self.canvas, rt_txt,
                                       px + pw / 2, py + ph * 0.38 + big * 3.0, mid,
                                       tags=("banner",)))
        self.banner_items = self._box_behind(self.banner_items, pad_x=28, pad_y=18, tag="banner") + self.banner_items
        # Cindy 04:59 UTC Dec 17: no GAME TOTAL on short-round banners; game totals
        # show only with the leaderboard (every fifth short round, and at time over).
        self.banner_until = self.ufowin_end
        self.update_hud(force=True)
        self.log(f"STATE {dname} wins: all saucers gone, ship and icons survive, "
                 f"bonus {UFO_WIN_BONUS}")

    @staticmethod
    def fit_size(text, size, pw):
        """Shrink a banner size until the text fits the screen width."""
        while size > 12 and vtext_width(text, size) > pw * 0.92:
            size -= 1
        return size

    def banked_scores(self):
        """Cindy 17:37 UTC Dec 16: only the round winner's score is added to its aggregate;
        the loser gets zero, and a tie banks nothing. A round left unfinished
        (quit mid-round) banks both scores as before."""
        w = getattr(self, "round_winner", None)
        if w == "ufo":
            return self.score_ufo, 0
        if w == "def":
            return 0, self.score_def
        if w == "tie":
            return 0, 0
        return self.score_ufo, self.score_def

    def bank_lines(self, dname):
        u, d = self.banked_scores()
        w = getattr(self, "round_winner", None)
        hw = hud_words()
        d_disp = hw["win"] if dname == "WIN" else dname
        rtl = is_rtl_lang()
        gt = _rtl_tk_visual(ui_text("game_total")) if rtl else ui_text("game_total")
        if w == "tie":
            return [_rtl_tk_visual(ui_text("tie")) if rtl else ui_text("tie")]
        # Cindy 18:48/18:49 UTC Dec 16: only the winner, shown as its GAME TOTAL (the running
        # total on the high-score board, including this round)
        if w == "ufo":
            sc = format_score(self.game_total('UFO', u))
            return [f"{sc} {hw['ufo']}  {gt}" if rtl else f"{gt}  {hw['ufo']} {sc}"]
        if w == "def":
            sc = format_score(self.game_total(dname, d))
            return [f"{sc} {d_disp}  {gt}" if rtl else f"{gt}  {d_disp} {sc}"]
        su = format_score(self.game_total('UFO', 0))
        sd = format_score(self.game_total(dname, 0))
        if rtl:
            return [f"{sd} {d_disp}   {su} {hw['ufo']}  {gt}"]
        return [f"{gt}  {hw['ufo']} {su}   {d_disp} {sd}"]

    def game_total(self, name, added):
        """Running total for one side over the high-score window, plus this
        round's banked score when it is not on disk yet."""
        try:
            games = prune_games([g for g in load_games() if not g.get("rival")])
            tot = sum(int(g["score"]) for g in games if g["name"] == name)
        except Exception:
            tot = 0
        if not getattr(self, "round_recorded", False):
            tot += int(added)
        return tot

    def record_scores(self):
        """Add this round's scores to the weekly totals on disk (once per round).
        Only the winner's score counts; the loser banks zero (Cindy 17:37 UTC Dec 16)."""
        if getattr(self, "round_recorded", False):
            return [], []
        self.round_recorded = True
        dname = {"windows": "WIN", "linux": "TUX"}.get(self.theme, "CAR")
        u, d = self.banked_scores()
        try:
            return add_scores([("UFO", u), (dname, d)], dname=dname)
        except Exception as exc:          # a bad scores file must not stop the game
            self.log(f"scores unavailable: {exc!r}")
            return [], []

    def start_timeover(self):
        survivors = self.icons_alive_count()   # real icons only (Cindy 17:35 UTC Dec 16)
        self.score_def += 50 * survivors
        # Cindy 17:37 UTC Dec 16: time ran out: the higher round score wins; a tie banks nothing
        if self.score_ufo > self.score_def:
            self.round_winner = "ufo"
        elif self.score_def > self.score_ufo:
            self.round_winner = "def"
        else:
            self.round_winner = "tie"
        self.short_rounds = 0        # Cindy 04:59 UTC Dec 17: the board was just shown
        table, ranks = self.record_scores()
        self.show_board_screen(table, ranks)
        dname = {"windows": "WIN", "linux": "TUX"}.get(self.theme, "CAR")
        self.log(f"STATE timeover (UFO {self.score_ufo}, {dname} {self.score_def}, "
                 f"{survivors} survivors)")

    def show_board_screen(self, table, ranks, heading="GAME TIME OVER"):
        """Clear the field and show the leaderboard (with game totals) for the
        game-over time, then a new round starts.  Used at time over and, since
        Cindy 04:59 UTC Dec 17, after every fifth short round."""
        self.phase = "timeover"
        self.timeover_end = time.monotonic() + self.args.gameover_seconds
        c = self.canvas
        for s in self.saucers:
            c.delete(s.tag)
        self.saucers = []
        for w in self.walls:
            c.delete(w.tag)
        self.walls = []
        c.delete("ship")
        self.ship = None
        c.delete("builder")
        self.builder = None
        for ic in self.icons:
            if ic.tag:
                c.delete(ic.tag)
        self.icons = []
        for it in self.craters:
            c.delete(it)
        self.craters = []
        self.bullets.clear()
        self._clear_items(self.banner_items)
        dname = {"windows": "WIN", "linux": "TUX"}.get(self.theme, "CAR")
        self.board_heading = heading     # Cindy 06:14 UTC Dec 17
        self.draw_board(table, ranks, dname)
        self.update_hud(force=True)

    def draw_board(self, table, ranks, dname):
        self._clear_items(self.board_items)
        px, py, pw, ph = self.prim
        cx = px + pw / 2
        big = max(30, int(ph / 13))
        mid = max(14, int(ph / 42))
        y = py + ph * 0.10
        add = self.board_items.extend
        # Cindy 05:37 UTC Dec 17: the round number on every round's banner
        n = self.round_no()
        # Cindy 05:43, 06:14 UTC Dec 17: the board is headed "ROUND 7:" over
        # "GAME TIME OVER" (14-minute round) or "GAME OVER" (fifth short round)
        hw = hud_words()
        rtl = is_rtl_lang()
        raw_head = getattr(self, "board_heading", "GAME TIME OVER")
        head_key = "game_over" if raw_head == "GAME OVER" else "game_time_over"
        line1 = _rtl_tk_visual(ui_text("round_hdr", n=n)) if rtl else ui_text("round_hdr", n=n)
        line2 = _rtl_tk_visual(ui_text(head_key)) if rtl else ui_text(head_key)
        tsz = min(self.fit_size(line1, big, pw), self.fit_size(line2, big, pw))
        add(vtext(self.canvas, line1, cx, y, tsz, width=3, tags=("board",)))
        y += tsz * 1.4
        add(vtext(self.canvas, line2, cx, y, tsz, width=3, tags=("board",)))
        y += big * 1.7
        d_disp = hw["win"] if dname == "WIN" else dname
        if rtl:
            rt_lbl = _rtl_tk_visual(ui_text("round_total"))
            rt_line = f"{format_score(self.score_def)} {d_disp}     {format_score(self.score_ufo)} {hw['ufo']}   {rt_lbl}"
        else:
            rt_line = f"{ui_text('round_total')}   {hw['ufo']} {format_score(self.score_ufo)}     {d_disp} {format_score(self.score_def)}"
        add(vtext(self.canvas, rt_line, cx, y, mid, tags=("board",)))
        y += mid * 1.6
        for line in self.bank_lines(dname):
            add(vtext(self.canvas, line, cx, y, mid * 0.85, tags=("board",)))
            y += mid * 1.5
        y += mid * 1.1
        add(vtext(self.canvas, ui_text("high_scores"), cx, y, mid, tags=("board",)))
        y += mid * 2.0
        rows = list(table[:BOARD_SIZE])
        # always exactly 10 rows: pad with blank "---" placeholders scoring 0
        while len(rows) < BOARD_SIZE:
            rows.append({"name": "---", "score": 0, "date": ""})
        for i, e in enumerate(rows):
            mark = "<" if (rtl and i in ranks) else (">" if i in ranks else " ")
            sc_txt = format_score(int(e.get('score', 0)))
            if rtl:
                line = f"‫{e.get('date', '')}  {sc_txt:>9s}  {e.get('name', '???'):4s}  .{i + 1:2d}{mark}‬"
            else:
                line = f"{mark}{i + 1:2d}. {e.get('name', '???'):4s}  {sc_txt:>9s}  {e.get('date', '')}"
            add(vtext(self.canvas, line, cx, y, mid * 0.85, tags=("board",)))
            y += mid * 1.55
        self.board_items = self._box_behind(self.board_items, pad_x=32, pad_y=20, tag="board") + self.board_items
        self.countdown_y = y + mid
        self.countdown_items = []
        self.countdown_text = None

    def step_timeover(self, now, dt):
        left = max(0, int(math.ceil(self.timeover_end - now)))
        raw_text = ui_text("new_game_in", s=f"{left:02d}")
        text = _rtl_tk_visual(raw_text) if is_rtl_lang() else raw_text
        if text != self.countdown_text:
            self._clear_items(self.countdown_items)
            px, py, pw, ph = self.prim
            self.countdown_items = vtext(self.canvas, text, px + pw / 2, self.countdown_y,
                                         max(14, int(ph / 42)), tags=("board",))
            self.countdown_items = self._box_behind(self.countdown_items, pad_x=20, pad_y=10, tag="board") + self.countdown_items
            self.countdown_text = text
        self.update_particles(dt)
        if now >= self.timeover_end:
            self._clear_items(self.countdown_items)
            self.start_round()

    # ---- HUD -------------------------------------------------------------
    def _box_behind(self, items, pad_x=24, pad_y=14, tag="hud"):
        """Cindy Dec 17: on Version A, place a solid black box behind displayed
        written info so white text stays legible over any desktop photo."""
        if self.args.background == "black" or not items:
            return []
        xs, ys = [], []
        for it in items:
            bb = self.canvas.bbox(it)
            if bb:
                xs.extend((bb[0], bb[2]))
                ys.extend((bb[1], bb[3]))
        if not xs:
            return []
        rect = self.canvas.create_rectangle(
            min(xs) - pad_x, min(ys) - pad_y,
            max(xs) + pad_x, max(ys) + pad_y,
            fill="#000000", outline="", tags=(tag,))
        self.canvas.tag_lower(rect, items[0])
        return [rect]

    def update_hud(self, force=False):
        px, py, pw, ph = self.prim
        size = max(14, int(ph / 45))
        hw = hud_words()
        dname = {"windows": hw["win"], "linux": tux_label()}.get(self.theme, "CAR")
        if self.phase == "play":
            left = max(0, self.round_end - time.monotonic())
            clock = f"{int(left // 60):02d}:{int(left % 60):02d}"
        else:
            clock = "00:00"
        rtl = is_rtl_lang()
        ufo_txt = f"{self.score_ufo:06d} {hw['ufo']}" if rtl else f"{hw['ufo']} {self.score_ufo:06d}"
        def_txt = f"{self.score_def:06d} {dname}" if rtl else f"{dname} {self.score_def:06d}"
        want = {
            "ufo": (ufo_txt, px + pw * (0.70 if rtl else 0.30), "c"),
            "clock": (clock, px + pw * 0.5, "c"),
            "def": (def_txt, px + pw * (0.30 if rtl else 0.70), "c"),
        }
        # live counts for both sides (Cindy, Dec 16): kills in red, alive in green.
        # UFO side: saucers killed / saucers left in the round's finite force.
        # WIN side: icons killed / icons alive.  Each pair is stacked in the gap
        # between the UFO score and the clock, and between the clock and WIN.
        # Cindy 17:31 UTC Dec 16: the HUD icon count includes only real target icons, not the builder
        ialive = len(self.alive_icons())
        ikilled = len(self.icons) - ialive
        ukilled = getattr(self, "saucers_killed", 0)
        ualive = self.ufos_left()
        pairs = {
            "ufo": ((f"{hw['dead']} {ukilled:02d}", HUD_RED), (f"{hw['aliens']} {ualive:02d}", HUD_GREEN)),
            "win": ((f"{hw['dead']} {ikilled:02d}", HUD_RED), (f"{hw['icons']} {ialive:02d}", HUD_GREEN)),
        }
        half = lambda t, sz: vtext_width(t, sz) / 2.0
        left_k, right_k = ("def", "ufo") if rtl else ("ufo", "def")
        gap_u = (want[left_k][1] + half(want[left_k][0], size),
                 want["clock"][1] - half(clock, size))
        gap_w = (want["clock"][1] + half(clock, size),
                 want[right_k][1] - half(want[right_k][0], size))
        texts = [t for pr in pairs.values() for t, _ in pr]
        csize = size
        # stacked in each gap: KILLS (red) over ALIVE (green)
        while csize > 8 and any(
                max(vtext_width(t, csize) for t in texts) > (g[1] - g[0]) - 18
                for g in (gap_u, gap_w)):
            csize -= 1
        # Cindy, Dec 16: stat lines 1/4 smaller than the fitted size
        csize = max(6, int(round(csize * 0.75)))
        _hud_mcache = getattr(self, "_hud_mcache", None)
        if _hud_mcache is None:
            _hud_mcache = {}
            self._hud_mcache = _hud_mcache
        def _hud_bbox_wh(s, sz):
            su = s.upper()
            key_m = (su, sz)
            cached = _hud_mcache.get(key_m)
            if cached is not None:
                return cached
            try:
                tmp = vtext(self.canvas, su, -9999, -9999, sz, anchor="nw")
                bb = self.canvas.bbox(*tmp) if tmp else None
                for it in tmp:
                    self.canvas.delete(it)
                if bb:
                    res = (float(bb[2] - bb[0]), float(bb[3] - bb[1]))
                    _hud_mcache[key_m] = res
                    return res
            except Exception:
                pass
            res = (float(vtext_width(su, sz)), float(sz))
            _hud_mcache[key_m] = res
            return res
        def _hud_measure(s, sz):
            return _hud_bbox_wh(s, sz)[0]
        row_h = max((_hud_bbox_wh(t.rpartition(" ")[0], csize)[1] for t in texts), default=float(csize))
        line = max(csize * 1.35, row_h + 6.0)
        if self.args.background != "black":
            ribbon_h = max(int(py + 10 + size * 1.45), int(py + 3 + line * 2 + row_h * 0.35))
            rib = getattr(self, "_hud_top_ribbon", None)
            if rib is None or force:
                if rib is not None:
                    self.canvas.delete(rib)
                self._hud_top_ribbon = self.canvas.create_rectangle(
                    px, py, px + pw, ribbon_h,
                    fill="#000000", outline="", tags=("hud_ribbon",))
                self.canvas.tag_lower("hud_ribbon")
                self.canvas.tag_lower("bg")
        for key, spec in want.items():
            text, x, anchor = spec[:3]
            if force or self.hud_text.get(key) != text:
                for it in self.hud_items.get(key, []):
                    self.canvas.delete(it)
                self.hud_items[key] = vtext(self.canvas, text, x, py + 10, size,
                                            anchor=anchor, tags=("hud",))
                self.hud_text[key] = text
        # Cindy, Dec 16: UFO pair at the far left, WIN pair at the far right
        # Cindy, Dec 16: about 1.5 inches (140 px at 1440 wide) in from the edges;
        # the label word is white, the number keeps its red/green colour.
        inset = pw * 140.0 / 1440.0
        gap_px = 8.0
        left_side, right_side = ("win", "ufo") if rtl else ("ufo", "win")
        left_limit = want[left_k][1] - _hud_measure(want[left_k][0], size) / 2.0
        right_limit = want[right_k][1] + _hud_measure(want[right_k][0], size) / 2.0
        col_gap = max(18.0, _hud_measure("   ", csize))
        def _side_cols(side_key):
            parts = [t.rpartition(" ") for t, _ in pairs[side_key]]
            mw_bare = max(_hud_measure(w, csize) for w, _, _ in parts)
            mn_bare = max(_hud_measure(n, csize) for _, _, n in parts)
            mw = mw_bare + col_gap
            mn = mn_bare + col_gap
            return mw, mn, mw_bare, mn_bare

        lmw, lmn, lmw_b, lmn_b = _side_cols(left_side)
        rmw, rmn, rmw_b, rmn_b = _side_cols(right_side)
        left_w = (lmn + lmw_b) if rtl else (lmw + lmn_b)
        right_w = (rmw + rmn_b) if rtl else (rmn + rmw_b)
        left_x = px + inset
        if left_x + left_w > left_limit - gap_px:
            left_x = max(px + 4, left_limit - gap_px - left_w)
        right_x = px + pw - inset
        if right_x - right_w < right_limit + gap_px:
            right_x = min(px + pw - 4, right_limit + gap_px + right_w)
        for side, ex, anchor, mw, mn, mn_b in (
            (left_side, left_x, "w", lmw, lmn, lmn_b),
            (right_side, right_x, "e", rmw, rmn, rmn_b),
        ):
            col_sig = (csize, round(mw, 1), round(mn, 1))
            for row, (text, fill) in enumerate(pairs[side]):
                key = f"{side}{row}"
                if force or self.hud_text.get(key) != text or self.hud_csize.get(key) != col_sig:
                    for it in self.hud_items.get(key, []):
                        self.canvas.delete(it)
                    word, _, num = text.rpartition(" ")
                    word_col = TEXT_COLOR
                    yy = py + 3 + row * line
                    if anchor == "w":
                        if rtl:
                            items = vtext(self.canvas, num, ex + mn_b, yy, csize, anchor="e",
                                          fill=fill, tags=("hud",))
                            wx = ex + mn
                            items += vtext(self.canvas, word, wx, yy, csize, anchor="w",
                                           fill=word_col, tags=("hud",))
                        else:
                            items = vtext(self.canvas, word, ex, yy, csize, anchor="w",
                                          fill=word_col, tags=("hud",))
                            nx = ex + mw + mn_b
                            items += vtext(self.canvas, num, nx, yy, csize, anchor="e",
                                           fill=fill, tags=("hud",))
                    else:
                        if rtl:
                            items = vtext(self.canvas, word, ex, yy, csize, anchor="e",
                                          fill=word_col, tags=("hud",))
                            nx = ex - mw
                            items += vtext(self.canvas, num, nx, yy, csize, anchor="e",
                                           fill=fill, tags=("hud",))
                        else:
                            items = vtext(self.canvas, num, ex, yy, csize, anchor="e",
                                          fill=fill, tags=("hud",))
                            wx = ex - mn
                            items += vtext(self.canvas, word, wx, yy, csize, anchor="e",
                                           fill=word_col, tags=("hud",))
                    self.hud_items[key] = items
                    self.hud_text[key] = text
                    self.hud_csize[key] = col_sig
        if self.args.background != "black" and getattr(self, "_hud_top_ribbon", None) is not None:
            self.canvas.tag_lower("hud_ribbon")
            self.canvas.tag_lower("bg")
            self.canvas.tag_raise("hud")
        self.update_side_clock(force=force)

    def update_side_clock(self, force=False):
        """Cindy 19:25 UTC Dec 17: horizontal bottom-edge date followed by
        24-hour time + zone in Consolas, starting after icon panic behind the
        gameplay.  Version B uses muted medium gray (#808080); Version A picks
        whichever of black (#000000), white (#ffffff), or gray (#808080) has
        the highest contrast against the underlying background strip."""
        show = bool(getattr(self, "panic", False))
        if not show:
            if self.side_clock_items:
                for it in self.side_clock_items.values():
                    self.canvas.delete(it)
                self.side_clock_items = {}
                self.side_clock_state = None
            return
        dtext, ttext = side_clock_texts()
        vert = is_vertical_clock_lang()
        state = (vert, dtext, ttext)
        if not force and self.side_clock_state == state and self.side_clock_items:
            return
        px, py, pw, ph = self.prim
        target_px = max(50, int(round(ph * 0.08125)))
        fam = "Consolas" if IS_WINDOWS else "DejaVu Sans Mono"
        if vert:
            longest = max(len(dtext), len(ttext), 1)
            max_h_px = max(24, int(round(ph * 0.88 / (longest * 0.62))))
            font_px = min(target_px, max_h_px)
            font = (fam, -font_px)
            margin = max(24, int(round(font_px * 0.72)))
            lx = px + margin
            rx = px + pw - margin
            cy = py + ph * 0.50
            if self.args.background == "black":
                fill_l = fill_r = SIDE_CLOCK_COLOR_B
            else:
                fill_l = fill_r = TEXT_COLOR
            if not self.side_clock_items or "date" not in self.side_clock_items or force:
                for it in self.side_clock_items.values():
                    self.canvas.delete(it)
                items = {}
                if self.args.background != "black":
                    rw = margin + font_px * 0.62
                    items["rib_l"] = self.canvas.create_rectangle(
                        px, py, px + rw, py + ph,
                        fill="#000000", outline="", tags=("side_clock_bg",))
                    items["rib_r"] = self.canvas.create_rectangle(
                        px + pw - rw, py, px + pw, py + ph,
                        fill="#000000", outline="", tags=("side_clock_bg",))
                items["date"] = self.canvas.create_text(
                    lx, cy, text=dtext, fill=fill_l,
                    font=font, angle=90, anchor="c", tags=("side_clock",))
                items["time"] = self.canvas.create_text(
                    rx, cy, text=ttext, fill=fill_r,
                    font=font, angle=270, anchor="c", tags=("side_clock",))
                self.side_clock_items = items
                self.canvas.tag_lower("side_clock")
                if self.args.background != "black":
                    self.canvas.tag_lower("side_clock_bg")
                self.canvas.tag_lower("bg")
            else:
                self.canvas.itemconfigure(self.side_clock_items["date"], text=dtext)
                self.canvas.itemconfigure(self.side_clock_items["time"], text=ttext)
        else:
            rtl = is_rtl_lang()
            d_disp = dtext.replace(". ", " ").rstrip(".") if rtl else dtext
            line = f"{d_disp}    {ttext}"
            max_w_px = max(24, int(round(pw * 0.88 / (max(1, len(line)) * 0.62))))
            font_px = min(target_px, max_w_px)
            _clk_bold = _locale_uses_system_font()
            font = (fam, -font_px, "bold") if _clk_bold else (fam, -font_px)
            margin = max(24, int(round(font_px * 0.72)))
            cx = px + pw * 0.50
            by = py + ph - margin
            if self.args.background == "black":
                fill_col = SIDE_CLOCK_COLOR_B
            else:
                fill_col = TEXT_COLOR
            if rtl:
                if not self.side_clock_items or "clock_date" not in self.side_clock_items or force:
                    for it in self.side_clock_items.values():
                        self.canvas.delete(it)
                    items = {}
                    if self.args.background != "black":
                        items["rib_b"] = self.canvas.create_rectangle(
                            px, by - font_px * 0.68, px + pw, py + ph,
                            fill="#000000", outline="", tags=("side_clock_bg",))
                    try:
                        fnt = tkfont.Font(root=self.root, family=fam, size=-font_px, weight=("bold" if _clk_bold else "normal"))
                        tw = fnt.measure(ttext)
                        dw = fnt.measure(d_disp)
                        gw = fnt.measure("    ")
                    except Exception:
                        tw = len(ttext) * font_px * 0.56
                        dw = len(d_disp) * font_px * 0.56
                        gw = 4 * font_px * 0.56
                    x0 = cx - (tw + gw + dw) * 0.5
                    items["clock_time"] = self.canvas.create_text(
                        x0, by, text=ttext, fill=fill_col,
                        font=font, angle=0, anchor="w", tags=("side_clock",))
                    items["clock_date"] = self.canvas.create_text(
                        x0 + tw + gw, by, text=d_disp, fill=fill_col,
                        font=font, angle=0, anchor="w", tags=("side_clock",))
                    self.side_clock_items = items
                    self.canvas.tag_lower("side_clock")
                    if self.args.background != "black":
                        self.canvas.tag_lower("side_clock_bg")
                    self.canvas.tag_lower("bg")
                else:
                    self.canvas.itemconfigure(self.side_clock_items["clock_time"], text=ttext)
                    self.canvas.itemconfigure(self.side_clock_items["clock_date"], text=d_disp)
            else:
                if not self.side_clock_items or "clock" not in self.side_clock_items or force:
                    for it in self.side_clock_items.values():
                        self.canvas.delete(it)
                    items = {}
                    if self.args.background != "black":
                        items["rib_b"] = self.canvas.create_rectangle(
                            px, by - font_px * 0.68, px + pw, py + ph,
                            fill="#000000", outline="", tags=("side_clock_bg",))
                    items["clock"] = self.canvas.create_text(
                        cx, by, text=line, fill=fill_col,
                        font=font, angle=0, anchor="c", tags=("side_clock",))
                    self.side_clock_items = items
                    self.canvas.tag_lower("side_clock")
                    if self.args.background != "black":
                        self.canvas.tag_lower("side_clock_bg")
                    self.canvas.tag_lower("bg")
                else:
                    self.canvas.itemconfigure(self.side_clock_items["clock"], text=line)
        self.side_clock_state = state

    # ---- spawning ----------------------------------------------------------
    def spawn_saucer(self, small, at=None):
        c = self.canvas
        # Cindy 04:32 UTC Dec 17: UFOs enter from random places on all four edges
        # (fair edge pick by exponential race, exponential spot along the edge).
        speed = 115.0 if small else 70.0
        edge = fair_choice(("left", "right", "top", "bottom"))
        if edge == "left":
            x, y, vx, vy = -25.0, exp_between(self.H * 0.1, self.H * 0.9), speed, 0.0
        elif edge == "right":
            x, y, vx, vy = self.W + 25.0, exp_between(self.H * 0.1, self.H * 0.9), -speed, 0.0
        elif edge == "top":
            x, y, vx, vy = exp_between(self.W * 0.1, self.W * 0.9), -25.0, exp_signed(speed * 0.6), speed
        else:
            x, y, vx, vy = exp_between(self.W * 0.1, self.W * 0.9), self.H + 25.0, exp_signed(speed * 0.6), -speed
        if at is not None:              # an Asteroids shortcut icon turned saucer
            x, y = at
            edge = "icon"
        s = Saucer(small, x, y, vx, vy)
        s.edge = edge
        now = time.monotonic()
        s.turn_t = now + wait_time(2.5)
        s.shot_t = now + wait_time(1.8 if small else 2.6)
        s.leave_t = now + wait_time(75.0)
        self._saucer_seq = getattr(self, "_saucer_seq", 0) + 1
        s.tag = f"saucer{self._saucer_seq}"
        sc = s.scale
        s.plane = False          # airplanes removed at Cindy's request
        shape = PLANE_SHAPE if s.plane else SAUCER_SHAPE
        flip = -1.0 if (s.plane and s.vx < 0) else 1.0
        for stroke in shape:
            _poly(c, [(px * sc * flip, py * sc) for px, py in stroke], x, y,
                  width=2 if not small else 1.5, tags=("saucer", s.tag))
        self.saucers.append(s)

    def spawn_wave(self):
        cap = 3                 # Cindy 18:11 UTC Dec 16: cap simultaneous UFOs at 3 (was 9)
        left = self._ufo_force() - getattr(self, "saucers_spawned", 0)
        if left <= 0:
            return                      # the round's UFO force is used up
        # Cindy 18:20 UTC Dec 16: original 15:29 UTC wave sizes (geometric); only the cap is 3
        if self.defender_arrived:
            n = min(geometric(0.4), 6)
        else:
            n = min(geometric(0.55), 3) + (1 if not self.saucers else 0)
        n = min(n, left)
        for _ in range(n):
            if len(self.saucers) >= cap:
                break
            self.spawn_saucer(small=chance(0.3))
            self.saucers_spawned = getattr(self, "saucers_spawned", 0) + 1
        self.log(f"wave of {n} (now {len(self.saucers)} saucers)")

    def launch_ship(self):
        c = self.canvas
        px, py, pw, ph = self.prim
        x, y = px + 34, py + ph - 34
        self.ship = {"x": x, "y": y, "vx": 0.0, "vy": -90.0, "a": -math.pi / 2,
                     "fire_t": time.monotonic() + 0.8, "thrust": False}
        self.ship_item = c.create_line(0, 0, 0, 0, fill=DRAW_COLOR, width=2, joinstyle="round",
                                       tags=("ship",))
        self.flame_item = c.create_line(0, 0, 0, 0, fill=DRAW_COLOR, width=1.5, tags=("ship",))
        logo = []
        for stroke in WINDOWS_LOGO:
            logo.append(_poly(c, stroke, x, y, width=2, tags=("fx",)))
        for it in logo:
            self.labels.append((it, time.monotonic() + 1.4))
        if not self.defender_arrived:
            self.defender_arrived = True
            self.next_wave = time.monotonic() + wait_time(4.0)   # ...and more aliens arrive
        self.log("defender ship launched")

    def draw_ship(self):
        s = self.ship
        a, x, y = s["a"], s["x"], s["y"]
        ca, sa = math.cos(a), math.sin(a)

        def p(fx, fy):
            return x + fx * ca - fy * sa, y + fx * sa + fy * ca
        pts = [p(16, 0), p(-10, 9), p(-6, 0), p(-10, -9), p(16, 0)]
        self.canvas.coords(self.ship_item, *[v for pt in pts for v in pt])
        if s["thrust"] and (self.frame_no % 4) < 2:
            fl = [p(-7, 4), p(-16, 0), p(-7, -4)]
            self.canvas.coords(self.flame_item, *[v for pt in fl for v in pt])
            self.canvas.itemconfigure(self.flame_item, state="normal")
        else:
            self.canvas.itemconfigure(self.flame_item, state="hidden")

    def make_wall(self):
        """Pick a site and plan one Anthropic house. Cindy 18:54 UTC Dec 16: the builder
        lays two houses a round, so the site avoids any standing wall."""
        px, py, pw, ph = self.prim
        for _try in range(40):
            tx = exp_between(px + pw * 0.22, px + pw * 0.78 - 210)
            ty = exp_between(py + ph * 0.25, py + ph * 0.75 - 84)
            clash = False
            for o in self.walls:
                ow, oh = o.cols * o.bw, o.rows * o.bh
                if tx < o.x + ow + 60 and o.x < tx + ow + 60 and \
                        ty < o.y + oh + 60 and o.y < ty + oh + 60:
                    clash = True
                    break
            if not clash:
                break
        trap = chance(0.4)
        wall = Wall(tx, ty, trap)
        self._wall_seq = getattr(self, "_wall_seq", 0) + 1
        wall.tag = f"wall{self._wall_seq}"
        order = TRAP_ORDER if trap else SAFE_ORDER
        p = 0.42 if trap else 0.5
        plan = []
        for col in range(wall.cols):                       # roof
            plan.append((tx + col * wall.bw, ty))
        for row in range(1, wall.rows):                    # two pillars
            plan.append((tx, ty + row * wall.bh))
            plan.append((tx + (wall.cols - 1) * wall.bw, ty + row * wall.bh))
        wall.plan = [(bx, by, pick(order, p)) for bx, by in plan]
        self.walls.append(wall)
        self.houses_built = getattr(self, "houses_built", 0) + 1
        self.log(f"house {self.houses_built} planned (trap={trap})")
        return wall

    def _is_hypertorus_bg(self):
        return bool(IS_LINUX and getattr(self, "_linux_live_bg_win", None) is not None)

    def _point_on_torus_ribbon(self, x, y, radius=14):
        info = getattr(self, "_linux_live_bg_rgb", None)
        if not info:
            return False
        rgb, bw, bh = info
        ix, iy = int(x), int(y)
        for dx, dy in ((0, 0), (radius, 0), (-radius, 0), (0, radius), (0, -radius)):
            px, py = ix + dx, iy + dy
            if 0 <= px < bw and 0 <= py < bh:
                off = (py * bw + px) * 3
                if rgb[off] + rgb[off + 1] + rgb[off + 2] > 45:
                    return True
        return False

    def start_builder(self):
        c = self.canvas
        # Cindy 18:55 UTC Dec 16: two enclosures per trip when no walls are already up
        # Cindy 18:57 UTC Dec 16: not always two, but with high probability (90%, geometric try)
        pair = (not any(o.standing() or not o.complete for o in self.walls)) and chance(0.9)
        self.builder_trips = getattr(self, "builder_trips", 0) + 1
        wall = self.make_wall()
        tx, ty = wall.x, wall.y
        sx = -30 if chance(0.5) else self.W + 30
        self.builder = {"x": sx, "y": ty - 40, "wall": wall, "state": "fly", "pair": pair,
                        "next_brick": 0.0, "beam": None}
        for stroke in ANTHROPIC_SHAPE:
            _poly(c, stroke, sx, ty - 40, width=2, tags=("builder",))
        self.builder["beam"] = c.create_line(0, 0, 0, 0, fill=DRAW_COLOR, width=1, dash=(3, 3),
                                             state="hidden", tags=("builder",))
        # Cindy 17:58/17:59 UTC Dec 16: no floor yet; in AD the builder lays the whole marble
        # floor when it arrives at the site, then builds the wall on top of it.
        self.builder_used = True          # one builder at a time

    def destroy_builder(self, by="ufo"):
        """The Anthropic builder was shot: it is gone for the rest of the round
        and lays no more bricks; walls already built stay."""
        b = self.builder
        if b is None:
            return
        self.explode(b["x"], b["y"], n=16, length=10)
        self.canvas.delete("builder")
        w = b["wall"]
        if not w.complete:
            w.plan = []
            w.complete = True
            w.end_t = time.monotonic() + wait_time(70.0)
            self.drop_unlaid_floor(w)
        self.builder = None
        self.builder_used = True
        self.builder_dead = True          # counts as a dead icon for WIN
        if by == "ufo":
            # icon value plus 10 for every brick on screen at that moment
            self.score_ufo += 100 + 10 * self.bricks_on_screen()
        # a WIN bullet: dead icon, but no points to either side
        self.log(f"builder destroyed by {by}: no more walls this round")

    def draw_floor(self, wall):
        """Cindy, Dec 16 11:14: white marble floor under the wall: white / off-white
        slabs with soft gray veining and subtle tile seams, so the bricks stand out
        from the background. Decoration only: icons move over it, shots pass as before."""
        c = self.canvas
        pad = 6
        x0 = wall.x - pad
        y0 = wall.y - pad
        x1 = wall.x + wall.cols * wall.bw + pad
        y1 = wall.y + wall.rows * wall.bh + pad
        slabs = ("#f7f7f5", "#efefec", "#fbfbf9", "#e9e9e6")
        veins = ("#c9c9c6", "#d6d6d3", "#bcbcb8")
        seam = "#cfcfcc"
        items = []
        # base: the interior floor only (inside the brick ring); the tiles under the
        # bricks are drawn per brick in draw_floor_tile and go when the brick goes
        items.append(c.create_rectangle(wall.x + wall.bw, wall.y + wall.bh,
                                        wall.x + (wall.cols - 1) * wall.bw,
                                        wall.y + wall.rows * wall.bh + pad,
                                        fill=slabs[0], outline="",
                                        tags=("wall", wall.tag, "floor")))
        tile_w, tile_h = 44, 30
        row = 0
        x0, y0 = wall.x + wall.bw, wall.y + wall.bh
        x1, y1 = wall.x + (wall.cols - 1) * wall.bw, wall.y + wall.rows * wall.bh + pad
        y = y0
        while y < y1:
            yb = min(y + tile_h, y1)
            col = 0
            x = x0 + (-tile_w / 2 if row % 2 else 0)
            while x < x1:
                xa, xe = max(x, x0), min(x + tile_w, x1)
                if xe - xa > 1:
                    items.append(c.create_rectangle(xa, y, xe, yb, fill=slabs[(row + col) % len(slabs)],
                                                    outline=seam, width=1,
                                                    tags=("wall", wall.tag, "floor")))
                    for v in range(3):
                        vx = xa + 4 + ((row * 7 + col * 11 + v * 13) % max(1, int(xe - xa - 12)))
                        vy = y + 4 + ((row * 5 + col * 3 + v * 9) % max(1, int(yb - y - 10)))
                        items.append(c.create_line(vx, vy + 5, vx + 5, vy + 2, vx + 9, vy + 4, vx + 13, vy,
                                                   fill=veins[(row + col + v) % len(veins)], width=1,
                                                   smooth=True, tags=("wall", wall.tag, "floor")))
                x += tile_w
                col += 1
            y = yb
            row += 1
        wall.floor_items = items
        # Cindy 17:21 UTC Dec 16: the marble floor belongs to its bricks. Each planned brick
        # position owns the floor tile under it (the pad border goes with the
        # nearest edge brick); the interior floor stays until the whole wall goes.
        wall.floor_tiles = {}
        wall.floor_plan = [(bx, by) for bx, by, _m in wall.plan]
        for ic in self.icons:          # keep icons above the floor
            if ic.tag:
                c.tag_raise(ic.tag)

    def draw_floor_tile(self, wall, b):
        """Marble tile under brick b (AD only). Removed when the brick goes."""
        c = self.canvas
        pad = 6
        x0, y0 = b.x, b.y
        x1, y1 = b.x + b.w, b.y + b.h
        wl, wt = wall.x - pad, wall.y - pad
        wr = wall.x + wall.cols * wall.bw + pad
        wb = wall.y + wall.rows * wall.bh + pad
        if b.x <= wall.x + 0.5:
            x0 = wl
        if b.x + b.w >= wall.x + wall.cols * wall.bw - 0.5:
            x1 = wr
        if b.y <= wall.y + 0.5:
            y0 = wt
        if b.y + b.h >= wall.y + wall.rows * wall.bh - 0.5:
            y1 = wb
        k = len(wall.floor_tiles)
        items = [c.create_rectangle(x0, y0, x1, y1, fill=("#f7f7f5", "#efefec", "#fbfbf9")[k % 3],
                                    outline="#cfcfcc", width=1,
                                    tags=("wall", wall.tag, "floor"))]
        vx, vy = x0 + 4, y0 + 3
        items.append(c.create_line(vx, vy + 4, vx + 6, vy + 1, vx + 11, vy + 3, vx + 16, vy,
                                   fill=("#c9c9c6", "#d6d6d3", "#bcbcb8")[k % 3], width=1,
                                   smooth=True, tags=("wall", wall.tag, "floor")))
        wall.floor_tiles[(round(b.x), round(b.y))] = items
        b.floor_key = (round(b.x), round(b.y))
        for it in b.items:
            c.tag_raise(it)
        for ic in self.icons:
            if ic.tag:
                c.tag_raise(ic.tag)

    def drop_floor_tile(self, b):
        """Remove the marble tile under a brick that was destroyed or disappeared."""
        key = getattr(b, "floor_key", None)
        if key is None:
            return
        for w in self.walls:
            tiles = getattr(w, "floor_tiles", None)
            if tiles and key in tiles and b in w.bricks:
                for it in tiles.pop(key):
                    self.canvas.delete(it)
                break
        b.floor_key = None

    def drop_unlaid_floor(self, wall):
        """Planned bricks that were never laid own no floor: remove their tiles."""
        tiles = getattr(wall, "floor_tiles", None)
        if tiles is None:
            return
        laid = {(round(b.x), round(b.y)) for b in wall.bricks}
        for bx, by in getattr(wall, "floor_plan", []):
            key = (round(bx), round(by))
            if key not in laid and key in tiles:
                for it in tiles.pop(key):
                    self.canvas.delete(it)

    def lay_brick(self, wall, bx, by, material):
        c = self.canvas
        color, hits, _, _ = MATERIALS[material]
        dashed = chance(0.5)
        if not dashed:
            hits += geometric(0.6) - 1
        b = Brick(bx, by, wall.bw, wall.bh, material, hits)
        b.dashed = dashed
        j = 1 if wall.trap else 0      # the subtle tell: trap mortar is a hair crooked
        if dashed:
            # old dashed/open outline brick
            dash = {"dash": (3, 3)}
            if material in ("white_sand", "yellow_sand"):
                # faint gray outline so light dashed bricks stand out on the marble floor
                b.items.append(c.create_rectangle(bx, by, bx + wall.bw, by + wall.bh,
                                                  outline="#8a8a86", width=1, tags=("wall", wall.tag)))
            b.items.append(c.create_rectangle(bx + 1, by + 1, bx + wall.bw - 1, by + wall.bh - 1,
                                              outline=color, width=2, tags=("wall", wall.tag), **dash))
            b.items.append(c.create_line(bx + 4, by + wall.bh / 2 + j, bx + wall.bw - 4,
                                         by + wall.bh / 2 - j, fill=color, width=1,
                                         tags=("wall", wall.tag), **dash))
        else:
            # whole, solid-filled brick with a darker mortar edge
            edge = {"earth": "#4a2e14", "red_clay": "#6e2206", "gray_clay": "#4e4e4e",
                    "yellow_sand": "#8a7326", "white_sand": "#8c8672"}.get(material, color)
            b.items.append(c.create_rectangle(bx + 1, by + 1, bx + wall.bw - 1, by + wall.bh - 1,
                                              outline=edge, fill=color, width=1, tags=("wall", wall.tag)))
        wall.bricks.append(b)
        if getattr(wall, "floor_tiles", None) is not None:
            key = (round(b.x), round(b.y))
            if key in wall.floor_tiles:      # floor was laid first: the brick owns its tile
                b.floor_key = key
                for it in b.items:
                    c.tag_raise(it)
            else:
                self.draw_floor_tile(wall, b)
        # Cindy 19:19 UTC Dec 16: icons and their dots always show over the bricks (BC too)
        for ic in self.icons:
            if ic.tag:
                c.tag_raise(ic.tag)

    def crumble(self, wall, b, gentle=False):
        if not b.alive:
            return
        if getattr(b, "dashed", False) and not gentle:
            b.leak = max(b.leak, 0.01)
            return
        b.alive = False
        self.drop_floor_tile(b)
        color, _, speed, _ = MATERIALS[b.material]
        for it in b.items:
            self.canvas.delete(it)
        b.items = []
        hz = "sand" if getattr(b, "dashed", False) else "heavy"
        bx, by = b.x + b.w / 2, b.y + b.h / 2
        # the brick itself breaks loose as a chunk, then splits into debris
        # (Earth: falls with gravity; Space: radiates outward in polar
        # coordinates from the wall center with Weibull radial distance)
        in_space = (self.args.background == "black")
        wcx = (wall.zone[0] + wall.zone[2]) * 0.5
        wcy = (wall.zone[1] + wall.zone[3]) * 0.5
        item = self.particles.take()
        if item is not None:
            self.canvas.itemconfigure(item, fill=color, width=3)
            if in_space:
                vx, vy = space_radial_velocity(wcx, wcy, bx, by, life=1.1, scale=75.0, shape=1.5)
                chunk_grav = 0.0
            else:
                vx, vy, chunk_grav = exp_signed(25.0), 10.0, 300.0
            self.particles.live.append([item, bx, by, vx, vy, 0.0,
                                        angle(-3, 3), b.w * 0.8, 1.1, chunk_grav, hz])
        frag_n = 5 if gentle else 8
        frag_life = 0.9 / speed + 0.4
        if in_space:
            for _ in range(frag_n):
                it = self.particles.take()
                if it is None:
                    break
                self.canvas.itemconfigure(it, fill=color, width=2)
                life_i = min(frag_life * 2.5, max(0.25, wait_time(frag_life)))
                vx, vy = space_radial_velocity(
                    wcx, wcy, bx, by, life=life_i, scale=65.0 * speed, shape=1.5, jitter=0.22)
                self.particles.live.append([
                    it, bx, by, vx, vy, angle(), angle(-6, 6), 3.0, life_i, 0.0, hz])
        else:
            self.explode(bx, by, n=frag_n, color=color,
                         speed=30 * speed, life=frag_life, length=3,
                         gravity=260 * speed, hazard=hz)

    def collapse(self, wall):
        # Not every trap destroys what is inside: when it starts collapsing,
        # the sand bricks (yellow + white) may leak away and open a gap the
        # trapped icons escape through.  Escape odds grow with the share of
        # sand in the wall; decided by one geometric try (memoryless rule).
        sand = [b for b in wall.bricks if getattr(b, "dashed", False)]
        share = len(sand) / max(1, len(wall.bricks))
        if wall.occupants and sand and chance(min(0.9, share * 1.5)):
            self.log(f"trap leak: sand share {share:.2f}, {len(wall.occupants)} icons escape")
            for b in sand:
                self.crumble(wall, b)
            for b in wall.bricks:           # the rest of the trap gives way soon after
                if b.alive and chance(0.5):
                    self.crumble(wall, b)
            now = time.monotonic()
            cx = (wall.zone[0] + wall.zone[2]) / 2.0
            for ic in list(wall.occupants):
                ic.sheltered = None
                ic.slot = None
                ic.target_wall = None
                away = -1.0 if ic.x < cx else 1.0
                if abs(ic.x - cx) < 4:
                    away = -1.0 if chance(0.5) else 1.0
                ic.heading = 0.0 if away > 0 else math.pi
                ic.heading += angle(-0.35, 0.35)
                ic.speed = 150.0
                ic.vx = math.cos(ic.heading) * 150.0
                ic.vy = math.sin(ic.heading) * 150.0
                ic.mode = "red"          # Cindy 18:41 UTC Dec 16: never leave a wall on green
                ic.leaving = False
                ic.mode_t = now + wait_time(1.5)
            wall.occupants = []
            wall.trap = False
            wall.end_t = now + 1.0
            self.stats["escapes"] = self.stats.get("escapes", 0) + 1
            return
        self.log(f"trap wall collapses on {len(wall.occupants)} icons")
        for b in wall.bricks:
            self.crumble(wall, b)
        x0, y0, x1, y1 = wall.zone
        for ic in list(wall.occupants):
            self.kill_icon(ic, by="ufo")
        wall.occupants = []

    def kill_icon(self, ic, by="ufo"):
        if not ic.alive:
            return
        ic.alive = False
        self.stats["kills"] += 1
        self.kills_this_set += 1
        if by == "ufo":
            self.score_ufo += 100
        self.explode(ic.x, ic.y, n=14, speed=120)
        if ic.sheltered and ic in ic.sheltered.occupants:
            ic.sheltered.occupants.remove(ic)
        ic.sheltered = None
        ic.target_wall = None
        if (ic.x, ic.y) == ic.home:
            # Cindy 17:40 UTC Dec 16: in AD (wallpaper) the fallen M and its head are white; BC keeps DIM
            crater_col = "#ffffff" if self.args.background != "black" else DIM
            # a little crater where the game copy stood (the real icon is untouched)
            self.craters.append(self.canvas.create_line(
                ic.x - 12, ic.y + 12, ic.x - 6, ic.y + 6, ic.x, ic.y + 11, ic.x + 6, ic.y + 5,
                ic.x + 12, ic.y + 12, fill=crater_col, width=1.5, tags=("fx",)))
            # round head beside the M, just right of its rightmost stroke (ends at
            # ic.x + 12) with a small gap, level with the M's body (Cindy, Dec 16)
            self.craters.append(self.canvas.create_oval(
                ic.x + 15, ic.y + 4, ic.x + 23, ic.y + 12, outline=crater_col, width=1.5, tags=("fx",)))
        self.canvas.delete(ic.tag)
        ic.tag = None
        if not self.panic and self.kills_this_set >= getattr(self, "panic_after", 2):
            self.start_panic()

    def pick_panic_after(self):
        """Cindy 04:44 UTC Dec 17: panic starts after two or three dead icons, not
        always two.  One geometric try: 2 on success (p 0.5), otherwise 3."""
        n = 2 if chance(0.5) else 3
        return n

    def start_panic(self):
        self.panic = True
        now = time.monotonic()
        self._panic_start_t = now
        for ic in self.alive_icons():
            self._add_pilot(ic)
            # names disappear once the icons start moving (Cindy, Dec 16)
            if getattr(ic, "photo_nolabel", None) is not None and getattr(ic, "image_item", None):
                self.canvas.itemconfigure(ic.image_item, image=ic.photo_nolabel)
                self.canvas.move(ic.image_item, 0, ic.nolabel_dy)
            if getattr(ic, "label_item", None):
                self.canvas.itemconfigure(ic.label_item, state="hidden")
            ic.mode_t = now
            ic.shot_t = now + wait_time(2.8)
            ic.heading = angle()
        if self.theme == "windows" and self.defender_due is not None:
            self.defender_due = min(self.defender_due, now + wait_time(25.0))
        if IS_LINUX and getattr(self, "linux_bag_sprites", None):
            self._linux_bag_queue = list(self.linux_bag_sprites)
            self._linux_bag_emitted = 0
            bag_ic = None
            for ic in self.icons:
                if "software" in str(getattr(ic, "label", "")).lower():
                    bag_ic = ic
                    break
            if bag_ic is not None:
                self._linux_bag_last_pos = (bag_ic.x, bag_ic.y)
            else:
                self._linux_bag_last_pos = (self.prim[0] + self.prim[2] * 0.2, self.prim[1] + self.prim[3] * 0.5)
            # Spread release over ~12-24 s so all icons are out by the time the defender arrives
            span = 12.0 + min(12.0, wait_time(8.0))
            self._linux_bag_end_t = now + span
            self._linux_bag_next_t = now + 0.15
            self.log("panic: queued {} icons to fly out of Ubuntu Software bag over {:.1f}s".format(
                len(self._linux_bag_queue), span))
        self.log("panic: icons start moving")

    # ---- pilots ------------------------------------------------------------
    def decide(self, ic, now):
        """Pick where the pilot flies next.  Windows dots bumble on purpose."""
        sau, dist = self.nearest(self.saucers, ic.x, ic.y)
        walls = [w for w in self.walls if w.standing() and w.free_slot() is not None]
        # Cindy 18:50 UTC Dec 16 (comedy): the Recycle Bin races to a standing wall and hides
        # there on green as long as it can; it only turns yellow/red to leave when
        # it is the last real icon alive.
        is_bin = "recycle" in str(getattr(ic, "label", "")).lower()
        # Cindy 18:51 UTC Dec 16: but not always: with fewer than 5 icons alive the bin acts
        # like any other icon and its dot can go yellow or red.
        bin_hides = is_bin and self.icons_alive_count() >= 5
        if bin_hides and ic.sheltered is not None and not getattr(ic, "leaving", False):
            ic.mode = "green"
            ic.mode_t = now + wait_time(3.0)
            return
        if bin_hides and ic.sheltered is None and walls:
            w, _ = self.nearest(walls, ic.x, ic.y)
            ic.target_wall = w
            ic.slot = w.free_slot()
            ic.mode = "green"
            ic.speed = 170.0              # it RACES for the wall
            ic.mode_t = now + wait_time(3.0)
            return
        if ic.sheltered is not None:
            if self.theme in ("linux", "other"):
                ic.mode_t = now + wait_time(3.0)
                return
            # Cindy 17:50 UTC Dec 16: a hiding icon never leaves while its dot is green.
            # Its dot first turns yellow or red (visible for a moment), then it leaves.
            if not getattr(ic, "leaving", False):
                ic.mode = pick(["green", "yellow", "red"], 0.6)
                if ic.mode == "green":
                    ic.mode_t = now + wait_time(3.0)
                    return
                ic.leaving = True
                ic.mode_t = now + 0.8
                return
            ic.leaving = False
            w = ic.sheltered
            if ic in w.occupants:
                w.occupants.remove(ic)
            ic.sheltered = None
            ic.slot = None
            ic.just_left = True
        if self.theme == "windows":
            if getattr(ic, "just_left", False):
                ic.just_left = False   # Cindy 18:41 UTC Dec 16: walk out on the yellow/red it showed
            else:
                ic.mode = pick(["green", "yellow", "red"], 0.45)
            ic.target_wall = None
            if ic.mode == "green":
                if walls and chance(0.6):
                    w, _ = self.nearest(walls, ic.x, ic.y)
                    ic.target_wall = w
                    ic.slot = w.free_slot()
                elif sau:
                    ic.heading = math.atan2(ic.y - sau.y, ic.x - sau.x) + angle(-0.7, 0.7)
                ic.speed = 85.0
            elif ic.mode == "yellow":
                ic.heading = angle()
                ic.speed = 55.0
            else:
                if sau:
                    ic.heading = math.atan2(sau.y - ic.y, sau.x - ic.x) + angle(-0.35, 0.35)
                ic.speed = 70.0
            ic.mode_t = now + wait_time(2.2)
        else:
            # Linux penguins, and carousel horses on other systems, steer sensibly
            ic.target_wall = None
            if walls and chance(0.7):
                w, _ = self.nearest(walls, ic.x, ic.y)
                ic.target_wall = w
                ic.slot = w.free_slot()
            elif sau:
                ic.heading = math.atan2(ic.y - sau.y, ic.x - sau.x) + angle(-0.25, 0.25)
            if self._is_hypertorus_bg():
                if getattr(ic, "in_torus_vortex", False):
                    ic.mode = "red"
                else:
                    ic.mode = pick(["green", "yellow"], 0.65)
            else:
                ic.mode = "green"
            ic.speed = 80.0
            ic.mode_t = now + wait_time(1.5)

    def danger_point(self, ic):
        """Nearest threat to ic: a saucer, an alien shot, or falling brick debris."""
        best, bd = None, 1e9
        for s in self.saucers:
            d = math.hypot(s.x - ic.x, s.y - ic.y)
            if d < bd:
                best, bd = (s.x, s.y), d
        for rec in self.bullets.live:
            if rec[6] == "ufo":
                d = math.hypot(rec[1] - ic.x, rec[2] - ic.y)
                if d < bd:
                    best, bd = (rec[1], rec[2]), d
        for p in self.particles.live:
            if len(p) > 10 and p[10] is not None:
                d = math.hypot(p[1] - ic.x, p[2] - ic.y)
                if d < bd:
                    best, bd = (p[1], p[2]), d
        return best, bd

    def maybe_shove(self, ic, now, alive):
        """Selfish icons: an icon may save itself by bumping a
        nearby icon that is closer to danger into the path of the threat, using
        it as a shield.  Occasional: exponential timer, geometric chance."""
        if now < ic.shove_t:
            return
        ic.shove_t = now + wait_time(7.0)
        danger, dd = self.danger_point(ic)
        if danger is None or dd > 320:
            return
        if geometric(0.5) > 2:          # only sometimes, even when tempted
            return
        dx, dy = danger[0] - ic.x, danger[1] - ic.y
        dn = math.hypot(dx, dy) or 1.0
        ux, uy = dx / dn, dy / dn
        victim, vd = None, 1e9
        for o in alive:
            if o is ic or o.sheltered is not None:
                continue
            ox, oy = o.x - ic.x, o.y - ic.y
            d = math.hypot(ox, oy)
            if d > 110 or d < 1:
                continue
            if math.hypot(o.x - danger[0], o.y - danger[1]) >= dd:
                continue                 # only one that is closer to the danger
            if d < vd:
                victim, vd = o, d
        if victim is None:
            return
        # push the neighbour onto the line between this icon and the danger
        tx, ty = ic.x + ux * (vd + 34), ic.y + uy * (vd + 34)
        px, py = tx - victim.x, ty - victim.y
        pn = math.hypot(px, py) or 1.0
        victim.vx += px / pn * 260 + ux * 60
        victim.vy += py / pn * 260 + uy * 60
        victim.bump_until = now + 0.35
        ic.vx -= ux * 70                 # the shover's own little recoil
        ic.vy -= uy * 70
        ic.bump_until = now + 0.25
        self.stats["shoves"] = self.stats.get("shoves", 0) + 1
        self.log(f"shove: {ic.label!r} bumps {victim.label!r}")

    def maybe_rescue(self, ic, now, alive):
        """Rescues happen only when directed by a pilot (AI dot on Windows,
        penguin/gnome on Linux): the pilot steers its icon to nudge another
        icon out of a shot's path or toward a wall.  Windows dots bumble, so
        their rescue sometimes goes wrong and pushes the other icon into
        danger instead.  Occasional: exponential timer, geometric chance."""
        if ic.pilot is None or now < ic.rescue_t:
            return
        ic.rescue_t = now + wait_time(6.0)
        walls = [w for w in self.walls if w.standing()]
        target, threat = None, None
        for o in alive:
            if o is ic or o.sheltered is not None:
                continue
            if math.hypot(o.x - ic.x, o.y - ic.y) > 120:
                continue
            dpt, dd = self.danger_point(o)
            if dpt is not None and dd < 260:
                target, threat = o, dpt
                break
        if target is None:
            return
        if self.theme == "windows" and chance(0.4):
            # bumbling dot: gets it wrong, nudges the other icon toward the danger
            dx, dy = threat[0] - target.x, threat[1] - target.y
            dn = math.hypot(dx, dy) or 1.0
            target.vx += dx / dn * 220
            target.vy += dy / dn * 220
            target.bump_until = now + 0.35
            ic.bump_until = now + 0.2
            self.stats["botched_rescues"] = self.stats.get("botched_rescues", 0) + 1
            self.log(f"rescue gone wrong: {ic.label!r} nudges {target.label!r} toward danger")
            return
        if geometric(0.6) > 2 and self.theme == "windows":
            return                                   # bumbling dot: hesitates, misses it
        w, wd = self.nearest(walls, target.x, target.y) if walls else (None, 1e9)
        if w is not None and wd < 320 and w.free_slot() is not None:
            sx, sy = w.slots()[w.free_slot()]
            dx, dy = sx - target.x, sy - target.y          # toward the wall
        else:
            dx, dy = threat[0] - target.x, threat[1] - target.y
            dn = math.hypot(dx, dy) or 1.0
            side = -1.0 if chance(0.5) else 1.0
            dx, dy = -dy / dn * side, dx / dn * side       # sideways, out of the shot's path
            dx += (target.x - threat[0]) / dn * 0.4
            dy += (target.y - threat[1]) / dn * 0.4
        dn = math.hypot(dx, dy) or 1.0
        push = 240.0 if self.theme in ("linux", "other") else 190.0
        target.vx += dx / dn * push
        target.vy += dy / dn * push
        target.bump_until = now + 0.35
        ic.vx += (target.x - ic.x) * 1.5                   # pilot steers its icon into the nudge
        ic.vy += (target.y - ic.y) * 1.5
        ic.bump_until = now + 0.25
        if self.theme == "windows" and isinstance(ic.pilot, int):
            ic.mode = "green"
        self.stats["rescues"] = self.stats.get("rescues", 0) + 1
        self.log(f"rescue: {ic.label!r} nudges {target.label!r} to safety")

    def step_icons(self, dt, now):
        c = self.canvas
        alive_now = self.alive_icons()
        blink = (self.frame_no // 6) % 2 == 0
        for ic in self.icons:
            if not ic.alive:
                continue
            if not self.panic:
                continue
            if now >= ic.mode_t:
                self.decide(ic, now)
            if ic.sheltered is None:
                self.maybe_shove(ic, now, alive_now)
                self.maybe_rescue(ic, now, alive_now)
            if ic.sheltered is not None:
                tvx = tvy = 0.0
            elif ic.target_wall is not None:
                w = ic.target_wall
                if not w.standing() or ic.slot is None:
                    ic.target_wall = None
                    ic.mode_t = now
                    tvx = tvy = 0.0
                else:
                    sx, sy = w.slots()[ic.slot]
                    dx, dy = sx - ic.x, sy - ic.y
                    d = math.hypot(dx, dy)
                    if d < 6:
                        taken = {o.slot for o in w.occupants}
                        if ic.slot in taken or len(w.occupants) >= 3:
                            ic.slot = w.free_slot()
                            if ic.slot is None:
                                ic.target_wall = None
                                ic.mode_t = now
                            tvx = tvy = 0.0
                        else:
                            w.occupants.append(ic)
                            ic.sheltered = w
                            ic.target_wall = None
                            ic.mode = "green"      # hiding starts green (Cindy 17:50 UTC Dec 16)
                            ic.leaving = False
                            self._move_icon(ic, sx, sy)
                            ic.vx = ic.vy = 0.0
                            tvx = tvy = 0.0
                            if w.trap and w.collapse_t is None:
                                w.collapse_t = now + wait_time(9.0)
                    else:
                        sp = min(ic.speed + 20, d * 2.5)
                        tvx, tvy = dx / d * sp, dy / d * sp
            else:
                tvx, tvy = math.cos(ic.heading) * ic.speed, math.sin(ic.heading) * ic.speed
            k = min(1.0, 3.0 * dt)
            ic.vx += (tvx - ic.vx) * k
            ic.vy += (tvy - ic.vy) * k
            if ic.sheltered is None and self._is_hypertorus_bg():
                cx = self.prim[0] + self.prim[2] * 0.5
                cy = self.prim[1] + self.prim[3] * 0.5
                rx, ry = cx - ic.x, cy - ic.y
                dist = math.hypot(rx, ry)
                ux, uy = (rx / dist, ry / dist) if dist > 1e-3 else (0.0, 1.0)
                touching = self._point_on_torus_ribbon(ic.x, ic.y, radius=14)
                grace_until = getattr(ic, "torus_grace_until", 0.0)
                if touching and now >= grace_until:
                    if not getattr(ic, "in_torus_vortex", False):
                        ic._torus_entry_ang = math.atan2(ic.y - cy, ic.x - cx)
                    ic.in_torus_vortex = True
                    ic.mode = "red"
                if getattr(ic, "in_torus_vortex", False):
                    # Caught by the swirling Clifford Torus ribbons: spiral into the center eye,
                    # then exit out the opposite side of the torus and restore to full size
                    if dist < 22.0:
                        self.explode(cx, cy, n=8, speed=70)
                        exit_ang = getattr(ic, "_torus_entry_ang", angle()) + math.pi + angle(-0.35, 0.35)
                        r_exit = min(self.prim[2], self.prim[3]) * 0.45
                        ex = cx + math.cos(exit_ang) * r_exit
                        ey = cy + math.sin(exit_ang) * r_exit
                        # Step outward if exit lands on a ribbon so it emerges cleanly in dark space
                        for _step in range(4):
                            if not self._point_on_torus_ribbon(ex, ey, radius=18):
                                break
                            r_exit += 24.0
                            ex = cx + math.cos(exit_ang) * r_exit
                            ey = cy + math.sin(exit_ang) * r_exit
                        ex = max(self.prim[0] + 36.0, min(self.prim[0] + self.prim[2] - 36.0, ex))
                        ey = max(self.prim[1] + 68.0, min(self.prim[1] + self.prim[3] - 115.0, ey))
                        self._move_icon(ic, ex, ey)
                        # Restore sprite to full size on exit
                        if getattr(ic, "image_item", None) is not None and getattr(ic, "photo_full", None) is not None:
                            base_ph = getattr(ic, "photo_nolabel", None) or ic.photo_full
                            c.itemconfigure(ic.image_item, image=base_ph)
                        ic._torus_scale = 1
                        ic.in_torus_vortex = False
                        ic.mode = "green"
                        ic.torus_grace_until = now + 4.0
                        ic.heading = exit_ang
                        ic.vx = math.cos(exit_ang) * 185.0
                        ic.vy = math.sin(exit_ang) * 185.0
                        self.explode(ex, ey, n=8, speed=85)
                        continue
                    r_max = max(240.0, min(self.prim[2], self.prim[3]) * 0.55)
                    prox = max(0.0, 1.0 - dist / (r_max * 1.35))
                    inward = 60.0 + 230.0 * (prox ** 1.5)
                    swirl = 55.0 + 190.0 * (prox ** 1.2)
                    ic.vx += (ux * inward - uy * swirl) * dt * 2.4
                    ic.vy += (uy * inward + ux * swirl) * dt * 2.4
                    spd_now = math.hypot(ic.vx, ic.vy)
                    if spd_now > 260.0:
                        ic.vx = ic.vx / spd_now * 260.0
                        ic.vy = ic.vy / spd_now * 260.0
                    if getattr(ic, "image_item", None) is not None and getattr(ic, "photo_full", None) is not None:
                        want_stage = 3 if dist < 42.0 else (2 if dist < 85.0 else 1)
                        cur_stage = getattr(ic, "_torus_scale", 1)
                        if want_stage != cur_stage:
                            base_ph = getattr(ic, "photo_nolabel", None) or ic.photo_full
                            if want_stage == 1:
                                c.itemconfigure(ic.image_item, image=base_ph)
                            else:
                                attr = "_torus_ph_{}".format(want_stage)
                                sub_ph = getattr(ic, attr, None)
                                if sub_ph is None:
                                    try:
                                        sub_ph = base_ph.subsample(want_stage, want_stage)
                                        self.sprite_photos.append(sub_ph)
                                        setattr(ic, attr, sub_ph)
                                    except Exception:
                                        sub_ph = base_ph
                                c.itemconfigure(ic.image_item, image=sub_ph)
                            ic._torus_scale = want_stage
                else:
                    # Not touching the swirling ribbons: actively stay away from the torus
                    spd_h = math.hypot(ic.vx, ic.vy)
                    hx_dir = (ic.vx / spd_h) if spd_h > 1.0 else math.cos(ic.heading)
                    hy_dir = (ic.vy / spd_h) if spd_h > 1.0 else math.sin(ic.heading)
                    ahead_ribbon = self._point_on_torus_ribbon(ic.x + hx_dir * 52.0, ic.y + hy_dir * 52.0, radius=22)
                    near_ribbon = self._point_on_torus_ribbon(ic.x, ic.y, radius=38)
                    if ahead_ribbon or near_ribbon:
                        # Steer outward away from the torus center and slide around its rim
                        repel = 210.0 if near_ribbon else 145.0
                        ic.vx += (-ux * repel - uy * 45.0) * dt * 2.5
                        ic.vy += (-uy * repel + ux * 45.0) * dt * 2.5
                        ic.heading = math.atan2(ic.vy, ic.vx)
                        if ic.mode != "yellow":
                            ic.mode = "yellow" 
            if ic.sheltered is None:
                nx, ny = ic.x + ic.vx * dt, ic.y + ic.vy * dt
                # Cindy 18:10 UTC Dec 16: icons bounce off the edges instead of wrapping
                hx0, hy0 = getattr(ic, "half", (15, 17))
                nx, ny, nvx, nvy, hx, hy = self.bounce(nx, ny, ic.vx, ic.vy, hx0 + 2, hy0 + 2)
                if hx or hy:
                    ic.vx, ic.vy = nvx, nvy
                    ic.heading = math.atan2(ic.vy, ic.vx)
                self._move_icon(ic, nx, ny)
            if ic.pilot == "horse":
                # carousel bob: the horse rides up and down its pole
                want = 3.0 * math.sin(now * 4.0 + ic.bob)
                for it in ic.horse_items:
                    c.move(it, 0, want - ic.bob_y)
                ic.bob_y = want
            if now < ic.bump_until and (self.frame_no % 2 == 0):
                # visible bump: a quick jitter while being shoved / recoiling
                c.move(ic.tag, exp_signed(3.0), exp_signed(3.0))
            if (self.theme == "windows" or self._is_hypertorus_bg()) and isinstance(ic.pilot, int):
                col = PILOT_COLORS[ic.mode if ic.sheltered else ("green" if ic.target_wall else ic.mode)]
                c.itemconfigure(ic.pilot, fill=col if blink else "#202020")
            if self.theme == "linux" and now >= ic.shot_t:
                ic.shot_t = now + wait_time(2.8)
                sau, dist = self.nearest(self.saucers, ic.x, ic.y)
                if sau and dist < 520:
                    a = math.atan2(sau.y - ic.y, sau.x - ic.x) + angle(-0.15, 0.15)
                    self.fire(ic.x + 14, ic.y - 30, a, 330.0, "def", life=1.6)

    # ---- one simulation step ----------------------------------------------
    def _step_linux_bag_release(self, now):
        """Release queued Ubuntu Software bag icons one by one from the moving Software icon."""
        if not getattr(self, "_linux_bag_queue", None):
            return
        if now < self._linux_bag_next_t:
            return
        bag_ic = None
        for ic in self.icons:
            if ic.alive and "software" in str(getattr(ic, "label", "")).lower():
                bag_ic = ic
                break
        if bag_ic is not None:
            bx, by = bag_ic.x, bag_ic.y
            self._linux_bag_last_pos = (bx, by)
        elif self._linux_bag_last_pos is not None:
            bx, by = self._linux_bag_last_pos
        else:
            bx, by = self.prim[0] + self.prim[2] * 0.2, self.prim[1] + self.prim[3] * 0.5

        blabel, bpng, bw, bh = self._linux_bag_queue.pop(0)
        k = self._linux_bag_emitted
        self._linux_bag_emitted += 1
        try:
            bph = self.tk.PhotoImage(master=self.root, data=bpng, format="png")
            self.sprite_photos.append(bph)
            bic = Icon(blabel, "real", bx, by)
            bic.half = (bw / 2.0, bh / 2.0)
            bic.cell_top = -bh / 2.0
            bic.tag = "icon{}".format(len(self.icons) + 1)
            bic.sprite = bph
            bic.photo_full = bph
            bic.image_item = self.canvas.create_image(
                bx, by, image=bph, tags=("icon", bic.tag))
            self._add_pilot(bic)
            ang = angle()
            spd = 175.0 + (k % 5) * 18.0
            bic.heading = ang
            bic.speed = spd
            bic.vx = math.cos(ang) * spd
            bic.vy = math.sin(ang) * spd
            bic.mode = "red"
            bic.mode_t = now + 0.8 + wait_time(0.9)
            bic.shot_t = now + wait_time(2.8)
            bic.torus_grace_until = now + 2.5
            self.icons.append(bic)
        except Exception:
            pass

        rem = len(self._linux_bag_queue)
        if rem > 0:
            time_left = max(0.25, self._linux_bag_end_t - now)
            avg_gap = time_left / rem
            self._linux_bag_next_t = now + min(time_left, max(0.15, wait_time(avg_gap)))

    def step(self, dt, now):
        c = self.canvas
        if IS_LINUX and self._linux_live_bg_win is not None:
            self._update_linux_live_bg(now)
        if IS_LINUX and self._linux_bag_queue:
            self._step_linux_bag_release(now)
        # waves
        # Cindy 05:09 UTC Dec 17: no UFOs before the icons are on screen (B drops them in late)
        if getattr(self, "_icons_pending", False) or not self.icons:
            self.next_wave = max(self.next_wave, now + 1.5)
        elif now >= self.next_wave:
            self.spawn_wave()
            # Cindy 18:20 UTC Dec 16: original 15:29 UTC spawn waits
            self.next_wave = now + wait_time(14.0 if self.defender_arrived else 22.0)
        # saucers
        icons = self.alive_icons()
        for s in list(self.saucers):
            tgt = getattr(s, "target", None)
            if (tgt is None or not tgt.alive or tgt not in icons) and icons:
                tgt = fair_choice(icons)      # fair pick (exponential race), kept until that icon dies
                s.target = tgt
            if tgt is not None and (not tgt.alive or tgt not in icons):
                tgt = None
            if now >= s.turn_t:   # Cindy 18:20 UTC Dec 16: original 15:29 UTC saucer movement
                s.turn_t = now + wait_time(2.5)
                # Cindy 04:32 UTC Dec 17: no turns until the saucer is on screen (top/bottom
                # entrants would stall off screen); turn speed from the saucer's own speed.
                if getattr(s, "entered", False):
                    sp = 115.0 if s.small else 70.0
                    if abs(s.vx) < sp * 0.5:
                        s.vx = sp if s.vx >= 0 else -sp
                    s.vy = pick([0.0, sp * 0.6, -sp * 0.6], 0.4)
            # Cindy 18:10 UTC Dec 16: saucers no longer leave the screen; once fully visible
            # they stay on screen and bounce off the edges (only the builder leaves).
            nx, ny = s.x + s.vx * dt, s.y + s.vy * dt
            mxs, mys = s.r + 2, s.r * 0.7 + 2
            if not getattr(s, "entered", False) and mxs <= nx <= self.W - mxs and mys <= ny <= self.H - mys:
                s.entered = True
            if getattr(s, "entered", False):
                nx, ny, s.vx, s.vy, _hx, _hy = self.bounce(nx, ny, s.vx, s.vy, mxs, mys)
            elif getattr(s, "edge", "left") in ("top", "bottom"):
                if nx < mxs or nx > self.W - mxs:      # keep top/bottom entrants inside sideways
                    nx, _y, s.vx, _vy, _hx, _hy = self.bounce(nx, s.y, s.vx, s.vy, mxs, mys)
            elif ny < mys or ny > self.H - mys:
                _x, ny, _vx, s.vy, _hx, _hy = self.bounce(s.x, ny, s.vx, s.vy, mxs, mys)
            c.move(s.tag, nx - s.x, ny - s.y)
            s.x, s.y = nx, ny
            if now >= s.shot_t:
                # Cindy 18:20 UTC Dec 16: original 15:29 UTC fire rate
                s.shot_t = now + wait_time(1.8 if s.small else 2.6)
                # Cindy, Dec 16 11:03: fair random target, no positional bias
                # (nearest-icon aiming hit the left column, where the Asteroids
                # icons sit, first). Uniform pick by exponential race.
                # Cindy, Dec 16 11:15: each saucer keeps its fairly (exponential-race) chosen target
                # until that icon dies (or is gone), then picks another the same way.
                # Cindy 17:53 UTC Dec 16: old shot life restored (2.4 s, ~670 px).
                target = getattr(s, "target", None)
                if target is None or not target.alive or target not in icons:
                    target = fair_choice(icons)
                    s.target = target
                life = None
                if self.ship and chance(0.3):
                    a = math.atan2(self.ship["y"] - s.y, self.ship["x"] - s.x)
                elif target:
                    # original 15:29 UTC aim (straight at the target), fair-picked target
                    a = math.atan2(target.y - s.y, target.x - s.x)
                else:
                    a = angle()
                a += angle(-0.15, 0.15) if s.small else angle(-0.5, 0.5)
                self.fire(s.x, s.y + 4, a, 280.0, "ufo", life=life)
        # Windows defender
        if self.theme == "windows":
            if self.ship is None and self.defender_due is not None and now >= self.defender_due:
                self.defender_due = None
                self.launch_ship()
            if self.ship is not None:
                self.step_ship(dt, now)
        # Anthropic builder & walls (omitted over live Hypertorus moving background)
        if (not self._is_hypertorus_bg()
                and self.next_build is not None and now >= self.next_build and self.builder is None
                and not getattr(self, "builder_used", False)):
            # Cindy, Dec 16: the Anthropic builder is unique, only one per round
            if len([w for w in self.walls if w.standing() or not w.complete]) < 2:
                self.start_builder()
            else:
                self.next_build = now + 1.0   # walls in the way: try again shortly
        if self.builder is not None:
            self.step_builder(dt, now)
        self.step_walls(now)
        self.step_leaks(dt)
        self.step_icons(dt, now)
        self.step_bullets(dt)
        self.update_particles(dt)
        # all icons gone and the defender wiped out too: UFO wins the round
        if self.ufo_wipeout():
            self.start_ufo_win(now)
            return
        # every saucer of the round gone, ship and an icon left: WIN wins
        if self.win_side_wins():
            self.start_side_win(now, "win")
            return
        # all icons gone: restore them after a moment
        if self.icons and not self.alive_icons():
            if self.restore_at is None:
                self.restore_at = now + 6.0
            elif now >= self.restore_at:
                for it in self.craters:
                    c.delete(it)
                self.craters = []
                for w in self.walls:
                    w.occupants = []
                self.build_icons()
                self.log("icons restored")

    def step_ship(self, dt, now):
        s = self.ship
        target, dist = self.nearest(self.saucers, s["x"], s["y"])
        if target:
            lead = dist / 420.0
            tx, ty = target.x + target.vx * lead, target.y + target.vy * lead
            want = math.atan2(ty - s["y"], tx - s["x"])
        else:
            want = s["a"] + 0.6
        err = (want - s["a"] + math.pi) % TAU - math.pi
        s["a"] += max(-4.0 * dt, min(4.0 * dt, err))
        s["thrust"] = bool(target) and abs(err) < 0.6 and dist > 230
        if s["thrust"]:
            s["vx"] += math.cos(s["a"]) * 170 * dt
            s["vy"] += math.sin(s["a"]) * 170 * dt
        fr = max(0.0, 1.0 - 0.7 * dt)
        s["vx"] *= fr
        s["vy"] *= fr
        sp = math.hypot(s["vx"], s["vy"])
        if sp > 230:
            s["vx"] *= 230 / sp
            s["vy"] *= 230 / sp
        # Cindy 18:10 UTC Dec 16: the triangle ship bounces off the edges instead of wrapping
        nx, ny, s["vx"], s["vy"], _hx, _hy = self.bounce(
            s["x"] + s["vx"] * dt, s["y"] + s["vy"] * dt, s["vx"], s["vy"], 20, 20)
        s["x"], s["y"] = nx, ny
        if target and abs(err) < 0.2 and now >= s["fire_t"]:
            s["fire_t"] = now + wait_time(0.5)
            self.fire(s["x"] + math.cos(s["a"]) * 16, s["y"] + math.sin(s["a"]) * 16,
                      s["a"] + (1 if chance(0.5) else -1) * RNG.expovariate(1.0 / 0.02),
                      420.0, "def")
        self.draw_ship()

    def step_builder(self, dt, now):
        b = self.builder
        c = self.canvas
        w = b["wall"]
        if b["state"] == "fly":
            tx, ty = w.x + w.bw * w.cols / 2.0, w.y - 40
            dx, dy = tx - b["x"], ty - b["y"]
            d = math.hypot(dx, dy)
            step = min(d, 220 * dt)
            if d < 3:
                b["state"] = "build"
                b["next_brick"] = now
                # Cindy 05:38 UTC Dec 17: the marble floor in both versions (B too);
                # it was A only (17:22 UTC Dec 16).
                # Cindy 17:59 UTC Dec 16: the builder lays the marble floor FIRST, before any brick
                self.draw_floor(w)
                for bx, by, _m in list(w.plan):
                    fb = Brick(bx, by, w.bw, w.bh, "earth", 1)
                    self.draw_floor_tile(w, fb)
            else:
                mx, my = dx / d * step, dy / d * step
                c.move("builder", mx, my)
                c.coords(b["beam"], 0, 0, 0, 0)
                b["x"] += mx
                b["y"] += my
        elif b["state"] == "build":
            if now >= b["next_brick"]:
                if w.plan:
                    bx, by, mat = w.plan.pop(0)
                    self.lay_brick(w, bx, by, mat)
                    c.itemconfigure(b["beam"], state="normal")
                    c.coords(b["beam"], b["x"], b["y"] + 17, bx + w.bw / 2, by + w.bh / 2)
                    b["next_brick"] = now + 0.12
                else:
                    w.complete = True
                    w.end_t = now + wait_time(70.0)
                    self.drop_unlaid_floor(w)
                    for ic in self.icons:     # Cindy 18:50 UTC Dec 16: the Recycle Bin notices at once
                        if ic.alive and ic.sheltered is None and \
                                "recycle" in str(getattr(ic, "label", "")).lower():
                            ic.mode_t = now
                    w.joke_t = now + wait_time(12.0)
                    if w.trap:
                        w.collapse_t = now + 8.0 + wait_time(20.0)
                    c.itemconfigure(b["beam"], state="hidden")
                    # Cindy 18:54 UTC Dec 16: build a second enclosure before leaving
                    if (b.get("pair") and self.round_winner is None
                            and len([o for o in self.walls if o.standing() or not o.complete]) < 2):
                        b["wall"] = self.make_wall()
                        b["pair"] = False
                        b["state"] = "fly"
                        return
                    b["state"] = "leave"
                    b["vx"] = -200.0 if b["x"] < self.W / 2 else 200.0
        else:
            c.move("builder", b["vx"] * dt, 0)
            b["x"] += b["vx"] * dt
            if b["x"] < -60 or b["x"] > self.W + 60:
                c.delete("builder")
                self.builder = None

    def step_leaks(self, dt):
        """Yellow and white sand bricks leak sand of their own colour and
        shrink away; white sand leaks faster."""
        c = self.canvas
        for w in self.walls:
            for b in w.bricks:
                if not b.alive or b.leak <= 0:
                    continue
                rate = 0.9 if b.material == "white_sand" else 0.4
                b.leak += rate * dt
                color = MATERIALS[b.material][0]
                b.leak_acc += dt * (14 if b.material == "white_sand" else 8)
                while b.leak_acc >= 1:
                    b.leak_acc -= 1
                    item = self.particles.take()
                    if item is None:
                        break
                    px = exp_between(b.x + 2, b.x + b.w - 2)
                    py = b.y + b.h * (1 - min(1.0, b.leak))
                    c.itemconfigure(item, fill=color, width=3)
                    c.tag_raise(item)
                    grain_life = 1.2 + wait_time(0.6)
                    if self.args.background == "black":
                        # Space: grains radiate outward from wall center (Weibull distance)
                        wcx = (w.zone[0] + w.zone[2]) * 0.5
                        wcy = (w.zone[1] + w.zone[3]) * 0.5
                        vx, vy = space_radial_velocity(
                            wcx, wcy, px, py, life=grain_life, scale=70.0, shape=1.5, jitter=0.18)
                        grav = 0.0
                    else:
                        # Earth: grains fall down
                        vx, vy, grav = exp_signed(6.0), 20.0, 220.0
                    self.particles.live.append([item, px, py, vx, vy,
                                                math.pi / 2, 0.0, 3.0,
                                                grain_life, grav, "sand"])
                if b.leak >= 1.0:
                    b.alive = False
                    self.drop_floor_tile(b)
                    for it in b.items:
                        c.delete(it)
                    b.items = []
                    continue
                k = 1.0 - b.leak
                cx = b.x + b.w / 2
                if len(b.items) >= 1:
                    c.coords(b.items[0], cx - (b.w / 2 - 1) * k, b.y + 1 + b.h * b.leak * 0.5,
                             cx + (b.w / 2 - 1) * k, b.y + b.h - 1)
                if len(b.items) >= 2:
                    c.coords(b.items[1], cx - (b.w / 2 - 4) * k, b.y + b.h / 2 + b.h * b.leak * 0.25,
                             cx + (b.w / 2 - 4) * k, b.y + b.h / 2 + b.h * b.leak * 0.25)

    def step_walls(self, now):
        c = self.canvas
        for w in list(self.walls):
            if not w.complete:
                continue
            if w.trap and w.collapse_t is not None and now >= w.collapse_t and w.standing():
                self.collapse(w)
            elif not w.trap and now >= w.end_t and w.standing():
                for b in w.bricks:            # the safe wall gently dissolves
                    if getattr(b, "dashed", False):
                        b.leak = max(b.leak, 0.01)
                    else:
                        self.crumble(w, b, gentle=True)
                for ic in w.occupants:
                    ic.sheltered = None
                    ic.mode = "yellow"   # Cindy 18:41 UTC Dec 16: never leave a wall on green
                    ic.leaving = False
                    ic.mode_t = now + 0.8
                w.occupants = []
            if w.standing() and now >= w.joke_t and w.joke is None:
                w.joke_t = now + wait_time(15.0)
                browns = [b for b in w.bricks if b.alive and b.material == "earth"]
                if browns:
                    b = browns[min(geometric(0.4), len(browns)) - 1]
                    c.itemconfigure(b.items[0], outline=MATERIALS["yellow_sand"][0])
                    w.joke = (b, now + 0.7)
            if w.joke is not None and now >= w.joke[1]:
                b = w.joke[0]
                if b.alive and b.items:
                    c.itemconfigure(b.items[0], outline=MATERIALS["earth"][0])
                w.joke = None
            if not w.standing():
                for ic in w.occupants:
                    ic.sheltered = None
                    ic.mode = "red"      # Cindy 18:41 UTC Dec 16: never leave a wall on green
                    ic.leaving = False
                    ic.mode_t = now + 0.8
                w.occupants = []
                c.delete(w.tag)
                self.walls.remove(w)
                # Cindy 18:30 UTC Dec 16: when the Anthropic house is destroyed, another appears
                # 15-30 s later (15 s + exponential, redrawn past 30 s); at most two per round.
                if (getattr(self, "builder_trips", 0) < 2 and self.round_winner is None
                        and not self.walls and not getattr(self, "builder_dead", False)):
                    delay = 15.0 + wait_time(5.0)
                    while delay > 30.0:
                        delay = 15.0 + wait_time(5.0)
                    self.next_build = now + delay
                    self.builder_due = self.next_build
                    self.builder_used = False
                    self.log(f"house gone: second house due in {delay:.1f} s")

    def step_bullets(self, dt):
        c = self.canvas
        keep = []
        icons = self.alive_icons()
        for rec in self.bullets.live:
            item, x, y, vx, vy, life, team = rec
            life -= dt
            x, y = self.wrap(x + vx * dt, y + vy * dt, 4)
            dead = life <= 0
            if not dead:
                for w in self.walls:
                    if not w.complete and not w.bricks:
                        continue
                    if not (w.x - 2 <= x <= w.x + w.bw * w.cols + 2 and
                            w.y - 2 <= y <= w.y + w.bh * w.rows + 2):
                        continue
                    for b in w.bricks:
                        if b.alive and b.x <= x <= b.x + b.w and b.y <= y <= b.y + b.h:
                            if team == "def":
                                break          # friendly fire passes the wall
                            b.hits -= 1
                            if getattr(b, "dashed", False):
                                b.leak = max(b.leak, 0.01)   # starts leaking its own sand
                                if b.material == "white_sand":
                                    b.leak = max(b.leak, 0.2)
                            elif b.hits <= 0:
                                self.crumble(w, b)
                                self.score_ufo += 10
                                dead = True
                            else:
                                if self.args.background == "black":
                                    wcx = (w.zone[0] + w.zone[2]) * 0.5
                                    wcy = (w.zone[1] + w.zone[3]) * 0.5
                                    col = MATERIALS[b.material][0]
                                    for _ in range(3):
                                        it = self.particles.take()
                                        if it is None:
                                            break
                                        c.itemconfigure(it, fill=col, width=2)
                                        vx, vy = space_radial_velocity(
                                            wcx, wcy, x, y, life=0.5, scale=50.0, shape=1.5, jitter=0.25)
                                        self.particles.live.append([
                                            it, x, y, vx, vy, angle(), angle(-6, 6), 2.0, 0.5, 0.0, None])
                                else:
                                    self.explode(x, y, n=3, color=MATERIALS[b.material][0],
                                                 speed=40, life=0.5, length=2, gravity=200)
                                dead = True
                            break
                    if dead:
                        break
            if not dead and team == "ufo":
                for ic in icons:
                    if ic.alive and abs(ic.x - x) < getattr(ic, "half", (15, 17))[0] \
                            and abs(ic.y - y) < getattr(ic, "half", (15, 17))[1]:
                        self.kill_icon(ic, by="ufo")
                        dead = True
                        break
                if not dead and self.ship is not None:
                    if abs(self.ship["x"] - x) < 11 and abs(self.ship["y"] - y) < 11:
                        self.explode(self.ship["x"], self.ship["y"], n=16, length=10)
                        self.canvas.delete("ship")
                        self.ship = None
                        # Cindy 19:06 UTC Dec 16: a lost triangle may or may not be replaced
                        self.defender_due = (time.monotonic() + wait_time(12.0)
                                             if chance(0.5) else None)
                        # UFO fire destroyed the defender ship (Cindy, Dec 16)
                        self.score_ufo += 500
                        dead = True
            elif not dead and team == "def":
                for s in self.saucers:
                    if abs(s.x - x) < s.r and abs(s.y - y) < s.r * 0.7:
                        self.score_def += 1000 if s.small else 200
                        self.stats["saucers_shot"] += 1
                        self.saucers_killed = getattr(self, "saucers_killed", 0) + 1
                        self.explode(s.x, s.y, n=16, length=10)
                        c.delete(s.tag)
                        self.saucers.remove(s)
                        dead = True
                        break
            # Cindy 17:34 UTC Dec 16: the unique Anthropic builder is invulnerable; shots of
            # either side pass straight through it and it is never a target.
            if dead:
                self.bullets.release(item)
            else:
                rec[1], rec[2], rec[5] = x, y, life
                c.coords(item, x - 2, y - 2, x + 2, y + 2)
                keep.append(rec)
        self.bullets.live = keep

    def update_particles(self, dt):
        c = self.canvas
        keep = []
        for p in self.particles.live:
            p[8] -= dt
            if p[8] <= 0:
                self.particles.release(p[0])
                continue
            p[4] += p[9] * dt
            p[1] += p[3] * dt
            p[2] += p[4] * dt
            p[5] += p[6] * dt
            dx, dy = math.cos(p[5]) * p[7] / 2, math.sin(p[5]) * p[7] / 2
            c.coords(p[0], p[1] - dx, p[2] - dy, p[1] + dx, p[2] + dy)
            hz = p[10] if len(p) > 10 else None
            if hz is not None:
                hit = None
                for ic in self.icons:
                    if ic.alive and abs(ic.x - p[1]) < getattr(ic, "half", (15, 17))[0] \
                            and abs(ic.y - p[2]) < getattr(ic, "half", (15, 17))[1]:
                        hit = ic
                        break
                if hit is not None:
                    # friendly fire: heavy earth/clay kills; sand rarely does
                    if hz == "heavy" or chance(0.12):
                        self.kill_icon(hit, by="debris")
                    self.particles.release(p[0])
                    continue
            keep.append(p)
        self.particles.live = keep

    # ---- main loop ----------------------------------------------------------
    def tick(self):
        if self.unlocked:
            return
        if takeover_requested():
            # a newer game instance asked us to hand over: save scores, close, no lock
            self.save_on_exit()
            self.lock_windows = False
            self.start_watcher = False
            self.log("STATE takeover -> scores saved, closing for the new instance")
            try:
                self.root.quit()
            except self.tk.TclError:
                pass
            return
        if self._icons_pending and self._icons_ready:
            self._drop_in_icons()
        now = time.monotonic()
        dt = min(0.1, now - self.last)
        self.last = now
        self.frame_no += 1
        self.stats["frames"] += 1
        if self._global_input_quit():
            return
        try:
            # pointer position is not checked: mouse motion is ignored
            if self.input_state is None:
                if self.phase == "play":
                    self.step(dt, now)
                    if self.phase == "play" and now >= self.round_end:
                        self.start_timeover()
                elif self.phase == "ufowin":
                    if now >= self.ufowin_end:
                        self._clear_items(self.banner_items)
                        # resume: bank the round's scores (weekly totals carry
                        # over), then a fresh round; only a click or key exits
                        table, ranks = self.record_scores()
                        # Cindy 06:14 UTC Dec 17: every fifth short round already went
                        # straight to the leaderboard at the round's end
                        self.start_round()
                else:
                    self.step_timeover(now, dt)
                if self.banner_items and now >= self.banner_until:
                    self._clear_items(self.banner_items)
                if self.labels:
                    keep = []
                    for it, until in self.labels:
                        if now >= until:
                            self.canvas.delete(it)
                        else:
                            keep.append((it, until))
                    self.labels = keep
                self.update_hud()   # every frame, so the counts are live
                # Cindy 19:22 UTC Dec 16: no brick or floor ever covers the round/game totals
                if self.banner_items:
                    self.canvas.tag_raise("banner")
                if getattr(self, "board_items", None):
                    self.canvas.tag_raise("board")
                # Cindy 19:56 UTC Dec 16: no bricks or marble floor shown at all while the
                # round/game totals are up; they come back when the totals go
                showing = bool(self.banner_items) or bool(getattr(self, "board_items", None))
                if showing:
                    if not getattr(self, "_walls_hidden", False):
                        # Cindy 19:57 UTC Dec 16: floors and bricks vanish first, then the tally
                        self._tally_reveal_at = now + 0.8
                    self.canvas.itemconfigure("wall", state="hidden")
                    self._walls_hidden = True
                    tstate = "hidden" if now < self._tally_reveal_at else "normal"
                    self.canvas.itemconfigure("banner", state=tstate)
                    self.canvas.itemconfigure("board", state=tstate)
                elif getattr(self, "_walls_hidden", False):
                    self.canvas.itemconfigure("wall", state="normal")
                    self._walls_hidden = False
            elif self.input_state == "gameover" and now >= self.gameover_until:
                if self.windows_mode:
                    self.exit_to_windows_lock()
                else:
                    self.show_prompt()
            elif self.input_state == "prompt" and now >= self.prompt_deadline:
                self.back_to_game("timeout")
        except Exception as exc:          # never let one bad frame kill the lock
            self.log(f"frame error: {exc!r}")
        if self.args.log and self.frame_no % (self.args.fps * 10) == 0:
            self.log(f"stats frames={self.frame_no} items={len(self.canvas.find_all())} "
                     f"saucers={len(self.saucers)} icons_alive={len(self.alive_icons())} "
                     f"walls={len(self.walls)} bullets={len(self.bullets.live)} "
                     f"particles={len(self.particles.live)} pool_created="
                     f"{self.particles.created + self.bullets.created} "
                     f"ufo={self.score_ufo} def={self.score_def} rss_kb={rss_kb()}")
        spent = (time.monotonic() - now) * 1000
        self._tick_id = self.root.after(max(1, int(self.frame_ms - spent)), self.tick)

    def exit_to_windows_lock(self):
        """Windows mode: close the game, then hand over to the normal Windows lock."""
        self.input_state = "locking"
        self.save_on_exit()
        self.start_watcher = not self.demo
        self.lock_windows = not self.demo
        self.log("STATE exit -> Windows lock" + (" (demo: not locking)" if self.demo else ""))
        try:
            self.root.quit()
        except self.tk.TclError:
            pass

    def run(self):
        root = self.root
        fam = "Segoe UI" if IS_WINDOWS else "DejaVu Sans"
        self.label_font = (fam, 8)
        self.small_font = (fam, 8, "bold")
        self.frame_no = 0
        self.last = time.monotonic()
        self.phase = "play"
        flash_was_up = self._lock_flash is not None or self._lock_flash_shown
        if flash_was_up:
            # Cindy 03:26 UTC Dec 17: the words go away, then the game starts at once
            stop_lock_flash(self._lock_flash, wait=True)
            self._lock_flash = None
        root.update()
        if self.win_api and not self.demo and not self.args.no_hook:
            if not self.win_api.install_keyboard_hook():
                print("Note: keyboard hook could not be installed; "
                      "Win keys / Alt+Tab may not be blocked.", file=sys.stderr)
        self._try_grab()
        try:
            self.game.focus_force()
        except self.tk.TclError:
            pass
        self.start_round()
        self.update_hud(force=True)
        if not flash_was_up and IS_WINDOWS and not self.demo:
            self._show_locking_note()           # fallback if the words window could not start
        if not self.demo:
            self._keepalive_id = root.after(KEEPALIVE_MS, self._keepalive)
        self._tick_id = root.after(self.frame_ms, self.tick)
        try:
            root.mainloop()
        finally:
            self._teardown()

    def _show_locking_note(self):
        """Cindy 03:10/03:11 UTC Dec 17: as soon as the desktop appears,
        '...Locking Screen Now...' flashes, then fades away as the game starts,
        so she can walk away right away knowing it is working."""
        try:
            px, py, pw, ph = self.prim
            cx, cy = px + pw / 2, py + ph / 2
            fam = "Segoe UI" if IS_WINDOWS else "DejaVu Sans"
            size = max(20, int(ph / 22))
            fg = self.canvas.winfo_rgb(self.fg)
            fg = tuple(v // 257 for v in fg)
            bg = (0, 0, 0)
            shot = self.win_shot
            if shot is not None and self.args.background != "black":
                tot, n = [0, 0, 0], 0
                for gx in range(-8, 9):
                    for gy in range(-2, 3):
                        sx = int(cx + gx * pw / 40)
                        sy = int(cy + gy * size / 2)
                        if 0 <= sx < shot.w and 0 <= sy < shot.h:
                            r, g, b_ = shot.get(sx, sy)
                            tot[0] += r; tot[1] += g; tot[2] += b_; n += 1
                if n:
                    bg = tuple(t // n for t in tot)
            it = self.canvas.create_text(cx, cy, text=_rtl_tk_visual(ui_text("locking")),
                                         fill=self.fg, font=(fam, size, "bold"),
                                         tags=("locknote",))
        except Exception as exc:
            self.log(f"locking note failed: {exc!r}")
            return
        # timeline (ms): 3 flashes on/off, a short hold, then a smooth fade
        steps = []
        for _ in range(3):
            steps += [("show", 280), ("hide", 180)]
        steps += [("show", 900)]
        fade_n = 24
        for k in range(1, fade_n + 1):
            t = k / fade_n
            col = "#%02x%02x%02x" % tuple(int(f + (g - f) * t) for f, g in zip(fg, bg))
            steps.append((col, 70))
        steps.append(("delete", 0))

        def run(i=0):
            if i >= len(steps):
                return
            what, wait = steps[i]
            try:
                if what == "delete":
                    self.canvas.delete(it)
                    return
                if what == "show":
                    self.canvas.itemconfigure(it, state="normal", fill=self.fg)
                elif what == "hide":
                    self.canvas.itemconfigure(it, state="hidden")
                else:
                    self.canvas.itemconfigure(it, state="normal", fill=what)
                self.canvas.tag_raise(it)
                self.root.after(wait, lambda: run(i + 1))
            except Exception:
                pass

        run()

    def unlock(self):
        self.unlocked = True
        try:
            self.root.quit()
        except self.tk.TclError:
            pass

    def _teardown(self):
        if getattr(self, "_lock_flash", None) is not None:
            stop_lock_flash(self._lock_flash)
            self._lock_flash = None
        for attr in ("_keepalive_id", "_tick_id"):
            ident = getattr(self, attr)
            if ident is not None:
                try:
                    self.root.after_cancel(ident)
                except Exception:
                    pass
                setattr(self, attr, None)
        if self.win_api:
            self.win_api.remove_keyboard_hook()
        try:
            self.root.grab_release()
        except Exception:
            pass
        self.bg_photo = None
        # Cindy 04:27 UTC Dec 17: lock Windows first, while the game still
        # covers the screen, and close the game and bring the windows back only
        # after the sign-in screen is up, so her earlier screen never flashes.
        if IS_WINDOWS and not self.demo and getattr(self, "lock_windows", False):
            self._locked_early = windows_lock_and_wait()
        elif IS_LINUX and not self.demo and getattr(self, "lock_windows", False):
            self._locked_early = linux_lock_and_wait()
        try:
            self.root.destroy()
        except Exception:
            pass
        if IS_WINDOWS and not self.demo:
            windows_keep_awake(False)
            if getattr(self, "_minimized_all", False):
                self._minimized_all = False
                windows_restore_all()


def rss_kb():
    try:
        with open("/proc/self/status") as fh:
            for line in fh:
                if line.startswith("VmRSS:"):
                    return int(line.split()[1])
    except OSError:
        pass
    return -1



# --------------------------------------------------------------------------
# Password setup (same as transparent_screen_lock.py)
# --------------------------------------------------------------------------
def prompt_new_password_console():
    while True:
        p1 = getpass.getpass("New unlock password: ")
        if not p1:
            print("Password cannot be empty.")
            continue
        p2 = getpass.getpass("Type it again: ")
        if p1 != p2:
            print("Passwords did not match. Try again.")
            continue
        return p1


def prompt_new_password_gui(tk):
    from tkinter import simpledialog, messagebox
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)
    try:
        while True:
            p1 = simpledialog.askstring(APP_NAME, "Choose an unlock password:",
                                        show="\u2022", parent=root)
            if p1 is None:
                return None
            if not p1:
                messagebox.showwarning(APP_NAME, "Password cannot be empty.", parent=root)
                continue
            p2 = simpledialog.askstring(APP_NAME, "Type it again:", show="\u2022", parent=root)
            if p2 is None:
                return None
            if p1 != p2:
                messagebox.showwarning(APP_NAME, "Passwords did not match.", parent=root)
                continue
            return p1
    finally:
        root.destroy()


def set_password_interactive(tk=None):
    if sys.stdin is not None and sys.stdin.isatty():
        password = prompt_new_password_console()
    elif tk is not None:
        password = prompt_new_password_gui(tk)
        if password is None:
            print("Password not changed.")
            return None
    else:
        print("Cannot ask for a password: no console and no GUI.", file=sys.stderr)
        return None
    path = save_password(password)
    print(f"Password saved to {path}")
    return password


def session_type_note():
    if IS_LINUX:
        st = os.environ.get("XDG_SESSION_TYPE", "").lower()
        if st == "wayland" or os.environ.get("WAYLAND_DISPLAY"):
            print("Note: Wayland session detected. Wayland limits global keyboard "
                  "grabs and desktop snapshots; for the full experience log in with "
                  "'Ubuntu on Xorg'.", file=sys.stderr)


# --------------------------------------------------------------------------
# Self-test (no window; leaves no files behind)
# --------------------------------------------------------------------------
def self_test():
    import contextlib
    import io
    import re
    failures = []

    def check(name, cond):
        print(("PASS " if cond else "FAIL ") + name)
        if not cond:
            failures.append(name)

    rec = hash_password("correct horse", iterations=10_000)
    check("correct password verifies", verify_password("correct horse", rec))
    check("wrong password rejected", not verify_password("Correct horse", rec))
    check("empty password rejected", not verify_password("", rec))
    check("plain password not stored", "correct horse" not in json.dumps(rec))
    check("bad record rejected", not verify_password("x", {"algo": "pbkdf2_sha256"}))

    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, "cfg.json")
        save_password("s3cret!", p)
        check("saved password verifies after reload", verify_password("s3cret!", load_record(p)))
        if not IS_WINDOWS:
            check("config file is chmod 600", stat.S_IMODE(os.stat(p).st_mode) == 0o600)
        sp = os.path.join(d, "scores.json")
        t0 = time.time()
        table, ranks = add_scores([("UFO", 1200), ("WIN", 4500)], sp, now=t0)
        def stored_totals(want_rival):
            tot = {}
            for g in load_games(sp, now=t0):
                if bool(g.get("rival")) is want_rival:
                    tot[g["name"]] = tot.get(g["name"], 0) + g["score"]
            return tot
        mine = stored_totals(False)
        check("scores saved and ranked", mine.get("UFO") == 1200 and mine.get("WIN") == 4500
              and len(table) == BOARD_SIZE
              and all(table[i]["name"] in ("UFO", "WIN") for i in ranks))
        rivals = [e["name"] for e in table if e.get("rival")]
        check("fictional rivals seeded with a number, machine names without",
              len(rivals) >= 1 and all(n[-1].isdigit() for n in rivals)
              and not any(ch.isdigit() for e in table if not e.get("rival")
                          for ch in e["name"]))
        before = sorted(stored_totals(True).items())
        table2, _ = add_scores([("UFO", 300), ("WIN", 100)], sp, now=t0 + 3600)
        check("rivals unchanged within 24 h, machine totals accumulate",
              sorted(stored_totals(True).items()) == before
              and len(table2) == BOARD_SIZE
              and stored_totals(False).get("WIN") == 4600)
        table3, _ = add_scores([("UFO", 0), ("WIN", 0)], sp, now=t0 + 25 * 3600)
        check("leaderboard after 24 h still lists rivals",
              any(e.get("rival") for e in table3))
        for i in range(12):
            add_scores([("TUX", i * 100), ("LIN%d" % 0, 0)][:1], sp, now=t0 + 26 * 3600)
        t = load_scores(sp)
        check("leaderboard keeps top 10", len(t) <= 10
              and [e["score"] for e in t] == sorted((e["score"] for e in t), reverse=True))
        old = [{"name": "WIN", "score": 99999, "t": t0 - 8 * 24 * 3600, "rival": False}]
        check("games older than 7 days are dropped",
              prune_games(old, t0) == [] and weekly_table(old, t0) == [])
        check("no temp files left behind",
              sorted(os.listdir(d)) == ["cfg.json", "scores.json"])
        desk = os.path.join(d, "Desktop")
        os.makedirs(os.path.join(desk, "Projects"))
        for n in ("notes.txt", "Spotify.url", "desktop.ini", ".hidden", "game.exe"):
            open(os.path.join(desk, n), "w").close()
        with open(os.path.join(desk, "term.desktop"), "w") as fh:
            fh.write("[Desktop Entry]\nName=Terminal\n")
        win = list_desktop_items([desk], "windows")
        check("windows icons listed, sorted, hidden skipped",
              [l for l, _ in win] == ["Recycle Bin", "game", "notes", "Projects",
                                      "Spotify", "Terminal"])
        lin = list_desktop_items([desk], "linux")
        check("linux icons keep names, read .desktop Name",
              [l for l, _ in lin] == ["game.exe", "notes.txt", "Projects", "Spotify",
                                      "Terminal"])
        kinds = dict(win)
        check("icon kinds", kinds["Projects"] == "folder" and kinds["Spotify"] == "link"
              and kinds["game"] == "app" and kinds["notes"] == "doc")

    g = grid_positions(5, 0, 0, 75, 75, rows=2)
    check("grid is column-major", g[0][0] == g[1][0] < g[2][0] and g[0][1] < g[1][1])

    parser = build_parser()
    a = parser.parse_args([])
    check("default round 14 min, game-time-over 60 s",
          a.round_minutes == 14.0 and a.gameover_seconds == 60.0)
    a = parser.parse_args(["--demo", "--platform", "linux", "--round-minutes", "0.2",
                           "--gameover-seconds", "5", "--set-password", "--demo-size",
                           "800x600"])
    check("options parse", a.demo and a.platform == "linux" and a.round_minutes == 0.2
          and a.gameover_seconds == 5 and a.set_password and a.demo_size == (800, 600))
    for bad in (["--round-minutes", "0"], ["--platform", "mac"], ["--demo-size", "10x10"]):
        try:
            with contextlib.redirect_stderr(io.StringIO()):
                parser.parse_args(bad)
            ok = False
        except SystemExit:
            ok = True
        check(f"bad option rejected {bad}", ok)

    # Randomness: memoryless distributions only
    RNG.seed(1234)
    n = 20000
    m = sum(wait_time(2.0) for _ in range(n)) / n
    check(f"exponential mean ~2.0 (got {m:.2f})", 1.9 < m < 2.1)
    gs = [geometric(0.25) for _ in range(n)]
    gm = sum(gs) / n
    check(f"geometric mean ~4.0 (got {gm:.2f})", 3.85 < gm < 4.15 and min(gs) == 1)
    tr = sum(chance(0.4) for _ in range(n)) / n
    check(f"per-try chance ~0.40 (got {tr:.3f})", 0.38 < tr < 0.42)
    ws = [weibull(80.0, 1.5) for _ in range(n)]
    wm = sum(ws) / n
    w_exp = 80.0 * math.gamma(1.0 + 1.0 / 1.5)
    check(f"Weibull(80, 1.5) mean ~{w_exp:.1f} (got {wm:.1f})",
          abs(wm - w_exp) < 2.5 and min(ws) >= 0.0)
    try:
        with open(os.path.abspath(__file__), encoding="utf-8") as fh:
            src = fh.read()
        banned = re.findall(r"\.(gauss|normalvariate|lognormvariate|binomialvariate|"
                            r"gammavariate|betavariate|triangular)\(", src)
        check("no Gaussian/binomial/other non-memoryless draws in code", not banned)
    except OSError:
        pass

    used = ("GAME OVER GAME TIME OVER HIGH SCORES NEW GAME IN 0123456789 UFO WIN TUX "
            "MICROSOFT FIRES BACK! AI PILOTS ENGAGED PENGUINS TO THE RESCUE! "
            "A WALL OF SAFETY? RESTORING ICONS FROM BACKUP DESKTOP INVADERS :.>-/'")
    check("vector font covers every HUD string", all(ch in VFONT for ch in used))
    check("vector text width", abs(vtext_width("AB", 12) - 20.0) < 1e-9)
    a = parser.parse_args([])
    check("mode flags default unset (Windows mode chosen on Windows)",
          not a.windows_lock and not a.custom_password)
    a = parser.parse_args(["--custom-password"])
    check("--custom-password parses", a.custom_password)
    a = parser.parse_args(["--windows-lock"])
    check("--windows-lock parses", a.windows_lock)
    try:
        with contextlib.redirect_stderr(io.StringIO()):
            parser.parse_args(["--windows-lock", "--custom-password"])
        ok = False
    except SystemExit:
        ok = True
    check("--windows-lock and --custom-password are exclusive", ok)
    check("materials: sand is weakest", all(MATERIALS[m][1] == 1 for m in SAND)
          and MATERIALS["earth"][1] > MATERIALS["red_clay"][1] >= 3)
    sd, st = side_clock_texts()
    sd_pad, _ = side_clock_texts(datetime.datetime(2027, 1, 3, 9, 5, 7, tzinfo=datetime.timezone.utc).timestamp())
    check("side clock formats date as YYYY Mon DD (locale month, zero-padded day) and 24h time with zone",
          bool(re.match(r"^\d{4} \S+ \d{2}$", sd))
          and sd_pad.endswith(" 03")
          and bool(re.match(r"^\d{2}:\d{2}:\d{2} \S+$", st)))
    dark_bg = ScreenImage(40, 20); dark_bg.px[:] = b"\x10\x10\x10" * (40 * 20)
    light_bg = ScreenImage(40, 20); light_bg.px[:] = b"\xf0\xf0\xf0" * (40 * 20)
    mixed_bg = ScreenImage(40, 20)
    mixed_bg.px[:] = (b"\x00\x00\x00" * 20 + b"\xff\xff\xff" * 20) * 20
    check("Version A light-background colours: black vessels, yellow lettering and clock",
          contrast_colour(dark_bg) == "#ffffff"
          and contrast_colour(light_bg) == "#000000"
          and text_contrast_colour(contrast_colour(light_bg)) == "#ffd800"
          and clock_contrast_colour(dark_bg, (0, 0, 40, 20)) == "#ffffff"
          and clock_contrast_colour(light_bg, (0, 0, 40, 20)) == "#ffd800"
          and clock_contrast_colour(mixed_bg, (0, 0, 40, 20)) == "#808080")
    check("HUD words localize with native accents/scripts",
          hud_words("en")["icons"] == "ICONS"
          and hud_words("fr")["icons"] == "ICÔNES"
          and hud_words("es")["icons"] == "ÍCONOS"
          and hud_words("es")["ufo"] == "OVNI"
          and hud_words("sv")["dead"] == "DÖDA"
          and hud_words("ja")["dead"] == "撃破")
    check("leaderboard scores format with locale thousands separator",
          format_score(12340, ",") == "12,340"
          and format_score(12340, ".") == "12.340"
          and format_score(12340, " ") == "12 340"
          and format_score(0, ",") == "0"
          and "," in VFONT)
    check("full localization (Locking Screen, Russian, Arabic RTL, Hebrew RTL, Mongolian, Inuktitut, Kalaallisut)",
          ui_text("locking", "fr") == "Verrouillage de l'écran..."
          and ui_text("locking", "de") == "Bildschirm wird gesperrt..."
          and ui_text("locking", "ru") == "Блокировка экрана..."
          and not any(v["locking"].startswith((".", "…")) for v in UI_TEXT.values())
          and is_rtl_lang("ar") and is_rtl_lang("he") and not is_rtl_lang("ru")
          and "قفل الشاشة" in ui_text("locking", "ar")
          and "נועל את המסך" in ui_text("locking", "he")
          and "mn" in HUD_WORDS and "iu" in HUD_WORDS and "kl" in HUD_WORDS
          and "ja" in UI_TEXT and "zh" in UI_TEXT and "ko" in UI_TEXT)
    check("regional locale wording overrides (en-GB/en-UK MATCH, fr-CA CONCOURS)",
          ui_text("round_over", "en-GB", n=1) == "MATCH 1 OVER:"
          and ui_text("round_total", "en-UK") == "MATCH TOTAL"
          and ui_text("round_over", "fr-CA", n=2) == "CONCOURS 2 TERMINÉ :"
          and ui_text("round_total", "fr-CA") == "TOTAL CONCOURS"
          and ui_text("round_total", "fr-FR") == "TOTAL MANCHE")
    check("all Microsoft Windows languages (>=95), bout/match wording, Farsi RTL, and vertical clock languages",
          len(_LANG_PACKS) >= 95
          and "GEFECHT" in ui_text("round_over", "de", n=1)
          and "БОЙ" in ui_text("round_over", "ru", n=1)
          and "קרב" in ui_text("round_over", "he", n=1)
          and "نبرد" in ui_text("round_over", "fa", n=1)
          and is_rtl_lang("fa") and is_rtl_lang("ur") and is_rtl_lang("ku")
          and not any(is_vertical_clock_lang(c) for c in ("ja", "zh", "ko", "mn", "vi", "km"))
          and HUD_WORDS["ko"]["ufo"] == "비행접시"
          and HUD_WORDS["ja"]["ufo"] == "円盤"
          and not is_vertical_clock_lang("de")
          and "UTC" in side_clock_texts(lang="de")[1]
          and "تعم" in side_clock_texts(lang="ar")[1])
    print("\nAll checks passed." if not failures else f"\n{len(failures)} check(s) FAILED.")
    return 0 if not failures else 1


# --------------------------------------------------------------------------
# Main
# --------------------------------------------------------------------------
def dump_icons():
    if not IS_WINDOWS:
        print("--dump-icons works on Windows only.")
        return 1
    try:
        import ctypes
        ctypes.windll.user32.SetProcessDpiAwarenessContext(ctypes.c_void_p(-4))
    except Exception:
        pass
    dump = windows_desktop_icons(timeout=20.0)
    if not dump:
        print("Could not read the desktop icons.")
        return 1
    mons = windows_monitors()
    print(f"desktop list origin={dump['origin']} size={dump['size']} spacing={dump['spacing']}")
    print(f"monitors={mons}")
    print(f"wallpaper={wallpaper_settings()}")
    ox, oy = dump["origin"]
    if dump["size"][0] <= 0:
        ox, oy = 0, 0
    sx, sy = dump["spacing"]
    for it in sorted(dump["items"], key=lambda i: (i["x"], i["y"])):
        print(f"{it['x'] + ox:5d} {it['y'] + oy:5d}  {sx}x{sy}  {it['name']}")
    print(f"count={len(dump['items'])}")
    return 0


# Cindy 05:52 UTC Dec 17: --install-shortcuts makes the two desktop icons, the
# same way Cindy's own A and B shortcuts are set up.  It uses Windows' own
# shortcut maker (WScript.Shell through PowerShell); nothing is compiled.
INSTALL_PS = r"""
$ErrorActionPreference = 'Stop'
$w = New-Object -ComObject WScript.Shell
$l = $w.CreateShortcut($env:DI_LNK)
$l.TargetPath = $env:DI_TARGET
$l.Arguments = $env:DI_ARGS
$l.WorkingDirectory = $env:DI_DIR
$l.WindowStyle = 7
$l.Description = $env:DI_DESC
if ($env:DI_ICON) { $l.IconLocation = $env:DI_ICON }
if ($env:DI_HOTKEY) { $l.Hotkey = $env:DI_HOTKEY }
$l.Save()
"""


def _install_shortcuts_linux():
    """Linux/Ubuntu: install Asteroids A, Asteroids B, and Settings .desktop
    launchers into ~/.local/share/applications, ~/Desktop, and ~/Downloads,
    converting .ico files to PNG icons when present."""
    import shutil
    import subprocess
    script = os.path.abspath(__file__)
    folder = os.path.dirname(script)
    home = os.path.expanduser("~")
    py = sys.executable or shutil.which("python3") or "/usr/bin/python3"

    icon_dir = os.path.join(home, ".local", "share", "icons", "asteroid-invaders")
    os.makedirs(icon_dir, exist_ok=True)

    def ensure_png_icon(ico_names, out_name):
        out_path = os.path.join(icon_dir, out_name)
        for nm in ico_names:
            cand = os.path.join(folder, nm)
            if os.path.isfile(cand):
                if cand.lower().endswith(".png"):
                    shutil.copy2(cand, out_path)
                    return out_path
                try:
                    from PIL import Image
                    im = Image.open(cand).convert("RGBA")
                    im.save(out_path, "PNG")
                    return out_path
                except Exception:
                    pass
        return out_path if os.path.isfile(out_path) else "applications-games"

    icon_a = ensure_png_icon(("Asteroids A.ico", "asteroids_sc.ico", "asteroids-a.png"), "asteroids-a.png")
    icon_b = ensure_png_icon(("Asteroids B.ico", "asteroids_saucer.ico", "asteroids-b.png"), "asteroids-b.png")

    entries = [
        ("Asteroids A", "Asteroid Invaders A (Earth): plays over your desktop.",
         "Asteroid_Invaders_on_Earth_A.py", "", icon_a),
        ("Asteroids B", "Asteroid Invaders B (Space): plays against black space.",
         "Asteroid_Invaders_in_Space_B.py", " --background black", icon_b),
    ]
    settings_py = os.path.join(folder, "Asteroid_Invaders_Settings.py")
    if os.path.isfile(settings_py):
        entries.append((
            "Asteroid Invaders Settings",
            "Configure Asteroid Invaders language, calendar, and background.",
            "Asteroid_Invaders_Settings.py", "", "preferences-system",
        ))

    desktop = linux_desktop_dir(home)
    apps_dir = os.path.join(home, ".local", "share", "applications")
    downloads = os.path.join(home, "Downloads")
    os.makedirs(apps_dir, exist_ok=True)
    backup_dir = os.path.join(home, ".local", "share", "DesktopInvaders", "shortcut-backups")
    stamp = time.strftime("%Y%m%d-%H%M%SZ", time.gmtime())

    made = 0
    for place in (apps_dir, desktop, downloads):
        if not os.path.isdir(place):
            print(f"Skipped {place} (folder not found).")
            continue
        for name, comment, fname, extra, icon_ref in entries:
            target = os.path.join(folder, fname)
            if not os.path.isfile(target):
                target = script
            exec_cmd = f'"{py}" "{target}"{extra}'
            content = (
                "[Desktop Entry]\n"
                "Version=1.0\n"
                "Type=Application\n"
                f"Name={name}\n"
                f"Comment={comment}\n"
                f"Exec={exec_cmd}\n"
                f"Icon={icon_ref}\n"
                "Terminal=false\n"
                "Categories=Game;Utility;\n"
            )
            out_file = os.path.join(place, name + ".desktop")
            if os.path.exists(out_file):
                os.makedirs(backup_dir, exist_ok=True)
                bak = os.path.join(backup_dir, f"{name}.{stamp}.desktop")
                try:
                    shutil.move(out_file, bak)
                except OSError:
                    pass
            with open(out_file, "w", encoding="utf-8") as fh:
                fh.write(content)
            os.chmod(out_file, 0o755)
            if place == desktop:
                try:
                    subprocess.run(
                        ["gio", "set", out_file, "metadata::trusted", "true"],
                        stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=3,
                    )
                except Exception:
                    pass
            made += 1
            print(f"Installed {out_file}")
    return 0 if made else 1


def install_shortcuts():
    """Windows only: make 'Asteroids A' (your desktop) and 'Asteroids B' (black
    space) shortcuts on the desktop and in Downloads.  An existing shortcut with
    the same name is moved to %LOCALAPPDATA%\\DesktopInvaders\\shortcut-backups
    first, never deleted."""
    if IS_LINUX:
        return _install_shortcuts_linux()
    if not IS_WINDOWS:
        print("--install-shortcuts works on Windows and Linux only.")
        return 1
    import shutil
    import subprocess
    script = os.path.abspath(__file__)
    folder = os.path.dirname(script)
    no_window = 0x08000000                 # CREATE_NO_WINDOW
    pyw = os.path.join(os.path.dirname(sys.executable), "pythonw.exe")
    pre = ""
    if not os.path.isfile(pyw):
        pyw = shutil.which("pythonw") or ""
    if not pyw:
        pyw, pre = shutil.which("pyw") or "", "-3 "
    if not pyw:
        print("Could not find pythonw.exe or pyw.exe; install Python 3 from python.org first.")
        return 1
    ps = shutil.which("powershell") or "powershell"
    try:
        desktop = subprocess.run(
            [ps, "-NoProfile", "-NonInteractive", "-Command",
             "[Environment]::GetFolderPath('Desktop')"],
            capture_output=True, text=True, timeout=60,
            creationflags=no_window).stdout.strip()
    except Exception:
        desktop = ""
    if not desktop or not os.path.isdir(desktop):
        desktop = os.path.join(os.path.expanduser("~"), "Desktop")
    downloads = os.path.join(os.path.expanduser("~"), "Downloads")
    stamp = time.strftime("%Y%m%d-%H%M%SZ", time.gmtime())
    # Cindy 06:28 UTC Dec 17: the A and B names used on GitHub, with the
    # older single file and icon names as the fallback
    versions = (
        ("Asteroids A", "", "Asteroid_Invaders_on_Earth_A",
         ("Asteroids A.ico", "asteroids_sc.ico"), "Alt+Ctrl+A",
         "Asteroid Invaders A: plays over your own desktop."),
        ("Asteroids B", " --background black", "Asteroid_Invaders_in_Space_B",
         ("Asteroids B.ico", "asteroids_saucer.ico"), "Alt+Ctrl+B",
         "Asteroid Invaders B: plays on black space."),
    )
    made = 0
    for place, hotkeys in ((desktop, True), (downloads, False)):
        if not os.path.isdir(place):
            print(f"Skipped {place} (folder not found).")
            continue
        for name, extra, base, icos, key, desc in versions:
            own = os.path.join(folder, base + ".py")
            target = own if os.path.isfile(own) else script
            icon = next((os.path.join(folder, i) for i in icos
                         if os.path.isfile(os.path.join(folder, i))), "")
            lnk = os.path.join(place, name + ".lnk")
            if os.path.exists(lnk):
                # Cindy 05:54 UTC Dec 17: backups go to a folder off the desktop,
                # so only "Asteroids A" and "Asteroids B" show there.
                keep = os.path.join(os.environ.get("LOCALAPPDATA", folder),
                                    "DesktopInvaders", "shortcut-backups")
                os.makedirs(keep, exist_ok=True)
                old = os.path.join(keep, f"{os.path.basename(place)}-{name}.lnk.bak-{stamp}")
                os.replace(lnk, old)
                print(f"Kept the old {lnk} as {old}")
            env = dict(os.environ,
                       DI_LNK=lnk, DI_TARGET=pyw, DI_DIR=folder, DI_DESC=desc,
                       DI_ARGS=f'{pre}"{target}"{extra}',
                       DI_ICON=(icon + ",0") if icon else "",
                       DI_HOTKEY=key if hotkeys else "")
            r = subprocess.run([ps, "-NoProfile", "-NonInteractive", "-Command", INSTALL_PS],
                               env=env, capture_output=True, text=True, timeout=60,
                               creationflags=no_window)
            if r.returncode == 0 and os.path.isfile(lnk):
                print(f"Made {lnk}")
                made += 1
            else:
                print(f"Could not make {lnk}: {(r.stderr or r.stdout).strip()}")
    return 0 if made else 1


def main(argv=None):
    args = build_parser().parse_args(argv)
    if args.self_test:
        return self_test()
    pref_bg = _load_user_settings().get("background", "shortcut")
    if pref_bg in ("desktop", "black"):
        args.background = pref_bg
    if args.dump_icons:
        return dump_icons()
    if args.install_shortcuts:
        return install_shortcuts()
    if args.seed is not None:
        RNG.seed(args.seed)
    try:
        import tkinter as tk
    except ImportError:
        tk = None
    if args.set_password:
        return 0 if set_password_interactive(tk) is not None else 1

    if args.windows_lock or IS_WINDOWS:
        # Cindy 03:04 UTC Dec 17: on Windows nothing from the Transparent Screen Lock
        # app is used; exit always hands over to the normal Windows sign-in.
        windows_mode = True
    elif args.custom_password:
        windows_mode = False
    else:
        windows_mode = (IS_WINDOWS or IS_LINUX)
    args.windows_mode = windows_mode

    record = None if windows_mode else load_record()
    session_password = args.pin if args.pin is not None else os.environ.get(PASSWORD_ENV)
    if session_password is not None:
        check_password = lambda typed: bool(typed) and hmac.compare_digest(
            typed.encode("utf-8"), session_password.encode("utf-8"))
    elif windows_mode:
        check_password = lambda typed: False   # unused: Windows' own lock takes over
    elif record is not None:
        check_password = lambda typed: bool(typed) and verify_password(typed, record)
    elif args.demo:
        print("Demo: no password is set, so pressing Enter in the box closes the demo.")
        check_password = lambda typed: True
    else:
        print("No password is set yet. Choose one now.")
        if set_password_interactive(tk) is None:
            return 1
        record = load_record()
        if record is None:
            print("Could not read the saved password.", file=sys.stderr)
            return 1
        check_password = lambda typed: bool(typed) and verify_password(typed, record)

    if tk is None:
        print("tkinter is not installed. On Ubuntu run: sudo apt install python3-tk\n"
              "On Windows, reinstall Python from python.org with 'tcl/tk and IDLE' ticked.",
              file=sys.stderr)
        return 1
    theme = args.platform or ("windows" if IS_WINDOWS else "linux" if IS_LINUX else "other")
    if theme == "amiga":          # alias: forces the carousel-horse "other" theme
        theme = "other"
    session_type_note()
    if IS_WINDOWS and not args.demo:
        if not claim_game_instance():
            return 0            # another instance is running and did not hand over
    try:
        game = DesktopInvaders(tk, args, check_password, theme)
    except tk.TclError as exc:
        print(f"Could not open a window: {exc}", file=sys.stderr)
        return 1
    try:
        game.run()
    except KeyboardInterrupt:
        game._teardown()
    if game.lock_windows and IS_WINDOWS and not getattr(game, "_locked_early", False):
        try:
            import ctypes
            ctypes.windll.user32.LockWorkStation()
        except Exception as exc:
            print(f"Could not lock Windows: {exc}", file=sys.stderr)
    elif game.lock_windows and IS_LINUX and not getattr(game, "_locked_early", False):
        linux_lock_and_wait()
    # Cindy 18:16 UTC Dec 16: the idle auto-start watcher is removed; the game never starts it.
    return 0


GAME_MUTEX_NAME = "Local\\DesktopInvadersGame"
WATCHER_MUTEX_NAME = "Local\\DesktopInvadersWatcher"
_game_mutex = None


def hold_game_mutex():
    """Hold a named mutex while the game runs so the watcher knows it is running."""
    global _game_mutex
    if not IS_WINDOWS:
        return
    try:
        import ctypes
        k32 = ctypes.windll.kernel32
        k32.CreateMutexW.restype = ctypes.c_void_p
        _game_mutex = k32.CreateMutexW(None, False, GAME_MUTEX_NAME)
    except Exception:
        _game_mutex = None


TAKEOVER_EVENT_NAME = "Local\\DesktopInvadersTakeover"
ERROR_ALREADY_EXISTS = 183


def _mutex_exists(k32):
    import ctypes
    k32.OpenMutexW.restype = ctypes.c_void_p
    h = k32.OpenMutexW(0x00100000, False, GAME_MUTEX_NAME)
    if h:
        k32.CloseHandle(ctypes.c_void_p(h))
        return True
    return False


def claim_game_instance(timeout=8.0):
    """Single instance (Dec 16). If another game instance (SC or BC) holds the
    game mutex, ask it to save its scores and close, wait for it to go, then
    take over. If it does not close within timeout, return False so this new
    instance exits instead of stacking a second full-screen window."""
    global _game_mutex
    if not IS_WINDOWS:
        return True
    try:
        import ctypes
        k32 = ctypes.windll.kernel32
        if _mutex_exists(k32):
            k32.CreateEventW.restype = ctypes.c_void_p
            ev = k32.CreateEventW(None, True, False, TAKEOVER_EVENT_NAME)
            if ev:
                k32.SetEvent(ctypes.c_void_p(ev))
            deadline = time.monotonic() + timeout
            while _mutex_exists(k32) and time.monotonic() < deadline:
                time.sleep(0.2)
            if ev:
                k32.ResetEvent(ctypes.c_void_p(ev))
                k32.CloseHandle(ctypes.c_void_p(ev))
            if _mutex_exists(k32):
                return False
        k32.CreateMutexW.restype = ctypes.c_void_p
        h = k32.CreateMutexW(None, False, GAME_MUTEX_NAME)
        if h and k32.GetLastError() == ERROR_ALREADY_EXISTS:
            # lost a race with another new instance
            k32.CloseHandle(ctypes.c_void_p(h))
            return False
        _game_mutex = h
        # listen for later takeover requests
        k32.CreateEventW.restype = ctypes.c_void_p
        global _takeover_event
        _takeover_event = k32.CreateEventW(None, True, False, TAKEOVER_EVENT_NAME)
        if _takeover_event:
            k32.ResetEvent(ctypes.c_void_p(_takeover_event))
        return True
    except Exception:
        hold_game_mutex()
        return True


_takeover_event = None


def takeover_requested():
    if not _takeover_event:
        return False
    try:
        import ctypes
        return ctypes.windll.kernel32.WaitForSingleObject(ctypes.c_void_p(_takeover_event), 0) == 0
    except Exception:
        return False


def launch_watcher():
    """Start the hidden watcher unless it is already running (named mutex)."""
    try:
        import ctypes
        import subprocess
        k32 = ctypes.windll.kernel32
        k32.OpenMutexW.restype = ctypes.c_void_p
        h = k32.OpenMutexW(0x00100000, False, WATCHER_MUTEX_NAME)
        if h:
            k32.CloseHandle(h)
            return
        here = os.path.dirname(os.path.abspath(__file__))
        watcher = os.path.join(here, "desktop_invaders_watcher.py")
        if not os.path.exists(watcher):
            return
        exe = sys.executable or "pythonw.exe"
        if os.path.basename(exe).lower() == "python.exe":
            cand = os.path.join(os.path.dirname(exe), "pythonw.exe")
            if os.path.exists(cand):
                exe = cand
        subprocess.Popen([exe, watcher], cwd=here, close_fds=True,
                         creationflags=0x08000000 | 0x00000008)
    except Exception:
        pass


if __name__ == "__main__":
    sys.exit(main())
