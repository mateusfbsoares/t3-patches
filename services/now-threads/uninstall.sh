#!/usr/bin/env bash
set -euo pipefail
UNITS=${XDG_CONFIG_HOME:-$HOME/.config}/systemd/user
systemctl --user disable --now t3code-now-threads.service 2>/dev/null || true
rm -f "$UNITS/t3code-now-threads.service" "$HOME/.local/bin/t3-now"
rm -f "$HOME/.t3/now-threads.json" "$HOME/.t3/now-threads.lock"
systemctl --user daemon-reload
