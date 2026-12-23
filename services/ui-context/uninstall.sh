#!/usr/bin/env bash
# Stops the ui-context user service and deletes the saved context files.
set -euo pipefail
UNITS=${XDG_CONFIG_HOME:-$HOME/.config}/systemd/user
systemctl --user disable --now t3code-ui-context.service 2>/dev/null || true
rm -f "$UNITS/t3code-ui-context.service"
systemctl --user daemon-reload
rm -rf "${T3_UI_CONTEXT_DIR:-$HOME/.t3/ui-context}"
echo "Removed."
