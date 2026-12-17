"""Verify SHA-256 hashes of installed Asteroid Invaders files."""
import hashlib
import os
import sys


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest().lower()


def main():
    inst_dir = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
    manifest = os.path.join(inst_dir, "SHA256SUMS_INSTALL.txt")
    log_path = os.path.join(inst_dir, "sha256_verify.log")

    lines = ["Asteroid Invaders SHA-256 Integrity Verification", "=" * 48]
    all_ok = True
    checked = 0

    if not os.path.isfile(manifest):
        lines.append("ERROR: SHA256SUMS_INSTALL.txt not found.")
        all_ok = False
    else:
        with open(manifest, "r", encoding="utf-8") as f:
            for raw in f:
                raw = raw.strip()
                if not raw:
                    continue
                parts = raw.split("  ", 1)
                if len(parts) != 2:
                    continue
                expected, rel = parts[0].strip().lower(), parts[1].strip()
                target = os.path.join(inst_dir, rel)
                checked += 1
                if not os.path.isfile(target):
                    lines.append(f"FAIL  {rel}  (file missing)")
                    all_ok = False
                    continue
                actual = sha256_file(target)
                if actual == expected:
                    lines.append(f"PASS  {rel}")
                    lines.append(f"      SHA-256: {actual}")
                else:
                    lines.append(f"FAIL  {rel}")
                    lines.append(f"      Expected: {expected}")
                    lines.append(f"      Actual:   {actual}")
                    all_ok = False

    if checked == 0:
        lines.append("ERROR: No files listed in SHA256SUMS_INSTALL.txt.")
        all_ok = False

    lines.append("=" * 48)
    lines.append("STATUS: PASSED" if all_ok else "STATUS: FAILED")
    report = "\r\n".join(lines) + "\r\n"
    with open(log_path, "w", encoding="utf-8", newline="") as out:
        out.write(report)
    print(report)
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
