#!/usr/bin/env bash
set -euo pipefail
ROOT=$(dirname "$(readlink -f "$0")")
UNITS=${XDG_CONFIG_HOME:-$HOME/.config}/systemd/user
BIN=$HOME/.local/bin
command -v python3 >/dev/null || { echo "Missing python3"; exit 1; }
mkdir -p "$UNITS" "$BIN"
ln -sfn "$ROOT/t3-now" "$BIN/t3-now"
{
  cat "$ROOT/t3code-now-threads.service"
  printf 'ExecStart="%s/t3-now" serve\n\n[Install]\nWantedBy=default.target\n' "$ROOT"
} >"$UNITS/t3code-now-threads.service"
systemctl --user daemon-reload
systemctl --user enable t3code-now-threads.service
systemctl --user restart t3code-now-threads.service
