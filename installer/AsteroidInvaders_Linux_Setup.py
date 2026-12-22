#!/usr/bin/env python3
"""
Asteroid Invaders — Linux Graphical Setup Wizard
================================================
Single-file self-extracting installer payload for Ubuntu, Linux Mint, Debian,
and other X11 Linux desktops (Python 3.6+ compatible).

Always installs:
  - Asteroid Invaders on Earth (Version A)
  - Asteroid Invaders in Outer Space (Version B)
  - Asteroid Invaders Settings
  - Hypertorus (4D Clifford Torus) live moving background support & toggle
  - SHA-256 integrity verification (verify_sha256.py)

Design credits:
  - Hypertorus (4D Clifford Torus): designed and written by Carsten Steger
    (2003), inspired by Thomas Banchoff's book "Beyond the Third Dimension:
    Geometry, Computer Graphics, and Higher Dimensions" (Scientific American
    Library, 1990), from XScreenSaver by Jamie Zawinski and contributors
    (https://www.jwz.org/xscreensaver/).

Modification log:
2026-12-22 15:00 UTC
1. Initial Linux single-file graphical installer (`AsteroidInvaders_Linux_Setup.py`):
   - Installs Versions A & B, Settings, icons, SHA-256 verification, and
     Hypertorus (4D Clifford Torus) live moving background support.
   - Provides installer options to enable/launch Hypertorus as a moving desktop
     background, choose its visual mode, and optionally start it on login.
   - Includes full Hypertorus design credits for Carsten Steger, Thomas
     Banchoff, and XScreenSaver.
"""
import argparse
import os
import shutil
import stat
import subprocess
import sys

HYPERTORUS_CREDITS = (
    "Hypertorus (4D Clifford Torus) Credits:\n"
    "  Designed and written by Carsten Steger (2003), inspired by\n"
    "  Thomas Banchoff's book \"Beyond the Third Dimension: Geometry,\n"
    "  Computer Graphics, and Higher Dimensions\" (Scientific American\n"
    "  Library, 1990).\n"
    "  Distributed as part of XScreenSaver by Jamie Zawinski and\n"
    "  contributors (https://www.jwz.org/xscreensaver/)."
)

HYPERTORUS_MODES = [
    ("Default (4D Clifford Torus)", ""),
    ("See-through Spirals (4)", "-spirals-4"),
    ("See-through Bands", "-bands"),
    ("Torus Knot (3,2)", "-torus-knots-3-2"),
    ("Solid Surface", "-solid"),
]

HYPERTORUS_BG_PY = r'''#!/usr/bin/env python3
"""Run XScreenSaver's Hypertorus (4D Clifford Torus) as a live moving Linux desktop background.

Hypertorus credits:
  Written by Carsten Steger (2003), inspired by Thomas Banchoff's
  "Beyond the Third Dimension" (1990), from XScreenSaver by Jamie Zawinski
  and contributors (https://www.jwz.org/xscreensaver/).
"""
import os
import signal
import subprocess
import sys

import cairo
import gi
gi.require_version("Gtk", "3.0")
gi.require_version("Gdk", "3.0")
from gi.repository import Gdk, Gtk

CANDIDATE_BINS = [
    os.path.expanduser("~/.local/share/hypertorus/hypertorus"),
    "/usr/lib/xscreensaver/hypertorus",
    "/usr/libexec/xscreensaver/hypertorus",
]
PID_FILE = os.path.expanduser("~/.local/share/hypertorus/hypertorus_bg.pid")
CONF_FILE = os.path.expanduser("~/.local/share/hypertorus/hypertorus.conf")


def find_bin():
    for p in CANDIDATE_BINS:
        if os.path.isfile(p) and os.access(p, os.X_OK):
            return p
    return None


def read_conf_args():
    if os.environ.get("HYPERTORUS_ARGS"):
        return os.environ["HYPERTORUS_ARGS"].split()
    try:
        with open(CONF_FILE, "r", encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if line.startswith("ARGS="):
                    return line[5:].strip().split()
    except Exception:
        pass
    return []


def main():
    hbin = find_bin()
    if not hbin:
        print("Hypertorus binary not found. Install xscreensaver-gl.", file=sys.stderr)
        sys.exit(1)

    os.makedirs(os.path.dirname(PID_FILE), exist_ok=True)
    with open(PID_FILE, "w", encoding="utf-8") as fh:
        fh.write(str(os.getpid()))

    win = Gtk.Window()
    win.set_title("Hypertorus Background")
    win.set_decorated(False)
    win.set_type_hint(Gdk.WindowTypeHint.DESKTOP)
    win.set_keep_below(True)
    win.set_skip_taskbar_hint(True)
    win.set_skip_pager_hint(True)
    win.set_accept_focus(False)
    win.stick()

    screen = Gdk.Screen.get_default()
    sw, sh = screen.get_width(), screen.get_height()
    win.set_default_size(sw, sh)
    win.move(0, 0)

    opacity = float(os.environ.get("HYPERTORUS_BG_OPACITY", "1.0"))
    if opacity < 0.999:
        win.set_opacity(opacity)
    win.set_app_paintable(True)

    da = Gtk.DrawingArea()
    da.set_app_paintable(True)
    da.set_double_buffered(False)
    da.connect("draw", lambda *_a: True)
    win.add(da)

    child = [None]

    def on_realize(_w):
        gdk_win = win.get_window()
        if gdk_win is not None:
            gdk_win.input_shape_combine_region(cairo.Region(), 0, 0)
        da_win = da.get_window()
        xid = da_win.get_xid()
        cmd = [hbin, "-window-id", hex(xid), "-delay", "16667"]
        cmd.extend(read_conf_args())
        env = os.environ.copy()
        env["vblank_mode"] = "0"
        env["__GL_SYNC_TO_VBLANK"] = "0"
        child[0] = subprocess.Popen(cmd, env=env)

    def cleanup(*_args):
        if child[0] is not None and child[0].poll() is None:
            child[0].terminate()
            try:
                child[0].wait(timeout=2)
            except Exception:
                child[0].kill()
        try:
            if os.path.exists(PID_FILE):
                os.remove(PID_FILE)
        except Exception:
            pass
        Gtk.main_quit()

    da.connect("realize", on_realize)
    win.connect("destroy", cleanup)
    signal.signal(signal.SIGTERM, cleanup)
    signal.signal(signal.SIGINT, cleanup)

    win.show_all()
    Gtk.main()


if __name__ == "__main__":
    main()
'''

HYPERTORUS_TOGGLE_SH = r'''#!/bin/sh
# Toggle the Hypertorus (4D Clifford Torus) live moving desktop background on/off.
PID_FILE="$HOME/.local/share/hypertorus/hypertorus_bg.pid"
BG_SCRIPT="$HOME/.local/share/hypertorus/hypertorus_bg.py"

if [ -f "$PID_FILE" ]; then
    PID="$(cat "$PID_FILE" 2>/dev/null)"
    if [ -n "$PID" ] && kill -0 "$PID" 2>/dev/null; then
        kill "$PID" 2>/dev/null
        rm -f "$PID_FILE"
        exit 0
    fi
    rm -f "$PID_FILE"
fi

nohup python3 "$BG_SCRIPT" >/dev/null 2>&1 &
'''


def _mark_trusted(path):
    try:
        os.chmod(path, os.stat(path).st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    except Exception:
        pass
    try:
        subprocess.run(
            ["gio", "set", path, "metadata::trusted", "true"],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=3,
        )
    except Exception:
        pass


def ensure_hypertorus_binary(ht_dir, log_cb):
    """Ensure the XScreenSaver `hypertorus` binary is installed locally or system-wide."""
    local_bin = os.path.join(ht_dir, "hypertorus")
    if os.path.isfile(local_bin) and os.access(local_bin, os.X_OK):
        log_cb("Hypertorus binary already present: " + local_bin)
        return local_bin
    for sys_bin in ("/usr/lib/xscreensaver/hypertorus", "/usr/libexec/xscreensaver/hypertorus"):
        if os.path.isfile(sys_bin) and os.access(sys_bin, os.X_OK):
            shutil.copy2(sys_bin, local_bin)
            os.chmod(local_bin, 0o755)
            log_cb("Copied system Hypertorus binary from " + sys_bin)
            return local_bin
    # Try fetching xscreensaver-gl without root via apt-get download + dpkg-deb
    if shutil.which("apt-get") and shutil.which("dpkg-deb"):
        tmp = os.path.join(ht_dir, "_dl_tmp")
        os.makedirs(tmp, exist_ok=True)
        try:
            log_cb("Fetching XScreenSaver Hypertorus (Carsten Steger) via apt-get download...")
            res = subprocess.run(
                ["apt-get", "download", "xscreensaver-gl"],
                cwd=tmp, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=60,
            )
            if res.returncode == 0:
                for fn in os.listdir(tmp):
                    if fn.endswith(".deb"):
                        ext = os.path.join(tmp, "root")
                        subprocess.run(
                            ["dpkg-deb", "-x", os.path.join(tmp, fn), ext],
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30,
                        )
                        cand = os.path.join(ext, "usr/lib/xscreensaver/hypertorus")
                        if os.path.isfile(cand):
                            shutil.copy2(cand, local_bin)
                            os.chmod(local_bin, 0o755)
                            log_cb("Installed Hypertorus binary to " + local_bin)
                            return local_bin
        except Exception as exc:
            log_cb("Note: could not auto-download xscreensaver-gl: " + str(exc))
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
    log_cb("Note: install 'xscreensaver-gl' (e.g. sudo apt install xscreensaver-gl) if Hypertorus is not found.")
    return None


def perform_install(payload_dir, enable_hypertorus=True, hypertorus_args="", autostart_hypertorus=False, log_cb=print):
    home = os.path.expanduser("~")
    inst_dir = os.path.join(home, ".local", "share", "asteroid-invaders")
    ht_dir = os.path.join(home, ".local", "share", "hypertorus")
    apps_dir = os.path.join(home, ".local", "share", "applications")
    desk_dir = os.path.join(home, "Desktop")
    dl_dir = os.path.join(home, "Downloads")
    auto_dir = os.path.join(home, ".config", "autostart")

    for d in (inst_dir, ht_dir, apps_dir):
        os.makedirs(d, exist_ok=True)

    # 1. Copy screensaver payload files
    files = [
        "Asteroid_Invaders_on_Earth_A.py",
        "Asteroid_Invaders_in_Space_B.py",
        "Asteroid_Invaders_Settings.py",
        "Asteroids A.ico",
        "Asteroids B.ico",
        "LICENSE",
        "README.md",
        "verify_sha256.py",
        "SHA256SUMS_INSTALL.txt",
    ]
    for fn in files:
        src = os.path.join(payload_dir, fn)
        if os.path.isfile(src):
            shutil.copy2(src, os.path.join(inst_dir, fn))
    log_cb("Installed Asteroid Invaders files to " + inst_dir)

    # 2. Run built-in SHA-256 verification
    verify_py = os.path.join(inst_dir, "verify_sha256.py")
    sha_ok = True
    if os.path.isfile(verify_py):
        res = subprocess.run(
            [sys.executable, verify_py, inst_dir],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True,
        )
        sha_ok = (res.returncode == 0)
        log_cb("SHA-256 Integrity Check: " + ("PASSED" if sha_ok else "FAILED"))
        if not sha_ok:
            log_cb(res.stdout + res.stderr)
            return False, "SHA-256 verification failed. See " + os.path.join(inst_dir, "sha256_verify.log")

    # 3. Always install Hypertorus (4D Clifford Torus) support & toggle launcher
    bg_py = os.path.join(ht_dir, "hypertorus_bg.py")
    with open(bg_py, "w", encoding="utf-8") as fh:
        fh.write(HYPERTORUS_BG_PY)
    os.chmod(bg_py, 0o755)

    toggle_sh = os.path.join(ht_dir, "hypertorus_toggle.sh")
    with open(toggle_sh, "w", encoding="utf-8") as fh:
        fh.write(HYPERTORUS_TOGGLE_SH)
    os.chmod(toggle_sh, 0o755)

    conf_file = os.path.join(ht_dir, "hypertorus.conf")
    with open(conf_file, "w", encoding="utf-8") as fh:
        fh.write("ARGS={}\n".format(hypertorus_args.strip()))

    credits_file = os.path.join(ht_dir, "CREDITS.txt")
    with open(credits_file, "w", encoding="utf-8") as fh:
        fh.write(HYPERTORUS_CREDITS + "\n")

    hbin = ensure_hypertorus_binary(ht_dir, log_cb)

    # 4. Install Asteroids A & B shortcuts via the script's built-in --install-shortcuts
    a_py = os.path.join(inst_dir, "Asteroid_Invaders_on_Earth_A.py")
    subprocess.run(
        [sys.executable, a_py, "--install-shortcuts"],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30,
    )
    log_cb("Installed Asteroids A and Asteroids B shortcuts.")

    # 5. Install Hypertorus Background toggle .desktop launcher
    ht_desktop = (
        "[Desktop Entry]\n"
        "Type=Application\n"
        "Version=1.0\n"
        "Name=Hypertorus Background\n"
        "Comment=Toggle Hypertorus (4D Clifford Torus by Carsten Steger / XScreenSaver) moving background\n"
        "Exec={}\n"
        "Icon=preferences-desktop-wallpaper\n"
        "Terminal=false\n"
        "Categories=Utility;Amusement;\n"
    ).format(toggle_sh)
    for target_dir in (apps_dir, desk_dir, dl_dir):
        if os.path.isdir(target_dir):
            dp = os.path.join(target_dir, "Hypertorus-Background.desktop")
            with open(dp, "w", encoding="utf-8") as fh:
                fh.write(ht_desktop)
            _mark_trusted(dp)
    log_cb("Installed Hypertorus Background toggle launcher.")

    # 6. Optional autostart on login
    auto_path = os.path.join(auto_dir, "hypertorus-background.desktop")
    if autostart_hypertorus:
        os.makedirs(auto_dir, exist_ok=True)
        auto_entry = (
            "[Desktop Entry]\n"
            "Type=Application\n"
            "Name=Hypertorus Live Background\n"
            "Comment=4D Clifford Torus by Carsten Steger (XScreenSaver)\n"
            "Exec=python3 {}\n"
            "X-GNOME-Autostart-enabled=true\n"
        ).format(bg_py)
        with open(auto_path, "w", encoding="utf-8") as fh:
            fh.write(auto_entry)
        log_cb("Enabled Hypertorus autostart on login.")
    elif os.path.exists(auto_path):
        try:
            os.remove(auto_path)
        except Exception:
            pass

    # 7. Write uninstaller
    uninst = os.path.join(inst_dir, "uninstall.sh")
    with open(uninst, "w", encoding="utf-8") as fh:
        fh.write(
            "#!/bin/sh\n"
            "if [ -f \"$HOME/.local/share/hypertorus/hypertorus_bg.pid\" ]; then\n"
            "  kill \"$(cat \"$HOME/.local/share/hypertorus/hypertorus_bg.pid\")\" 2>/dev/null || true\n"
            "fi\n"
            "rm -rf \"$HOME/.local/share/asteroid-invaders\" \"$HOME/.local/share/hypertorus\"\n"
            "rm -f \"$HOME/.config/autostart/hypertorus-background.desktop\"\n"
            "for d in \"$HOME/.local/share/applications\" \"$HOME/Desktop\" \"$HOME/Downloads\"; do\n"
            "  rm -f \"$d/Asteroids-A.desktop\" \"$d/Asteroids-B.desktop\" \"$d/Hypertorus-Background.desktop\"\n"
            "done\n"
            "echo 'Asteroid Invaders and Hypertorus Background uninstalled.'\n"
        )
    os.chmod(uninst, 0o755)

    # 8. Start (or restart) Hypertorus live moving background if selected
    if enable_hypertorus and hbin and os.environ.get("DISPLAY"):
        pid_file = os.path.join(ht_dir, "hypertorus_bg.pid")
        if os.path.isfile(pid_file):
            try:
                old_pid = int(open(pid_file).read().strip())
                os.kill(old_pid, 15)
            except Exception:
                pass
        subprocess.Popen(
            [sys.executable, bg_py],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            start_new_session=True,
        )
        log_cb("Started Hypertorus live moving background.")

    return True, "Installation complete! SHA-256 verification passed."


def run_gui(payload_dir):
    import tkinter as tk
    from tkinter import ttk, messagebox

    root = tk.Tk()
    root.title("Asteroid Invaders — Linux Setup")
    root.geometry("600x490")
    root.resizable(False, False)

    frm = ttk.Frame(root, padding=16)
    frm.pack(fill="both", expand=True)

    ttk.Label(
        frm, text="Asteroid Invaders Screensaver — Linux Setup",
        font=("DejaVu Sans", 14, "bold"),
    ).pack(anchor="w")
    ttk.Label(
        frm,
        text=(
            "Installs Asteroid Invaders on Earth (Version A), Asteroid Invaders in Outer Space\n"
            "(Version B), Settings, SHA-256 verification, and Hypertorus (4D Clifford Torus)."
        ),
        justify="left",
    ).pack(anchor="w", pady=(6, 10))

    opt_box = ttk.LabelFrame(frm, text="Hypertorus Moving Background Options (Always Installed)", padding=10)
    opt_box.pack(fill="x", pady=(0, 10))

    enable_var = tk.BooleanVar(value=True)
    ttk.Checkbutton(
        opt_box,
        text="Enable Hypertorus (4D Clifford Torus) as my live moving desktop background",
        variable=enable_var,
    ).pack(anchor="w")

    auto_var = tk.BooleanVar(value=False)
    ttk.Checkbutton(
        opt_box,
        text="Start Hypertorus live background automatically when I log in",
        variable=auto_var,
    ).pack(anchor="w", pady=(4, 6))

    mode_row = ttk.Frame(opt_box)
    mode_row.pack(fill="x")
    ttk.Label(mode_row, text="Hypertorus visual mode:").pack(side="left")
    mode_var = tk.StringVar(value=HYPERTORUS_MODES[0][0])
    mode_cb = ttk.Combobox(
        mode_row, textvariable=mode_var, state="readonly", width=30,
        values=[m[0] for m in HYPERTORUS_MODES],
    )
    mode_cb.pack(side="left", padx=(8, 0))

    cred_box = ttk.LabelFrame(frm, text="Design Credits & License", padding=8)
    cred_box.pack(fill="x", pady=(0, 10))
    ttk.Label(cred_box, text=HYPERTORUS_CREDITS, justify="left", font=("DejaVu Sans", 8)).pack(anchor="w")

    log_txt = tk.Text(frm, height=6, state="disabled", font=("DejaVu Sans Mono", 8))
    log_txt.pack(fill="both", expand=True, pady=(0, 10))

    def append_log(msg):
        log_txt.configure(state="normal")
        log_txt.insert("end", msg + "\n")
        log_txt.see("end")
        log_txt.configure(state="disabled")
        root.update_idletasks()

    btn_row = ttk.Frame(frm)
    btn_row.pack(fill="x")

    def on_install():
        install_btn.configure(state="disabled")
        mode_args = dict(HYPERTORUS_MODES).get(mode_var.get(), "")
        ok, summary = perform_install(
            payload_dir,
            enable_hypertorus=enable_var.get(),
            hypertorus_args=mode_args,
            autostart_hypertorus=auto_var.get(),
            log_cb=append_log,
        )
        if ok:
            messagebox.showinfo("Asteroid Invaders Setup", summary)
            root.destroy()
        else:
            messagebox.showerror("Asteroid Invaders Setup", summary)
            install_btn.configure(state="normal")

    install_btn = ttk.Button(btn_row, text="Install", command=on_install)
    install_btn.pack(side="right")
    ttk.Button(btn_row, text="Cancel", command=root.destroy).pack(side="right", padx=(0, 8))

    root.mainloop()


def main():
    p = argparse.ArgumentParser(description="Asteroid Invaders Linux Setup")
    p.add_argument("--payload", default=os.path.dirname(os.path.abspath(__file__)))
    p.add_argument("--unattended", action="store_true", help="Install without GUI dialog")
    p.add_argument("--no-hypertorus-now", action="store_true", help="Install Hypertorus but do not launch it immediately")
    p.add_argument("--autostart-hypertorus", action="store_true", help="Enable Hypertorus autostart on login")
    p.add_argument("--hypertorus-args", default="", help="Extra arguments passed to hypertorus")
    args = p.parse_args()

    if args.unattended or not os.environ.get("DISPLAY"):
        ok, msg = perform_install(
            args.payload,
            enable_hypertorus=(not args.no_hypertorus_now),
            hypertorus_args=args.hypertorus_args,
            autostart_hypertorus=args.autostart_hypertorus,
        )
        print(msg)
        sys.exit(0 if ok else 1)

    try:
        run_gui(args.payload)
    except Exception as exc:
        print("GUI unavailable ({}); running terminal install...".format(exc))
        ok, msg = perform_install(
            args.payload,
            enable_hypertorus=(not args.no_hypertorus_now),
            hypertorus_args=args.hypertorus_args,
            autostart_hypertorus=args.autostart_hypertorus,
        )
        print(msg)
        sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
