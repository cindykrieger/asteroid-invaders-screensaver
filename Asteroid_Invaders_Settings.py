#!/usr/bin/env python3
"""
Asteroid Invaders — Language & Calendar Settings Utility
========================================================

Standalone pure-Python Tkinter settings tool for Asteroid Invaders
(Earth Version A and Space Version B). Lets the user either leave
language and calendar detection to Windows Regional Settings (Automatic)
or explicitly select any of the 100+ supported languages and calendar mode.

Settings file location:
  * Windows: %APPDATA%\\AsteroidInvaders\\settings.json
  * Linux / macOS: ~/.config/asteroid-invaders/settings.json

Modification log (UTC)
----------------------
2026-12-18 00:18 UTC
  1. Initial release of Asteroid_Invaders_Settings.py (compiled to
     Asteroid_Invaders_Settings.exe via GitHub Actions):
     - Language selector with "Use Windows locale settings (Automatic)" or
       explicit selection across all 101 base languages and regional variants
       (en-GB, fr-CA, zh-TW, zh-HK, zh-MO).
     - Calendar selector with "Use Windows calendar setting (Automatic)",
       "Gregorian Calendar", or "Hebrew Lunar Calendar (לוח עברי)".
     - Background / Version selector: follow shortcut default, Earth
       (Version A — your desktop background), or Outer Space (Version B —
       solid black background, saves wear and tear on LEDs).
     - Live display of current Windows locale & calendar detection, plus
       Save Settings and Reset to Windows Defaults actions.
     - Pure Python standard library (tkinter + stdlib) with `--self-test`.
     (Some language translations are still being tested.)
2026-12-18 01:28 UTC
  2. Added Singapore Chinese (`zh-SG`, 简体中文 新加坡) and Malaysian Chinese
     (`zh-MY`, 简体中文 马来西亚) to the language selector alongside Mainland
     Simplified (`zh`), Taiwan (`zh-TW`), Hong Kong (`zh-HK`), Macao (`zh-MO`),
     and Malay (`ms`, Bahasa Melayu). (Some language translations are still
     being tested.)
"""

import json
import locale
import os
import sys

IS_WINDOWS = sys.platform == "win32"

# All 101 supported base languages + regional variants: (tag, display_label)
LANGUAGES = [
    ("af", "Afrikaans (af)"),
    ("sq", "Albanian — Shqip (sq)"),
    ("am", "Amharic — አማርኛ (am)"),
    ("ar", "Arabic — العربية (ar)"),
    ("hy", "Armenian — Հայերեն (hy)"),
    ("as", "Assamese — অসমীয়া (as)"),
    ("az", "Azerbaijani — Azərbaycanca (az)"),
    ("eu", "Basque — Euskara (eu)"),
    ("be", "Belarusian — Беларуская (be)"),
    ("bn", "Bengali — বাংলা (bn)"),
    ("bs", "Bosnian — Bosanski (bs)"),
    ("bg", "Bulgarian — Български (bg)"),
    ("my", "Burmese — မြန်မာ (my)"),
    ("ca", "Catalan — Català (ca)"),
    ("chr", "Cherokee — ᏣᎳᎩ (chr)"),
    ("zh", "Chinese (Simplified) — 简体中文 (zh)"),
    ("zh_sg", "Chinese (Simplified, Singapore) — 简体中文 (新加坡, zh-SG)"),
    ("zh_my", "Chinese (Simplified, Malaysia) — 简体中文 (马来西亚, zh-MY)"),
    ("zh_tw", "Chinese (Traditional, Taiwan) — 繁體中文 (zh-TW)"),
    ("zh_hk", "Chinese (Traditional, Hong Kong) — 繁體中文 (zh-HK)"),
    ("zh_mo", "Chinese (Traditional, Macao) — 繁體中文 (zh-MO)"),
    ("hr", "Croatian — Hrvatski (hr)"),
    ("cs", "Czech — Čeština (cs)"),
    ("da", "Danish — Dansk (da)"),
    ("prs", "Dari — دری (prs)"),
    ("nl", "Dutch — Nederlands (nl)"),
    ("en", "English (US / Default) (en)"),
    ("en_gb", "English (United Kingdom) (en-GB)"),
    ("et", "Estonian — Eesti (et)"),
    ("fa", "Farsi / Persian — فارسی (fa)"),
    ("fil", "Filipino — Filipino (fil)"),
    ("fi", "Finnish — Suomi (fi)"),
    ("fr", "French — Français (fr)"),
    ("fr_ca", "French (Canada) — Français (Canada) (fr-CA)"),
    ("gl", "Galician — Galego (gl)"),
    ("ka", "Georgian — ქართული (ka)"),
    ("de", "German — Deutsch (de)"),
    ("el", "Greek — Ελληνικά (el)"),
    ("kl", "Greenlandic — Kalaallisut (kl)"),
    ("gu", "Gujarati — ગુજરાતી (gu)"),
    ("ha", "Hausa (ha)"),
    ("he", "Hebrew — עברית (he)"),
    ("hi", "Hindi — हिन्दी (hi)"),
    ("hu", "Hungarian — Magyar (hu)"),
    ("is", "Icelandic — Íslenska (is)"),
    ("ig", "Igbo (ig)"),
    ("id", "Indonesian — Bahasa Indonesia (id)"),
    ("iu", "Inuktitut — ᐃᓄᒃᑎᑐᑦ (iu)"),
    ("ga", "Irish — Gaeilge (ga)"),
    ("it", "Italian — Italiano (it)"),
    ("ja", "Japanese — 日本語 (ja)"),
    ("kn", "Kannada — ಕನ್ನಡ (kn)"),
    ("kk", "Kazakh — Қазақша (kk)"),
    ("km", "Khmer — ខ្មែរ (km)"),
    ("quc", "K'iche' (quc)"),
    ("rw", "Kinyarwanda (rw)"),
    ("kok", "Konkani — कोंकणी (kok)"),
    ("ko", "Korean — 한국어 (ko)"),
    ("ku", "Kurdish — کوردی (ku)"),
    ("ky", "Kyrgyz — Кыргызча (ky)"),
    ("lo", "Lao — ລາວ (lo)"),
    ("lv", "Latvian — Latviešu (lv)"),
    ("lt", "Lithuanian — Lietuvių (lt)"),
    ("lb", "Luxembourgish — Lëtzebuergesch (lb)"),
    ("mk", "Macedonian — Македонски (mk)"),
    ("ms", "Malay — Bahasa Melayu (ms)"),
    ("ml", "Malayalam — മലയാളം (ml)"),
    ("mt", "Maltese — Malti (mt)"),
    ("mi", "Māori — Te Reo Māori (mi)"),
    ("mr", "Marathi — मराठी (mr)"),
    ("mn", "Mongolian — Монгол (mn)"),
    ("ne", "Nepali — नेपाली (ne)"),
    ("no", "Norwegian — Norsk (no)"),
    ("nso", "Northern Sotho — Sesotho sa Leboa (nso)"),
    ("or", "Odia — ଓଡ଼ିଆ (or)"),
    ("pl", "Polish — Polski (pl)"),
    ("pt", "Portuguese — Português (pt)"),
    ("pa", "Punjabi — ਪੰਜਾਬੀ (pa)"),
    ("quz", "Quechua — Runasimi (quz)"),
    ("ro", "Romanian — Română (ro)"),
    ("ru", "Russian — Русский (ru)"),
    ("gd", "Scottish Gaelic — Gàidhlig (gd)"),
    ("sr", "Serbian — Српски (sr)"),
    ("tn", "Setswana (tn)"),
    ("sd", "Sindhi — سنڌي (sd)"),
    ("si", "Sinhala — සිංහල (si)"),
    ("sk", "Slovak — Slovenčina (sk)"),
    ("sl", "Slovenian — Slovenščina (sl)"),
    ("es", "Spanish — Español (es)"),
    ("sw", "Swahili — Kiswahili (sw)"),
    ("sv", "Swedish — Svenska (sv)"),
    ("ta", "Tamil — தமிழ் (ta)"),
    ("tt", "Tatar — Татарча (tt)"),
    ("te", "Telugu — తెలుగు (te)"),
    ("th", "Thai — ไทย (th)"),
    ("ti", "Tigrinya — ትግርኛ (ti)"),
    ("tr", "Turkish — Türkçe (tr)"),
    ("tk", "Turkmen — Türkmençe (tk)"),
    ("uk", "Ukrainian — Українська (uk)"),
    ("ur", "Urdu — اردو (ur)"),
    ("ug", "Uyghur — ئۇيغۇرچە (ug)"),
    ("uz", "Uzbek — Oʻzbekcha (uz)"),
    ("vi", "Vietnamese — Tiếng Việt (vi)"),
    ("cy", "Welsh — Cymraeg (cy)"),
    ("wo", "Wolof (wo)"),
    ("xh", "Xhosa — isiXhosa (xh)"),
    ("yo", "Yoruba — Yorùbá (yo)"),
    ("zu", "Zulu — isiZulu (zu)"),
]

CALENDARS = [
    ("auto", "Use Windows calendar setting (Automatic)"),
    ("gregorian", "Gregorian Calendar"),
    ("regional", "Regional / Language-specific Calendar (Hebrew Lunar, Persian, Hijri, etc.)"),
]

BACKGROUNDS = [
    ("black", "Outer Space — Version B (Default — solid black background, saves wear and tear on LEDs)"),
    ("desktop", "Land on Earth — Version A (your desktop background)"),
    ("shortcut", "Use each shortcut's own setting (Asteroids A = Earth / Asteroids B = Outer Space)"),
]

VALID_LANG_TAGS = {tag for tag, _ in LANGUAGES}
VALID_CAL_MODES = {mode for mode, _ in CALENDARS}
VALID_BG_MODES = {mode for mode, _ in BACKGROUNDS}


def settings_path():
    if IS_WINDOWS:
        base = os.environ.get("APPDATA") or os.environ.get("LOCALAPPDATA") or os.path.expanduser("~")
        return os.path.join(base, "AsteroidInvaders", "settings.json")
    return os.path.join(os.path.expanduser("~"), ".config", "asteroid-invaders", "settings.json")


def load_settings(path=None):
    p = path or settings_path()
    out = {"language": "auto", "calendar": "auto", "background": "black"}
    try:
        with open(p, "r", encoding="utf-8") as fh:
            data = json.load(fh)
        if isinstance(data, dict):
            lang = str(data.get("language", "auto")).strip().replace("-", "_").lower()
            cal = str(data.get("calendar", "auto")).strip().lower()
            bg = str(data.get("background", "black")).strip().lower()
            if lang == "auto" or lang in VALID_LANG_TAGS:
                out["language"] = lang
            if cal == "hebrew":
                cal = "regional"
            if cal in VALID_CAL_MODES:
                out["calendar"] = cal
            if bg in VALID_BG_MODES:
                out["background"] = bg
    except Exception:
        pass
    return out


def save_settings(language="auto", calendar="auto", background="black", path=None):
    p = path or settings_path()
    lang = str(language or "auto").strip().replace("-", "_").lower()
    cal = str(calendar or "auto").strip().lower()
    bg = str(background or "black").strip().lower()
    if lang != "auto" and lang not in VALID_LANG_TAGS:
        lang = "auto"
    if cal not in VALID_CAL_MODES:
        cal = "auto"
    if bg not in VALID_BG_MODES:
        bg = "black"
    os.makedirs(os.path.dirname(p), exist_ok=True)
    payload = {"language": lang, "calendar": cal, "background": bg}
    with open(p, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2)
        fh.write("\n")
    return payload


def detect_windows_info():
    loc_name = ""
    cal_label = "Gregorian"
    if IS_WINDOWS:
        try:
            import ctypes
            buf = ctypes.create_unicode_buffer(85)
            if ctypes.windll.kernel32.GetUserDefaultLocaleName(buf, len(buf)) > 0:
                loc_name = buf.value
        except Exception:
            pass
        try:
            import winreg
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Control Panel\International") as k:
                cal_id = str(winreg.QueryValueEx(k, "iCalendarType")[0]).strip()
            cal_map = {
                "1": "Gregorian",
                "8": "Hebrew Lunar (iCalendarType=8)",
                "6": "Hijri",
                "22": "Persian / Solar Hijri",
                "23": "UmAlQura Hijri",
            }
            cal_label = cal_map.get(cal_id, f"Windows calendar type {cal_id}")
        except Exception:
            pass
    if not loc_name:
        try:
            loc_name = locale.getlocale()[0] or "en-US"
        except Exception:
            loc_name = "en-US"
    return loc_name, cal_label


def run_gui():
    import tkinter as tk
    from tkinter import ttk, messagebox

    current = load_settings()
    win_loc, win_cal = detect_windows_info()

    root = tk.Tk()
    root.title("Asteroid Invaders — Language & Calendar Settings")
    root.resizable(False, False)

    # Try to set window icon if Asteroids A.ico is beside the script/exe
    try:
        base_dir = os.path.dirname(sys.executable if getattr(sys, "frozen", False) else os.path.abspath(__file__))
        ico = os.path.join(base_dir, "Asteroids A.ico")
        if os.path.isfile(ico):
            root.iconbitmap(ico)
    except Exception:
        pass

    pad = {"padx": 14, "pady": 6}
    main = ttk.Frame(root, padding=16)
    main.pack(fill="both", expand=True)

    ttk.Label(
        main,
        text="Asteroid Invaders — Language & Calendar",
        font=("Segoe UI", 13, "bold"),
    ).pack(anchor="w", pady=(0, 4))

    ttk.Label(
        main,
        text=f"Detected Windows setting: {win_loc}  |  Calendar: {win_cal}",
        foreground="#555555",
    ).pack(anchor="w", pady=(0, 12))

    # --- Language frame ---
    lang_frame = ttk.LabelFrame(main, text="Display Language", padding=12)
    lang_frame.pack(fill="x", pady=(0, 10))

    lang_mode = tk.StringVar(value="auto" if current["language"] == "auto" else "manual")
    label_by_tag = {t: lbl for t, lbl in LANGUAGES}
    tag_by_label = {lbl: t for t, lbl in LANGUAGES}
    all_labels = [lbl for _, lbl in LANGUAGES]

    default_lbl = label_by_tag.get(current["language"], label_by_tag["en"])
    lang_choice = tk.StringVar(value=default_lbl)

    def _sync_combo(*_):
        combo.configure(state="readonly" if lang_mode.get() == "manual" else "disabled")

    ttk.Radiobutton(
        lang_frame,
        text="Use Windows locale settings (Automatic)",
        variable=lang_mode,
        value="auto",
        command=_sync_combo,
    ).pack(anchor="w", pady=(0, 4))

    ttk.Radiobutton(
        lang_frame,
        text="Choose a specific language:",
        variable=lang_mode,
        value="manual",
        command=_sync_combo,
    ).pack(anchor="w", pady=(0, 4))

    combo = ttk.Combobox(lang_frame, textvariable=lang_choice, values=all_labels, width=50, height=16, state="readonly")
    combo.pack(anchor="w", padx=(22, 0), pady=(2, 2))
    _sync_combo()

    # --- Calendar frame ---
    cal_frame = ttk.LabelFrame(main, text="Date Calendar", padding=12)
    cal_frame.pack(fill="x", pady=(0, 10))

    cal_var = tk.StringVar(value=current["calendar"])
    for mode, label in CALENDARS:
        ttk.Radiobutton(cal_frame, text=label, variable=cal_var, value=mode).pack(anchor="w", pady=2)

    # --- Background / Version frame ---
    bg_frame = ttk.LabelFrame(main, text="Battlefield Background (Earth vs. Outer Space)", padding=12)
    bg_frame.pack(fill="x", pady=(0, 12))

    bg_var = tk.StringVar(value=current["background"])
    for mode, label in BACKGROUNDS:
        ttk.Radiobutton(bg_frame, text=label, variable=bg_var, value=mode).pack(anchor="w", pady=2)

    status_var = tk.StringVar(value=f"Settings file: {settings_path()}")
    ttk.Label(main, textvariable=status_var, foreground="#444444", font=("Segoe UI", 8)).pack(anchor="w", pady=(0, 10))

    # --- Buttons ---
    btn_row = ttk.Frame(main)
    btn_row.pack(fill="x")

    def on_save():
        chosen_lang = "auto" if lang_mode.get() == "auto" else tag_by_label.get(lang_choice.get(), "auto")
        chosen_cal = cal_var.get()
        chosen_bg = bg_var.get()
        saved = save_settings(chosen_lang, chosen_cal, chosen_bg)
        status_var.set(f"Saved: language={saved['language']}, calendar={saved['calendar']}, background={saved['background']}")
        messagebox.showinfo(
            "Settings Saved",
            "Your Asteroid Invaders settings have been saved.\n"
            "They will take effect the next time you launch Asteroids A or Asteroids B.",
        )

    def on_reset():
        lang_mode.set("auto")
        cal_var.set("auto")
        bg_var.set("black")
        _sync_combo()
        save_settings("auto", "auto", "black")
        status_var.set("Reset to defaults (language=auto, calendar=auto, background=black / Version B).")
        messagebox.showinfo(
            "Defaults Restored",
            "Defaults restored: Automatic language & calendar, Outer Space (Version B) background.",
        )

    ttk.Button(btn_row, text="Save Settings", command=on_save).pack(side="left", padx=(0, 8))
    ttk.Button(btn_row, text="Reset to Defaults", command=on_reset).pack(side="left", padx=(0, 8))
    ttk.Button(btn_row, text="Close", command=root.destroy).pack(side="right")

    root.update_idletasks()
    w, h = root.winfo_width(), root.winfo_height()
    sw, sh = root.winfo_screenwidth(), root.winfo_screenheight()
    root.geometry(f"+{(sw - w) // 2}+{(sh - h) // 2}")
    root.mainloop()


def self_test():
    import tempfile
    assert len(LANGUAGES) >= 100, f"expected >=100 languages, got {len(LANGUAGES)}"
    assert "he" in VALID_LANG_TAGS and "fa" in VALID_LANG_TAGS and "en_gb" in VALID_LANG_TAGS
    with tempfile.TemporaryDirectory() as td:
        p = os.path.join(td, "settings.json")
        assert load_settings(p) == {"language": "auto", "calendar": "auto", "background": "black"}
        save_settings("he", "regional", "desktop", p)
        assert load_settings(p) == {"language": "he", "calendar": "regional", "background": "desktop"}
        save_settings("auto", "auto", "black", p)
        assert load_settings(p) == {"language": "auto", "calendar": "auto", "background": "black"}
    print("PASS Asteroid_Invaders_Settings self-test")
    return 0


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        sys.exit(self_test())
    run_gui()
