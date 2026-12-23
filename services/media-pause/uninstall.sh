#!/usr/bin/env bash
# Stops and removes the media-pause user service.
set -euo pipefail
UNITS=${XDG_CONFIG_HOME:-$HOME/.config}/systemd/user
systemctl --user disable --now t3code-media-pause.service 2>/dev/null || true
rm -f "$UNITS/t3code-media-pause.service"
systemctl --user daemon-reload
echo "Removed."
