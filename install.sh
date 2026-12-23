#!/usr/bin/env bash
set -euo pipefail
ROOT=$(dirname "$(readlink -f "$0")")
UNITS=${XDG_CONFIG_HOME:-$HOME/.config}/systemd/user
STATE=${XDG_DATA_HOME:-$HOME/.local/share}/t3code-custom-ui
manual=false
if [[ ${1:-} == --manual ]]; then manual=true; shift; fi
if (( $# == 0 )); then set -- all; fi
"$ROOT/bin/selected-patches" "$@"
for tool in node git python3 flock; do
  command -v "$tool" >/dev/null || { echo "Missing $tool"; exit 1; }
done
command -v pnpm >/dev/null || command -v corepack >/dev/null || { echo "Install pnpm or corepack"; exit 1; }
mkdir -p "$STATE"
printf '%s\n' "$@" >"$STATE/selection.tmp"
mv "$STATE/selection.tmp" "$STATE/selection"
if "$manual"; then
  "$ROOT/bin/t3code-custom-ui-update"
else
  dirs=$(for tool in node pnpm corepack git python3 flock; do
    if path=$(command -v "$tool"); then dirname "$path"; fi
  done | awk '!seen[$0]++' | paste -sd: -)
  mkdir -p "$UNITS"
  unit() { # name script
    cat "$ROOT/systemd/$1.service"
    printf 'Environment="PATH=%s:/usr/local/bin:/usr/bin:/bin"\n' "$dirs"
    printf 'Environment="XDG_DATA_HOME=%s"\n' "${STATE%/*}"
    printf 'ExecStart="%s/bin/%s"\n' "$ROOT" "$2"
  }
  unit t3code-custom-ui t3code-custom-ui-update >"$UNITS/t3code-custom-ui.service"
  unit t3code-custom-ui-next prepare-next-version >"$UNITS/t3code-custom-ui-next.service"
  cp "$ROOT/systemd/t3code-custom-ui."{path,timer} "$ROOT/systemd/t3code-custom-ui-next.timer" "$UNITS/"
  systemctl --user daemon-reload
  systemctl --user enable --now t3code-custom-ui.path t3code-custom-ui.timer t3code-custom-ui-next.timer
  systemctl --user start t3code-custom-ui.service
fi
cat "$STATE/status"
echo "View → Use Custom Frontend… → $STATE/frontend"
