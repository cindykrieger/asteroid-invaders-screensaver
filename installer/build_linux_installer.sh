#!/usr/bin/env bash
# Build the single-file self-extracting Linux graphical installer:
#   dist/AsteroidInvaders_Linux_Setup.run
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
BUILD_DIR="$REPO_ROOT/build_linux"
OUT_DIR="$REPO_ROOT/dist"
OUT_FILE="$OUT_DIR/AsteroidInvaders_Linux_Setup.run"

rm -rf "$BUILD_DIR"
mkdir -p "$BUILD_DIR/payload" "$OUT_DIR"

cp "$REPO_ROOT/Asteroid_Invaders_on_Earth_A.py" "$BUILD_DIR/payload/"
cp "$REPO_ROOT/Asteroid_Invaders_in_Space_B.py" "$BUILD_DIR/payload/"
cp "$REPO_ROOT/Asteroid_Invaders_Settings.py" "$BUILD_DIR/payload/"
cp "$REPO_ROOT/Asteroids A.ico" "$BUILD_DIR/payload/"
cp "$REPO_ROOT/Asteroids B.ico" "$BUILD_DIR/payload/"
cp "$REPO_ROOT/LICENSE" "$BUILD_DIR/payload/"
cp "$REPO_ROOT/README.md" "$BUILD_DIR/payload/"
cp "$REPO_ROOT/installer/verify_sha256.py" "$BUILD_DIR/payload/"
cp "$REPO_ROOT/installer/AsteroidInvaders_Linux_Setup.py" "$BUILD_DIR/payload/"

# Generate SHA256SUMS_INSTALL.txt for the files checked by verify_sha256.py
(
  cd "$BUILD_DIR/payload"
  sha256sum \
    Asteroid_Invaders_on_Earth_A.py \
    Asteroid_Invaders_in_Space_B.py \
    Asteroid_Invaders_Settings.py \
    "Asteroids A.ico" \
    "Asteroids B.ico" \
    LICENSE > SHA256SUMS_INSTALL.txt
)

tar -czf "$BUILD_DIR/payload.tar.gz" -C "$BUILD_DIR/payload" .

cat <<'STUB' > "$OUT_FILE"
#!/usr/bin/env sh
# Asteroid Invaders — Single-File Linux Graphical Installer (.run)
# Includes Hypertorus (4D Clifford Torus) support by Carsten Steger / XScreenSaver.
set -e
TMPDIR="$(mktemp -d "${TMPDIR:-/tmp}/asteroid-invaders-setup.XXXXXX")"
trap 'rm -rf "$TMPDIR"' EXIT INT TERM
ARCHIVE_LINE="$(awk '/^__ARCHIVE_BELOW__$/ {print NR + 1; exit 0;}' "$0")"
tail -n +"$ARCHIVE_LINE" "$0" | tar -xz -C "$TMPDIR"
python3 "$TMPDIR/AsteroidInvaders_Linux_Setup.py" --payload "$TMPDIR" "$@"
exit 0
__ARCHIVE_BELOW__
STUB

cat "$BUILD_DIR/payload.tar.gz" >> "$OUT_FILE"
chmod +x "$OUT_FILE"
sha256sum "$OUT_FILE" > "$OUT_FILE.sha256"
rm -rf "$BUILD_DIR"

echo "Built: $OUT_FILE"
cat "$OUT_FILE.sha256"
