#!/usr/bin/env bash
# Installs and starts the thread-summaries user service. Run again after moving the checkout.
set -euo pipefail
ROOT=$(dirname "$(readlink -f "$0")")
UNITS=${XDG_CONFIG_HOME:-$HOME/.config}/systemd/user
command -v python3 >/dev/null || { echo "Missing python3"; exit 1; }
dirs=$(for tool in claude codex node; do
  if path=$(command -v "$tool"); then dirname "$path"; fi
done | awk '!seen[$0]++' | paste -sd: -)
mkdir -p "$UNITS"
{
  cat "$ROOT/thread-summaries.service"
  printf 'Environment="PATH=%s:/usr/local/bin:/usr/bin:/bin"\n' "$dirs"
  printf 'ExecStart="%s/thread-summaries"\n' "$ROOT"
  printf '\n[Install]\nWantedBy=default.target\n'
} >"$UNITS/t3code-thread-summaries.service"
systemctl --user daemon-reload
systemctl --user enable t3code-thread-summaries.service
systemctl --user restart t3code-thread-summaries.service
echo "Running. Log: journalctl --user -u t3code-thread-summaries.service"
