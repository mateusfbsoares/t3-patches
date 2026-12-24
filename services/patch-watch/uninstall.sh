#!/usr/bin/env bash
set -euo pipefail
UNITS=${XDG_CONFIG_HOME:-$HOME/.config}/systemd/user
systemctl --user disable --now t3code-patch-log.service t3code-patch-watch.timer || true
rm -f "$UNITS"/t3code-patch-log.service "$UNITS"/t3code-patch-watch.{service,timer}
systemctl --user daemon-reload
