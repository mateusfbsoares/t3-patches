#!/usr/bin/env bash
# Installs and starts the ui-context user service. Run again after moving the checkout.
set -euo pipefail
ROOT=$(dirname "$(readlink -f "$0")")
UNITS=${XDG_CONFIG_HOME:-$HOME/.config}/systemd/user
command -v python3 >/dev/null || { echo "Missing python3"; exit 1; }
mkdir -p "$UNITS"
{
  cat "$ROOT/t3code-ui-context.service"
  printf 'ExecStart="%s/ui-context-writer"\n' "$ROOT"
  printf '\n[Install]\nWantedBy=default.target\n'
} >"$UNITS/t3code-ui-context.service"
systemctl --user daemon-reload
systemctl --user enable t3code-ui-context.service
systemctl --user restart t3code-ui-context.service
echo "Running. Log: journalctl --user -u t3code-ui-context.service"
