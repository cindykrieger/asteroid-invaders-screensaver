# Asteroid Invaders Desktop Screensaver

A Windows desktop screen saver based on the Asteroids (1979) arcade game that is set to the sound of silence.

Alien saucers attack game copies of your desktop icons. The game plays in rounds with a running scoreboard, and any key press or mouse click ends it and locks Windows.

## Two versions

- **A version: Asteroid Invaders on Earth.** The game plays over your own desktop wallpaper.
  `pythonw desktop_invaders_screensaver.py`
- **B version: Asteroid Invaders in Space.** The game plays against black space.
  `pythonw desktop_invaders_screensaver.py --background black`

## Usage notes

- **Starting it.** Double-click the A or B shortcut, or press its hotkey if you gave the shortcut one (for example Ctrl+Alt+A for A and Ctrl+Alt+B for B). As soon as the desktop appears, "...Locking Screen Now..." shows once, steadily, for up to 1.5 seconds while the game gets ready, so you can walk away right away knowing it is working.
- **Your open windows.** When the game starts, every open window is minimized (nothing is closed) so only the desktop shows, even if a full-screen document was open. The windows come back when the game ends.
- **Ending it.** Any key press, click, or real mouse movement shows GAME OVER, then the game closes and hands over to the normal Windows sign-in screen.
- **Windows' own screensaver or lock.** Your Windows screensaver settings are never changed. While the game runs it tells Windows the screen is in use, so the Windows idle screensaver (or a lock program set as the screensaver) does not start on top of it. When the game is not running, your normal idle timer works as before.
- **Rounds.** Each round plays for 14 minutes, then the round and game totals show for one minute, and a new round starts. Scores are only ever added, so it is never a zero-sum game. High scores are kept in `~/.desktop_invaders_scores.json`.
- **Try it in a window.** `pythonw desktop_invaders_screensaver.py --demo` runs it in a window without locking.

## Videos

- [Asteroid Invaders on Earth (A version)](Asteroid_Invaders_on_Earth_A.mp4)
- [Asteroid Invaders in Space (B version)](Asteroid_Invaders_in_Space_B.mp4)

## Requirements

Windows with Python 3 (tkinter is included with the standard python.org installer). Run `python desktop_invaders_screensaver.py --help` for all options.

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

## License

Copyright © 2026 Cindy Krieger. Programmed by Cinders' Grok.

Licensed under the Creative Commons Attribution-NoDerivatives 4.0 International License (CC BY-ND 4.0). See [LICENSE](LICENSE) or https://creativecommons.org/licenses/by-nd/4.0/.
