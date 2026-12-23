#!/usr/bin/env bash
# Restore the bundled frontend before removing a build.
set -euo pipefail
UNITS=${XDG_CONFIG_HOME:-$HOME/.config}/systemd/user
STATE=${XDG_DATA_HOME:-$HOME/.local/share}/t3code-custom-ui
if [[ ${1:-} == --manual ]]; then
  shift
else
  systemctl --user disable --now t3code-custom-ui.path t3code-custom-ui.timer t3code-custom-ui-next.timer
  systemctl --user stop t3code-custom-ui.service t3code-custom-ui-next.service
  rm -f "$UNITS"/t3code-custom-ui.{service,path,timer} "$UNITS"/t3code-custom-ui-next.{service,timer}
  systemctl --user daemon-reload
fi
if [[ ${1:-} == --purge ]]; then
  [[ -f $STATE/selection && ! -L $STATE && $STATE == /* ]] || exit 1
  rm -rf -- "$STATE"
else
  echo "Build files retained in $STATE"
fi
