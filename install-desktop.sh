#!/usr/bin/env bash
# Installs the desktop (AppImage) patches and keeps them applied across app updates.
#   ./install-desktop.sh [/path/to/T3-Code.AppImage]
#   ./install-desktop.sh --uninstall
set -euo pipefail
ROOT=$(dirname "$(readlink -f "$0")")
UNITS=${XDG_CONFIG_HOME:-$HOME/.config}/systemd/user
STATE=${XDG_DATA_HOME:-$HOME/.local/share}/t3code-desktop-patch
app=${1:-$(sed -n "s/^app='\(.*\)'$/\1/p" "$HOME/.t3/bin/t3" 2>/dev/null)}

if [[ ${1:-} == --uninstall ]]; then
  systemctl --user disable --now t3code-desktop-patch.{path,timer}
  app=$(sed -n "s/^app='\(.*\)'$/\1/p" "$HOME/.t3/bin/t3" 2>/dev/null)
  rm -f "$UNITS"/t3code-desktop-patch.{service,path,timer}
  systemctl --user daemon-reload
  # Put the official app back, unless an update already replaced the patched one.
  if [[ -f $app && -f $STATE/original.AppImage ]] && tail -c 64 "$app" | grep -aq t3-patches-desktop; then
    cp "$STATE/original.AppImage" "$app.restoring"
    chmod +x "$app.restoring"
    mv -f "$app.restoring" "$app"
    echo "Restored the official app. Restart T3 Code."
  fi
  exit 0
fi

for tool in unsquashfs mksquashfs python3; do
  command -v "$tool" >/dev/null || { echo "Missing $tool"; exit 1; }
done
[[ -f $app ]] || { echo "Give the AppImage path: ./install-desktop.sh /path/to/T3-Code.AppImage"; exit 1; }
app=$(readlink -f "$app")
mkdir -p "$UNITS"
cp "$ROOT/systemd/t3code-desktop-patch.timer" "$UNITS/"
sed "s|@APPIMAGE@|${app//%/%%}|" "$ROOT/systemd/t3code-desktop-patch.path" >"$UNITS/t3code-desktop-patch.path"
{
  cat "$ROOT/systemd/t3code-desktop-patch.service"
  printf 'Environment="T3_APPIMAGE=%s"\n' "${app//%/%%}"
  printf 'ExecStart="%s/bin/desktop-patch"\n' "$ROOT"
} >"$UNITS/t3code-desktop-patch.service"
systemctl --user daemon-reload
systemctl --user enable --now t3code-desktop-patch.{path,timer}
systemctl --user start t3code-desktop-patch.service
echo "Patched. It takes effect the next time T3 Code starts."
