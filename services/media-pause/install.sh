#!/usr/bin/env bash
# Installs and starts the media-pause user service. Run again after moving the checkout.
set -euo pipefail
ROOT=$(dirname "$(readlink -f "$0")")
UNITS=${XDG_CONFIG_HOME:-$HOME/.config}/systemd/user
python3 -c "import dbus" 2>/dev/null || { echo "Missing python3 with dbus (sudo apt install python3-dbus)"; exit 1; }
mkdir -p "$UNITS"
{
  cat "$ROOT/t3code-media-pause.service"
  printf 'ExecStart="%s/media-pause"\n' "$ROOT"
  printf '\n[Install]\nWantedBy=default.target\n'
} >"$UNITS/t3code-media-pause.service"
systemctl --user daemon-reload
systemctl --user enable t3code-media-pause.service
systemctl --user restart t3code-media-pause.service
echo "Running. Log: journalctl --user -u t3code-media-pause.service"
